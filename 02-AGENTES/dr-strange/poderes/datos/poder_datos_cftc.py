"""Poder datos_cftc — Commitments of Traders (Legacy, futuros) publico.

Dataset Socrata 6dca-aqww de CFTC Public Reporting Environment. Solo lectura.
Busca por texto en market_and_exchange_names y devuelve los ultimos reportes.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

DATASET = "https://publicreporting.cftc.gov/resource/6dca-aqww.json"
CACHE_TTL_S = 300
_CACHE = {}


def _n(x):
    try:
        v = float(x)
        return int(v) if v.is_integer() else v
    except Exception:
        return x


def _clean(row):
    def g(k):
        return _n(row.get(k))
    long_nc, short_nc = g("noncomm_positions_long_all"), g("noncomm_positions_short_all")
    out = {
        "market": row.get("market_and_exchange_names"),
        "report_date": str(row.get("report_date_as_yyyy_mm_dd") or "")[:10],
        "contract_market_name": row.get("contract_market_name"),
        "contract_code": row.get("cftc_contract_market_code"),
        "market_code": row.get("cftc_market_code"),
        "commodity_name": row.get("commodity_name"),
        "open_interest": g("open_interest_all"),
        "noncommercial_long": long_nc, "noncommercial_short": short_nc,
        "noncommercial_spread": g("noncomm_postions_spread_all"),
        "commercial_long": g("comm_positions_long_all"),
        "commercial_short": g("comm_positions_short_all"),
        "nonreportable_long": g("nonrept_positions_long_all"),
        "nonreportable_short": g("nonrept_positions_short_all"),
        "pct_open_interest_noncommercial_long": g("pct_of_oi_noncomm_long_all"),
        "pct_open_interest_noncommercial_short": g("pct_of_oi_noncomm_short_all"),
    }
    if isinstance(long_nc, (int, float)) and isinstance(short_nc, (int, float)):
        out["net_noncommercial"] = long_nc - short_nc
    return out


def poder_datos_cftc(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    mercado = str(params.get("mercado") or params.get("market") or "").strip()
    if len(mercado) < 2:
        return C._error("E_INVALID", "falta mercado (texto): ej. GOLD, BITCOIN, S&P 500")
    try:
        limite = max(1, min(int(params.get("limite") or 5), 20))
    except Exception:
        limite = 5
    clave = (mercado.upper(), limite)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    patron = mercado.upper().replace("'", "''")
    q = {"$where": "upper(market_and_exchange_names) like '%%%s%%'" % patron,
         "$order": "report_date_as_yyyy_mm_dd DESC", "$limit": str(limite)}
    url = DATASET + "?" + urllib.parse.urlencode(q)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                    "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "CFTC rate limit HTTP 429")
        return C._error("E_HTTP", "CFTC HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "CFTC: %s: %s" % (type(e).__name__, e))
    rows = [_clean(x) for x in (raw or [])]
    if not rows:
        return C._error("E_NOT_FOUND", "sin resultados COT para mercado: %s" % mercado)
    datos = {"query": mercado, "observations": rows,
             "latest_report_date": rows[0].get("report_date"),
             "source": "CFTC Commitments of Traders — Legacy Futures Only",
             "dataset": "6dca-aqww", "fetched_at": datetime.now(timezone.utc).isoformat(),
             "cached": False,
             "disclaimer": "CO T historico y semanal; no es asesoramiento financiero. Solo lectura."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
