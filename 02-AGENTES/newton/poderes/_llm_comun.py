"""Helpers comunes de los skills LLM de Newton.

Centraliza config de proveedores (Gemini -> Groq -> OpenAI -> DeepSeek opt-in), llamada HTTP,
parseo/extraccion de JSON de la respuesta, cache con TTL y logs JSONL con
rotacion. Cada poder LLM importa esto en lugar de duplicar ~200 lineas.

Uso tipico en un poder:

    from . import _llm_comun as C
    LOG = C.nuevo_log("mi_skill")          # logs/mi_skill.jsonl
    CACHE = C.nuevo_cache_dir("mi_skill")  # data/mi_skill_cache/
    ...
    res = C.llm_analizar(prompt, timeout_s, max_tokens)
    plan, err, reparado = C.extraer_json(res["data"]["texto"])
    C.log_append(LOG, {...})
    C.cache_escribir(CACHE, clave, plan, proveedor, modelo)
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

# --- Providers. La cadena por defecto usa primero los planes gratuitos del usuario. ---
GEMINI_API_KEY_ENV = "GEMINI_API_KEY"
GEMINI_MODEL = "gemini-3.5-flash-lite"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"

OPENAI_API_KEY_ENV = "OPENAI_API_KEY"
OPENAI_MODEL = "gpt-6-luna"
OPENAI_URL = "https://api.openai.com/v1/chat/completions"

DEEPSEEK_API_KEY_ENV = "DEEPSEEK_API_KEY"
DEEPSEEK_MODEL = "deepseek-flash"
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

GROQ_API_KEY_ENV = "GROQ_API_KEY"
GROQ_MODEL = "openai/gpt-oss-120b"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def proveedores_activos():
    """Cadena efectiva: Gemini gratuito -> Groq gratuito -> OpenAI pago.

    DeepSeek queda fuera por defecto porque el usuario no aclaro su plan y no
    queremos enviar trafico a un proveedor de costo desconocido. Se habilita
    explicitamente con NEWTON_INCLUIR_DEEPSEEK=1.
    """
    out = [
        {"proveedor": "gemini", "api_key_env": GEMINI_API_KEY_ENV,
         "modelo": GEMINI_MODEL, "url": GEMINI_URL, "plan": "gratuito"},
        {"proveedor": "groq", "api_key_env": GROQ_API_KEY_ENV,
         "modelo": GROQ_MODEL, "url": GROQ_URL, "plan": "gratuito"},
        {"proveedor": "openai", "api_key_env": OPENAI_API_KEY_ENV,
         "modelo": OPENAI_MODEL, "url": OPENAI_URL, "plan": "pago"},
    ]
    if os.environ.get("NEWTON_INCLUIR_DEEPSEEK", "").strip().lower() in ("1", "on", "true", "si"):
        out.append({"proveedor": "deepseek", "api_key_env": DEEPSEEK_API_KEY_ENV,
                    "modelo": DEEPSEEK_MODEL, "url": DEEPSEEK_URL, "plan": "no_declarado"})
    return out


def proveedores_configurados():
    return [p["proveedor"] for p in proveedores_activos() if os.environ.get(p["api_key_env"])]

# Los modelos de razonamiento consumen tokens en razonamiento oculto y
# devuelven content vacio con max_tokens bajo (finish_reason="length").
DEFAULT_MAX_TOKENS = 16000
DEFAULT_TIMEOUT_S = 300
MIN_MAX_TOKENS = 4000
MIN_TIMEOUT_S = 30

NEWTON_DIR = Path(__file__).resolve().parents[1]
LOGS_DIR = Path(os.environ.get("NEWTON_LOGS_DIR") or (NEWTON_DIR / "logs"))
DATA_DIR = Path(os.environ.get("NEWTON_DATA_DIR") or (NEWTON_DIR / "data"))

CACHE_TTL_S = 7 * 24 * 3600  # 7 dias
MAX_LOG_BYTES = 5_000_000    # 5 MB por archivo

# Errores que NO vale la pena reintentar tal cual
NO_REINTENTABLE = {"E_INVALID", "E_CONFIG", "E_PARSE", "E_VALIDATION", "E_LLM"}


# ---------------------------------------------------------------- respuestas

def ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {},
            "mensaje": mensaje}


def error(code, detail, reintentable=None):
    if reintentable is None:
        reintentable = code not in NO_REINTENTABLE
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail,
                      "reintentable": bool(reintentable)}}


# ------------------------------------------------------------ rutas por skill

def nuevo_log(nombre):
    """Ruta del log JSONL del skill: logs/<nombre>.jsonl."""
    return LOGS_DIR / (nombre + ".jsonl")


def nuevo_cache_dir(nombre):
    """Directorio del cache del skill: data/<nombre>_cache."""
    return DATA_DIR / (nombre + "_cache")


# ------------------------------------------------------------------ utilidades

def ts():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def safe(s):
    """Convierte a string seguro para log (nunca lanza)."""
    try:
        return s if isinstance(s, str) else json.dumps(s, ensure_ascii=False, default=str)
    except Exception:
        return str(s)


# -------------------------------------------------------------------- logs

MAX_BACKUPS_LOG = 10  # maximo de .bak por log (rota los mas viejos)


def rotar_log(ruta, max_bytes=MAX_LOG_BYTES):
    """Rota el log si supera max_bytes. Nunca lanza.

    El nombre del backup incluye microsegundos y un sufijo unico: dos
    rotaciones dentro del mismo segundo no se pisan (antes se perdia el
    historico anterior). Mantiene como maximo MAX_BACKUPS_LOG backups.
    """
    try:
        ruta = Path(ruta)
        if not ruta.is_file() or ruta.stat().st_size <= max_bytes:
            return
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        destino = ruta.with_name("%s.%s.bak" % (ruta.name, stamp))
        n = 1
        while destino.exists():
            destino = ruta.with_name("%s.%s-%d.bak" % (ruta.name, stamp, n))
            n += 1
        ruta.replace(destino)
        # limpiar backups viejos (conservar los MAX_BACKUPS_LOG mas recientes)
        backups = sorted(ruta.parent.glob(ruta.name + ".*.bak"))
        for viejo in backups[:-MAX_BACKUPS_LOG]:
            try:
                viejo.unlink()
            except Exception:
                pass
    except Exception:
        pass


def log_append(ruta, registro):
    """Escribe una entrada en el log JSONL. Nunca lanza."""
    try:
        ruta = Path(ruta)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        rotar_log(ruta)
        if isinstance(registro, dict) and not registro.get("request_id"):
            try:
                from trazabilidad import get_request_id
                rid = get_request_id()
                if rid:
                    registro = dict(registro)
                    registro["request_id"] = rid
            except Exception:
                pass
        with open(ruta, "a", encoding="utf-8") as f:
            f.write(safe(registro) + "\n")
    except Exception:
        pass


def log_leer(ruta, limite=20):
    """Ultimas entradas del log (mas reciente primero)."""
    try:
        if not ruta.is_file():
            return []
        lineas = ruta.read_text(encoding="utf-8").splitlines()[-int(limite):]
        out = []
        for l in lineas:
            try:
                out.append(json.loads(l))
            except Exception:
                pass
        return list(reversed(out))
    except Exception:
        return []


# -------------------------------------------------------------------- cache

def clave_cache(entrada, contexto=None):
    """Clave determinista por entrada + contexto."""
    payload = json.dumps({"entrada": entrada, "contexto": contexto or {}},
                         ensure_ascii=False, sort_keys=True, default=str)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:24]


def cache_leer(cache_dir, clave, ttl_s=CACHE_TTL_S):
    """Lee una entrada de cache si existe y no expiro (TTL). Devuelve dict o None."""
    ruta = cache_dir / (clave + ".json")
    try:
        if not ruta.is_file():
            return None
        data = json.loads(ruta.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return None
        ts_val = data.get("ts")
        if ts_val and ttl_s:
            try:
                t = datetime.fromisoformat(ts_val)
                if (datetime.now(t.tzinfo) - t).total_seconds() > ttl_s:
                    return None
            except Exception:
                pass
        return data
    except Exception:
        return None


def cache_escribir(cache_dir, clave, plan, proveedor, modelo):
    """Guarda un plan en cache. Nunca lanza."""
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
        ruta = cache_dir / (clave + ".json")
        ruta.write_text(json.dumps({
            "ts": ts(), "clave": clave, "plan": plan,
            "proveedor": proveedor, "modelo": modelo,
        }, ensure_ascii=False, default=str), encoding="utf-8")
    except Exception:
        pass


# ---------------------------------------------------------------------- LLM

class _TextoConUso(str):
    """str compatible que transporta usage sin romper llamadas existentes."""
    usage = {}

    def __new__(cls, texto, usage=None):
        obj = str.__new__(cls, texto)
        obj.usage = dict(usage or {})
        return obj


def llm_call(url, api_key, model, prompt, timeout_s=DEFAULT_TIMEOUT_S,
             max_tokens=DEFAULT_MAX_TOKENS, user_agent="moovex-newton-skill/1"):
    """Llamada generica a un LLM (chat completions). Devuelve (ok, texto_o_error)."""
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_completion_tokens" if "api.openai.com" in url else "max_tokens": max_tokens,
    }).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + api_key,
        "User-Agent": user_agent,
    }
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            data = json.loads(body)
            choices = data.get("choices") or []
            if not choices:
                return False, "respuesta sin choices"
            texto = (choices[0].get("message") or {}).get("content") or ""
            finish = choices[0].get("finish_reason")
            if not texto.strip():
                return False, ("respuesta vacia (finish_reason=" + str(finish) + "). "
                               "Probable agotamiento de tokens en razonamiento; "
                               "aumenta max_tokens.")
            usage = data.get("usage") or {}
            details = usage.get("prompt_tokens_details") or {}
            cached = details.get("cached_tokens")
            if cached is None:
                cached = usage.get("cached_tokens", 0)
            usage_limpio = {
                "prompt_tokens": int(usage.get("prompt_tokens") or 0),
                "completion_tokens": int(usage.get("completion_tokens") or 0),
                "total_tokens": int(usage.get("total_tokens") or 0),
                "cached_tokens": int(cached or 0),
            }
            return True, _TextoConUso(texto, usage_limpio)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        return False, "HTTP " + str(e.code) + ": " + body[:200]
    except urllib.error.URLError as e:
        return False, "URLError: " + str(e.reason)
    except Exception as e:
        return False, type(e).__name__ + ": " + str(e)


def llm_analizar(prompt, timeout_s=DEFAULT_TIMEOUT_S,
                 max_tokens=DEFAULT_MAX_TOKENS, user_agent="moovex-newton-skill/1",
                 request_id=None, etapa=None, workflow_id=None):
    """Prueba Gemini -> Groq -> OpenAI -> DeepSeek opt-in via ok()/error()."""
    if not prompt or not isinstance(prompt, str):
        return error("E_INVALID", "prompt (str) es requerido")
    intentos = []
    for prov in proveedores_activos():
        key = os.environ.get(prov["api_key_env"])
        if not key:
            continue
        if prov["plan"] == "pago":
            try:
                from costos import permite_pago
                permitido, _estado = permite_pago()
                if not permitido:
                    intentos.append({"proveedor": prov["proveedor"],
                                     "error": "PRESUPUESTO_USD_DIARIO agotado"})
                    continue
            except Exception:
                pass
        ok_, r = llm_call(prov["url"], key, prov["modelo"], prompt,
                          timeout_s, max_tokens, user_agent)
        if ok_ and r and r.strip():
            usage = getattr(r, "usage", {}) or {}
            try:
                from trazabilidad import get_request_id
                rid = request_id or get_request_id()
            except Exception:
                rid = request_id
            costo = None
            try:
                from costos import registrar
                costo = registrar(prov["proveedor"], prov["modelo"], usage,
                                  request_id=rid, etapa=etapa,
                                  workflow_id=workflow_id or request_id)
            except Exception:
                pass
            return ok({"proveedor": prov["proveedor"], "modelo": prov["modelo"],
                       "texto": str(r), "intentos": intentos,
                       "usage": usage, "costo": costo})
        intentos.append({"proveedor": prov["proveedor"], "error": r or "respuesta vacia"})

    if not intentos:
        return error("E_CONFIG", "no hay GEMINI_API_KEY, GROQ_API_KEY ni OPENAI_API_KEY en el entorno")
    return error("E_LLM", "todos los proveedores fallaron: " + json.dumps(intentos))


# ------------------------------------------------------------------- parseo

def parse_json_laxo(texto):
    """Intenta reparar JSON truncado cerrando comillas y llaves abiertas.

    Reparacion iterativa: quita coma final, cierra string abierto y cierra
    contenedores abiertos (respetando strings). Devuelve (obj, ok).
    """
    t = texto.strip()
    for _ in range(6):
        try:
            return json.loads(t), True
        except Exception:
            pass
        t = t.rstrip()
        if t.endswith(','):
            t = t[:-1]
            continue
        if t.count('"') % 2 == 1:
            t += '"'
            continue
        abiertos = []
        en_str = False
        esc = False
        for ch in t:
            if en_str:
                if esc:
                    esc = False
                elif ch == '\\':
                    esc = True
                elif ch == '"':
                    en_str = False
            elif ch == '"':
                en_str = True
            elif ch in '[{':
                abiertos.append(ch)
            elif ch in ']}':
                if abiertos:
                    abiertos.pop()
        if not abiertos:
            break
        cierre = {'[': ']', '{': '}'}
        t += ''.join(cierre[c] for c in reversed(abiertos))
    return None, False


def extraer_json(texto):
    """Extrae el plan JSON de la respuesta del LLM.

    Devuelve (plan, err, reparado). reparado=True si hubo que cerrar un JSON
    truncado (el plan puede estar incompleto).
    """
    if not isinstance(texto, str):
        return None, "respuesta LLM no es texto", False

    cands = []
    try:
        plan = json.loads(texto)
        if isinstance(plan, dict):
            return plan, None, False
    except Exception:
        pass

    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", texto, re.DOTALL)
    if m:
        try:
            plan = json.loads(m.group(1))
            if isinstance(plan, dict):
                return plan, None, False
        except Exception:
            pass
        cands.append(m.group(1))

    idx = texto.find("{")
    if idx > 0:
        try:
            plan = json.loads(texto[idx:].strip())
            if isinstance(plan, dict):
                return plan, None, False
        except Exception:
            pass

    m = re.search(r"(\{.*\})", texto, re.DOTALL)
    if m:
        try:
            plan = json.loads(m.group(1))
            if isinstance(plan, dict):
                return plan, None, False
        except Exception:
            pass
        cands.append(m.group(1))

    if idx >= 0:
        cands.append(texto[idx:])
    cands.append(texto)
    for cand in cands:
        if not cand or not cand.strip():
            continue
        plan, parsed = parse_json_laxo(cand)
        if parsed and isinstance(plan, dict):
            return plan, None, True

    return None, "no se pudo extraer JSON valido de la respuesta LLM", False
