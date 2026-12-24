"""Poder orchestrate - Newton ejecuta el flujo completo de skills fin-a-fin.

Skill ORCHESTRATION PIPELINE (v1).

Une los 5 skills en una sola llamada:
    task_decomposition -> agent_selection -> routing_orchestration
    -> workflow_management -> task_assignment

Responde a "dame el plan completo para este objetivo" en UNA invocacion,
sin encadenar poderes a mano. Cada etapa queda trazada (id, estado, cache).

Garantias:
  - Si una etapa falla, devuelve el error de ESA etapa con su nombre
    (no un error generico): "fallo en routing_orchestration: ...".
  - Los datos fluyen de etapa a etapa (no se re-piden a mano).
  - No ejecuta tareas (delegar): solo planifica y asigna. `ejecutar=true`
    delega la primera tarea lista al final.
  - Idempotente por objetivo si se pasa workflow_id existente.
  - Retry por etapa: si una etapa LLM devuelve una respuesta invalida
    (E_PARSE/E_VALIDATION/E_INTERNAL), se reintenta hasta `reintentos`
    veces con backoff, sin cache, registrando los intentos en la etapa.

Log: logs/orchestrate.jsonl
"""

from __future__ import annotations

import importlib
import time

from . import _llm_comun as _C

NEWTON_DIR = _C.NEWTON_DIR
LOGS_DIR = _C.LOGS_DIR
DATA_DIR = _C.DATA_DIR
LOG = _C.nuevo_log("orchestrate")


def _ok(data=None, mensaje=""):
    return _C.ok(data, mensaje)


def _error(code, detail, reintentable=None):
    return _C.error(code, detail, reintentable)


def _ts():
    return _C.ts()


def _log_append(registro):
    return _C.log_append(LOG, registro)


def _poder(nombre):
    """Importa el modulo del poder (por nombre publico)."""
    return importlib.import_module("poderes.poder_" + nombre)


def _llamar_poder(nombre, params):
    """Invoca un poder via el registro (respeta la API publica de poderes)."""
    import poderes as _P
    return _P.invocar(nombre, params)


def poder_orchestrate(params):
    """Ejecuta el pipeline completo de skills.

    params:
      - objetivo (str, requerido): el objetivo a planificar.
      - contexto (dict, opcional)
      - ejecutar (bool, opcional): delegar la primera tarea lista.
      - workflow_id (str, opcional): si ya existe, lo usa.
      - usar_cache (bool, opcional, default True)
      - reintentos (int, opcional, default 2, max 5): retry por etapa LLM
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    objetivo = params.get("objetivo")
    if not isinstance(objetivo, str) or not objetivo.strip():
        return _error("E_INVALID", "falta 'objetivo' (str no vacio)")
    objetivo = objetivo.strip()[:4000]
    contexto = params.get("contexto") or {}
    usar_cache = params.get("usar_cache", True)

    def _log(estado, extra=None):
        entrada = {"ts": _ts(), "objetivo": objetivo[:200], "estado": estado,
                   "duracion_s": round(time.monotonic() - t0, 2)}
        if extra:
            entrada.update(extra)
        _log_append(entrada)

    etapas = {}

    # Codigos que indican una respuesta LLM invalida/transitoria: la etapa
    # puede reintentarse (el LLM pudo devolver JSON incompleto o sin campo).
    REINTENTABLES = {"E_PARSE", "E_VALIDATION", "E_INTERNAL", "E_LLM",
                     "E_TIMEOUT", "E_UPSTREAM"}
    max_reintentos = params.get("reintentos", 2)
    try:
        max_reintentos = max(0, min(int(max_reintentos), 5))
    except (TypeError, ValueError):
        max_reintentos = 2

    def _ejecutar_etapa(etapa, nombre_poder, params_etapa):
        """Llama a una etapa; si el fallo es transitorio, reintenta.

        Devuelve (resultado, intentos). Sin cache en los reintentos: la
        respuesta invalida pudo haberse cacheado y hay que pedir una nueva.
        """
        intentos = 0
        while True:
            intentos += 1
            res = _llamar_poder(nombre_poder, dict(params_etapa))
            if res.get("status") == "ok":
                return res, intentos
            err = res.get("error") or {}
            codigo = err.get("code")
            if codigo not in REINTENTABLES or intentos > max_reintentos:
                return res, intentos
            # backoff exponencial corto (0.5s, 1s, ...)
            time.sleep(min(0.5 * (2 ** (intentos - 1)), 3.0))
            params_etapa = dict(params_etapa)
            params_etapa["usar_cache"] = False

    def _fallo(etapa, res, intentos=None):
        err = res.get("error") or {}
        _log("error", {"etapa": etapa, "error": err.get("code"),
                       "detalle": str(err.get("detail"))[:200],
                       "intentos": intentos})
        return _error(err.get("code") or "E_INTERNAL",
                      "fallo en %s: %s" % (etapa, err.get("detail") or "sin detalle"),
                      err.get("reintentable"))

    # --- 1. task_decomposition ---
    r, _intentos = _ejecutar_etapa(
        "task_decomposition", "task_decomposition",
        {"objetivo": objetivo, "contexto": contexto, "usar_cache": usar_cache})
    if r.get("status") != "ok":
        return _fallo("task_decomposition", r, _intentos)
    plan_td = (r.get("data") or {}).get("plan") or {}
    etapas["task_decomposition"] = {
        "ok": True, "cache": (r.get("data") or {}).get("cache"),
        "n_fases": len(plan_td.get("main_phases") or []),
        "intentos": _intentos}

    # --- 2. agent_selection ---
    r, _intentos = _ejecutar_etapa(
        "agent_selection", "agent_selection",
        {"objetivo": objetivo, "contexto": contexto, "usar_cache": usar_cache})
    if r.get("status") != "ok":
        return _fallo("agent_selection", r, _intentos)
    plan_as = (r.get("data") or {}).get("plan") or {}
    etapas["agent_selection"] = {
        "ok": True, "cache": (r.get("data") or {}).get("cache"),
        "primary": plan_as.get("primary_candidate"),
        "intentos": _intentos}

    # --- 3. routing_orchestration ---
    r, _intentos = _ejecutar_etapa(
        "routing_orchestration", "routing_orchestration",
        {"objetivo": objetivo, "contexto": contexto, "usar_cache": usar_cache})
    if r.get("status") != "ok":
        return _fallo("routing_orchestration", r, _intentos)
    plan_ro = (r.get("data") or {}).get("plan") or {}
    etapas["routing_orchestration"] = {
        "ok": True, "cache": (r.get("data") or {}).get("cache"),
        "workflow_id": plan_ro.get("workflow_id"),
        "n_tareas": len(plan_ro.get("tasks") or []),
        "intentos": _intentos}

    # --- 4. workflow_management ---
    wf_id = params.get("workflow_id") or plan_ro.get("workflow_id")
    plan_para_wf = dict(plan_ro)
    # El plan de routing puede no repetir el objetivo; el workflow debe conservarlo
    # para trazabilidad y para el auditor de calidad (hallazgo real de 0.4.0).
    plan_para_wf["objetivo"] = plan_para_wf.get("objetivo") or objetivo
    if wf_id:
        plan_para_wf["workflow_id"] = wf_id
    r = _llamar_poder("workflow_management",
                      {"accion": "iniciar", "plan": plan_para_wf})
    if r.get("status") != "ok":
        # si ya existia, tomar el estado
        if (r.get("error") or {}).get("code") == "E_CONFLICT" and wf_id:
            r2 = _llamar_poder("workflow_management",
                              {"accion": "estado", "workflow_id": wf_id})
            if r2.get("status") == "ok":
                r = r2
            else:
                return _fallo("workflow_management", r2)
        else:
            return _fallo("workflow_management", r)
    workflow = (r.get("data") or {}).get("workflow") or r.get("data")
    wf_id = (workflow or {}).get("workflow_id") or wf_id
    if isinstance(workflow, dict) and not str(workflow.get("objetivo") or "").strip():
        # Reparación controlada de workflows creados antes del fix 0.4.0:
        # solo rellena un objetivo vacío, nunca sobrescribe uno existente.
        rr = _llamar_poder("workflow_management", {
            "accion": "reparar_objetivo", "workflow_id": wf_id, "objetivo": objetivo})
        if rr.get("status") == "ok":
            workflow = (rr.get("data") or {}).get("workflow") or workflow
    etapas["workflow_management"] = {
        "ok": True, "workflow_id": wf_id,
        "estado": (workflow or {}).get("estado"),
        "siguiente": (workflow or {}).get("siguiente")}

    # --- 5. task_assignment: planificar (LLM) y aplicar las propuestas ---
    # El LLM propone el reparto de TODAS las tareas listas; las reglas
    # deterministicas validan y solo las validas se aplican.
    asignacion = None
    siguiente = (workflow or {}).get("siguiente") or []
    if siguiente:
        r = _llamar_poder("task_assignment",
                          {"accion": "planificar", "workflow_id": wf_id,
                           "aplicar": True, "usar_cache": False})
        if r.get("status") == "ok":
            data = r.get("data") or {}
            aplicadas = data.get("aplicadas") or []
            asignacion = next((a for a in aplicadas
                               if a.get("task_id") == siguiente[0]), None)                          or (aplicadas[0] if aplicadas else None)
            etapas["task_assignment"] = {
                "ok": True, "proveedor": data.get("proveedor"),
                "modelo": data.get("modelo"),
                "n_propuestas": len(data.get("assignments") or []),
                "n_aplicadas": len(aplicadas),
                "aplicadas": [{"task_id": a.get("task_id"),
                               "agent_id": a.get("agent_id")}
                              for a in aplicadas],
                "sin_asignar": data.get("sin_asignar") or [],
            }
        else:
            # fallback: asignar la primera tarea con el agente del routing
            r2 = _llamar_poder("task_assignment",
                               {"accion": "asignar", "workflow_id": wf_id,
                                "task_id": siguiente[0]})
            if r2.get("status") == "ok":
                asignacion = (r2.get("data") or {}).get("asignacion")
                etapas["task_assignment"] = {
                    "ok": True, "fallback": True,
                    "task_id": siguiente[0],
                    "agent_id": (asignacion or {}).get("agent_id")}
            else:
                etapas["task_assignment"] = {
                    "ok": False,
                    "error": (r2.get("error") or {}).get("code"),
                    "planificar_error": (r.get("error") or {}).get("code")}

    # --- 6. ejecutar (opcional): delegar la primera tarea ---
    ejecucion = None
    if params.get("ejecutar") and asignacion:
        r = _llamar_poder("delegar",
                          {"cerebro": asignacion.get("agent_id"),
                           "payload": {"objetivo": objetivo,
                                       "task_id": asignacion.get("task_id")}})
        ejecucion = {"ok": r.get("status") == "ok",
                     "cerebro": asignacion.get("agent_id")}
        if r.get("status") == "ok":
            _llamar_poder("workflow_management",
                          {"accion": "marcar", "workflow_id": wf_id,
                           "task_id": asignacion.get("task_id"),
                           "estado": "running"})
        etapas["delegar"] = ejecucion

    _log("ok", {"workflow_id": wf_id,
                "etapas": {k: (v or {}).get("ok") for k, v in etapas.items()}})
    return _ok({"objetivo": objetivo, "workflow_id": wf_id,
                "etapas": etapas, "workflow": workflow,
                "asignacion": asignacion, "ejecucion": ejecucion})
