"""Utilidades minimas de respuesta comun."""
from datetime import datetime, timezone

NOMBRE = "sherlock-holmes"


def ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": NOMBRE, "data": data or {}, "mensaje": mensaje}
