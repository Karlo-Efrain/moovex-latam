"""Poder datos_red_bitcoin — estado de la red Bitcoin (solo lectura).

Combina dos fuentes publicas: mempool.space (comisiones recomendadas, altura de
punta y estado del mempool) y Blockstream Esplora (altura y estimaciones de
comision). Sin claves ni cuentas. Cache 15 s.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

MEMPOOL = "https://mempool.space"
ESPLORA = "https://blockstream.info/api"
CACHE_TTL_S = 15
_CACHE = {}


def _get(url, as_json=True):
    req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", "replace")
    return json.loads(body) if as_json else body.strip()


def _int(x):
    try:
        return int(x)
    except Exception:
        return x


def poder_datos_red_bitcoin(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    now = time.monotonic()
    cached = _CACHE.get(("resumen",))
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    out = {"source": "mempool.space + Blockstream Esplora", "fetched_at": datetime.now(timezone.utc).isoformat(),
           "cached": False, "mempool_space": {}, "blockstream": {}, "errors": []}
    try:
        fees = _get(MEMPOOL + "/api/v1/fees/recommended")
        height = _int(_get(MEMPOOL + "/api/blocks/tip/height", as_json=False))
        mp = _get(MEMPOOL + "/api/mempool")
        out["mempool_space"] = {
            "fees_sat_vb": fees,
            "tip_height": height,
            "mempool": {"count": mp.get("count"), "vsize": mp.get("vsize"),
                        "total_fee": mp.get("total_fee")},
        }
    except Exception as e:
        out["errors"].append({"source": "mempool.space", "detail": "%s: %s" % (type(e).__name__, e)})
    try:
        bh = _int(_get(ESPLORA + "/blocks/tip/height", as_json=False))
        bfees = _get(ESPLORA + "/fee-estimates")
        out["blockstream"] = {"tip_height": bh, "fee_estimates": bfees}
    except Exception as e:
        out["errors"].append({"source": "Blockstream Esplora", "detail": "%s: %s" % (type(e).__name__, e)})
    if not out["mempool_space"] and not out["blockstream"]:
        return C._error("E_NETWORK", "ninguna fuente de red Bitcoin respondio: %s" % out["errors"])
    out["disclaimer"] = "Datos publicos de la red Bitcoin; pueden estar retrasados. No ejecuta pagos ni operaciones."
    _CACHE[("resumen",)] = (now, out)
    return C._ok(out)
