"""Poder datos_coinmetrics — metricas on-chain gratuitas de Coin Metrics Community.

API: https://community-api.coinmetrics.io/v4 (sin API key para endpoints comunitarios).
Usa solo lectura. Algunas metricas pueden devolver 403 si son premium.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

BASE = "https://community-api.coinmetrics.io/v4"
DEFAULT_METRICS = ["PriceUSD", "CapMrktCurUSD", "AdrActCnt", "TxCnt", "FeeTotNtv", "SplyCur"]
CACHE_TTL_S = 60
MAX_ASSETS = 10
MAX_METRICS = 10
_CACHE = {}
_RE_ASSET = re.compile(r"^[a-z0-9._-]{1,20}$")
_RE_METRIC = re.compile(r"^[A-Za-z0-9_.-]{1,60}$")


def _lista(valor):
    if isinstance(valor, str):
        return [x.strip() for x in valor.split(",") if x.strip()]
    if isinstance(valor, (list, tuple)):
        return [str(x).strip() for x in valor if str(x).strip()]
    return []


def poder_datos_coinmetrics(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    assets = [x.lower() for x in _lista(params.get("assets") or params.get("activos") or "btc,eth")]
    assets = [x for x in assets if _RE_ASSET.match(x)][:MAX_ASSETS]
    if not assets:
        return C._error("E_INVALID", "falta assets: ej. btc, eth")
    metrics = _lista(params.get("metricas") or params.get("metrics")) or list(DEFAULT_METRICS)
    metrics = [x for x in metrics if _RE_METRIC.match(x)][:MAX_METRICS]
    if not metrics:
        return C._error("E_INVALID", "falta metricas: ej. PriceUSD, AdrActCnt")
    frequency = str(params.get("frecuencia") or params.get("frequency") or "1d").strip()
    if not re.match(r"^[1-9][0-9]*[a-z]$", frequency):
        return C._error("E_INVALID", "frecuencia invalida (ej. 1d, 1h)")
    try:
        limite = max(1, min(int(params.get("limite") or 10), 100))
    except Exception:
        limite = 10
    clave = (tuple(assets), tuple(metrics), frequency, limite)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    all_rows = []
    used_assets = []
    for asset in assets:
        q = {"assets": asset, "metrics": ",".join(metrics), "frequency": frequency,
             "page_size": str(limite)}
        url = BASE + "/timeseries/asset-metrics?" + urllib.parse.urlencode(q)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                        "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:300]
            if e.code == 403:
                return C._error("E_METRIC_NOT_AVAILABLE",
                                "Coin Metrics Community no incluye alguna metrica solicitada: %s" % body)
            if e.code == 429:
                return C._error("E_RATE_LIMIT", "Coin Metrics rate limit HTTP 429")
            return C._error("E_HTTP", "Coin Metrics HTTP %s: %s" % (e.code, body))
        except Exception as e:
            return C._error("E_NETWORK", "Coin Metrics: %s: %s" % (type(e).__name__, e))
        rows = raw.get("data") or []
        used_assets.append(asset)
        for row in rows:
            out = {"asset": row.get("asset", asset), "time": row.get("time")}
            for m in metrics:
                if m in row and row.get(m) is not None:
                    try:
                        out[m] = float(row[m])
                    except Exception:
                        out[m] = row[m]
            all_rows.append(out)
    all_rows.sort(key=lambda x: (x.get("asset") or "", x.get("time") or ""), reverse=True)
    latest = {}
    for row in all_rows:
        latest.setdefault(row.get("asset"), row)
    datos = {"assets": used_assets, "metrics": metrics, "frequency": frequency,
             "data": all_rows, "latest": latest,
             "source": "Coin Metrics Community API v4",
             "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False,
             "disclaimer": "Capa comunitaria gratuita; algunas metricas son premium. Solo lectura."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
