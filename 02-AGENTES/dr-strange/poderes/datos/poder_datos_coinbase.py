"""Poder datos_coinbase — ticker/stats publicos de Coinbase (solo lectura).

Usa api.exchange.coinbase.com/products/{product}/ticker y /stats. No usa
credenciales ni consulta cuentas, balances u ordenes. Cache de 15 s.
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

BASE = "https://api.exchange.coinbase.com"
CACHE_TTL_S = 15
MAX_PRODUCTOS = 15
_RE_PRODUCTO = re.compile(r"^[A-Z0-9]{1,12}-[A-Z0-9]{2,10}$")
_CACHE = {}


def normalizar_productos(valor):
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
        s = p.strip().upper().replace("/", "-").replace("_", "-")
        if s and _RE_PRODUCTO.match(s) and s not in out:
            out.append(s)
    return out[:MAX_PRODUCTOS]


def _num(x):
    try:
        return float(x)
    except Exception:
        return x


def _get(producto, recurso=""):
    url = BASE + "/products/" + urllib.parse.quote(producto, safe="") + recurso
    req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                               "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def poder_datos_coinbase(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "resumen").strip().lower()
    if accion not in ("ticker", "stats", "resumen"):
        return C._error("E_INVALID", "accion debe ser ticker, stats o resumen")
    productos = normalizar_productos(params.get("productos") or params.get("simbolos")
                                     or params.get("pares") or params.get("product_ids"))
    if not productos:
        return C._error("E_INVALID", "falta productos Coinbase: ej. BTC-USD, ETH-USD")
    clave = (accion, tuple(productos))
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    quotes, missing = [], []
    try:
        for prod in productos:
            try:
                q = {"product_id": prod}
                if accion in ("ticker", "resumen"):
                    t = _get(prod, "/ticker")
                    q.update({"price": _num(t.get("price")), "bid": _num(t.get("bid")),
                              "ask": _num(t.get("ask")), "size": _num(t.get("size")),
                              "volume_24h_base": _num(t.get("volume")),
                              "time": t.get("time"), "trade_id": t.get("trade_id")})
                if accion in ("stats", "resumen"):
                    st = _get(prod, "/stats")
                    q.update({"open_24h": _num(st.get("open")), "high_24h": _num(st.get("high")),
                              "low_24h": _num(st.get("low")), "last": _num(st.get("last")),
                              "volume_24h_base_stats": _num(st.get("volume")),
                              "volume_30day_base": _num(st.get("volume_30day"))})
                quotes.append(q)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    missing.append(prod)
                    continue
                if e.code == 429:
                    return C._error("E_RATE_LIMIT", "Coinbase rate limit HTTP 429")
                return C._error("E_HTTP", "Coinbase HTTP %s" % e.code)
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "Coinbase rate limit HTTP 429")
        return C._error("E_HTTP", "Coinbase HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "Coinbase: %s: %s" % (type(e).__name__, e))
    datos = {"accion": accion, "quotes": quotes, "missing": missing,
             "source": "Coinbase Exchange public API (lectura)",
             "fetched_at": datetime.now(timezone.utc).isoformat(),
             "disclaimer": "Datos publicos de Coinbase; pueden estar retrasados. No ejecuta operaciones.",
             "cached": False}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
