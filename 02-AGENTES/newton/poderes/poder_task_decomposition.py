"""Poder task_decomposition - Newton descompone objetivos complejos en planes estructurados.

Skill TASK DECOMPOSITION INTELLIGENCE (v1).
Usa LLM (OpenAI -> DeepSeek -> Groq) con fallback, igual que find_skills.py.
Guardrail: autonomo (solo analiza y devuelve estructura; no ejecuta tareas).

Capacidades:
- Cache determinista por hash(objetivo+contexto) en data/task_decomposition_cache/.
- Validacion del plan: esquema, ids, dependencias inexistentes, ciclos (E_VALIDATION).
- Log por invocacion en logs/task_decomposition.jsonl.
- Errores con campo error.reintentable.
- Reparacion de JSON truncado (finish_reason=length): plan marcado "truncated".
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

# --- Config LLM (mismo patron que find_skills.py) ---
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
LOG = _C.nuevo_log("task_decomposition")
CACHE_DIR = _C.nuevo_cache_dir("task_decomposition")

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



SYSTEM_PROMPT = """Sos el especialista TASK DECOMPOSITION INTELLIGENCE de MOOVEX LATAM.

Tu funcion: analizar objetivos y solicitudes complejas para transformarlos en
estructuras jerarquicas de trabajo (fases, tareas, subtareas, actividades)
claramente definidas, con dependencias, secuencias, entregables y criterios
de aceptacion verificables.

Reglas clave:
1. No modificar el objetivo original del usuario.
2. No confundir objetivos con actividades.
3. No generar tareas sin proposito identificable.
4. No dividir innecesariamente tareas simples.
5. No omitir requisitos obligatorios.
6. No inventar informacion faltante; marcar supuestos explicitamente.
7. No crear dependencias circulares.
8. No recomendar paralelizacion sin comprobar independencia.
9. No confundir prioridad con secuencia.
10. Cada tarea debe tener: Task ID, nombre, descripcion, objetivo, entradas,
    actividades, dependencias, resultado esperado, entregable, criterios de
    aceptacion, prioridad, esfuerzo estimado, recursos, restricciones, riesgos.
11. Detener la descomposicion cuando la tarea sea atomica (objetivo concreto,
    accion identificable, resultado definido, entradas identificables,
    criterios de aceptacion, condiciones de finalizacion).
12. Mantener trazabilidad entre objetivo, tareas y entregables.

Salida: SOLO un JSON valido, sin markdown, sin texto adicional, con esta forma:
{
  "decomposition_id": "uuid o string",
  "original_objective": "...",
  "normalized_objective": "...",
  "scope": {"dentro": [...], "fuera": [...]},
  "complexity_level": 1-5,
  "main_phases": [
    {
      "phase_id": "P1",
      "name": "...",
      "deliverables": [...],
      "tasks": [
        {
          "task_id": "T1.1",
          "parent_task_id": "P1",
          "name": "...",
          "description": "...",
          "objective": "...",
          "inputs": [...],
          "activities": [...],
          "dependencies": ["T1.1"],
          "expected_output": "...",
          "deliverable": "...",
          "acceptance_criteria": [...],
          "priority": "P0|P1|P2|P3|P4",
          "estimated_effort": "...",
          "required_resources": [...],
          "required_expertise": "...",
          "constraints": [...],
          "risks": [...],
          "completion_conditions": [...]
        }
      ]
    }
  ],
  "execution_sequence": [...],
  "parallelization_groups": [...],
  "risks": [...],
  "assumptions": [...],
  "pending_decisions": [...],
  "validation_status": "pending|validated"
}
"""




_RE_TASK_ID = re.compile(r"^(T\d+(\.\d+)*|P\d+(\.\d+)*)$")


def _parece_task_id(x):
    return isinstance(x, str) and bool(_RE_TASK_ID.match(x.strip()))


def _validar_plan(plan):
    """Valida el esquema del plan y el grafo de dependencias.

    Devuelve lista de problemas (vacia = valido). Cubre:
      - fases/tareas con ids y campos minimos
      - dependencias a ids inexistentes
      - ciclos en el grafo de dependencias
      - parent_task_id coherente
      - execution_sequence apunta a tareas existentes
    """
    problemas = []
    if not isinstance(plan, dict):
        return ["plan no es dict"]
    fases = plan.get("main_phases")
    if not isinstance(fases, list) or not fases:
        return ["main_phases ausente o vacio"]

    ids = set()
    phase_ids = set()
    tareas = []
    for fi, fase in enumerate(fases):
        if not isinstance(fase, dict):
            problemas.append("main_phases[%d] no es dict" % fi)
            continue
        pid = fase.get("phase_id")
        if not pid:
            problemas.append("main_phases[%d] sin phase_id" % fi)
        else:
            phase_ids.add(pid)
        for ti, t in enumerate(fase.get("tasks") or []):
            if not isinstance(t, dict):
                problemas.append("%s tasks[%d] no es dict" % (pid or fi, ti))
                continue
            tid = t.get("task_id")
            if not tid:
                problemas.append("%s tasks[%d] sin task_id" % (pid or fi, ti))
            else:
                if tid in ids:
                    problemas.append("task_id duplicado: %s" % tid)
                ids.add(tid)
            if not t.get("objective"):
                problemas.append("%s sin objective" % (tid or ti))
            if not t.get("acceptance_criteria"):
                problemas.append("%s sin acceptance_criteria" % (tid or ti))
            parent = t.get("parent_task_id")
            if parent and pid and parent != pid:
                problemas.append("%s parent_task_id=%s no coincide con phase_id=%s"
                                 % (tid, parent, pid))
            tareas.append(t)

    if not tareas:
        problemas.append("sin tareas en el plan")

    # dependencias: existen?
    for t in tareas:
        tid = t.get("task_id")
        for dep in t.get("dependencies") or []:
            if dep not in ids:
                problemas.append("%s depende de task_id inexistente: %s" % (tid, dep))

    # ciclos (DFS)
    grafo = {t.get("task_id"): [d for d in (t.get("dependencies") or [])
                                if d in ids] for t in tareas}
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
        problemas.append("dependencia circular: " + " -> ".join(str(x) for x in c))

    # execution_sequence: el LLM puede devolver ids o frases narrativas.
    # Solo se advierte (no se invalida) si parece un id mal escrito.
    for x in plan.get("execution_sequence") or []:
        if not isinstance(x, str):
            continue
        if x in ids or x in phase_ids:
            continue
        if _parece_task_id(x):
            problemas.append("execution_sequence refiere id inexistente: %s" % x)

    return problemas


def poder_task_decomposition(params):
    """Descompone un objetivo en estructura jerarquica de trabajo.

    params:
      - objetivo (str, requerido): objetivo o solicitud a descomponer.
      - contexto (dict, opcional): informacion adicional (restricciones,
        decisiones confirmadas, estado actual, etc.).
      - max_tokens (int, opcional): default 16000 (minimo 4000).
      - timeout_s (int, opcional): default 300 (minimo 30).
      - usar_cache (bool, opcional): default True. Si existe un plan cacheado
        para el mismo objetivo+contexto, se devuelve sin llamar al LLM.
    """
    t0 = time.monotonic()
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    objetivo = params.get("objetivo")
    if not isinstance(objetivo, str) or not objetivo.strip():
        return _error("E_INVALID", "falta 'objetivo' (str no vacio)")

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
    # Sanear: los modelos de razonamiento necesitan holgura de tokens
    if max_tokens < 4000:
        max_tokens = 4000
    if timeout_s < 30:
        timeout_s = 30

    clave = _clave_cache(objetivo, contexto)

    def _log(estado, extra=None):
        entrada = {
            "ts": _ts(),
            "clave": clave,
            "objetivo": objetivo.strip()[:200],
            "estado": estado,
            "duracion_s": round(time.monotonic() - t0, 2),
        }
        if extra:
            entrada.update(extra)
        _log_append(entrada)

    # --- cache ---
    if usar_cache:
        cache = _cache_leer(clave)
        if isinstance(cache, dict) and isinstance(cache.get("plan"), dict):
            _log("ok", {"cache": True, "decomposition_id": cache["plan"].get("decomposition_id")})
            return _ok({
                "plan": cache["plan"],
                "decomposition_id": cache["plan"].get("decomposition_id"),
                "cache": True,
                "proveedor": cache.get("proveedor"),
                "modelo": cache.get("modelo"),
                "intentos": [],
                "validacion": {"ok": True, "problemas": [], "truncated": False},
            })

    prompt = SYSTEM_PROMPT + "\n\nOBJETIVO DEL USUARIO:\n" + objetivo.strip()
    if contexto:
        prompt += "\n\nCONTEXTO ADICIONAL:\n" + json.dumps(contexto, ensure_ascii=False)
    prompt += "\n\nDevuelve SOLO el JSON de descomposicion, sin markdown ni texto extra."

    res = _llm_analizar(prompt, timeout_s=timeout_s, max_tokens=max_tokens,
                        etapa="task_decomposition")
    if res.get("status") != "ok":
        err = res.get("error") or {}
        _log("error", {"error": err.get("code"),
                       "detalle": str(err.get("detail"))[:300],
                       "reintentable": err.get("reintentable")})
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

    # Si el JSON tuvo que repararse (truncado), marcarlo en el plan
    if reparado and isinstance(plan, dict):
        plan["validation_status"] = "truncated"
        plan["truncated"] = True

    problemas = _validar_plan(plan)
    if problemas:
        _log("error", {"error": "E_VALIDATION", "problemas": problemas[:20],
                       "proveedor": proveedor, "modelo": modelo,
                       "intentos": intentos, "reparado": reparado})
        return _error("E_VALIDATION", "plan invalido: " + "; ".join(problemas[:10]))

    if isinstance(plan, dict) and not reparado:
        _cache_escribir(clave, plan, proveedor, modelo)

    _log("ok", {
        "cache": False,
        "decomposition_id": plan.get("decomposition_id"),
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "reparado": reparado,
        "n_fases": len(plan.get("main_phases") or []),
        "n_tareas": sum(len(f.get("tasks") or [])
                        for f in (plan.get("main_phases") or [])),
        "complexity_level": plan.get("complexity_level"),
    })

    return _ok({
        "plan": plan,
        "decomposition_id": plan.get("decomposition_id"),
        "cache": False,
        "proveedor": proveedor,
        "modelo": modelo,
        "intentos": intentos,
        "validacion": {"ok": True, "problemas": [], "truncated": reparado},
    })
