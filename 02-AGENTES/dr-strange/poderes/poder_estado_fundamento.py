"""Poder estado_fundamento — detalle de un fundamento por id."""
from __future__ import annotations
import json
from . import _comun as C


def poder_estado_fundamento(params):
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    fid = params.get("fundamento_id") or params.get("id")
    if not isinstance(fid, str) or not fid.strip():
        return C._error("E_INVALID", "falta fundamento_id (ej: DRS-01)")
    try:
        reg = json.loads(C.FOUNDATIONS_REG.read_text(encoding="utf-8"))
    except Exception as e:
        return C._error("E_IO", "no se pudo leer el registro: %s" % e)
    for f in reg.get("fundamentos", []):
        if f["id"] == fid.strip().upper():
            return C._ok({"fundamento": f})
    return C._error("E_NOT_FOUND", "fundamento no existe: %s" % fid)
