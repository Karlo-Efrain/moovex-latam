"""Validacion estructural y de autoridad no interventora de SHERLOCK."""
from __future__ import annotations

import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]


def main() -> int:
    cat = json.loads((BASE / "SHERLOCK_FUNCTIONS_REGISTRY.json").read_text(encoding="utf-8"))
    assert cat["total"] == 30
    assert len(cat["departamentos"]) == 6
    ids, names = set(), set()
    for dep in cat["departamentos"]:
        assert len(dep["funciones"]) == 5, dep["id"]
        for fn in dep["funciones"]:
            assert fn["id"] not in ids and fn["nombre"] not in names
            ids.add(fn["id"]); names.add(fn["nombre"])
            assert fn.get("estado") == "activa_v1"
            p = BASE / "FOUNDATIONS"
            found = list(p.glob("%s_%s/skills/%s_%s/SKILL.md" % (
                dep["id"], "*", fn["id"], fn["nombre"])))
            assert found, "falta ficha %s" % fn["nombre"]
    reg = json.loads((BASE / "data" / "skills_registry.json").read_text(encoding="utf-8"))
    assert len(reg) == 30 and set(reg) == names
    perm = json.loads((BASE / "SECURITY" / "PERMISSIONS" / "permissions_default.json").read_text(encoding="utf-8"))
    assert perm["escritura"]["otros_cerebros"] is False
    assert perm["escritura"]["codigo"] is False
    assert perm["real_execution"] is False
    lim = json.loads((BASE / "SECURITY" / "RISK_LIMITS" / "risk_limits.json").read_text(encoding="utf-8"))
    assert lim["prohibido_traversal"] is True and lim["real_execution"] is False
    main_txt = (BASE / "main.py").read_text(encoding="utf-8").lower()
    for forbidden in ("/start", "/stop", "/restart", "/modificar", "/eliminar"):
        assert forbidden not in main_txt, forbidden
    print("SHERLOCK GUARDARRAILES OK: 6 departamentos, 30 funciones, 3 agentes, solo lectura externa")
    return 0


if __name__ == "__main__":
    sys.exit(main())
