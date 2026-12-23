"""Poder datos_defillama — TVL global y stablecoins publicas de DefiLlama.

Solo lectura, sin credenciales. Cache 5 minutos.
Acciones: tvl_global (ultimos N dias), stablecoins (top por circulante).
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

CHARTS = "https://api.llama.fi/charts"
STABLES = "https://stablecoins.llama.fi/stablecoins?includePrices=true"
CACHE_TTL_S = 300
_CACHE = {}


def _n(x):
    try:
        return float(x)
    except Exception:
        return None


def _fecha(x):
    try:
        return datetime.fromtimestamp(int(x), tz=timezone.utc).date().isoformat()
    except Exception:
        return None


def _circ(a):
    d = a.get("circulating") or {}
    vals = [v for v in d.values() if isinstance(v, (int, float))]
    return sum(vals) if vals else None


def poder_datos_defillama(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "tvl_global").strip().lower()
    if accion in ("tvl", "charts"):
        accion = "tvl_global"
    if accion not in ("tvl_global", "stablecoins"):
        return C._error("E_INVALID", "accion debe ser tvl_global o stablecoins")
    try:
        limite = max(1, min(int(params.get("limite") or (30 if accion == "tvl_global" else 10)),
                            365 if accion == "tvl_global" else 50))
    except Exception:
        limite = 30 if accion == "tvl_global" else 10
    clave = (accion, limite)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    url = CHARTS if accion == "tvl_global" else STABLES
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                    "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "DefiLlama rate limit HTTP 429")
        return C._error("E_HTTP", "DefiLlama HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "DefiLlama: %s: %s" % (type(e).__name__, e))
    if accion == "tvl_global":
        rows = []
        for x in raw or []:
            if not isinstance(x, dict):
                continue
            dt = _fecha(x.get("date"))
            if dt:
                rows.append({"date": dt, "tvl_usd": _n(x.get("totalLiquidityUSD"))})
        rows.sort(key=lambda z: z["date"])
        rows = rows[-limite:]
        datos = {"accion": "tvl_global", "observations": rows,
                 "latest": rows[-1] if rows else None}
    else:
        assets = []
        for a in (raw or {}).get("peggedAssets", []):
            if not isinstance(a, dict):
                continue
            circ = _circ(a)
            if circ is None:
                continue
            prev = _circ({"circulating": a.get("circulatingPrevDay") or {}})
            assets.append({"name": a.get("name"), "symbol": a.get("symbol"),
                           "peg_type": a.get("pegType"), "price": a.get("price"),
                           "circulating_usd": circ, "circulating_prev_day_usd": prev,
                           "circulating_prev_week_usd": _circ({"circulating": a.get("circulatingPrevWeek") or {}}),
                           "circulating_prev_month_usd": _circ({"circulating": a.get("circulatingPrevMonth") or {}}),
                           "chains": len(a.get("chainCirculating") or {})})
        assets.sort(key=lambda z: z.get("circulating_usd") or 0, reverse=True)
        datos = {"accion": "stablecoins", "stablecoins": assets[:limite]}
    datos.update({"source": "DefiLlama public API", "fetched_at": datetime.now(timezone.utc).isoformat(),
                  "cached": False,
                  "disclaimer": "Datos publicos de DefiLlama; pueden estar retrasados. Solo lectura."})
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 30:
        _CACHE.clear()
    return C._ok(datos)
