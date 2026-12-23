"""Cliente LLM de SHERLOCK HOLMES — cadena con fallback.

Cadena: Gemini (primary) -> OpenAI -> Groq (sin DeepSeek: de pago).
La API key se lee de la variable de entorno (nunca del codigo ni de config).
Cada proveedor puede fallar; si uno falla se pasa al siguiente.
Si un 400 es por un parametro NO soportado por ese modelo, NO corta la cadena.

API publica:
  chat(messages, tools=None, temperature=1.0, max_tokens=None, reintentos=1) -> dict
  config() -> dict con la cadena
"""

from __future__ import annotations

import os
import time
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ENV_FILE = BASE / ".env"
ENV_FILE_SISTEMA = Path("/etc/moovex-sherlock.env")

# Cadena de proveedores (orden = prioridad). No se guardan claves aqui:
# se leen de la variable api_key_env.
CADENA = [
    {"proveedor": "gemini", "modelo": "gemini-3.5-flash-lite",
     "base_url": "https://generativelanguage.googleapis.com/v1beta/openai",
     "api_key_env": "GEMINI_API_KEY"},
    {"proveedor": "openai", "modelo": "gpt-6-luna",
     "base_url": "https://api.openai.com/v1",
     "api_key_env": "OPENAI_API_KEY"},
    {"proveedor": "groq", "modelo": "openai/gpt-oss-120b",
     "base_url": "https://api.groq.com/openai/v1",
     "api_key_env": "GROQ_API_KEY"},
]

# Codigos/reintentos: cuantos intentos por proveedor (reintenta 429/5xx/timeout)
REINTENTOS_POR_PROVEEDOR = 1


def _cargar_env() -> None:
    """Carga el env local y el EnvironmentFile del sistema sin sobrescribir.

    El servicio systemd ya recibe ENV_FILE_SISTEMA. Esta lectura ademas permite
    que invocaciones directas del motor (pruebas, CLI, tareas programadas)
    encuentren las mismas credenciales sin depender de que el shell las exporte.
    """
    for env_file in (ENV_FILE, ENV_FILE_SISTEMA):
        if not env_file.is_file():
            continue
        try:
            for linea in env_file.read_text(encoding="utf-8").splitlines():
                linea = linea.strip()
                if not linea or linea.startswith("#") or "=" not in linea:
                    continue
                k, v = linea.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())
        except Exception:
            pass


def _api_key(env_name: str) -> str | None:
    _cargar_env()
    return os.environ.get(env_name)


def config() -> dict:
    """Configuración de la cadena (sin exponer las claves)."""
    return {"cadena": [
        {"proveedor": p["proveedor"], "modelo": p["modelo"],
         "base_url": p["base_url"], "api_key_env": p["api_key_env"],
         "clave_presente": bool(_api_key(p["api_key_env"]))}
        for p in CADENA
    ]}


def _llamar_proveedor(prov: dict, messages: list[dict],
                      tools: list[dict] | None, temperature: float,
                      max_tokens: int | None, timeout_s: float) -> dict:
    """POST /chat/completions a un proveedor. Devuelve {ok,...} o {ok:False, tipo}."""
    key = _api_key(prov["api_key_env"])
    if not key:
        return {"ok": False, "error": "falta env var %s" % prov["api_key_env"],
                "tipo": "auth"}

    try:
        import requests
    except ImportError:
        return {"ok": False, "error": "falta la libreria 'requests'", "tipo": "config"}

    url = prov["base_url"].rstrip("/") + "/chat/completions"
    payload: dict = {"model": prov["modelo"], "messages": messages}
    # openai gpt-6-luna solo acepta temperature=1 (default)
    if not (prov["proveedor"] == "openai" and float(temperature) != 1.0):
        payload["temperature"] = temperature
    if max_tokens is not None:
        payload["max_tokens"] = max_tokens
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"

    headers = {"Authorization": "Bearer %s" % key,
               "Content-Type": "application/json"}
    t0 = time.time()
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=timeout_s)
    except requests.Timeout:
        return {"ok": False, "error": "timeout", "tipo": "timeout"}
    except requests.ConnectionError as e:
        return {"ok": False, "error": "connection: %s" % e, "tipo": "connection"}
    except requests.RequestException as e:
        return {"ok": False, "error": "request: %s" % e, "tipo": "request"}

    latencia_ms = int((time.time() - t0) * 1000)

    if r.status_code == 429:
        return {"ok": False, "error": "rate limit 429", "tipo": "rate_limit"}
    if r.status_code >= 500:
        return {"ok": False, "error": "server %s" % r.status_code, "tipo": "server"}
    if r.status_code in (401, 403):
        return {"ok": False, "error": "auth %s" % r.status_code, "tipo": "auth"}
    if r.status_code == 400:
        texto = r.text[:300]
        incompatible = any(x in texto.lower() for x in (
            "unsupported", "not supported", "temperature", "max_tokens",
            "max_completion_tokens", "invalid_request_error"))
        return {"ok": False, "error": "bad request 400: %s" % texto,
                "tipo": "bad_request", "no_fallback": not incompatible}
    if r.status_code != 200:
        return {"ok": False, "error": "http %s: %s" % (r.status_code, r.text[:200]),
                "tipo": "http"}

    try:
        data = r.json()
    except ValueError as e:
        return {"ok": False, "error": "json invalido: %s" % e, "tipo": "json"}

    choices = data.get("choices") or []
    if not choices:
        return {"ok": False, "error": "sin choices", "tipo": "empty"}
    msg = choices[0].get("message", {})
    usage = data.get("usage") or {}
    prompt_details = usage.get("prompt_tokens_details") or {}
    cached_tokens = prompt_details.get("cached_tokens")
    if cached_tokens is None:
        cached_tokens = usage.get("cached_tokens", 0)
    return {"ok": True,
            "proveedor": prov["proveedor"],
            "modelo": prov["modelo"],
            "content": msg.get("content") or "",
            "tool_calls": msg.get("tool_calls") or [],
            "usage": {"prompt_tokens": usage.get("prompt_tokens", 0),
                      "completion_tokens": usage.get("completion_tokens", 0),
                      "total_tokens": usage.get("total_tokens", 0),
                      "cached_tokens": int(cached_tokens or 0)},
            "latencia_ms": latencia_ms}


def chat(messages: list[dict], tools: list[dict] | None = None,
         temperature: float = 1.0, max_tokens: int | None = None,
         timeout_s: float = 300,
         intentos: int | None = None) -> dict:
    """Llama al LLM con fallback: Gemini -> OpenAI -> Groq.

    `intentos` = intentos por proveedor (default 1). Reintenta 429/5xx/timeout.
    Devuelve:
      OK:  {ok:True, proveedor, modelo, content, tool_calls, usage,
            latencia_ms, fallback_usado, errores_previos}
      error:{ok:False, error, errores_previos}
    """
    intentos = max(1, int(intentos or REINTENTOS_POR_PROVEEDOR))
    errores_previos: list[dict] = []

    for i, prov in enumerate(CADENA):
        for n in range(intentos):
            res = _llamar_proveedor(prov, messages, tools, temperature,
                                    max_tokens, timeout_s)
            if res.get("ok"):
                try:
                    from . import registro as _reg
                    _reg.registrar("llm", {
                        "proveedor": prov["proveedor"], "modelo": prov["modelo"],
                        "ok": True, "latencia_ms": res.get("latencia_ms"),
                        "total_tokens": res["usage"].get("total_tokens", 0),
                        "fallback_usado": i > 0, "intentos": n + 1,
                    }, archivo="llm")
                except Exception:
                    pass
                return {
                    "ok": True,
                    "proveedor": prov["proveedor"],
                    "modelo": prov["modelo"],
                    "content": res.get("content", ""),
                    "tool_calls": res.get("tool_calls", []),
                    "usage": res.get("usage", {}),
                    "latencia_ms": res.get("latencia_ms"),
                    "fallback_usado": i > 0,
                    "errores_previos": errores_previos,
                }
            errores_previos.append({
                "proveedor": prov["proveedor"], "tipo": res.get("tipo", ""),
                "error": res.get("error", ""), "intento": n + 1})
            try:
                from . import registro as _reg
                _reg.registrar("llm", {
                    "proveedor": prov["proveedor"], "modelo": prov["modelo"],
                    "ok": False, "error": res.get("error", ""),
                    "intento": n + 1,
                }, archivo="llm")
            except Exception:
                pass
            if res.get("no_fallback"):
                break
            # solo reintentar errores transitorios
            if res.get("tipo") not in ("rate_limit", "server", "timeout"):
                break

    resumen = "; ".join(
        "%s: %s" % (e.get("proveedor", ""), str(e.get("error", ""))[:180])
        for e in errores_previos[-3:])
    return {"ok": False, "tipo": "all_failed",
            "error": "todos los proveedores fallaron: %s" % resumen,
            "errores_previos": errores_previos}
