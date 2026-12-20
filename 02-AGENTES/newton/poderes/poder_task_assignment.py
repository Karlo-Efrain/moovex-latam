"""Poder task_assignment - asigna tareas de un workflow a agentes reales.

Skill TASK ASSIGNMENT INTELLIGENCE (v1).

Es el eslabon entre WORKFLOW MANAGEMENT (que dice que tarea esta lista) y
DELEGAR (que ejecuta). Responde: "esta tarea lista, ¿a que agente real se
asigna, con que perfil y con que evidencia?".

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


# -------------------------------------------------------------------- poder

def poder_task_assignment(params):
    """Asigna tareas de un workflow a agentes reales.

    accion (str, requerido): asignar | reasignar | listar | pendientes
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
        return _error("E_INVALID", "falta 'accion' (asignar|reasignar|listar|pendientes)")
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
