"""Poder workflow_management - ciclo de vida de un workflow de Newton.

Skill WORKFLOW MANAGEMENT INTELLIGENCE (v1).

Gestiona el estado de un workflow ya disenado por ROUTING & ORCHESTRATION
INTELLIGENCE: que tarea esta lista, que depende de que, y si termino.
No ejecuta tareas: es la maquina de estados que coordina su ciclo de vida.

Modelo:
  - Tarea:   pending -> ready -> running -> completed
                                    \\-> failed -> (reintentar) ready
                              -> blocked (se desbloquea manualmente)
  - Workflow: pending | running | blocked | completed | failed | cancelled

Garantias:
  - No se marca 'ready' una tarea cuyas dependencias no esten completadas.
  - No se inicia un plan con dependencias inexistentes o circulares.
  - Las transiciones de estado son legales (estados finales no se salen).
  - Escritura atomica (tmp + replace) para no corromper el estado.
  - Historial de cambios con timestamp (trazabilidad).

Persistencia: data/workflow_management/<workflow_id>.json
Log:          logs/workflow_management.jsonl
"""

from __future__ import annotations

import json
import os
import re
import time
import uuid

from . import _llm_comun as _C

# --- Aliases locales (compatibilidad con el resto del modulo) ---
NEWTON_DIR = _C.NEWTON_DIR
LOGS_DIR = _C.LOGS_DIR
DATA_DIR = _C.DATA_DIR
LOG = _C.nuevo_log("workflow_management")
CACHE_DIR = _C.nuevo_cache_dir("workflow_management")
WM_WORKFLOWS_DIR = DATA_DIR / "workflow_management"


def _ok(data=None, mensaje=""):
    return _C.ok(data, mensaje)


def _error(code, detail, reintentable=None):
    return _C.error(code, detail, reintentable)


def _ts():
    return _C.ts()


def _log_append(registro):
    return _C.log_append(LOG, registro)


# --- Estados ---
ESTADOS_TAREA = ("pending", "ready", "running", "completed", "failed", "blocked")
ESTADOS_FINALES_TAREA = {"completed", "failed"}
ESTADOS_WORKFLOW = ("pending", "running", "blocked", "completed", "failed", "cancelled")

# Transiciones legales por tarea (de -> permitidos)
TRANSICIONES = {
    "pending": {"ready", "blocked"},
    "ready": {"running", "pending", "blocked"},
    "running": {"completed", "failed", "blocked"},
    "failed": {"ready", "blocked", "completed"},
    "blocked": {"pending", "ready", "running"},
    "completed": set(),  # estado final
}

ACCIONES = ("iniciar", "siguiente", "marcar", "estado", "listar", "cancelar",
            "reintentar", "reparar_objetivo")


# --------------------------------------------------------------- validacion

from . import _validacion as _V
RE_TASK_ID = _V.RE_TASK_ID


def _validar_plan_workflow(plan):
    """Valida que el plan sirva para gestionar el workflow.

    Comprueba: tasks no vacio, task_id presente y unico, dependencias
    existentes, sin ciclos, y que toda tarea refiera un agente o destino.
    Devuelve lista de problemas (vacia = ok).
    """
    problemas = []
    tareas = plan.get("tasks")
    if not isinstance(tareas, list) or not tareas:
        return ["el plan no tiene 'tasks' (lista no vacia)"]

    ids = set()
    for i, t in enumerate(tareas):
        if not isinstance(t, dict):
            problemas.append(f"tasks[{i}] no es dict")
            continue
        tid = t.get("task_id")
        if not isinstance(tid, str) or not tid.strip():
            problemas.append(f"tasks[{i}].task_id faltante")
        else:
            if not RE_TASK_ID.match(tid):
                problemas.append(f"tasks[{i}].task_id invalido: {tid!r}")
            if tid in ids:
                problemas.append(f"task_id duplicado: {tid}")
            ids.add(tid)

    for i, t in enumerate(tareas):
        if not isinstance(t, dict):
            continue
        tid = t.get("task_id")
        deps = t.get("dependencies") or t.get("dependencias") or []
        if not isinstance(deps, list):
            problemas.append(f"{tid}: dependencies debe ser lista")
            continue
        for d in deps:
            if d not in ids:
                problemas.append(f"{tid} depende de task_id inexistente: {d}")
        if not t.get("agent_id") and not t.get("destination_component"):
            problemas.append(f"{tid}: sin agent_id ni destination_component")

    # ciclos (DFS sobre las dependencias)
    grafo = {}
    for t in tareas:
        if not isinstance(t, dict):
            continue
        deps = t.get("dependencies") or t.get("dependencias") or []
        grafo[t.get("task_id")] = [d for d in deps if d in ids]
    visitando, visitados, ciclos = set(), set(), []

    def _dfs(n, ruta):
        if n in visitados:
            return
        if n in visitando:
            ciclos.append(ruta + [n])
            return
        visitando.add(n)
        for d in grafo.get(n, []):
            _dfs(d, ruta + [n])
        visitando.discard(n)
        visitados.add(n)

    for n in grafo:
        _dfs(n, [])
    for c in ciclos:
        problemas.append("dependencia circular: " + " -> ".join(str(x) for x in c))
    return problemas


# ------------------------------------------------------------- construccion

def _ruta_workflow(workflow_id):
    """Archivo JSON con el estado del workflow (nombre seguro)."""
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", str(workflow_id))[:80]
    return WM_WORKFLOWS_DIR / (safe + ".json")


def _cargar_workflow(workflow_id):
    ruta = _ruta_workflow(workflow_id)
    try:
        if ruta.is_file():
            data = json.loads(ruta.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else None
    except Exception:
        pass
    return None


def _guardar_workflow(wf):
    """Escritura atomica: tmp + replace. Devuelve True/False."""
    try:
        WM_WORKFLOWS_DIR.mkdir(parents=True, exist_ok=True)
        ruta = _ruta_workflow(wf["workflow_id"])
        tmp = ruta.with_name(ruta.name + ".tmp")
        tmp.write_text(json.dumps(wf, ensure_ascii=False, indent=2,
                                  default=str), encoding="utf-8")
        os.replace(tmp, ruta)
        return True
    except Exception:
        return False


def _progreso(tareas):
    return {
        "total": len(tareas),
        "completadas": sum(1 for t in tareas if t.get("estado") == "completed"),
        "fallidas": sum(1 for t in tareas if t.get("estado") == "failed"),
        "en_curso": sum(1 for t in tareas if t.get("estado") == "running"),
        "pendientes": sum(1 for t in tareas
                          if t.get("estado") in ("pending", "ready")),
        "bloqueadas": sum(1 for t in tareas if t.get("estado") == "blocked"),
    }


def _nueva_entrada(plan):
    """Construye el estado inicial del workflow a partir del plan de routing."""
    tareas = []
    for t in (plan.get("tasks") or []):
        if not isinstance(t, dict):
            continue
        tareas.append({
            "task_id": t.get("task_id"),
            "estado": "pending",
            "dependencias": list(t.get("dependencies") or
                                 t.get("dependencias") or []),
            "agente": t.get("agent_id") or t.get("destination_component"),
            "objetivo": t.get("objective") or t.get("expected_output"),
            "intentos": 0,
            "nota": None,
            "actualizado_en": _ts(),
        })
    return {
        "workflow_id": plan.get("workflow_id") or ("wf-" + uuid.uuid4().hex[:10]),
        "routing_id": plan.get("routing_id"),
        "objetivo": plan.get("objetivo") or "",
        "workflow_type": plan.get("workflow_type"),
        "estado": "pending",
        "creado_en": _ts(),
        "actualizado_en": _ts(),
        "tareas": tareas,
        "historial": [],
        "progreso": _progreso(tareas),
        "siguiente": [],
    }


# ------------------------------------------------------------ maquina de estados

def _calcular_siguiente(wf):
    """Tareas listas: todas sus dependencias estan completadas."""
    por_id = {t["task_id"]: t for t in wf.get("tareas") or []}
    listas = []
    for t in wf.get("tareas") or []:
        if t.get("estado") not in ("pending", "ready"):
            continue
        deps = t.get("dependencias") or []
        if all(por_id.get(d, {}).get("estado") == "completed" for d in deps):
            listas.append(t)
    return listas


def _bloqueadas_por_dependencia(wf):
    """Tareas que no pueden avanzar porque alguna dependencia fallo."""
    por_id = {t["task_id"]: t for t in wf.get("tareas") or []}
    out = []
    for t in wf.get("tareas") or []:
        if t.get("estado") not in ("pending", "ready"):
            continue
        deps = t.get("dependencias") or []
        if any(por_id.get(d, {}).get("estado") == "failed" for d in deps):
            out.append(t["task_id"])
    return out


def _sincronizar(wf):
    """Recalcula 'siguiente', progreso y estado global. Idempotente."""
    listas = _calcular_siguiente(wf)
    for t in listas:
        if t.get("estado") == "pending":
            t["estado"] = "ready"
            t["actualizado_en"] = _ts()
    wf["siguiente"] = [t["task_id"] for t in listas]
    wf["progreso"] = _progreso(wf.get("tareas") or [])
    prog = wf["progreso"]

    if wf.get("estado") in ("cancelled",):
        pass
    elif prog["total"] and prog["completadas"] == prog["total"]:
        wf["estado"] = "completed"
    elif prog["fallidas"] and prog["pendientes"] == 0 and prog["en_curso"] == 0:
        wf["estado"] = "failed"
    elif any(t.get("estado") == "blocked" for t in wf.get("tareas") or []):
        wf["estado"] = "blocked"
    elif prog["completadas"] or prog["en_curso"]:
        wf["estado"] = "running"
    else:
        wf["estado"] = "pending"
    wf["actualizado_en"] = _ts()
    return wf


def _evento(wf, accion, task_id=None, detalle=None):
    wf.setdefault("historial", []).append({
        "ts": _ts(), "accion": accion, "task_id": task_id, "detalle": detalle,
    })


def _buscar_tarea(wf, task_id):
    return next((t for t in wf.get("tareas") or []
                 if t.get("task_id") == task_id), None)


# -------------------------------------------------------------------- poder

def poder_workflow_management(params):
    """Gestiona el ciclo de vida de un workflow.

    params:
      - accion (str, requerido): iniciar | siguiente | marcar | estado |
        listar | cancelar | reintentar
      - plan (dict o str JSON): para 'iniciar' (plan de routing/orchestration)
      - workflow_id (str): identifica el workflow (salvo 'iniciar'/'listar')
      - task_id (str): tarea a marcar/reintentar
      - estado (str): running|completed|failed|blocked|pending|ready
      - nota (str, opcional): para 'marcar'
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    accion = params.get("accion")
    if not isinstance(accion, str) or not accion.strip():
        return _error("E_INVALID", "falta 'accion' (" + "|".join(ACCIONES) + ")")
    accion = accion.strip()

    def _log(estado, extra=None):
        entrada = {"ts": _ts(), "accion": accion, "estado": estado,
                   "duracion_s": round(time.monotonic() - t0, 2)}
        if extra:
            entrada.update(extra)
        _log_append(entrada)

    try:
        # ------------------------------------------------------- iniciar
        if accion == "iniciar":
            plan = params.get("plan")
            if isinstance(plan, str):
                plan, _err, _rep = _C.extraer_json(plan)
            if not isinstance(plan, dict):
                return _error("E_INVALID", "falta 'plan' (dict o JSON)")
            problemas = _validar_plan_workflow(plan)
            if problemas:
                _log("error", {"error": "E_VALIDATION", "problemas": problemas[:10]})
                return _error("E_VALIDATION", "plan invalido: " +
                              "; ".join(problemas[:10]))
            wf = _nueva_entrada(plan)
            if _cargar_workflow(wf["workflow_id"]) is not None:
                _log("error", {"error": "E_CONFLICT", "workflow_id": wf["workflow_id"]})
                return _error("E_CONFLICT",
                              "ya existe un workflow con id: " + wf["workflow_id"])
            _sincronizar(wf)
            _evento(wf, "iniciar")
            if not _guardar_workflow(wf):
                _log("error", {"error": "E_INTERNAL"})
                return _error("E_INTERNAL", "no se pudo guardar el workflow")
            _log("ok", {"workflow_id": wf["workflow_id"],
                        "n_tareas": len(wf["tareas"])})
            return _ok({"workflow": wf, "workflow_id": wf["workflow_id"]})

        # -------------------------------------------------------- listar
        if accion == "listar":
            salida = []
            if WM_WORKFLOWS_DIR.is_dir():
                for f in sorted(WM_WORKFLOWS_DIR.glob("*.json")):
                    try:
                        d = json.loads(f.read_text(encoding="utf-8"))
                        salida.append({
                            "workflow_id": d.get("workflow_id"),
                            "estado": d.get("estado"),
                            "objetivo": (d.get("objetivo") or "")[:120],
                            "progreso": d.get("progreso"),
                            "actualizado_en": d.get("actualizado_en"),
                        })
                    except Exception:
                        continue
            _log("ok", {"n": len(salida)})
            return _ok({"workflows": salida, "n": len(salida)})

        # --------------------------------------------- resto: por workflow
        workflow_id = params.get("workflow_id")
        if not isinstance(workflow_id, str) or not workflow_id.strip():
            return _error("E_INVALID", "falta 'workflow_id'")
        workflow_id = workflow_id.strip()
        wf = _cargar_workflow(workflow_id)
        if wf is None:
            return _error("E_NOT_FOUND", "workflow no encontrado: " + workflow_id)

        # ------------------------------------------------- estado / siguiente
        if accion == "reparar_objetivo":
            nuevo = params.get("objetivo")
            if not isinstance(nuevo, str) or not nuevo.strip():
                return _error("E_INVALID", "falta 'objetivo' no vacio")
            if isinstance(wf.get("objetivo"), str) and wf["objetivo"].strip():
                return _ok({"workflow": wf, "workflow_id": workflow_id,
                            "reparado": False,
                            "detalle": "el workflow ya tiene objetivo; no se sobrescribe"})
            wf["objetivo"] = nuevo.strip()
            wf["actualizado_en"] = _ts()
            _evento(wf, "reparar_objetivo", detalle="objetivo vacio completado")
            _sincronizar(wf)
            if not _guardar_workflow(wf):
                return _error("E_INTERNAL", "no se pudo guardar el objetivo reparado")
            _log("ok", {"workflow_id": workflow_id, "reparado": True})
            return _ok({"workflow": wf, "workflow_id": workflow_id,
                        "reparado": True, "detalle": "objetivo vacio completado"})

        if accion == "estado":
            _sincronizar(wf)
            _log("ok", {"workflow_id": workflow_id, "estado": wf.get("estado")})
            return _ok({"workflow": wf, "workflow_id": workflow_id,
                        "siguiente": wf.get("siguiente"),
                        "progreso": wf.get("progreso")})

        if accion == "siguiente":
            _sincronizar(wf)
            _guardar_workflow(wf)
            s = wf.get("siguiente") or []
            _log("ok", {"workflow_id": workflow_id, "siguiente": s})
            return _ok({"workflow_id": workflow_id, "siguiente": s,
                        "hay_siguiente": bool(s), "estado": wf.get("estado"),
                        "bloqueadas_por_dependencia":
                            _bloqueadas_por_dependencia(wf)})

        # --------------------------------------------------------- marcar
        if accion == "marcar":
            task_id = params.get("task_id")
            estado = params.get("estado")
            if not isinstance(task_id, str) or not task_id.strip():
                return _error("E_INVALID", "falta 'task_id'")
            if estado not in ESTADOS_TAREA:
                return _error("E_INVALID", "estado invalido: %s (use %s)"
                              % (estado, ",".join(ESTADOS_TAREA)))
            tarea = _buscar_tarea(wf, task_id)
            if tarea is None:
                return _error("E_NOT_FOUND",
                              "task_id no existe en el workflow: " + task_id)
            actual = tarea.get("estado")
            permitidos = TRANSICIONES.get(actual, set())
            if estado == actual:
                # Re-marcar el mismo estado no es una transicion: es un error
                # del llamador (antes se aceptaba en silencio, incluso para
                # 'completed', que es final).
                _log("error", {"error": "E_INVALID", "workflow_id": workflow_id,
                               "task_id": task_id, "de": actual, "a": estado,
                               "motivo": "mismo_estado"})
                return _error("E_INVALID",
                              "la tarea %s ya esta en '%s' (no es una transicion)"
                              % (task_id, actual))
            if estado not in permitidos:
                _log("error", {"error": "E_INVALID", "workflow_id": workflow_id,
                               "task_id": task_id, "de": actual, "a": estado})
                return _error("E_INVALID",
                              "transicion no permitida: %s -> %s (permite: %s)"
                              % (actual, estado, ",".join(sorted(permitidos)) or "ninguna"))
            if estado == "running":
                deps = tarea.get("dependencias") or []
                por_id = {t["task_id"]: t for t in wf.get("tareas") or []}
                faltan = [d for d in deps
                          if por_id.get(d, {}).get("estado") != "completed"]
                if faltan:
                    _log("error", {"error": "E_PRECONDITION", "workflow_id": workflow_id,
                                   "task_id": task_id, "faltan": faltan})
                    return _error("E_PRECONDITION",
                                  "no se puede iniciar: dependencias no completadas: "
                                  + ",".join(faltan))
            tarea["estado"] = estado
            tarea["nota"] = params.get("nota")
            tarea["actualizado_en"] = _ts()
            if estado == "failed":
                tarea["intentos"] = int(tarea.get("intentos") or 0) + 1
            _evento(wf, "marcar", task_id=task_id, detalle=estado)
            _sincronizar(wf)
            if not _guardar_workflow(wf):
                return _error("E_INTERNAL", "no se pudo guardar el workflow")
            _log("ok", {"workflow_id": workflow_id, "task_id": task_id,
                        "nuevo_estado": estado, "estado": wf.get("estado")})
            return _ok({"workflow_id": workflow_id, "task": tarea,
                        "progreso": wf.get("progreso"),
                        "estado": wf.get("estado"), "siguiente": wf.get("siguiente")})

        # ------------------------------------------------------ reintentar
        if accion == "reintentar":
            task_id = params.get("task_id")
            if not isinstance(task_id, str) or not task_id.strip():
                return _error("E_INVALID", "falta 'task_id'")
            tarea = _buscar_tarea(wf, task_id)
            if tarea is None:
                return _error("E_NOT_FOUND",
                              "task_id no existe en el workflow: " + task_id)
            if tarea.get("estado") != "failed":
                return _error("E_INVALID",
                              "solo se reintenta una tarea 'failed' (actual: %s)"
                              % tarea.get("estado"))
            if wf.get("estado") == "cancelled":
                return _error("E_INVALID", "el workflow esta cancelado")
            tarea["estado"] = "ready"
            tarea["actualizado_en"] = _ts()
            _evento(wf, "reintentar", task_id=task_id)
            _sincronizar(wf)
            _guardar_workflow(wf)
            _log("ok", {"workflow_id": workflow_id, "task_id": task_id})
            return _ok({"workflow_id": workflow_id, "task": tarea,
                        "estado": wf.get("estado"), "siguiente": wf.get("siguiente")})

        # -------------------------------------------------------- cancelar
        if accion == "cancelar":
            if wf.get("estado") in ("completed", "cancelled"):
                return _error("E_INVALID",
                              "no se puede cancelar un workflow %s" % wf.get("estado"))
            wf["estado"] = "cancelled"
            _evento(wf, "cancelar")
            wf["actualizado_en"] = _ts()
            _guardar_workflow(wf)
            _log("ok", {"workflow_id": workflow_id})
            return _ok({"workflow": wf, "workflow_id": workflow_id})

        return _error("E_INVALID", "accion desconocida: " + accion)
    except Exception as e:
        _log("error", {"error": "E_INTERNAL", "detalle": type(e).__name__})
        return _error("E_INTERNAL", "error interno: %s" % type(e).__name__)
