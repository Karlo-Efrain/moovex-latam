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
        fid_n = str(fid).strip().upper()
        # validar que el fundamento exista (antes devolvia ok con lista vacia)
        validos = {s.get("foundation_id") for s in skills}
        if fid_n not in validos:
            return C._error("E_NOT_FOUND", "fundamento no existe: %s" % fid)
        skills = [s for s in skills if s.get("foundation_id") == fid_n]
    return C._ok({"total": len(skills),
                  "skills": [{"skill_id": s["skill_id"], "name": s["name"],
                              "foundation_id": s["foundation_id"]} for s in skills]})
