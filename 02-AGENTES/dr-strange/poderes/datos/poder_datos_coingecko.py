"""Poder datos_coingecko — datos publicos de criptomonedas (solo lectura).

API: CoinGecko v3. Sin clave usa el tier publico con rate limit. Si existe
COINGECKO_API_KEY (Demo) o COINGECKO_PRO_API_KEY, envia el header correspondiente.
No ejecuta operaciones. Cache de 30 s por consulta.

Acciones:
  precios: /simple/price con ids (bitcoin, ethereum, ...)
  mercado: /coins/markets con ids
  global:  /global
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

TIMEOUT = 20
CACHE_TTL_S = 30
MAX_IDS = 30
MAX_MONEDAS = 8
_RE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,60}$")
_RE_MONEDA = re.compile(r"^[a-z]{2,8}$")
_CACHE = {}


def _base_y_headers():
    headers = {"User-Agent": "MOOVEX-LATAM/3.0 read-only",
               "Accept": "application/json"}
    pro = os.environ.get("COINGECKO_PRO_API_KEY", "").strip()
    demo = os.environ.get("COINGECKO_API_KEY", "").strip()
    if pro:
        headers["x-cg-pro-api-key"] = pro
        return "https://pro-api.coingecko.com/api/v3", headers
    if demo:
        headers["x-cg-demo-api-key"] = demo
    return "https://api.coingecko.com/api/v3", headers


def normalizar_ids(valor):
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
        s = p.strip().lower()
        if s and _RE_ID.match(s) and s not in out:
            out.append(s)
    return out[:MAX_IDS]


def normalizar_monedas(valor):
    if valor is None:
        return ["usd"]
    if isinstance(valor, str):
        partes = valor.split(",")
    elif isinstance(valor, (list, tuple)):
        partes = []
        for x in valor:
            if isinstance(x, str):
                partes.extend(x.split(","))
    else:
        return ["usd"]
    out = []
    for p in partes:
        s = p.strip().lower()
        if s and _RE_MONEDA.match(s) and s not in out:
            out.append(s)
    return out[:MAX_MONEDAS] or ["usd"]


def _get(path, params, headers, base):
    url = base + path + "?" + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def poder_datos_coingecko(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or params.get("operacion") or "precios").strip().lower()
    alias = {"simple": "precios", "precio": "precios", "market": "mercado",
             "markets": "mercado", "resumen": "global"}
    accion = alias.get(accion, accion)
    if accion not in ("precios", "mercado", "global"):
        return C._error("E_INVALID", "accion debe ser precios, mercado o global")
    ids = normalizar_ids(params.get("ids") or params.get("cripto_ids") or params.get("monedas"))
    monedas = normalizar_monedas(params.get("vs") or params.get("monedas_vs")
                                 or params.get("moneda") or "usd")
    if accion in ("precios", "mercado") and not ids:
        return C._error("E_INVALID",
                        "falta ids de CoinGecko: ej. bitcoin, ethereum, solana")
    clave = (accion, tuple(ids), tuple(monedas))
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        datos = dict(cached[1])
        datos["cached"] = True
        return C._ok(datos)
    base, headers = _base_y_headers()
    try:
        if accion == "precios":
            q = {"ids": ",".join(ids), "vs_currencies": ",".join(monedas),
                 "include_24hr_change": "true", "include_market_cap": "true",
                 "include_24hr_vol": "true", "include_last_updated_at": "true"}
            raw = _get("/simple/price", q, headers, base)
            # CoinGecko devuelve por id: <moneda>, <moneda>_market_cap,
            # <moneda>_24h_vol, <moneda>_24h_change y last_updated_at.
            precios = raw or {}
            datos = {"accion": accion, "precios": precios,
                     "missing_ids": [x for x in ids if x not in precios],
                     "vs_currencies": monedas}
        elif accion == "mercado":
            q = {"vs_currency": monedas[0], "ids": ",".join(ids),
                 "order": "market_cap_desc", "per_page": str(min(250, max(1, len(ids)))),
                 "page": "1", "sparkline": "false", "price_change_percentage": "24h"}
            raw = _get("/coins/markets", q, headers, base)
            campos = ("id", "symbol", "name", "current_price", "market_cap",
                      "market_cap_rank", "total_volume", "high_24h", "low_24h",
                      "price_change_24h", "price_change_percentage_24h",
                      "circulating_supply", "total_supply", "max_supply",
                      "ath", "ath_change_percentage", "atl", "last_updated")
            mercado = [{k: c.get(k) for k in campos} for c in (raw or [])]
            vistos = {c.get("id") for c in mercado}
            datos = {"accion": accion, "mercado": mercado,
                     "missing_ids": [x for x in ids if x not in vistos],
                     "vs_currency": monedas[0]}
        else:
            raw = _get("/global", {}, headers, base)
            g = (raw or {}).get("data") or {}
            datos = {"accion": "global",
                     "total_market_cap_usd": (g.get("total_market_cap") or {}).get("usd"),
                     "total_volume_usd": (g.get("total_volume") or {}).get("usd"),
                     "market_cap_percentage": g.get("market_cap_percentage") or {},
                     "active_cryptocurrencies": g.get("active_cryptocurrencies"),
                     "markets": g.get("markets"),
                     "updated_at": g.get("updated_at"),
                     "missing_ids": []}
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "CoinGecko respondio 429 (rate limit)")
        return C._error("E_HTTP", "CoinGecko HTTP %s: %s" % (e.code, str(e)[:300]))
    except Exception as e:
        return C._error("E_NETWORK", "CoinGecko: %s: %s" % (type(e).__name__, e))
    datos.update({
        "source": "CoinGecko API v3 publica",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "cached": False,
        "disclaimer": ("Datos de terceros; pueden tener retraso o rate limit. "
                       "Solo lectura, sin ejecucion de operaciones."),
    })
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 200:
        _CACHE.clear()
    return C._ok(datos)
