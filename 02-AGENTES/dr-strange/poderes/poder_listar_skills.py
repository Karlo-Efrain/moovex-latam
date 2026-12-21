"""Poder listar_skills — skills por fundamento (o todos)."""
from __future__ import annotations
import json
from . import _comun as C


def poder_listar_skills(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    try:
        reg = json.loads(C.SKILLS_REG.read_text(encoding="utf-8"))
    except Exception as e:
        return C._error("E_IO", "no se pudo leer el registro: %s" % e)
    fid = params.get("fundamento_id")
    skills = reg.get("skills", [])
    if fid:
        skills = [s for s in skills if s.get("foundation_id") == str(fid).strip().upper()]
    return C._ok({"total": len(skills),
                  "skills": [{"skill_id": s["skill_id"], "name": s["name"],
                              "foundation_id": s["foundation_id"]} for s in skills]})
