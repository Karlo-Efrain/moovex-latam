"""Conectores a proveedores LLM."""

import os
import time
import requests

PROVIDERS = {
    "deepseek": {
        "url": os.getenv("DEEPSEEK_URL", "https://api.deepseek.com/v1"),
        "key": os.getenv("DEEPSEEK_API_KEY", ""),
    },
    "groq": {
        "url": os.getenv("GROQ_URL", "https://api.groq.com/openai/v1"),
        "key": os.getenv("GROQ_API_KEY", ""),
    },
    "openai": {
        "url": os.getenv("OPENAI_URL", "https://api.openai.com/v1"),
        "key": os.getenv("OPENAI_API_KEY", ""),
    },
}


def provider_configured(name: str) -> bool:
    p = PROVIDERS.get(name)
    return bool(p and p["key"])


def chat(provider: str, body: dict, timeout: int = 60):
    """Llama a /chat/completions del proveedor.

    Devuelve (ok: bool, status: int, data: dict|str, err: str).
    """
    p = PROVIDERS.get(provider)
    if not p or not p["key"]:
        return False, 0, None, "no_key"

    url = f"{p['url']}/chat/completions"
    # Forzar stream=false al provider. Router envuelve como SSE si cliente pidio stream=true.
    call_body = dict(body)
    call_body["stream"] = False
    call_body.pop("stream_options", None)
    try:
        r = requests.post(
            url,
            headers={
                "Authorization": f"Bearer {p['key']}",
                "Content-Type": "application/json",
            },
            json=call_body,
            timeout=timeout,
        )
    except requests.Timeout:
        return False, 0, None, "timeout"
    except requests.ConnectionError:
        return False, 0, None, "connection"
    except Exception as e:
        return False, 0, None, f"exc:{type(e).__name__}"

    try:
        data = r.json()
    except Exception:
        data = r.text[:200]

    # 2xx -> exito
    if 200 <= r.status_code < 300:
        return True, r.status_code, data, ""
    # 4xx -> error del cliente (no reintentar en otro provider salvo 429)
    # 5xx -> error del server (reintentar en siguiente)
    return False, r.status_code, data, f"http_{r.status_code}"


def ping(provider: str, timeout: int = 5) -> bool:
    """Health real: HEAD a /models o GET rapido."""
    p = PROVIDERS.get(provider)
    if not p or not p["key"]:
        return False
    try:
        r = requests.get(
            f"{p['url']}/models",
            headers={"Authorization": f"Bearer {p['key']}"},
            timeout=timeout,
        )
        return 200 <= r.status_code < 300
    except Exception:
        return False
