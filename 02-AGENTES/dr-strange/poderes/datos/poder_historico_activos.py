"""Poder historico_activos — consulta la carpeta local data/historicos/.

Acciones:
  listar:   catalogo de series con cobertura y fechas
  consultar: filtra una serie por id, archivo, simbolo o nombre.

Uso:
  {"accion":"listar"}
  {"accion":"consultar","serie":"BTCUSDT","desde":"2026-01-01","hasta":"2026-12-31","limite":30}
"""
from __future__ import annotations

import json

from .. import _comun as C

H = C.BASE / "data" / "historicos"


def _leer_index():
    return json.loads((H / "index.json").read_text(encoding="utf-8"))


def poder_historico_activos(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "listar").strip().lower()
    try:
        index = _leer_index()
    except Exception as e:
        return C._error("E_IO", "no se pudo leer data/historicos/index.json: %s" % e)
    if accion == "listar":
        return C._ok({"updated_at": index.get("updated_at"),
                      "total": len(index.get("series", [])),
                      "series": index.get("series", [])})
    if accion not in ("consultar", "leer", "query"):
        return C._error("E_INVALID", "accion debe ser listar o consultar")
    bruto = (params.get("serie") or params.get("id") or params.get("simbolo")
             or params.get("symbol"))
    if not isinstance(bruto, str) or not bruto.strip():
        return C._error("E_INVALID", "falta serie (id, archivo o simbolo)")
    q = bruto.strip().lower().replace("\\", "/")
    series = index.get("series", [])
    matches = []
    for s in series:
        if not isinstance(s, dict):
            continue
        candidates = {str(s.get("id", "")).lower(), str(s.get("file", "")).lower(),
                      str(s.get("symbol", "")).lower(), str(s.get("name", "")).lower()}
        if q == str(s.get("file", "")).lower() or q in candidates:
            matches.append(s)
    if not matches:
        for s in series:
            if not isinstance(s, dict):
                continue
            if q in str(s.get("symbol", "")).lower() or q in str(s.get("file", "")).lower():
                matches.append(s)
    if not matches:
        return C._error("E_NOT_FOUND", "serie no encontrada; usar accion=listar")
    if len(matches) > 1:
        return C._error("E_AMBIGUOUS", "varias series: %s" % ", ".join(str(x.get("id")) for x in matches))
    meta = matches[0]
    p = H / str(meta.get("file"))
    try:
        content = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        return C._error("E_IO", "no se pudo leer %s: %s" % (meta.get("file"), e))
    rows = content.get("data") or []
    desde = str(params.get("desde") or "").strip()
    hasta = str(params.get("hasta") or "").strip()
    filtradas = []
    for r in rows:
        d = str(r.get("date", ""))
        if desde and d < desde:
            continue
        if hasta and d > hasta:
            continue
        filtradas.append(r)
    try:
        limite = max(1, min(int(params.get("limite") or 100), 2000))
    except Exception:
        limite = 100
    # Por defecto se devuelven los registros mas recientes del rango.
    recorte = filtradas[-limite:]
    return C._ok({"serie": meta, "total_en_rango": len(filtradas),
                  "devolviendo": len(recorte), "desde": desde or None, "hasta": hasta or None,
                  "data": recorte,
                  "source": content.get("source"),
                  "fetched_at": content.get("fetched_at")})
