"""Poder gestionar_aprendizaje — registro y revisión gobernada de resultados."""
from __future__ import annotations

from . import _comun as C
from motor import aprendizaje


ACCIONES = {
    "registrar_resultado": "registrar_resultado",
    "registrar_evaluacion": "registrar_evaluacion",
    "revisar_evaluacion": "revisar_evaluacion",
    "proponer_leccion": "proponer_leccion",
    "revisar_leccion": "revisar_leccion",
    "programar_seguimiento": "programar_seguimiento",
    "cerrar_seguimiento": "cerrar_seguimiento",
}


def poder_gestionar_aprendizaje(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "").strip().lower()
    if accion not in ACCIONES:
        return C._error("E_INVALID", "accion inválida; opciones: %s" % ", ".join(sorted(ACCIONES)))
    payload = params.get("datos")
    if payload is None:
        payload = {k: v for k, v in params.items() if k not in ("accion",)}
    if not isinstance(payload, dict):
        return C._error("E_INVALID", "datos debe ser un objeto")
    try:
        fn = getattr(aprendizaje, ACCIONES[accion])
        return C._ok(fn(payload))
    except aprendizaje.AprendizajeNoEncontrado as exc:
        return C._error("E_NOT_FOUND", str(exc))
    except aprendizaje.AprendizajeNoPermitido as exc:
        return C._error("E_NOT_ALLOWED", str(exc))
    except aprendizaje.AprendizajeError as exc:
        return C._error("E_INVALID", str(exc))
    except Exception as exc:
        return C._error("E_LEARNING", "%s: %s" % (type(exc).__name__, exc))
