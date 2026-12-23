"""Poder gestionar_aprendizaje — registro y revisión gobernada de resultados."""
from __future__ import annotations

from . import _comun as C
from motor import aprendizaje, memoria_estructurada


ACCIONES = {
    "registrar_resultado": aprendizaje.registrar_resultado,
    "registrar_evaluacion": aprendizaje.registrar_evaluacion,
    "revisar_evaluacion": aprendizaje.revisar_evaluacion,
    "proponer_leccion": aprendizaje.proponer_leccion,
    "revisar_leccion": aprendizaje.revisar_leccion,
    "programar_seguimiento": aprendizaje.programar_seguimiento,
    "cerrar_seguimiento": aprendizaje.cerrar_seguimiento,
    "registrar_tesis": memoria_estructurada.registrar_tesis,
    "congelar_evidencia": memoria_estructurada.congelar_evidencia,
    "registrar_incidente": memoria_estructurada.registrar_incidente,
    "cerrar_incidente": memoria_estructurada.cerrar_incidente,
    "registrar_mandato": memoria_estructurada.registrar_mandato,
    "revocar_mandato": memoria_estructurada.revocar_mandato,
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
        return C._ok(ACCIONES[accion](payload))
    except aprendizaje.AprendizajeNoEncontrado as exc:
        return C._error("E_NOT_FOUND", str(exc))
    except aprendizaje.AprendizajeNoPermitido as exc:
        return C._error("E_NOT_ALLOWED", str(exc))
    except aprendizaje.AprendizajeError as exc:
        return C._error("E_INVALID", str(exc))
    except Exception as exc:
        return C._error("E_LEARNING", "%s: %s" % (type(exc).__name__, exc))
