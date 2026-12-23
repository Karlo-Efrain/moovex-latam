"""Poder consultar_memoria — lectura del registro de decisiones de DR-STRANGE."""
from __future__ import annotations

from . import _comun as C


def poder_consultar_memoria(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    raw_limite = params.get("limite", 20)
    if raw_limite is None:
        raw_limite = 20
    try:
        if isinstance(raw_limite, bool):
            raise ValueError("bool no es limite valido")
        limite = int(raw_limite)
    except Exception:
        return C._error("E_INVALID", "limite debe ser entero")
    if limite < 1 or limite > 100:
        return C._error("E_INVALID", "limite debe estar entre 1 y 100")
    tipo = params.get("tipo")
    request_id = params.get("request_id")
    if tipo is not None and not isinstance(tipo, str):
        return C._error("E_INVALID", "tipo debe ser texto")
    if request_id is not None and not isinstance(request_id, str):
        return C._error("E_INVALID", "request_id debe ser texto")
    incluir_aprendizaje = params.get("incluir_aprendizaje", True)
    if not isinstance(incluir_aprendizaje, bool):
        return C._error("E_INVALID", "incluir_aprendizaje debe ser booleano")
    try:
        from motor import memoria
        data = memoria.consultar(limite=limite, tipo=tipo, request_id=request_id)
        data["tipo_reporte"] = "memoria_decisiones_v1"
        data["modo"] = "solo_lectura"
        if incluir_aprendizaje:
            from motor import aprendizaje
            data["aprendizaje"] = aprendizaje.consultar(limite=min(limite, 20))["memoria_aprendizaje"]
            from motor import memoria_estructurada
            data["memoria_estructurada"] = memoria_estructurada.consultar(
                limite=min(limite, 20), request_id=request_id)
        return C._ok(data)
    except Exception as exc:
        return C._error("E_MEMORY", "%s: %s" % (type(exc).__name__, exc))
