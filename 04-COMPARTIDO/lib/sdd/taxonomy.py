"""Taxonomia de especificaciones SDD (listar, clasificar, grafo, validar_arbol)."""
import os
from . import spec as _spec

def _dominio(ruta, root):
    rel = os.path.relpath(ruta, root)
    partes = rel.split(os.sep)
    return partes[0] if len(partes) > 1 else "raiz"

def _deps(contenido):
    deps, en = [], False
    for linea in contenido.splitlines():
        l = linea.strip()
        if l.lower().startswith("## depende de"):
            en = True; continue
        if en and l.startswith("##"):
            break
        if en and l.startswith(("- ", "* ")):
            deps.append(l[2:].strip())
    return deps

def _uno(ruta_abs, root):
    with open(ruta_abs, "r", encoding="utf-8") as f:
        contenido = f.read()
    v = _spec.validar(contenido)
    estado = "incompleta"
    if v["valido"] and not v["ambiguedades"]: estado = "valida"
    elif v["valido"]: estado = "ambigua"
    return {"path": os.path.relpath(ruta_abs, root), "dominio": _dominio(ruta_abs, root),
            "estado": estado, "criterios": v["criterios_count"],
            "ambiguedades": len(v["ambiguedades"]), "sha256": v["sha256"],
            "depende_de": _deps(contenido)}

def _rec(raiz_abs):
    out = []
    for dp, _d, fs in os.walk(raiz_abs):
        for fn in fs:
            if fn.lower().endswith(".md"):
                out.append(os.path.join(dp, fn))
    return out

def run(accion, root, raiz="", spec_abs=None, dominio_filtro=None):
    raiz_abs = os.path.realpath(os.path.join(root, raiz)) if raiz else root
    if not raiz_abs.startswith(root + os.sep) and raiz_abs != root:
        return {"error": "E_FORBIDDEN"}
    if accion == "clasificar":
        if not spec_abs or not os.path.isfile(spec_abs):
            return {"error": "E_NOT_FOUND"}
        return {"accion": "clasificar", "item": _uno(spec_abs, root)}
    items = [_uno(r, root) for r in _rec(raiz_abs)]
    if dominio_filtro:
        items = [i for i in items if i["dominio"] == dominio_filtro]
    pd, pe = {}, {}
    for i in items:
        pd[i["dominio"]] = pd.get(i["dominio"], 0) + 1
        pe[i["estado"]] = pe.get(i["estado"], 0) + 1
    if accion == "listar":
        return {"accion": "listar", "total": len(items), "specs": items,
                "por_dominio": pd, "por_estado": pe}
    if accion == "grafo":
        n = [{"id": i["path"], "dominio": i["dominio"], "estado": i["estado"]} for i in items]
        a = [{"origen": i["path"], "destino": d} for i in items for d in i["depende_de"]]
        return {"accion": "grafo", "nodos": n, "aristas": a,
                "por_dominio": pd, "por_estado": pe}
    return {"accion": "validar_arbol", "total": len(items),
            "validas": [i for i in items if i["estado"] == "valida"],
            "incompletas": [i for i in items if i["estado"] == "incompleta"],
            "ambiguas": [i for i in items if i["estado"] == "ambigua"],
            "por_dominio": pd, "por_estado": pe}
