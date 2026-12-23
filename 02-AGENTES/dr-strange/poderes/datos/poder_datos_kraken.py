"""Poder datos_kraken — ticker publico de Kraken (solo lectura, sin claves)."""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

BASE = "https://api.kraken.com/0/public/Ticker"
CACHE_TTL_S = 15
MAX_PARES = 15
_RE_PAR = re.compile(r"^[A-Z0-9]{5,20}$")
_CACHE = {}


def normalizar_pares(valor):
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
        if s.startswith("BTC"):
            s = "XBT" + s[3:]
        if s and _RE_PAR.match(s) and s not in out:
            out.append(s)
    return out[:MAX_PARES]


def _num(x):
    try:
        return float(x)
    except Exception:
        return x


def _pick(a, i):
    return a[i] if isinstance(a, list) and len(a) > i else None


def poder_datos_kraken(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    pares = normalizar_pares(params.get("pares") or params.get("simbolos")
                             or params.get("pair") or params.get("symbols"))
    if not pares:
        return C._error("E_INVALID", "falta pares Kraken: ej. XBTUSD, ETHUSD")
    clave = tuple(pares)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    quotes, missing = [], []
    try:
        for par in pares:
            url = BASE + "?" + urllib.parse.urlencode({"pair": par})
            req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                        "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as r:
                d = json.loads(r.read().decode("utf-8"))
            errs = d.get("error") or []
            result = d.get("result") or {}
            if errs or not result:
                if errs and any("unknown asset pair" in str(x).lower() for x in errs):
                    missing.append(par)
                    continue
                if errs:
                    return C._error("E_KRAKEN", "; ".join(str(x) for x in errs)[:300])
                missing.append(par)
                continue
            k, x = next(iter(result.items()))
            quotes.append({
                "pair": par, "kraken_id": k,
                "last": _num(_pick(x.get("c"), 0)),
                "last_volume": _num(_pick(x.get("c"), 1)),
                "bid": _num(_pick(x.get("b"), 0)), "ask": _num(_pick(x.get("a"), 0)),
                "open": _num(x.get("o")),
                "high_today": _num(_pick(x.get("h"), 0)),
                "high_24h": _num(_pick(x.get("h"), 1)),
                "low_today": _num(_pick(x.get("l"), 0)),
                "low_24h": _num(_pick(x.get("l"), 1)),
                "vwap_today": _num(_pick(x.get("p"), 0)),
                "vwap_24h": _num(_pick(x.get("p"), 1)),
                "volume_today": _num(_pick(x.get("v"), 0)),
                "volume_24h": _num(_pick(x.get("v"), 1)),
                "trades_today": _pick(x.get("t"), 0),
                "trades_24h": _pick(x.get("t"), 1),
            })
    except urllib.error.HTTPError as e:
        if e.code in (429, 418):
            return C._error("E_RATE_LIMIT", "Kraken rate limit HTTP %s" % e.code)
        return C._error("E_HTTP", "Kraken HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "Kraken: %s: %s" % (type(e).__name__, e))
    datos = {"quotes": quotes, "missing": missing, "source": "Kraken public API (lectura)",
             "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False,
             "disclaimer": "Datos publicos de Kraken; pueden estar retrasados. No ejecuta operaciones."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
