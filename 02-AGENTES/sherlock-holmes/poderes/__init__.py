"""Registro de poderes de SHERLOCK HOLMES."""
from __future__ import annotations

from . import poder_expediente, poder_forense, poder_investigar, poder_metadatos

PODERES = {
    "metadatos": poder_metadatos,
    "expediente": poder_expediente,
    "forense": poder_forense,
    "investigar": poder_investigar,
}


def invocar(nombre: str, args: dict | None = None) -> dict:
    modulo = PODERES.get(nombre)
    if modulo is None:
        return {"status": "error", "cerebro": "sherlock-holmes",
                "error": {"code": "E_PODER", "detail": "poder no existe: %s" % nombre}}
    try:
        return modulo.ejecutar(args or {})
    except ValueError as exc:
        return {"status": "error", "cerebro": "sherlock-holmes",
                "error": {"code": "E_INVALID", "detail": str(exc)}}
    except Exception as exc:
        return {"status": "error", "cerebro": "sherlock-holmes",
                "error": {"code": "E_INTERNAL",
                          "detail": "%s: %s" % (type(exc).__name__, exc)}}
