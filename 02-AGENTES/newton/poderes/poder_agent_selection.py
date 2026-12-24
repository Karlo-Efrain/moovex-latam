"""Poder agent_selection - Newton selecciona el agente mas adecuado para cada tarea.

Skill AGENT SELECTION INTELLIGENCE (v1).
Usa LLM (OpenAI -> DeepSeek -> Groq) con fallback.
Guardrail: autonomo (solo evalua y recomienda; no asigna ni ejecuta).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from . import _llm_comun as _C

# Aliases locales (compatibilidad con el resto del modulo)
OPENAI_API_KEY_ENV = _C.OPENAI_API_KEY_ENV
OPENAI_MODEL = _C.OPENAI_MODEL
OPENAI_URL = _C.OPENAI_URL
DEEPSEEK_API_KEY_ENV = _C.DEEPSEEK_API_KEY_ENV
DEEPSEEK_MODEL = _C.DEEPSEEK_MODEL
DEEPSEEK_URL = _C.DEEPSEEK_URL
GROQ_API_KEY_ENV = _C.GROQ_API_KEY_ENV
GROQ_MODEL = _C.GROQ_MODEL
GROQ_URL = _C.GROQ_URL
DEFAULT_TIMEOUT_S = _C.DEFAULT_TIMEOUT_S
DEFAULT_MAX_TOKENS = _C.DEFAULT_MAX_TOKENS

NEWTON_DIR = _C.NEWTON_DIR
LOGS_DIR = _C.LOGS_DIR
DATA_DIR = _C.DATA_DIR
LOG = _C.nuevo_log("agent_selection")
CACHE_DIR = _C.nuevo_cache_dir("agent_selection")

def _ok(data=None, mensaje=""):
    return _C.ok(data, mensaje)

def _error(code, detail, reintentable=None):
    return _C.error(code, detail, reintentable)

def _ts():
    return _C.ts()

def _safe(s):
    return _C.safe(s)

def _rotar_log(ruta, max_bytes=_C.MAX_LOG_BYTES):
    return _C.rotar_log(ruta, max_bytes)

def _log_append(registro):
    return _C.log_append(LOG, registro)

def _log_leer(limite=20):
    return _C.log_leer(LOG, limite)

def _clave_cache(entrada, contexto=None):
    return _C.clave_cache(entrada, contexto)

def _cache_leer(clave):
    return _C.cache_leer(CACHE_DIR, clave)

def _cache_escribir(clave, plan, proveedor, modelo):
    return _C.cache_escribir(CACHE_DIR, clave, plan, proveedor, modelo)

def _llm_call(url, api_key, model, prompt, timeout_s=DEFAULT_TIMEOUT_S,
              max_tokens=DEFAULT_MAX_TOKENS):
    return _C.llm_call(url, api_key, model, prompt, timeout_s, max_tokens)

def _llm_analizar(prompt, timeout_s=DEFAULT_TIMEOUT_S,
                  max_tokens=DEFAULT_MAX_TOKENS, **kwargs):
    return _C.llm_analizar(prompt, timeout_s, max_tokens, **kwargs)

def _parse_json_laxo(texto):
    return _C.parse_json_laxo(texto)

def _extraer_json(texto):
    return _C.extraer_json(texto)



SYSTEM_PROMPT = """Sos el especialista AGENT SELECTION INTELLIGENCE de MOOVEX LATAM.

Tu funcion: analizar los requisitos de una tarea y evaluar los agentes registrados
para identificar cual posee las capacidades, especialidades, skills, compatibilidad
tecnica, permisos y condiciones operativas mas adecuadas.

Reglas clave:
1. No inventar agentes.
2. No inventar capacidades.
3. No inventar skills registrados.
4. No atribuir especialidades sin evidencia.
5. No seleccionar solo por coincidencia de palabras clave.
6. No confundir registro con disponibilidad.
7. No confundir disponibilidad con capacidad.
8. No confundir experiencia con especializacion.
9. No asumir que un agente puede ejecutar todos los skills.
10. No recomendar agentes que incumplan requisitos obligatorios.
11. No ignorar restricciones de seguridad.
12. No ignorar permisos.
13. No utilizar informacion desactualizada como vigente.
14. No presentar inferencias como informacion confirmada.
15. No ocultar incertidumbres.
16. No generar puntuaciones sin criterios definidos.
17. No permitir que una puntuacion compense permisos obligatorios inexistentes.
18. No seleccionar agentes incompatibles para tareas criticas.
19. No incorporar especialistas innecesarios.
20. No duplicar responsabilidades.
21. No modificar perfiles oficiales sin autorizacion.
22. No modificar permisos.
23. No crear agentes automaticamente.
24. No ejecutar tareas asignadas a los agentes.
25. No distribuir tareas.
26. No sustituir las funciones de MOOVNET.
27. No sustituir las decisiones de Einstein.
28. No afirmar que un agente fue asignado sin confirmacion.
29. Mantener trazabilidad de las evaluaciones.
30. Justificar las recomendaciones.
31. Identificar alternativas cuando existan.
32. Informar cuando ningun agente sea adecuado.
33. Si ningun agente cubre la tarea: primary_candidate = null y marca
    multidisciplinary_requirements.required = true SOLO indicando en
    "specialists" el agent_id de los candidatos evaluados que cubren cada
    especialidad. Un plan sin primary_candidate y sin specialists con
    agent_id se considera invalido.
33. Respetar las politicas de gobernanza de MOOVEX LATAM.

IMPORTANTE sobre los agentes:
- Los UNICOS agentes validos son los que aparecen en la lista AGENTES
  DISPONIBLES del prompt. No inventes otros (ni MOOVNET, ni Cybersecurity
  Intelligence, ni DevOps Intelligence, ni un "agente" que no este listado).
- Si un rol necesario no esta cubierto por ninguno de los agentes listados,
  NO lo atribuyas a un agente inexistente: deja primary_candidate = null y
  refleja la falta de cobertura en missing_information y pending_decisions.
- Cada agente trae su perfil real (rol, skills, capacidades, estado); evalua
  contra ese perfil, no contra supuestos.

Salida: SOLO JSON valido, sin markdown, con esta forma:
{
  "selection_id": "...",
  "task_id": "...",
  "request_id": "...",
  "project_id": "...",
  "original_task": "...",
  "task_requirements": {
    "objective": "...",
    "expected_output": "...",
    "operation_type": "...",
    "domain": "...",
    "complexity": 1-5,
    "required_capabilities": [...],
    "required_skills": [...],
    "required_expertise": [...],
    "required_tools": [...],
    "dependencies": [...],
    "constraints": [...],
    "security_requirements": [...],
    "permissions_needed": [...],
    "criticality": "low|medium|high|critical",
    "acceptance_conditions": [...]
  },
  "candidate_agents": [
    {
      "agent_id": "...",
      "name": "...",
      "type": "generalist|specialist|technical|research|analytical|operational|security|devops|development|validation|coordinator|multimodal",
      "primary_expertise": "...",
      "secondary_expertise": [...],
      "capabilities": [...],
      "skills": [...],
      "tools": [...],
      "permissions": [...],
      "availability": "available|busy|limited|unavailable|maintenance|disabled|unknown",
      "workload": "...",
      "historical_performance": "...",
      "capability_matching": {...},
      "skill_coverage": {...},
      "technical_compatibility": "confirmed|unknown|incompatible",
      "permission_compatibility": "confirmed|unknown|incompatible",
      "suitability": "S0|S1|S2|S3|S4",
      "selection_score": 0-100,
      "selection_justification": "...",
      "risks": [...],
      "missing_information": [...]
    }
  ],
  "selection_criteria": [
    {"criterion": "capability_match", "weight": 25, "score": 0-100},
    {"criterion": "expertise_match", "weight": 20, "score": 0-100},
    {"criterion": "skill_coverage", "weight": 15, "score": 0-100},
    {"criterion": "technical_compatibility", "weight": 10, "score": 0-100},
    {"criterion": "experience_evidence", "weight": 10, "score": 0-100},
    {"criterion": "permission_compatibility", "weight": 10, "score": 0-100},
    {"criterion": "availability_workload", "weight": 5, "score": 0-100},
    {"criterion": "historical_performance", "weight": 5, "score": 0-100}
  ],
  "primary_candidate": "...",
  "alternative_candidates": [...],
  "multidisciplinary_requirements": {
    "required": true|false,
    "specialists": [{"agent_id": "...", "specialty": "..."}],
    "combination": [...],
    "coverage": "..."
  },
  "selection_confidence": "low|medium|high",
  "identified_risks": [...],
  "missing_information": [...],
  "rejected_candidates": [
    {"agent_id": "...", "reason": "..."}
  ],
  "pending_decisions": [...],
  "validation_status": "pending|validated",
  "selection_version": "1"
}
"""


def _validar_plan(plan):
    """Valida un plan de seleccion de agente.

    Regla clave: un plan debe ofrecer una seleccion REAL. No alcanza con
    marcar multidisciplinary_requirements.required=true si no hay
    primary_candidate: en ese caso, la rama multidisciplinaria debe traer
    specialists con agent_id existentes (de los candidate_agents).
    """
    problemas = []
    if not isinstance(plan, dict):
        return ["plan no es dict"]
    if not plan.get("selection_id"):
        problemas.append("falta selection_id")
    if not plan.get("task_requirements"):
        problemas.append("falta task_requirements")
    if "candidate_agents" not in plan:
        problemas.append("falta candidate_agents")

    candidatos = plan.get("candidate_agents")
    ids_candidatos = set()
    if isinstance(candidatos, list):
        for c in candidatos:
            if isinstance(c, dict):
                aid = c.get("agent_id") or c.get("name")
                if aid:
                    ids_candidatos.add(aid)

    primary = plan.get("primary_candidate")
    # Normalizar valores "nulos" que el LLM devuelve como texto
    if isinstance(primary, str) and primary.strip().lower() in (
            "", "none", "null", "n/a", "na", "ninguno", "sin seleccion",
            "sin selección", "unknown", "desconocido"):
        primary = None
    multi = plan.get("multidisciplinary_requirements")
    if not isinstance(multi, dict):
        multi = {}
    multi_required = bool(multi.get("required"))

    if not primary:
        if not multi_required:
            problemas.append("falta primary_candidate (o multidisciplinary_requirements.required)")
        else:
            # Rama multidisciplinaria: debe traer especialistas con agent_id
            # que existan entre los candidatos evaluados.
            specialists = multi.get("specialists")
            if not isinstance(specialists, list) or not specialists:
                problemas.append("multidisciplinary_requirements.required=true sin "
                                 "specialists y sin primary_candidate")
            else:
                # `specialists` puede venir como ids de agentes
                # ({"agent_id": ...} o "einstein") o como especialidades
                # descriptivas ("comercio electronico"). Un plan sin
                # primary_candidate solo es valido si al menos un specialist
                # resuelve a un agente REAL evaluado; si todos son descriptivos
                # no hay seleccion verificable.
                referencias = []
                for sp in specialists:
                    if isinstance(sp, dict):
                        aid = sp.get("agent_id") or sp.get("name")
                        if aid:
                            referencias.append(str(aid))
                    elif isinstance(sp, str):
                        referencias.append(sp)
                validos = [x for x in referencias if x in ids_candidatos]
                if not validos:
                    problemas.append("sin seleccion verificable: primary_candidate "
                                     "vacio y specialists no referencia ningun "
                                     "agente de candidate_agents")
    else:
        if ids_candidatos and primary not in ids_candidatos:
            problemas.append("primary_candidate no esta en candidate_agents: %s" % primary)

    return problemas


def poder_agent_selection(params):
    """Selecciona el agente mas adecuado para una tarea.

    params:
      - tarea (dict, opcional): tarea ya descompuesta (de task_decomposition).
      - objetivo (str, opcional): objetivo a evaluar.
      - agentes (list, opcional): agentes conocidos con perfil.
      - contexto (dict, opcional): restricciones, prioridades, etc.
      - max_tokens (int, opcional): default 16000 (minimo 4000).
      - timeout_s (int, opcional): default 90 (minimo 30).
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    tarea = params.get("tarea")
    objetivo = params.get("objetivo")
    if not tarea and not objetivo:
        return _error("E_INVALID", "falta 'tarea' o 'objetivo'")
    if objetivo is not None and not isinstance(objetivo, str):
        return _error("E_INVALID", "'objetivo' debe ser str")
    if tarea is not None and not isinstance(tarea, dict):
        return _error("E_INVALID", "'tarea' debe ser dict")

    _obj_texto = objetivo if isinstance(objetivo, str) else (
        (tarea.get("objective") or tarea.get("name") or "")
        if isinstance(tarea, dict) else "")
    _obj_texto = str(_obj_texto or "").strip()

    def _log(estado, extra=None):
        entrada = {
            "ts": _ts(),
            "objetivo": _obj_texto[:200],
            "estado": estado,
            "duracion_s": round(time.monotonic() - t0, 2),
        }
        if extra:
            entrada.update(extra)
        _log_append(entrada)

    agentes = params.get("agentes")
    if agentes is not None and not isinstance(agentes, list):
        return _error("E_INVALID", "'agentes' debe ser list")
    if not agentes:
        try:
            from .poder_orquestar import descubrir_cerebros
            agentes = descubrir_cerebros()
        except Exception:
            agentes = []

    contexto = params.get("contexto")
    usar_cache = params.get("usar_cache", True)
    try:
        max_tokens = int(params.get("max_tokens", DEFAULT_MAX_TOKENS))
    except (TypeError, ValueError):
        return _error("E_INVALID", "'max_tokens' debe ser entero")
    try:
        timeout_s = int(params.get("timeout_s", DEFAULT_TIMEOUT_S))
    except (TypeError, ValueError):
        return _error("E_INVALID", "'timeout_s' debe ser entero")
    if max_tokens < 4000:
        max_tokens = 4000
    if timeout_s < 30:
        timeout_s = 30

    # --- cache ---
    clave = _clave_cache({"tarea": tarea, "objetivo": _obj_texto,
                          "agentes": agentes}, contexto)
    if usar_cache:
        cache = _cache_leer(clave)
        if isinstance(cache, dict) and isinstance(cache.get("plan"), dict):
            _log("ok", {"cache": True, "clave": clave,
                        "selection_id": cache["plan"].get("selection_id"),
                        "primary_candidate": cache["plan"].get("primary_candidate")})
            return _ok({
                "plan": cache["plan"],
                "selection_id": cache["plan"].get("selection_id"),
                "primary_candidate": cache["plan"].get("primary_candidate"),
                "cache": True,
                "proveedor": cache.get("proveedor"),
                "modelo": cache.get("modelo"),
                "intentos": [],
                "validacion": {"ok": True, "problemas": [], "truncated": False},
            })

    prompt = SYSTEM_PROMPT
    if tarea:
        prompt += "\n\nTAREA A EVALUAR:\n" + json.dumps(tarea, ensure_ascii=False)
    if objetivo:
        prompt += "\n\nOBJETIVO:\n" + objetivo.strip()
    prompt += "\n\nAGENTES DISPONIBLES:\n" + json.dumps(agentes, ensure_ascii=False)
    if contexto:
        prompt += "\n\nCONTEXTO:\n" + json.dumps(contexto, ensure_ascii=False)
    prompt += "\n\nDevuelve SOLO el JSON de seleccion de agente, sin markdown ni texto extra."

    res = _llm_analizar(prompt, timeout_s=timeout_s, max_tokens=max_tokens,
                        etapa="agent_selection")
    if res.get("status") != "ok":
        err = res.get("error") or {}
        _log("error", {"error": err.get("code"),
                       "detalle": str(err.get("detail"))[:300]})
        return res

    proveedor = res["data"]["proveedor"]
    modelo = res["data"]["modelo"]
    intentos = res["data"].get("intentos", [])

    texto = res["data"]["texto"]
    plan, err, reparado = _extraer_json(texto)
    if plan is None:
        _log("error", {"error": "E_PARSE", "detalle": (err or "")[:300],
                       "proveedor": proveedor, "modelo": modelo,
                       "intentos": intentos})
        return _error("E_PARSE", (err or "") + " | raw: " + texto[:500])

    if reparado and isinstance(plan, dict):
        plan["validation_status"] = "truncated"
        plan["truncated"] = True

    problemas = _validar_plan(plan)
    if problemas:
        _log("error", {"error": "E_VALIDATION", "problemas": problemas[:20],
                       "proveedor": proveedor, "modelo": modelo,
                       "intentos": intentos, "reparado": reparado})
        return _error("E_VALIDATION", "plan invalido: " + "; ".join(problemas[:10]))

    cands = plan.get("candidate_agents") or []
    if not reparado:
        _cache_escribir(clave, plan, proveedor, modelo)
    _log("ok", {
        "clave": clave,
        "cache": False,
        "selection_id": plan.get("selection_id"),
        "primary_candidate": plan.get("primary_candidate"),
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "reparado": reparado,
        "n_candidatos": len(cands),
        "selection_confidence": plan.get("selection_confidence"),
        "multidisciplinary_required": bool(
            (plan.get("multidisciplinary_requirements") or {}).get("required")),
    })

    return _ok({
        "plan": plan,
        "selection_id": plan.get("selection_id"),
        "primary_candidate": plan.get("primary_candidate"),
        "cache": False,
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "validacion": {"ok": True, "problemas": [], "truncated": reparado},
    })
