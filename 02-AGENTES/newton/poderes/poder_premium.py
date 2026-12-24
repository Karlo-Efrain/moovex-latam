"""Capa premium de Newton: centro de mando y busqueda de cerebros por capacidad."""
from __future__ import annotations

import os
import re
import unicodedata
from datetime import datetime, timezone

from . import _llm_comun as C
from .poder_orquestar import descubrir_cerebros


def _norm(texto):
    s = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def _tokens(texto):
    stop = {"para", "por", "con", "que", "del", "una", "uno", "los", "las", "the", "and"}
    return sorted({t for t in _norm(texto).split() if len(t) >= 3 and t not in stop})


def poder_centro_mando(params=None):
    """Estado consolidado: proveedores, errores y cerebros con sus capacidades."""
    import diagnostico
    error_cerebros = None
    try:
        cerebros = descubrir_cerebros()
    except Exception as exc:
        cerebros = []
        error_cerebros = type(exc).__name__
    rows = []
    for c in cerebros:
        rows.append({"nombre": c.get("nombre"), "puerto": c.get("puerto"),
                     "estado": c.get("estado"), "rol": c.get("rol"),
                     "skills": len(c.get("skills") or []),
                     "capacidades": len(c.get("capacidades") or [])})
    cadena = []
    for p in C.proveedores_activos():
        cadena.append({"proveedor": p["proveedor"], "modelo": p["modelo"],
                       "plan": p["plan"],
                       "configurado": bool(os.environ.get(p["api_key_env"]))})
    d = diagnostico.resumen_ventanas()["resumen"]
    try:
        import costos
        costo = costos.estado_costos()
    except Exception as exc:
        costo = {"error": type(exc).__name__}
    data = {"nivel": "premium", "version": "0.4.0",
            "generado_utc": datetime.now(timezone.utc).isoformat(),
            "proveedores": cadena,
            "errores": {k: d.get(k) for k in (
                "errores_24h", "fallos_reales_24h", "errores_7d",
                "fallos_reales_7d", "errores_historicos_totales",
                "fallos_reales_historicos", "ultimo_error")},
            "costos": costo,
            "cerebros": rows}
    if not rows:
        data["error_cerebros"] = error_cerebros
    return C.ok(data)


def poder_buscar_cerebro(params=None):
    """Ranking determinista de cerebros por coincidencia de requisito en skills/capacidades."""
    params = params or {}
    req = params.get("requisito") or params.get("capacidad") or params.get("texto") or ""
    toks = _tokens(req)
    if not toks:
        return C.error("E_INVALID", "requisito debe contener al menos un termino de 3+ letras")
    try:
        cerebros = descubrir_cerebros()
    except Exception as exc:
        return C.error("E_INTERNAL", "descubrimiento fallo: %s" % type(exc).__name__)
    out = []
    for c in cerebros:
        skills = list(c.get("skills") or [])
        caps = list(c.get("capacidades") or [])
        skills_norm = _norm(" ".join(skills))
        caps_norm = _norm(" ".join(caps))
        hay = skills_norm + " " + caps_norm
        hits = [t for t in toks if t in hay]
        if not hits:
            continue
        score = sum((2 if t in skills_norm else 0) + (1 if t in caps_norm else 0)
                    for t in hits)
        out.append({"nombre": c.get("nombre"), "estado": c.get("estado"),
                    "puerto": c.get("puerto"), "score": score, "matches": hits,
                    "skills_coincidentes": [s for s in skills if any(t in _norm(s) for t in hits)],
                    "capacidades_coincidentes": [x for x in caps if any(t in _norm(x) for t in hits)]})
    out.sort(key=lambda x: (-x["score"], x["nombre"]))
    return C.ok({"requisito": req, "tokens": toks, "candidatos": out,
                 "recomendado": out[0]["nombre"] if out else None,
                 "nota": "Ranking deterministico por coincidencia; no reemplaza agent_selection."})
