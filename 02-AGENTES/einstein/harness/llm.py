"""Cliente LLM de Einstein - 3 proveedores con fallback.

Cadena: OpenAI (primary) -> DeepSeek (fallback) -> Groq (opcional).
API keys solo desde env vars (nunca en codigo ni config.yaml).
Tracking a logs/usage.jsonl. Sanitiza content con guardrails.sanitizar().

API publica:
  chat(messages, tools=None, temperature=0.2, max_tokens=None) -> dict
"""

from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

from harness.guardrails import sanitizar

BASE = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE / "config.yaml"
USAGE_PATH = BASE / "logs" / "usage.jsonl"

USAGE_PATH.parent.mkdir(parents=True, exist_ok=True)
if not USAGE_PATH.exists():
    USAGE_PATH.write_text("", encoding="utf-8")


# ---------- config ----------

def _cargar_config() -> dict:
    """Lee config.yaml con yaml si esta; si no, parser minimo del bloque llm."""
    try:
        import yaml  # type: ignore
        return yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8")) or {}
    except ImportError:
        return _parser_minimo_llm(CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _parser_minimo_llm(texto: str) -> dict:
    """Parser minimo: extrae llm.primary/fallback/opcional y harness.timeout_s."""
    out: dict[str, Any] = {"llm": {}, "harness": {}}
    seccion = None
    sub = None
    for raw in texto.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        key, _, val = line.strip().partition(":")
        val = val.strip()
        if indent == 0:
            seccion = key
            sub = None
        elif seccion == "llm" and indent == 2:
            sub = key
            out["llm"][sub] = {}
        elif seccion == "llm" and indent == 4 and sub:
            out["llm"][sub][key] = val.strip("'\"")
        elif seccion == "harness" and indent == 2:
            out["harness"][key] = val.strip("'\"")
    return out


def _proveedores(cfg: dict) -> list[dict]:
    llm = cfg.get("llm", {})
    orden = ["primary", "fallback", "opcional", "respaldo"]
    return [llm[k] for k in orden if isinstance(llm.get(k), dict)]


def _api_key(env_name: str) -> str | None:
    return os.environ.get(env_name)


# ---------- tracking ----------

def _track_usage(registro: dict) -> None:
    with USAGE_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")


# ---------- llamada a un proveedor ----------

def _llamar_proveedor(prov: dict, messages: list[dict], tools: list[dict] | None,
                      temperature: float, max_tokens: int | None,
                      timeout_s: float) -> dict:
    """POST /chat/completions. Devuelve {ok, content, tool_calls, usage} o {ok:False, error, tipo}."""
    env_name = prov.get("api_key_env", "")
    key = _api_key(env_name)
    if not key:
        return {"ok": False, "error": f"falta env var {env_name}", "tipo": "auth"}

    url = prov.get("base_url", "").rstrip("/") + "/chat/completions"
    payload: dict[str, Any] = {
        "model": prov.get("modelo", ""),
        "messages": messages,
        "temperature": temperature,
    }
    # gpt-6-luna (OpenAI) solo acepta temperature=1 (default). Si no es 1,
    # se omite para no provocar 400.
    if prov.get("proveedor") == "openai" and float(temperature) != 1:
        payload.pop("temperature", None)
    if max_tokens is not None:
        payload["max_tokens"] = max_tokens
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"
        # gpt-6-luna (OpenAI) requiere reasoning_effort=none para tools en Chat Completions
        if prov.get("proveedor") == "openai" and prov.get("reasoning_effort"):
            payload["reasoning_effort"] = prov["reasoning_effort"]

    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    t0 = time.time()
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=timeout_s)
    except requests.Timeout:
        return {"ok": False, "error": "timeout", "tipo": "timeout"}
    except requests.ConnectionError as e:
        return {"ok": False, "error": f"connection: {e}", "tipo": "connection"}
    except requests.RequestException as e:
        return {"ok": False, "error": f"request: {e}", "tipo": "request"}

    latencia_ms = int((time.time() - t0) * 1000)

    if r.status_code == 429:
        return {"ok": False, "error": f"rate limit 429", "tipo": "rate_limit"}
    if r.status_code >= 500:
        return {"ok": False, "error": f"server {r.status_code}", "tipo": "server"}
    if r.status_code == 401 or r.status_code == 403:
        return {"ok": False, "error": f"auth {r.status_code}", "tipo": "auth"}
    if r.status_code == 400:
        # 400 puede ser un bug nuestro (request mal formada) o una
        # incompatibilidad del MODELO (parametro que ese modelo no soporta).
        # Solo cortamos la cadena en el primer caso: si el error habla de un
        # parametro no soportado, otro proveedor puede responder.
        texto = r.text[:300]
        incompatible = any(x in texto.lower() for x in (
            "unsupported", "not supported", "temperature", "max_tokens",
            "max_completion_tokens", "invalid_request_error"))
        return {"ok": False, "error": f"bad request 400: {texto}",
                "tipo": "bad_request",
                "no_fallback": not incompatible}
    if r.status_code != 200:
        return {"ok": False, "error": f"http {r.status_code}: {r.text[:200]}", "tipo": "http"}

    try:
        data = r.json()
    except ValueError as e:
        return {"ok": False, "error": f"json invalido: {e}", "tipo": "json"}

    choices = data.get("choices") or []
    if not choices:
        return {"ok": False, "error": "sin choices", "tipo": "empty"}
    msg = choices[0].get("message", {})
    content = msg.get("content") or ""
    tool_calls = msg.get("tool_calls") or []
    usage = data.get("usage") or {}

    return {
        "ok": True,
        "content": sanitizar(content),
        "tool_calls": tool_calls,
        "usage": {
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        },
        "latencia_ms": latencia_ms,
    }


# ---------- API publica ----------

def chat(messages: list[dict], tools: list[dict] | None = None,
         temperature: float = 0.2, max_tokens: int | None = None) -> dict:
    """Llama al LLM con fallback OpenAI -> DeepSeek -> Groq.

    Returns OK:
      {ok:True, proveedor, modelo, content, tool_calls, usage, latencia_ms,
       fallback_usado, errores_previos}
    Returns error:
      {ok:False, error, errores_previos}
    """
    cfg = _cargar_config()
    provs = _proveedores(cfg)
    timeout_s = float(cfg.get("harness", {}).get("timeout_s", 30))

    errores_previos: list[dict] = []
    for i, prov in enumerate(provs):
        res = _llamar_proveedor(prov, messages, tools, temperature, max_tokens, timeout_s)
        if res.get("ok"):
            _track_usage({
                "ts": datetime.now(timezone.utc).isoformat(),
                "proveedor": prov.get("proveedor", ""),
                "modelo": prov.get("modelo", ""),
                "prompt_tokens": res["usage"]["prompt_tokens"],
                "completion_tokens": res["usage"]["completion_tokens"],
                "total_tokens": res["usage"]["total_tokens"],
                "latencia_ms": res["latencia_ms"],
                "ok": True,
                "error": "",
            })
            return {
                "ok": True,
                "proveedor": prov.get("proveedor", ""),
                "modelo": prov.get("modelo", ""),
                "content": res["content"],
                "tool_calls": res["tool_calls"],
                "usage": res["usage"],
                "latencia_ms": res["latencia_ms"],
                "fallback_usado": i > 0,
                "errores_previos": errores_previos,
            }
        # error de este proveedor
        errores_previos.append({
            "proveedor": prov.get("proveedor", ""),
            "tipo": res.get("tipo", ""),
            "error": res.get("error", ""),
        })
        _track_usage({
            "ts": datetime.now(timezone.utc).isoformat(),
            "proveedor": prov.get("proveedor", ""),
            "modelo": prov.get("modelo", ""),
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "latencia_ms": 0,
            "ok": False,
            "error": res.get("error", ""),
        })
        if res.get("no_fallback"):
            # 400 -> no seguimos con el siguiente proveedor
            return {"ok": False, "error": res.get("error", ""),
                    "errores_previos": errores_previos}

    return {"ok": False, "error": "todos los proveedores fallaron",
            "errores_previos": errores_previos}
