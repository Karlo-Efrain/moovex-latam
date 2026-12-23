"""Poder listar_fundamentos — devuelve los 14 fundamentos."""
from __future__ import annotations
import json
from . import _comun as C


def poder_listar_fundamentos(params=None):
    try:
        reg = json.loads(C.FOUNDATIONS_REG.read_text(encoding="utf-8"))
    except Exception as e:
        return C._error("E_IO", "no se pudo leer el registro: %s" % e)
    return C._ok({"total": reg.get("total", 0),
                  "fundamentos": [
                      {"id": f["id"], "titulo": f["titulo"],
                       "slug": f["slug"], "n_skills": f.get("n_skills", 0), "estado": f.get("estado", "")}
                      for f in reg.get("fundamentos", [])]})
