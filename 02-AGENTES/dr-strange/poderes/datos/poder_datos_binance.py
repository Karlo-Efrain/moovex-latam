"""Poder datos_binance — ticker publico de Binance (solo lectura, sin claves).

Usa /api/v3/ticker/24hr y /api/v3/ticker/price. No consulta cuentas, balances
ni ordenes. Cache de 15 s. Respeta 429 como E_RATE_LIMIT.

Uso:
  {"accion":"ticker","simbolos":["BTCUSDT","ETHUSDT"]}
  {"accion":"precio","simbolos":["BTCUSDT"]}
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

BASES = ["https://data-api.binance.vision", "https://api.binance.com"]
CACHE_TTL_S = 15
MAX_SIMBOLOS = 20
_RE_SIMBOLO = re.compile(r"^[A-Z0-9]{4,20}$")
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
        s = p.strip().upper().replace("/", "").replace("-", "")
        if s and _RE_SIMBOLO.match(s) and s not in out:
            out.append(s)
    return out[:MAX_SIMBOLOS]


def _num(x):
    try:
        return float(x)
    except Exception:
        return x


def _ms_iso(x):
    try:
        return datetime.fromtimestamp(float(x) / 1000.0, tz=timezone.utc).isoformat()
    except Exception:
        return None


def _get(path, params):
    url = path + ("?" + urllib.parse.urlencode(params) if params else "")
    last = None
    for base in BASES:
        try:
            req = urllib.request.Request(base + url,
                                         headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                  "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 418, 451, 403) or e.code >= 500:
                continue
            raise
        except Exception as e:
            last = e
            continue
    if last:
        raise last
    raise RuntimeError("sin endpoint Binance disponible")


def poder_datos_binance(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "ticker").strip().lower()
    if accion not in ("ticker", "precio"):
        return C._error("E_INVALID", "accion debe ser ticker o precio")
    simbolos = normalizar_simbolos(params.get("simbolos") or params.get("symbols")
                                   or params.get("pares"))
    if not simbolos:
        return C._error("E_INVALID", "falta simbolos Binance: ej. BTCUSDT, ETHUSDT")
    clave = (accion, tuple(simbolos))
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    quotes, missing = [], []
    try:
        for sym in simbolos:
            try:
                if accion == "precio":
                    x = _get("/api/v3/ticker/price", {"symbol": sym})
                    quotes.append({"symbol": x.get("symbol"),
                                   "price": _num(x.get("price"))})
                else:
                    x = _get("/api/v3/ticker/24hr", {"symbol": sym})
                    quotes.append({
                        "symbol": x.get("symbol"),
                        "last": _num(x.get("lastPrice")),
                        "change_24h_abs": _num(x.get("priceChange")),
                        "change_24h_pct": _num(x.get("priceChangePercent")),
                        "weighted_avg_price": _num(x.get("weightedAvgPrice")),
                        "prev_close": _num(x.get("prevClosePrice")),
                        "bid": _num(x.get("bidPrice")), "ask": _num(x.get("askPrice")),
                        "open": _num(x.get("openPrice")), "high": _num(x.get("highPrice")),
                        "low": _num(x.get("lowPrice")),
                        "volume_base": _num(x.get("volume")),
                        "volume_quote": _num(x.get("quoteVolume")),
                        "trades": x.get("count"),
                        "open_time": _ms_iso(x.get("openTime")),
                        "close_time": _ms_iso(x.get("closeTime")),
                    })
            except urllib.error.HTTPError as e:
                if e.code == 400:
                    missing.append(sym)
                    continue
                if e.code == 429 or e.code == 418:
                    return C._error("E_RATE_LIMIT", "Binance rate limit HTTP %s" % e.code)
                return C._error("E_HTTP", "Binance HTTP %s" % e.code)
    except urllib.error.HTTPError as e:
        if e.code in (429, 418):
            return C._error("E_RATE_LIMIT", "Binance rate limit HTTP %s" % e.code)
        return C._error("E_HTTP", "Binance HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "Binance: %s: %s" % (type(e).__name__, e))
    datos = {"accion": accion, "quotes": quotes, "missing": missing,
             "source": "Binance public REST (lectura)", "fetched_at": datetime.now(timezone.utc).isoformat(),
             "disclaimer": "Datos publicos de Binance; pueden estar retrasados o limitados. No ejecuta operaciones.",
             "cached": False}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
