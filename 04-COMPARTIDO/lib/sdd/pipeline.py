"""Pipeline SDD: intencion -> EARS -> spec.md -> validar -> taxonomia."""
import os, re
from . import ears, spec, taxonomy

BASE = "/home/opc/moovex-latam-v3"
SPECS_ROOT = os.path.join(BASE, "01-DOCS", "specs")

def run(params, cerebro="sistema"):
    intencion = (params.get("intencion") or "").strip()
    if not intencion:
        return {"status": "error", "error": {"code": "E_INVALID", "detail": "falta 'intencion'"}}
    dominio = (params.get("dominio") or "").strip()
    if not dominio or not re.match(r'^[a-z0-9_\-]+$', dominio):
        return {"status": "error", "error": {"code": "E_INVALID", "detail": "dominio invalido"}}
    dom = os.path.join(SPECS_ROOT, dominio)
    if not dom.startswith(SPECS_ROOT + os.sep):
        return {"status": "error", "error": {"code": "E_FORBIDDEN", "detail": "fuera de specs"}}
    os.makedirs(dom, exist_ok=True)
    nombre = (params.get("nombre_spec") or "").strip() or \
             (re.sub(r'[^a-z0-9]+', '-', intencion.lower()).strip('-')[:40] or "spec")
    if not re.match(r'^[a-z0-9_\-]+$', nombre):
        return {"status": "error", "error": {"code": "E_INVALID", "detail": "nombre_spec invalido"}}
    r = ears.convertir(intencion, params.get("patron_ears"))
    if not r.get("convertido"):
        return {"status": "error", "error": {"code": "E_NO_CONVERTIBLE", "detail": r.get("detalle", "")}}
    contenido, sha = spec.generar(intencion, r["texto_ears"], dominio, nombre, params.get("depende_de"))
    ruta = os.path.join(dom, nombre + ".md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    v = spec.validar(contenido)
    t = taxonomy.run("clasificar", SPECS_ROOT, spec_abs=ruta)
    estado = t.get("item", {}).get("estado", "?")
    return {"status": "ok", "poder": "poder_sdd_pipeline", "data": {
        "spec_path": os.path.relpath(ruta, SPECS_ROOT), "sha256": sha,
        "valido": v["valido"], "patron_ears": r["patron"], "texto_ears": r["texto_ears"],
        "criterios": v["criterios_count"], "estado": estado,
        "depende_de": params.get("depende_de", []), "cerebro": cerebro}}
