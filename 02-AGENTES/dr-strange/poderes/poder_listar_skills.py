"""Poder listar_skills — catálogo con estado real de implementación.

ACTIVE/activo = tiene SKILL.md completo y es invocable.
PENDIENTE_DE_ESPECIFICACION = solo tiene ficha mínima; se lista pero no se ejecuta.
"""
from __future__ import annotations

import json

from . import _comun as C


def _activa(s):
    return str(s.get("status", "")).strip().upper() in ("ACTIVE", "ACTIVO")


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
    all_skills = reg.get("skills", [])
    skills = all_skills
    if fid:
        fid_n = str(fid).strip().upper()
        validos = {s.get("foundation_id") for s in all_skills}
        if fid_n not in validos:
            return C._error("E_NOT_FOUND", "fundamento no existe: %s" % fid)
        skills = [s for s in all_skills if s.get("foundation_id") == fid_n]
    activos = sum(1 for s in skills if _activa(s))
    return C._ok({
        "total": len(skills),
        "total_catalogo": len(all_skills),
        "implementadas": activos,
        "pendientes": len(skills) - activos,
        "skills": [{"skill_id": s["skill_id"], "name": s["name"],
                    "foundation_id": s["foundation_id"],
                    "display_name": s.get("display_name", s.get("name")),
                    "invocable": _activa(s),
                    "estado": "activo" if _activa(s) else "pendiente_de_especificacion",
                    "implementacion": "ejecutar_skill_llm_v1" if _activa(s) else "pendiente_de_especificacion"}
                   for s in skills]
    })
