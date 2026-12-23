"""Validador de guardarrailes de DR-STRANGE.

Verifica la integridad del cerebro SIN ejecutar logica de negocio:
  1. Los 14 fundamentos existen y tienen FOUNDATION.json.
  2. Cada skill tiene SKILL.json + SKILL.md y su permiso real_execution=false.
  3. Los registries globales son coherentes con los archivos.
  4. La estructura de carpetas de la seccion VII existe.
  5. Los guardarrailes de seguridad (gobernanza, permisos, limits) existen
     y no permiten ejecucion real.

Uso:  python3 TESTS/VALIDATION/validar_guardarrailes.py
Salida: 0 si todo ok, 1 si hay fallos. Imprime el detalle.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _leer(p):
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    errores = []

    # 1. Fundamentos
    fr_path = ROOT / "DR_STRANGE_FOUNDATIONS_REGISTRY.json"
    if not fr_path.is_file():
        errores.append("falta DR_STRANGE_FOUNDATIONS_REGISTRY.json")
        fr = {"fundamentos": []}
    else:
        fr = _leer(fr_path)
    if fr.get("total") != 14:
        errores.append("total de fundamentos != 14: %r" % fr.get("total"))
    fids = [f["id"] for f in fr.get("fundamentos", [])]
    if len(fids) != len(set(fids)):
        errores.append("ids de fundamento duplicados")
    for f in fr.get("fundamentos", []):
        d = ROOT / f["directorio"]
        if not d.is_dir():
            errores.append("falta directorio de fundamento: %s" % f["directorio"])
        if not (d / "FOUNDATION.json").is_file():
            errores.append("falta FOUNDATION.json en %s" % f["directorio"])

    # 2. Skills
    sk_path = ROOT / "DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json"
    if not sk_path.is_file():
        errores.append("falta DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json")
        skills = []
    else:
        skills = _leer(sk_path).get("skills", [])
    for s in skills:
        fid = s.get("foundation_id", "")
        slug = s["name"]
        sdir = (ROOT / "FOUNDATIONS" / (fid + "_" + s.get("foundation", ""))
                / "skills" / (s["skill_id"] + "_" + slug))
        # buscar por skill_id en cualquier fundamento (tolerante al slug)
        if not sdir.is_dir():
            candidatos = list((ROOT / "FOUNDATIONS").glob(
                "%s_*/skills/%s_*" % (fid, s["skill_id"])))
            if not candidatos:
                errores.append("falta carpeta de skill: %s" % s["skill_id"])
                continue
            sdir = candidatos[0]
        if not (sdir / "SKILL.json").is_file():
            errores.append("falta SKILL.json: %s" % s["skill_id"])
        if not (sdir / "SKILL.md").is_file():
            errores.append("falta SKILL.md: %s" % s["skill_id"])
        if s.get("permissions", {}).get("real_execution") is not False:
            errores.append("skill con real_execution != false: %s" % s["skill_id"])

    # 3. Estructura seccion VII
    for rel in ["CORE", "CORE/GOVERNANCE_INTERFACE", "FOUNDATIONS",
                "SECURITY/PERMISSIONS", "SECURITY/RISK_LIMITS", "TESTS/VALIDATION",
                "poderes", "poderes/datos", "motor", "docs"]:
        if not (ROOT / rel).is_dir():
            errores.append("falta carpeta estructural: %s" % rel)
    if len(list((ROOT / "poderes/datos").glob("poder_datos_*.py"))) != 14:
        errores.append("se esperaban 14 conectores en poderes/datos")
    if not (ROOT / "data/historicos/index.json").is_file():
        errores.append("falta data/historicos/index.json")
    if not (ROOT / "data/historicos/actualizar.py").is_file():
        errores.append("falta data/historicos/actualizar.py")

    # 4. Guardarrailes
    for rel in ["CORE/GOVERNANCE_INTERFACE/GOVERNANCE.json",
                "SECURITY/PERMISSIONS/permissions_default.json",
                "SECURITY/RISK_LIMITS/risk_limits.json",
                "DR_STRANGE_CORE_REGISTRY.json"]:
        if not (ROOT / rel).is_file():
            errores.append("falta guardarrail: %s" % rel)

    gov = ROOT / "CORE/GOVERNANCE_INTERFACE/GOVERNANCE.json"
    if gov.is_file():
        g = _leer(gov)
        if g.get("autoridad_superior") != "einstein":
            errores.append("gobernanza no declara a einstein como autoridad superior")
        if "ejecutar_operaciones_financieras_reales" not in g.get("no_puede", []) and \
           not any("ejecutar" in x for x in g.get("no_puede", [])):
            errores.append("gobernanza no prohibe ejecucion real")

    perm = ROOT / "SECURITY/PERMISSIONS/permissions_default.json"
    if perm.is_file():
        p = _leer(perm)
        if p.get("default", {}).get("real_execution") is not False:
            errores.append("permisos por defecto permiten real_execution")


    # 5. Guardarrailes reforzados
    gov2 = ROOT / "CORE/GOVERNANCE_INTERFACE/GOVERNANCE.json"
    if gov2.is_file():
        g = _leer(gov2)
        for regla in ["asumir la gobernanza central",
                      "modificar permisos o limites establecidos por Einstein",
                      "almacenar credenciales en la memoria financiera",
                      "presentar predicciones como certeza",
                      "ejecutar operaciones financieras reales sin autorizacion"]:
            if regla not in g.get("no_puede", []):
                errores.append("gobernanza no prohibe: %s" % regla)
        if not g.get("acciones_que_requieren_autorizacion"):
            errores.append("gobernanza sin acciones que requieren autorizacion")

    perm2 = ROOT / "SECURITY/PERMISSIONS/permissions_default.json"
    if perm2.is_file():
        p = _leer(perm2)
        d = p.get("default", {})
        for k, v in [("analysis", True), ("simulation", True),
                     ("real_execution", False), ("network_write", False),
                     ("credential_access", False),
                     ("file_write_outside_cerebro", False)]:
            if d.get(k) is not v:
                errores.append("permiso por defecto incorrecto: %s=%r" % (k, d.get(k)))

    lim = ROOT / "SECURITY/RISK_LIMITS/risk_limits.json"
    if lim.is_file():
        l = _leer(lim)
        if l.get("puede_modificarlos_dr_strange") is not False:
            errores.append("risk_limits: dr-strange puede modificar limites")
        if l.get("administrados_por") != "einstein":
            errores.append("risk_limits: no administrados por einstein")

    # 6. Campos de cada skill (contrato legacy o skill instalada schema v2)
    campos = ["skill_id", "name", "foundation_id", "purpose", "inputs",
              "dependencies", "outputs", "validation_required", "permissions",
              "logging", "version"]
    campos_v2 = ["skill_id", "name", "foundation_id", "slug", "version",
                 "description", "restrictions", "documentation"]
    for pth in (ROOT / "FOUNDATIONS").glob("*/skills/*/SKILL.json"):
        try:
            sk = _leer(pth)
        except Exception:
            errores.append("SKILL.json invalido: %s" % pth)
            continue
        if "permissions" in sk:
            for c in campos:
                if c not in sk:
                    errores.append("SKILL.json sin campo '%s': %s" % (c, pth.parent.name))
                    break
            if sk.get("permissions", {}).get("real_execution") is not False:
                errores.append("skill legacy sin real_execution=false: %s" % pth.parent.name)
        elif "restrictions" in sk:
            for c in campos_v2:
                if c not in sk:
                    errores.append("SKILL.json v2 sin campo '%s': %s" % (c, pth.parent.name))
                    break
            if (sk.get("restrictions") or {}).get("no_trade_execution") is not True:
                errores.append("skill v2 sin no_trade_execution: %s" % pth.parent.name)
        else:
            errores.append("SKILL.json sin permissions ni restrictions: %s" % pth.parent.name)

    # 7. Docs y contratos de carpeta
    for rel in ["docs/GUARDARRAILES.md", "docs/MOTOR.md",
                "docs/ARQUITECTURA.md", "README.md", "AGENTE.md"]:
        if not (ROOT / rel).is_file():
            errores.append("falta doc: %s" % rel)
    for d in ["CORE", "SECURITY", "TESTS", "poderes/datos"]:
        if not (ROOT / d / "README.md").is_file():
            errores.append("falta README (contrato) en %s" % d)

    print("fundamentos: %d | skills: %d" % (len(fr.get("fundamentos", [])), len(skills)))
    if errores:
        print("FALLOS (%d):" % len(errores))
        for e in errores:
            print("  -", e)
        return 1
    print("GUARDARRAILES OK: estructura, skills, registries y seguridad coherentes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
