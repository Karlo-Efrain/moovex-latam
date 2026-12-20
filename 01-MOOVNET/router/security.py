"""Autenticacion Bearer para el router."""

import os

LOCAL_KEY = os.getenv("LOCAL_ROUTER_KEY", "")


def check_auth(request) -> bool:
    """True si el request tiene Bearer valido.

    Acepta LOCAL_ROUTER_KEY o cualquier API key de provider (DEEPSEEK/OPENAI/GROQ).
    Eso permite que dsh u otros clientes usen la key que tienen configurada
    sin necesidad de duplicarla como LOCAL_ROUTER_KEY.

    Si LOCAL_ROUTER_KEY esta vacia -> se permite (dev/local).
    """
    if not LOCAL_KEY:
        return True
    header = request.headers.get("authorization", "")
    if header.lower().startswith("bearer "):
        token = header.split(" ", 1)[1].strip()
    else:
        token = request.headers.get("x-api-key", "").strip()
    if not token:
        return False

    return token == LOCAL_KEY
