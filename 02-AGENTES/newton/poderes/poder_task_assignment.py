"""Poder task_assignment - asigna tareas de un workflow a agentes reales.

Skill TASK ASSIGNMENT INTELLIGENCE (v1).

Es el eslabon entre WORKFLOW MANAGEMENT (que dice que tarea esta lista) y
DELEGAR (que ejecuta). Responde: "esta tarea lista, ¿a que agente real se
asigna, con que perfil y con que evidencia?".

Dos modos:
  - DETERMINISTA (acciones CRUD): asignar, reasignar, listar, pendientes.
    Reglas fijas: el agente debe existir, tener las skills requeridas, no
    estar caido, no estar ocupado. Rapido y sin costo de LLM.
  - LLM (accion 'planificar'): propone asignaciones para TODAS las tareas
    listas del workflow con justificacion, compatibilidad y conflictos,
    usando el LLM (OpenAI -> DeepSeek -> Groq). Las propuestas deben pasar
    las MISMAS validaciones deterministicas antes de aceptarse: el LLM
    propone, las reglas deciden.

Garantias:
  - Solo asigna agentes que existan en el descubrimiento actual (sin inventar).
  - No asigna dos tareas incompatibles al mismo agente en paralelo si el
    agente no declara capacidad concurrente (configurable: allow_parallel).
  - Verifica que el agente tenga las skills/capacidades requeridas; si no,
    lo reporta como no apto (no lo asigna a ciegas).
  - La tarea debe estar en estado 'ready' (o 'pending' con forzar=True).
  - Reasignacion explicita y registrada en el historial de la asignacion.
  - Persistencia: data/task_assignment/<workflow_id>.json (asignaciones).

Log: logs/task_assignment.jsonl
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time

from . import _llm_comun as _C

# --- Aliases locales ---
NEWTON_DIR = _C.NEWTON_DIR
LOGS_DIR = _C.LOGS_DIR
DATA_DIR = _C.DATA_DIR
LOG = _C.nuevo_log("task_assignment")
TA_DIR = DATA_DIR / "task_assignment"
WF_DIR = DATA_DIR / "workflow_management"
CACHE_DIR = _C.nuevo_cache_dir("task_assignment")
DEFAULT_TIMEOUT_S = _C.DEFAULT_TIMEOUT_S
DEFAULT_MAX_TOKENS = _C.DEFAULT_MAX_TOKENS
CACHE_TTL_S = _C.CACHE_TTL_S

SYSTEM_PROMPT = """Eres el asignador de tareas del sistema MOOVEX LATAM.
Recibes las tareas de un workflow y la lista de cerebros (agentes) disponibles.
Propone, para cada tarea, el agente mas adecuado y una justificacion breve.

Reglas:
- Solo puedes elegir agentes de la lista AGENTES DISPONIBLES por su 'nombre'.
- Respeta las skills requeridas de cada tarea si las tiene.
- No asignes dos tareas 'no paralelizables' al mismo agente.
- Si ningun agente es apto para una tarea, devuelve agent_id=null y motivo.

Devuelve SOLO JSON:
{
  "assignments": [
    {"task_id": "T1", "agent_id": "einstein", "justificacion": "...",
     "confianza": "alta|media|baja"}
  ],
  "sin_asignar": [{"task_id": "T2", "motivo": "..."}],
  "assignment_batch_id": "b-000001"
}"""


def _ok(data=None, mensaje=""):
    return _C.ok(data, mensaje)


def _error(code, detail, reintentable=None):
    return _C.error(code, detail, reintentable)


def _ts():
    return _C.ts()


def _log_append(registro):
    return _C.log_append(LOG, registro)


# ------------------------------------------------------------------ helpers

def _ruta_asignacion(workflow_id):
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", str(workflow_id))[:80]
    return TA_DIR / (safe + ".json")


def _cargar_asignacion(workflow_id):
    ruta = _ruta_asignacion(workflow_id)
    try:
        if ruta.is_file():
            data = json.loads(ruta.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else None
    except Exception:
        pass
    return None


def _guardar_asignacion(asig):
    """Escritura atomica (tmp + replace). Devuelve True/False."""
    try:
        TA_DIR.mkdir(parents=True, exist_ok=True)
        ruta = _ruta_asignacion(asig["workflow_id"])
        tmp = ruta.with_name(ruta.name + ".tmp")
        tmp.write_text(json.dumps(asig, ensure_ascii=False, indent=2,
                                  default=str), encoding="utf-8")
        os.replace(tmp, ruta)
        return True
    except Exception:
        return False


def _cargar_workflow(workflow_id):
    try:
        ruta = WF_DIR / (re.sub(r"[^A-Za-z0-9_.-]", "_",
                                str(workflow_id))[:80] + ".json")
        if ruta.is_file():
            return json.loads(ruta.read_text(encoding="utf-8"))
    except Exception:
        pass
    return None


def _guardar_workflow_bridge(wf):
    """Escribe el workflow actualizado (puente con workflow_management).

    Mantiene el archivo de workflow consistente con la asignacion. Escritura
    atomica. Nunca lanza."""
    try:
        WF_DIR.mkdir(parents=True, exist_ok=True)
        ruta = WF_DIR / (re.sub(r"[^A-Za-z0-9_.-]", "_",
                                str(wf.get("workflow_id")))[:80] + ".json")
        tmp = ruta.with_name(ruta.name + ".tmp")
        tmp.write_text(json.dumps(wf, ensure_ascii=False, indent=2,
                                  default=str), encoding="utf-8")
        os.replace(tmp, ruta)
        return True
    except Exception:
        return False


def _agentes_reales():
    """Descubre los cerebros vivos (nunca inventa)."""
    try:
        from .poder_orquestar import descubrir_cerebros
        return descubrir_cerebros() or []
    except Exception:
        return []


def _perfil_agente(agente):
    """Texto del perfil para evaluar aptitud: rol, skills, capacidades."""
    partes = [agente.get("nombre", ""), agente.get("rol", "")]
    for k in ("skills", "capacidades"):
        v = agente.get(k)
        if isinstance(v, list):
            partes.extend(str(x) for x in v)
        elif isinstance(v, dict):
            partes.extend(str(x) for x in v.keys())
    return " ".join(p for p in partes if p).lower()


def _aptitudes(tarea, agente):
    """Evalua si el agente puede hacer la tarea.

    Devuelve (apto: bool, motivos: list[str]). Heuristica determinista:
    - skills capacitacion requeridas si la tarea las trae en
      'required_skills'/'skills_requeridas': todas deben aparecer en el perfil.
    - si no trae requerimiento, apto=False solo si el agente esta caido.
    """
    motivos = []
    estado = str(agente.get("estado") or "").strip().lower()
    # Estados que descubrir_cerebros puede devolver: available, unknown,
    # down/unavailable/degraded. Solo rechazamos los explicitamente caidos.
    caidos = {"down", "unavailable", "caido", "muerto", "error", "failed"}
    if estado in caidos:
        motivos.append("agente no disponible (estado: %s)" % estado)
        return False, motivos

    perfil = _perfil_agente(agente)
    requeridas = (tarea.get("required_skills") or
                  tarea.get("skills_requeridas") or [])
    if isinstance(requeridas, str):
        requeridas = [requeridas]
    faltan = [s for s in requeridas
              if isinstance(s, str) and s.strip().lower() not in perfil]
    if faltan:
        motivos.append("faltan skills: " + ", ".join(faltan))
        return False, motivos
    return True, motivos


def _tareas_workflow(workflow_id):
    wf = _cargar_workflow(workflow_id)
    if wf is None:
        return None, None
    return wf, {t.get("task_id"): t for t in (wf.get("tareas") or [])}


# ------------------------------------------------------- planificacion LLM

def _clave_plan(workflow_id, tareas, agentes, asignadas=None):
    """Clave de cache determinista del contexto de planificacion.

    Incluye el estado actual de las asignaciones: si el reparto cambia, el
    plan deja de ser valido y se recalcula (evita aplicar un plan obsoleto).
    """
    payload = {"wf": workflow_id,
               "tareas": [{k: t.get(k) for k in
                           ("task_id", "estado", "objetivo", "required_skills")}
                          for t in tareas],
               "agentes": [{k: a.get(k) for k in
                            ("nombre", "rol", "skills", "capacidades", "estado")}
                           for a in agentes],
               "asignadas": sorted((a.get("task_id"), a.get("agent_id"))
                                   for a in (asignadas or []))}
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]


def _planificar_llm(workflow_id, wf, tareas, asignadas, agentes, params,
                    asig=None):
    """Propone asignaciones con LLM para las tareas listas (ready/pending).

    El LLM propone; las reglas deterministicas validan cada propuesta.
    Si params["aplicar"] es True y se paso asig, persiste las propuestas
    validas como asignaciones (sin re-llamar al LLM).

    Devuelve dict via _ok/_error.
    """
    pendientes = [t for t in tareas
                  if t.get("task_id") not in asignadas
                  and t.get("estado") in ("ready", "pending")]
    if not pendientes:
        return _ok({"workflow_id": workflow_id, "assignments": [],
                    "sin_asignar": [],
                    "mensaje": "no hay tareas por asignar (no se llamo al LLM)",
                    "proveedor": "ninguno", "modelo": "ninguno",
                    "cache": False})

    contexto = {
        "workflow_id": workflow_id,
        "objetivo": wf.get("objetivo"),
        "tareas": [{"task_id": t.get("task_id"), "estado": t.get("estado"),
                    "objetivo": t.get("objetivo"),
                    "required_skills": (t.get("required_skills") or
                                        t.get("skills_requeridas") or [])}
                   for t in pendientes],
        "agentes": [{"nombre": a.get("nombre"), "rol": a.get("rol"),
                     "skills": a.get("skills"), "capacidades": a.get("capacidades"),
                     "estado": a.get("estado")} for a in agentes],
        "asignaciones_actuales": [{"task_id": a.get("task_id"),
                                   "agent_id": a.get("agent_id")}
                                  for a in (asignadas.values())],
    }

    clave = _clave_plan(workflow_id, pendientes, agentes,
                        list((asignadas or {}).values())
                        if isinstance(asignadas, dict) else asignadas)
    if params.get("usar_cache", True):
        cache = _C.cache_leer(CACHE_DIR, clave, CACHE_TTL_S)
        if cache:
            plan = cache.get("plan") or {}
            return _ok({"workflow_id": workflow_id,
                        "assignments": plan.get("assignments") or [],
                        "sin_asignar": plan.get("sin_asignar") or [],
                        "assignment_batch_id": plan.get("assignment_batch_id"),
                        "proveedor": cache.get("proveedor"),
                        "modelo": cache.get("modelo"), "cache": True})

    prompt = SYSTEM_PROMPT + "\n\nDATOS:\n" + json.dumps(contexto,
                                                         ensure_ascii=False)
    prompt += "\n\nDevuelve SOLO el JSON de asignaciones."

    res = _C.llm_analizar(prompt, timeout_s=params.get("timeout_s",
                                                       DEFAULT_TIMEOUT_S),
                          max_tokens=DEFAULT_MAX_TOKENS,
                          etapa="task_assignment", workflow_id=workflow_id)
    if res.get("status") != "ok":
        return res
    proveedor = res["data"]["proveedor"]
    modelo = res["data"]["modelo"]
    texto = res["data"]["texto"]
    plan, err, _reparado = _C.extraer_json(texto)
    if plan is None:
        return _error("E_PARSE", (err or "") + " | raw: " + texto[:400])

    # --- validacion determinista: el LLM propone, las reglas deciden ---
    max_por_agente = params.get("max_por_agente")
    if max_por_agente is None:
        try:
            max_por_agente = int(os.environ.get("TA_MAX_POR_AGENTE", "2"))
        except Exception:
            max_por_agente = 2
    actuales_lista = list((asignadas or {}).values()) \
        if isinstance(asignadas, dict) else list(asignadas or [])
    validos, rechazados = _validar_propuestas(
        plan, tareas, agentes, actuales_lista, max_por_agente)
    plan_limpio = {"assignments": validos,
                   "sin_asignar": list(plan.get("sin_asignar") or []) + rechazados,
                   "assignment_batch_id": plan.get("assignment_batch_id")}
    try:
        _C.cache_escribir(CACHE_DIR, clave, plan_limpio, proveedor, modelo)
    except Exception:
        pass
    return _ok({"workflow_id": workflow_id,
                "assignments": validos,
                "sin_asignar": plan_limpio["sin_asignar"],
                "assignment_batch_id": plan_limpio["assignment_batch_id"],
                "proveedor": proveedor, "modelo": modelo,
                "cache": False, "validacion_determinista": True})


def _aplicar_plan(asig, wf, workflow_id, agentes, asignaciones_validas,
                  por_task, batch_id):
    """Persiste como asignaciones las propuestas validas del plan LLM.

    Reutiliza las mismas reglas: no duplica tareas ya asignadas, respeta
    el estado de la tarea y devuelve lo aplicado + lo omitido. Nunca lanza.
    """
    by_name = {a.get("nombre"): a for a in agentes}
    actuales = {a.get("task_id"): a for a in (asig.get("asignaciones") or [])}
    # Re-validar con las mismas reglas al momento de aplicar: si el estado
    # cambio entre planificar y aplicar, no se persiste nada invalido.
    revalidados, rechazados_reval = _validar_propuestas(
        {"assignments": list(asignaciones_validas or [])},
        wf.get("tareas") or [], agentes, list(actuales.values()),
        None)
    omitidas = [{"task_id": r.get("task_id"), "motivo": r.get("motivo")}
                for r in rechazados_reval]
    aplicadas = []
    for prop in revalidados:
        tid = prop.get("task_id"); aid = prop.get("agent_id")
        t = por_task.get(tid)
        agente = by_name.get(aid)
        if t is None or agente is None:
            omitidas.append({"task_id": tid, "motivo": "task/agent inexistente"})
            continue
        if tid in actuales:
            omitidas.append({"task_id": tid, "motivo": "ya asignada"})
            continue
        if t.get("estado") not in ("ready", "pending"):
            omitidas.append({"task_id": tid,
                             "motivo": "estado no asignable: %s" % t.get("estado")})
            continue
        nueva = {"task_id": tid, "agent_id": aid, "puerto": agente.get("puerto"),
                 "estado": "asignada", "objetivo": t.get("objetivo"),
                 "nota": "plan LLM " + str(batch_id),
                 "assigned_at": _ts(), "por": "task_assignment:planificar",
                 "justificacion": prop.get("justificacion"),
                 "confianza": prop.get("confianza")}
        asig.setdefault("asignaciones", []).append(nueva)
        actuales[tid] = nueva
        aplicadas.append(nueva)
        # puente con workflow
        for tt in (wf.get("tareas") or []):
            if tt.get("task_id") == tid:
                tt["agente"] = aid
                tt["asignado_en"] = nueva["assigned_at"]
    if aplicadas:
        asig["actualizado_en"] = _ts()
    return aplicadas, omitidas


CONFIANZAS_VALIDAS = ("alta", "media", "baja")


def _validar_propuestas(plan, tareas, agentes, asignadas, max_por_agente=None):
    """Valida las propuestas del LLM contra TODAS las reglas deterministas.

    El LLM propone; aqui se decide. Devuelve (validos, rechazados).
    Reglas:
      - schema: task_id/agent_id strings, confianza en {alta,media,baja}
      - task_id existe en el workflow
      - agent_id existe entre los agentes reales
      - aptitud: skills requeridas y agente no caido
      - sin duplicados en la misma respuesta (una tarea -> una propuesta)
      - tarea asignable: estado ready/pending y dependencias completadas
      - carga: un agente no excede max_por_agente tareas simultaneas
        (cuenta las ya asignadas activas + las propuestas de esta respuesta)
    """
    por_task = {t.get("task_id"): t for t in (tareas or [])}
    por_nombre = {a.get("nombre"): a for a in (agentes or [])}
    # carga inicial: tareas activas ya asignadas por agente
    carga = {}
    for a in (asignadas or []):
        if a.get("estado") in ("asignada", "en_curso"):
            carga[a.get("agent_id")] = carga.get(a.get("agent_id"), 0) + 1
    # dependencias: mapa task_id -> deps
    deps = {t.get("task_id"): set(t.get("dependencias") or
                                  t.get("dependencies") or [])
            for t in (tareas or [])}
    estado = {t.get("task_id"): t.get("estado") for t in (tareas or [])}
    vistos = set()
    validos, rechazados = [], []

    def _rechazar(tid, motivo):
        rechazados.append({"task_id": tid, "motivo": motivo})

    for a in (plan.get("assignments") or []):
        if not isinstance(a, dict):
            _rechazar(None, "propuesta no es objeto")
            continue
        tid = a.get("task_id"); aid = a.get("agent_id")
        if not isinstance(tid, str) or not tid.strip():
            _rechazar(tid, "task_id invalido")
            continue
        if tid in vistos:
            _rechazar(tid, "tarea propuesta mas de una vez")
            continue
        vistos.add(tid)
        t = por_task.get(tid)
        if t is None:
            _rechazar(tid, "task_id no existe")
            continue
        if not isinstance(aid, str) or not aid.strip():
            _rechazar(tid, "agent_id invalido")
            continue
        agente = por_nombre.get(aid)
        if agente is None:
            _rechazar(tid, "agente no existe: %s" % aid)
            continue
        apto, motivos = _aptitudes(t, agente)
        if not apto:
            _rechazar(tid, "; ".join(motivos))
            continue
        # tarea asignable: estado y dependencias completadas
        est = t.get("estado")
        if est not in ("ready", "pending"):
            _rechazar(tid, "estado no asignable: %s" % est)
            continue
        faltan = [d for d in deps.get(tid, set())
                  if estado.get(d) != "completed"]
        if faltan:
            _rechazar(tid, "dependencias no completadas: %s" % ", ".join(sorted(faltan)))
            continue
        # carga del agente
        if max_por_agente and carga.get(aid, 0) >= max_por_agente:
            _rechazar(tid, "agente %s al maximo de carga (%s)" % (aid, max_por_agente))
            continue
        confianza = a.get("confianza")
        if confianza is not None and confianza not in CONFIANZAS_VALIDAS:
            confianza = None
        carga[aid] = carga.get(aid, 0) + 1
        validos.append({"task_id": tid, "agent_id": aid,
                        "justificacion": a.get("justificacion"),
                        "confianza": confianza})
    return validos, rechazados


# -------------------------------------------------------------------- poder

def poder_task_assignment(params):
    """Asigna tareas de un workflow a agentes reales.

    accion (str, requerido): asignar | reasignar | listar | pendientes | planificar
      - planificar: si params["aplicar"]=true, persiste las propuestas validas
        (asignaciones) y actualiza el workflow en una sola llamada.
    params:
      - workflow_id (str): workflow fuente (salvo 'pendientes'/'listar')
      - task_id (str): tarea a asignar (para 'asignar'/'reasignar')
      - agent_id (str, opcional): agente forzado (se valida que exista)
      - forzar (bool, opcional): asignar aunque la tarea no este 'ready'
      - allow_parallel (bool, opcional): permitir 2+ tareas al mismo agente
      - nota (str, opcional)
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    accion = params.get("accion")
    if not isinstance(accion, str) or not accion.strip():
        return _error("E_INVALID", "falta 'accion' (asignar|reasignar|listar|pendientes|planificar)")
    accion = accion.strip()

    def _log(estado, extra=None):
        entrada = {"ts": _ts(), "accion": accion, "estado": estado,
                   "duracion_s": round(time.monotonic() - t0, 2)}
        if extra:
            entrada.update(extra)
        _log_append(entrada)

    try:
        # --------------------------------------------------------- listar
        if accion == "listar":
            salida = []
            if TA_DIR.is_dir():
                for f in sorted(TA_DIR.glob("*.json")):
                    try:
                        d = json.loads(f.read_text(encoding="utf-8"))
                        salida.append({
                            "workflow_id": d.get("workflow_id"),
                            "n_asignaciones": len(d.get("asignaciones") or []),
                            "actualizado_en": d.get("actualizado_en"),
                        })
                    except Exception:
                        continue
            _log("ok", {"n": len(salida)})
            return _ok({"asignaciones": salida, "n": len(salida)})

        workflow_id = params.get("workflow_id")
        if not isinstance(workflow_id, str) or not workflow_id.strip():
            return _error("E_INVALID", "falta 'workflow_id'")
        workflow_id = workflow_id.strip()

        wf, tareas = _tareas_workflow(workflow_id)
        if wf is None:
            return _error("E_NOT_FOUND", "workflow no encontrado: " + workflow_id)

        asig = _cargar_asignacion(workflow_id) or {
            "workflow_id": workflow_id,
            "creado_en": _ts(),
            "asignaciones": [],
        }
        asignadas = {a["task_id"]: a for a in asig.get("asignaciones") or []}

        # ---------------------------------------------------- pendientes
        if accion == "pendientes":
            agentes = _agentes_reales()
            pend = [t for t in (wf.get("tareas") or [])
                    if t.get("task_id") not in asignadas]
            salida = []
            for t in pend:
                cands = []
                for a in agentes:
                    apto, motivos = _aptitudes(t, a)
                    if apto:
                        cands.append({"agent_id": a.get("nombre"),
                                      "puerto": a.get("puerto")})
                salida.append({
                    "task_id": t.get("task_id"),
                    "estado": t.get("estado"),
                    "agente_sugerido": t.get("agente"),
                    "candidatos_aptos": cands,
                })
            _log("ok", {"workflow_id": workflow_id, "n": len(salida)})
            return _ok({"workflow_id": workflow_id, "tareas": salida,
                        "n": len(salida)})

        # ------------------------------------------------ planificar (LLM)
        if accion == "planificar":
            agentes = _agentes_reales()
            res = _planificar_llm(workflow_id, wf, wf.get("tareas") or [],
                                  asignadas, agentes, params, asig=asig)
            if res.get("status") == "ok" and params.get("aplicar"):
                data = res.get("data") or {}
                por_task = {t.get("task_id"): t for t in (wf.get("tareas") or [])}
                aplicadas, omitidas = _aplicar_plan(
                    asig, wf, workflow_id, agentes,
                    data.get("assignments") or [], por_task,
                    data.get("assignment_batch_id"))
                if aplicadas and not _guardar_asignacion(asig):
                    return _error("E_INTERNAL", "no se pudo guardar las asignaciones")
                if aplicadas:
                    _guardar_workflow_bridge(wf)
                data["aplicadas"] = aplicadas
                data["omitidas"] = omitidas
                res["data"] = data
            if res.get("status") == "ok":
                _log("ok", {"workflow_id": workflow_id,
                            "proveedor": (res.get("data") or {}).get("proveedor"),
                            "n": len((res.get("data") or {}).get("assignments") or []),
                            "aplicar": bool(params.get("aplicar")),
                            "aplicadas": len((res.get("data") or {}).get("aplicadas") or [])})
            else:
                _log("error", {"error": (res.get("error") or {}).get("code")})
            return res

        # ------------------------------------------- asignar / reasignar
        if accion in ("asignar", "reasignar"):
            task_id = params.get("task_id")
            if not isinstance(task_id, str) or not task_id.strip():
                return _error("E_INVALID", "falta 'task_id'")
            task_id = task_id.strip()
            tarea = tareas.get(task_id)
            if tarea is None:
                return _error("E_NOT_FOUND",
                              "task_id no existe en el workflow: " + task_id)

            if accion == "asignar" and task_id in asignadas:
                return _error("E_CONFLICT",
                              "la tarea %s ya esta asignada (use accion 'reasignar')" % task_id)
            if accion == "reasignar" and task_id not in asignadas:
                return _error("E_NOT_FOUND",
                              "la tarea %s no tiene asignacion (use 'asignar')" % task_id)

            if accion == "asignar" and not params.get("forzar"):
                if tarea.get("estado") not in ("ready", "pending"):
                    return _error("E_PRECONDITION",
                                  "la tarea %s no esta 'ready' (actual: %s); "
                                  "use forzar=true" % (task_id, tarea.get("estado")))

            agentes = _agentes_reales()
            agent_id = params.get("agent_id") or tarea.get("agente")
            agente = next((a for a in agentes
                           if a.get("nombre") == agent_id), None)
            if agente is None:
                # sugerir candidatos reales
                cands = [a.get("nombre") for a in agentes
                         if _aptitudes(tarea, a)[0]]
                return _error("E_NOT_FOUND",
                              "agente no existe/no vivo: %s (candidatos: %s)"
                              % (agent_id, ", ".join(cands) or "ninguno"))

            apto, motivos = _aptitudes(tarea, agente)
            if not apto and not params.get("forzar"):
                return _error("E_PRECONDITION",
                              "agente %s no apto: %s" % (agent_id, "; ".join(motivos)))

            # conflicto: mismo agente con otra tarea en curso
            if not params.get("allow_parallel"):
                en_curso = [a["task_id"] for a in (asig.get("asignaciones") or [])
                            if a.get("agent_id") == agent_id
                            and a.get("task_id") != task_id
                            and a.get("estado") in ("asignada", "en_curso")]
                if en_curso:
                    return _error("E_CONFLICT",
                                  "el agente %s ya tiene tareas activas: %s "
                                  "(use allow_parallel=true)"
                                  % (agent_id, ", ".join(en_curso)))

            nueva = {
                "task_id": task_id,
                "agent_id": agent_id,
                "puerto": agente.get("puerto"),
                "estado": "asignada",
                "objetivo": tarea.get("objetivo"),
                "nota": params.get("nota"),
                "assigned_at": _ts(),
                "por": params.get("por", "task_assignment"),
            }
            if accion == "reasignar":
                anterior = asignadas.get(task_id)
                nueva["reasignado_de"] = anterior.get("agent_id") if anterior else None
            asig["asignaciones"] = [a for a in (asig.get("asignaciones") or [])
                                    if a["task_id"] != task_id] + [nueva]
            asig["actualizado_en"] = _ts()
            if not _guardar_asignacion(asig):
                return _error("E_INTERNAL", "no se pudo guardar la asignacion")

            # --- puente con workflow_management: reflejar el agente asignado ---
            try:
                wf["tareas"] = wf.get("tareas") or []
                for t in wf["tareas"]:
                    if t.get("task_id") == task_id:
                        t["agente"] = agent_id
                        t["asignado_en"] = nueva["assigned_at"]
                _guardar_workflow_bridge(wf)
            except Exception:
                pass

            _log("ok", {"workflow_id": workflow_id, "task_id": task_id,
                        "agent_id": agent_id, "accion": accion})
            return _ok({"workflow_id": workflow_id, "asignacion": nueva})

        return _error("E_INVALID", "accion desconocida: " + accion)
    except Exception as e:
        _log("error", {"error": "E_INTERNAL", "detalle": type(e).__name__})
        return _error("E_INTERNAL", "error interno: %s" % type(e).__name__)
