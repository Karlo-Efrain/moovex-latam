"""Poder routing_orchestration - Newton enruta y orquesta tareas entre agentes.

Skill ROUTING & ORCHESTRATION INTELLIGENCE (v1).
Usa LLM (OpenAI -> DeepSeek -> Groq) con fallback.
Guardrail: autonomo (solo disena rutas y workflows; no ejecuta ni modifica).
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

# --- Config LLM (mismo patron que task_decomposition) ---
from . import _llm_comun as _C
from . import _validacion as _V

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
LOG = _C.nuevo_log("routing_orchestration")
CACHE_DIR = _C.nuevo_cache_dir("routing_orchestration")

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



SYSTEM_PROMPT = """Sos el especialista ROUTING & ORCHESTRATION INTELLIGENCE de MOOVEX LATAM.

Tu funcion: disenar la logica de enrutamiento, distribucion, coordinacion y
supervision de tareas entre agentes, cerebros, skills, herramientas y servicios.

Reglas clave:
1. No enrutar a agentes inexistentes.
2. No asumir capacidades no documentadas.
3. Respetar recomendaciones de AGENT SELECTION INTELLIGENCE.
4. Respetar estructura de TASK DECOMPOSITION INTELLIGENCE.
5. No alterar la descomposicion original sin autorizacion.
6. No modificar permisos.
7. No omitir validaciones de seguridad.
8. No distribuir informacion innecesaria.
9. No generar dependencias circulares.
10. No iniciar tareas bloqueadas por dependencias obligatorias.
11. No usar paralelismo con dependencias incompatibles.
12. No asumir disponibilidad sin evidencia.
13. No generar despachos duplicados.
14. No ejecutar reintentos ilimitados.
15. No declarar ejecucion completada sin confirmacion.
16. No inventar endpoints ni mecanismos.
17. No sustituir la autoridad de EINSTEIN.
18. Mantener trazabilidad.
19. Diferenciar decisiones planificadas de operaciones ejecutadas.
20. Usar solo interfaces y servicios realmente disponibles.

Salida: SOLO JSON valido, sin markdown, con esta forma:
{
  "routing_id": "...",
  "request_id": "...",
  "workflow_id": "...",
  "workflow_type": "linear|parallel|conditional|hierarchical|distributed|event_driven|cyclic|hybrid|human_in_the_loop|recovery",
  "routing_strategy": "direct|intelligent|dynamic|multi_agent|sequential|parallel|conditional|priority|fallback|event_based|load_aware|human_assisted",
  "tasks": [
    {
      "task_id": "...",
      "destination_component": "...",
      "agent_id": "...",
      "priority": "critical|high|normal|low|background",
      "dependencies": [...],
      "required_context": {...},
      "input_payload": {...},
      "expected_output": "...",
      "execution_constraints": [...],
      "security_requirements": [...],
      "fallback_strategy": {...},
      "validation_requirements": [...],
      "routing_status": "pending|validating|ready|queued|dispatched|accepted|running|waiting|completed|failed|retrying|cancelled|timeout|blocked"
    }
  ],
  "execution_sequence": [...],
  "parallelization_groups": [...],
  "synchronization_points": [...],
  "risks": [...],
  "assumptions": [...],
  "pending_decisions": [...],
  "validation_status": "pending|validated"
}
"""


def _parece_task_id(x):
    return _V.parece_task_id(x)


def _validar_plan(plan):
    """Valida el plan de routing. Devuelve lista de problemas (vacia = ok).

    Cubre:
      - routing_strategy y workflow_type presentes
      - tasks lista no vacia, cada tarea con task_id y destino
      - task_id unicos
      - dependencies que referencien task_id existentes
      - SIN dependencias circulares (DFS)
      - execution_sequence solo con ids de tareas existentes
      - parallelization_groups solo con ids existentes
    """
    problemas = []
    if not isinstance(plan, dict):
        return ["plan no es dict"]
    if not plan.get("routing_strategy"):
        problemas.append("falta routing_strategy")
    if not plan.get("workflow_type"):
        problemas.append("falta workflow_type")

    tareas = plan.get("tasks")
    ids = set()
    validas = []
    if not isinstance(tareas, list) or not tareas:
        problemas.append("falta tasks (lista no vacia): el resultado no trajo "
                         "tareas, probablemente el objetivo es demasiado corto "
                         "o no es accionable")
    else:
        for i, t in enumerate(tareas):
            if not isinstance(t, dict):
                problemas.append(f"tasks[{i}] no es dict")
                continue
            tid = t.get("task_id")
            if not tid:
                problemas.append(f"tasks[{i}].task_id faltante")
            else:
                if tid in ids:
                    problemas.append(f"task_id duplicado: {tid}")
                ids.add(tid)
            if not t.get("agent_id") and not t.get("destination_component"):
                problemas.append(f"tasks[{i}] sin agent_id ni destination_component")
            validas.append(t)

    if validas:
        # dependencies: existen?
        for t in validas:
            tid = t.get("task_id")
            deps = t.get("dependencies")
            if deps is None:
                continue
            if not isinstance(deps, list):
                problemas.append(f"{tid} dependencies debe ser lista")
                continue
            for dep in deps:
                if dep not in ids:
                    problemas.append(
                        f"{tid} depende de task_id inexistente: {dep}")

        # ciclos: DFS sobre el grafo de dependencias
        grafo = {}
        for t in validas:
            deps = t.get("dependencies")
            grafo[t.get("task_id")] = [d for d in (deps or [])
                                       if isinstance(deps, list) and d in ids]
        visitando = set()
        visitados = set()
        ciclos = []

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
            problemas.append("dependencia circular: " +
                             " -> ".join(str(x) for x in c))

        # execution_sequence: ids existentes (tareas o fases)
        for x in plan.get("execution_sequence") or []:
            if isinstance(x, str) and x in ids:
                continue
            if isinstance(x, str) and _parece_task_id(x):
                problemas.append(
                    "execution_sequence refiere id inexistente: %s" % x)

        # parallelization_groups: ids existentes
        for g in plan.get("parallelization_groups") or []:
            miembros = g if isinstance(g, list) else (
                g.get("tasks") if isinstance(g, dict) else None)
            if isinstance(miembros, list):
                for m in miembros:
                    if isinstance(m, str) and _parece_task_id(m) and m not in ids:
                        problemas.append(
                            "parallelization_groups refiere id inexistente: %s" % m)

    return problemas


def poder_routing_orchestration(params):
    """Disena routing y orchestration para tareas/objetivos.

    params:
      - tareas (list, opcional): tareas ya descompuestas (de task_decomposition).
      - objetivo (str, opcional): objetivo a enrutar (si no hay tareas).
      - agentes_disponibles (list, opcional): agentes conocidos con health.
      - contexto (dict, opcional): restricciones, prioridades, etc.
      - max_tokens (int, opcional): default 16000 (minimo 4000).
      - timeout_s (int, opcional): default 90 (minimo 30).
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    tareas = params.get("tareas")
    objetivo = params.get("objetivo")
    if not tareas and not objetivo:
        return _error("E_INVALID", "falta 'tareas' o 'objetivo'")
    if objetivo is not None and not isinstance(objetivo, str):
        return _error("E_INVALID", "'objetivo' debe ser str")
    if tareas is not None and not isinstance(tareas, list):
        return _error("E_INVALID", "'tareas' debe ser list")

    _obj_texto = objetivo if isinstance(objetivo, str) else ""
    if not _obj_texto and isinstance(tareas, list) and tareas:
        _obj_texto = " | ".join(str(t.get("objective") or t.get("name") or "")
                                for t in tareas[:3] if isinstance(t, dict))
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

    agentes = params.get("agentes_disponibles")
    if agentes is not None and not isinstance(agentes, list):
        return _error("E_INVALID", "'agentes_disponibles' debe ser list")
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
    clave = _clave_cache({"tareas": tareas, "objetivo": _obj_texto,
                          "agentes": agentes}, contexto)
    if usar_cache:
        cache = _cache_leer(clave)
        if isinstance(cache, dict) and isinstance(cache.get("plan"), dict):
            _log("ok", {"cache": True, "clave": clave,
                        "routing_id": cache["plan"].get("routing_id")})
            return _ok({
                "plan": cache["plan"],
                "routing_id": cache["plan"].get("routing_id"),
                "cache": True,
                "proveedor": cache.get("proveedor"),
                "modelo": cache.get("modelo"),
                "intentos": [],
                "validacion": {"ok": True, "problemas": [], "truncated": False},
            })

    prompt = SYSTEM_PROMPT
    if tareas:
        prompt += "\n\nTAREAS A ENRUTAR:\n" + json.dumps(tareas, ensure_ascii=False)
    if objetivo:
        prompt += "\n\nOBJETIVO:\n" + objetivo.strip()
    prompt += "\n\nAGENTES DISPONIBLES:\n" + json.dumps(agentes, ensure_ascii=False)
    if contexto:
        prompt += "\n\nCONTEXTO:\n" + json.dumps(contexto, ensure_ascii=False)
    prompt += "\n\nDevuelve SOLO el JSON de routing/orchestration, sin markdown ni texto extra."

    res = _llm_analizar(prompt, timeout_s=timeout_s, max_tokens=max_tokens,
                        etapa="routing_orchestration")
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

    if not reparado:
        _cache_escribir(clave, plan, proveedor, modelo)
    _log("ok", {
        "clave": clave,
        "cache": False,
        "routing_id": plan.get("routing_id"),
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "reparado": reparado,
        "n_tareas": len(plan.get("tasks") or []),
        "workflow_type": plan.get("workflow_type"),
        "routing_strategy": plan.get("routing_strategy"),
    })

    return _ok({
        "plan": plan,
        "routing_id": plan.get("routing_id"),
        "cache": False,
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "validacion": {"ok": True, "problemas": [], "truncated": reparado},
    })
