"""Poder datos_tradingview — lee cotizaciones publicas de TradingView.

Usa el endpoint publico (no oficial, sin SLA) scanner.tradingview.com/global/scan.
Es solo lectura. No ejecuta operaciones ni usa credenciales.

Uso:
  {"simbolos": ["NASDAQ:AAPL", "FX:EURUSD", "BITSTAMP:BTCUSD", "TVC:GOLD"]}
  {"simbolos": "NASDAQ:AAPL,FX:EURUSD"}

La respuesta informa fuente, fetched_at, update_mode por simbolo y faltantes.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

ENDPOINT = "https://scanner.tradingview.com/global/scan"
CAMPOS = ["close", "open", "high", "low", "volume", "change", "change_abs",
          "description", "currency", "exchange", "update_mode", "market_cap_basic"]
MAX_SIMBOLOS = 50
CACHE_TTL_S = 15
_RE_SIMBOLO = re.compile(r"^[A-Za-z0-9_.!:-]{2,50}$")
_CACHE = {}


def normalizar_simbolos(valor):
    if valor is None:
        return []
    if isinstance(valor, str):
        partes = valor.split(",")
    elif isinstance(valor, (list, tuple)):
        partes = []
        for x in valor:
            if isinstance(x, str):
                partes.extend(x.split(","))
    else:
        return []
    out = []
    for p in partes:
        s = p.strip().upper()
        if not s:
            continue
        if not _RE_SIMBOLO.match(s):
            continue
        if s not in out:
            out.append(s)
    return out[:MAX_SIMBOLOS]


def _leer(valor):
    """Normaliza un valor JSON de TradingView para no exponer NaN/inf."""
    if isinstance(valor, float):
        if valor != valor or valor in (float("inf"), float("-inf")):
            return None
    return valor


def _consulta(simbolos):
    body = {"symbols": {"tickers": simbolos, "query": {"types": []}},
            "columns": CAMPOS}
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(ENDPOINT, data=data,
                                 headers={"Content-Type": "application/json",
                                          "User-Agent": "MOOVEX-LATAM/3.0 read-only"},
                                 method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def poder_datos_tradingview(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    simbolos = normalizar_simbolos(params.get("simbolos") or params.get("tickers")
                                   or params.get("symbols"))
    if not simbolos:
        return C._error("E_INVALID",
                        "falta simbolos: lista/coma de tickers TradingView, "
                        "ej. NASDAQ:AAPL, FX:EURUSD, BITSTAMP:BTCUSD, TVC:GOLD")
    now = time.monotonic()
    clave = tuple(simbolos)
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        datos = dict(cached[1])
        datos["cached"] = True
        return C._ok(datos)
    try:
        crudo = _consulta(simbolos)
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "TradingView respondio 429 (rate limit)")
        return C._error("E_HTTP", "TradingView HTTP %s: %s" % (e.code, str(e)[:300]))
    except Exception as e:
        return C._error("E_NETWORK", "TradingView: %s: %s" % (type(e).__name__, e))
    filas = crudo.get("data") if isinstance(crudo, dict) else None
    if not isinstance(filas, list):
        return C._error("E_FORMAT", "respuesta TradingView sin lista 'data'")
    quotes, vistos = [], set()
    for fila in filas:
        if not isinstance(fila, dict):
            continue
        sym = str(fila.get("s") or "")
        if not sym:
            continue
        vistos.add(sym)
        d = dict(zip(CAMPOS, fila.get("d") or []))
        quotes.append({
            "symbol": sym,
            "description": _leer(d.get("description")),
            "exchange": _leer(d.get("exchange")),
            "currency": _leer(d.get("currency")),
            "close": _leer(d.get("close")),
            "open": _leer(d.get("open")),
            "high": _leer(d.get("high")),
            "low": _leer(d.get("low")),
            "volume": _leer(d.get("volume")),
            "change_pct": _leer(d.get("change")),
            "change_abs": _leer(d.get("change_abs")),
            "market_cap_basic": _leer(d.get("market_cap_basic")),
            "update_mode": _leer(d.get("update_mode")),
            "is_delayed": str(d.get("update_mode") or "").startswith("delayed"),
        })
    fecha = datetime.now(timezone.utc).isoformat()
    datos = {
        "source": "TradingView public scanner (no oficial, sin SLA)",
        "endpoint": ENDPOINT,
        "fetched_at": fecha,
        "disclaimer": ("Datos publicos no oficiales; pueden estar retrasados o "
                       "limitados. update_mode indica la frescura. No usar como "
                       "unico insumo para decisiones financieras."),
        "total_requested": len(simbolos), "total_returned": len(quotes),
        "quotes": quotes,
        "missing": [s for s in simbolos if s not in vistos],
        "cached": False,
    }
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
