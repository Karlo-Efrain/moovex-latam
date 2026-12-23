"""Poder gestionar_costos — registro y conciliación de facturas reales."""
from __future__ import annotations

from . import _comun as C
from motor import aprendizaje, facturacion


ACCIONES = {
    "registrar_factura": facturacion.registrar_factura,
    "conciliar_factura": facturacion.conciliar_factura,
    "conciliar_todas": facturacion.conciliar_todas,
    "listar_facturas": lambda _: {"facturas": facturacion.listar_facturas(conciliar=True)},
}


def poder_gestionar_costos(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "").strip().lower()
    if accion not in ACCIONES:
        return C._error("E_INVALID", "accion inválida; opciones: %s" % ", ".join(sorted(ACCIONES)))
    payload = params.get("datos")
    if payload is None:
        payload = {k: v for k, v in params.items() if k not in ("accion", "_rol_autenticado")}
    if not isinstance(payload, dict):
        return C._error("E_INVALID", "datos debe ser un objeto")
    rol = params.get("_rol_autenticado")
    if rol:
        payload = dict(payload)
        payload["actor"] = rol
    try:
        return C._ok(ACCIONES[accion](payload))
    except aprendizaje.AprendizajeNoEncontrado as exc:
        return C._error("E_NOT_FOUND", str(exc))
    except aprendizaje.AprendizajeError as exc:
        return C._error("E_INVALID", str(exc))
    except Exception as exc:
        return C._error("E_COSTOS", "%s: %s" % (type(exc).__name__, exc))
