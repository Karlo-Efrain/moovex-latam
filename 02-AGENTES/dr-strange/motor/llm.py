"""Cliente LLM de DR-STRANGE — motor definido: Gemini.

Unico proveedor: Gemini (endpoint OpenAI-compatible).
La API key se lee de la variable de entorno GEMINI_API_KEY (cargada desde
.env o del EnvironmentFile del servicio; nunca del codigo ni de config).

API publica:
  chat(messages, tools=None, temperature=1.0, max_tokens=None) -> dict
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ENV_FILE = BASE / ".env"

PROVEEDOR = "gemini"
MODELO = "gemini-3.5-flash-lite"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai"
ENV_KEY = "GEMINI_API_KEY"


def _cargar_env() -> None:
    """Carga .env si existe (sin sobrescribir variables ya definidas)."""
    if not ENV_FILE.is_file():
        return
    try:
        for linea in ENV_FILE.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if not linea or linea.startswith("#") or "=" not in linea:
                continue
            k, v = linea.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())
    except Exception:
        pass


def _api_key() -> str | None:
    _cargar_env()
    return os.environ.get(ENV_KEY)


def config() -> dict:
    return {"proveedor": PROVEEDOR, "modelo": MODELO,
            "base_url": BASE_URL, "api_key_env": ENV_KEY,
            "clave_presente": bool(_api_key())}


def chat(messages: list[dict], tools: list[dict] | None = None,
         temperature: float = 1.0, max_tokens: int | None = None,
         timeout_s: float = 300) -> dict:
    """Llama a Gemini via endpoint OpenAI-compatible.

    Returns OK:   {ok:True, proveedor, modelo, content, tool_calls, usage, latencia_ms}
    Returns error: {ok:False, error, tipo}
    """
    key = _api_key()
    if not key:
        return {"ok": False, "error": "falta env var %s" % ENV_KEY,
                "tipo": "auth"}

    try:
        import requests
    except ImportError:
        return {"ok": False, "error": "falta la libreria 'requests'",
                "tipo": "config"}

    url = BASE_URL.rstrip("/") + "/chat/completions"
    payload: dict = {"model": MODELO, "messages": messages}
    if float(temperature) != 1.0:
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
    try:
        from . import registro as _reg
        _reg.registrar("llm", {"proveedor": PROVEEDOR, "modelo": MODELO,
                               "ok": True, "latencia_ms": latencia_ms,
                               "total_tokens": usage.get("total_tokens", 0)},
                       archivo="llm")
    except Exception:
        pass
    return {"ok": True, "proveedor": PROVEEDOR, "modelo": MODELO,
            "content": msg.get("content") or "",
            "tool_calls": msg.get("tool_calls") or [],
            "usage": {"prompt_tokens": usage.get("prompt_tokens", 0),
                      "completion_tokens": usage.get("completion_tokens", 0),
                      "total_tokens": usage.get("total_tokens", 0)},
            "latencia_ms": latencia_ms}
