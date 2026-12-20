"""Health con cache de 30s para no martillar APIs."""

import time
from providers import PROVIDERS, ping

_CACHE = {"ts": 0, "data": None}
_TTL = 30


def provider_status():
    now = time.time()
    if _CACHE["data"] is not None and (now - _CACHE["ts"]) < _TTL:
        return _CACHE["data"]

    status = {}
    for name in PROVIDERS:
        configured = bool(PROVIDERS[name]["key"])
        operational = ping(name) if configured else False
        status[name] = {
            "configured": configured,
            "operational": operational,
        }
    _CACHE["ts"] = now
    _CACHE["data"] = status
    return status
