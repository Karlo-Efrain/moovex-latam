"""Poder datos_dexscreener — pares y liquidez DEX publicos (sin clave).

Usa https://api.dexscreener.com/latest/dex/search?q=... (solo lectura).
Devuelve los pares ordenados por liquidez USD.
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

BASE = "https://api.dexscreener.com/latest/dex/search"
CACHE_TTL_S = 15
MAX_LIMITE = 30
_CACHE = {}


def _num(x):
    try:
        return float(x)
    except Exception:
        return None


def _desde_ms(x):
    try:
        return datetime.fromtimestamp(float(x) / 1000.0, tz=timezone.utc).isoformat()
    except Exception:
        return None


def _resumen(p):
    bt = p.get("baseToken") or {}
    qt = p.get("quoteToken") or {}
    liq = p.get("liquidity") or {}
    vol = p.get("volume") or {}
    chg = p.get("priceChange") or {}
    return {
        "chain": p.get("chainId"), "dex": p.get("dexId"),
        "pair_address": p.get("pairAddress"), "url": p.get("url"),
        "base_symbol": bt.get("symbol"), "base_name": bt.get("name"),
        "base_address": bt.get("address"),
        "quote_symbol": qt.get("symbol"), "quote_name": qt.get("name"),
        "quote_address": qt.get("address"),
        "price_usd": p.get("priceUsd"), "price_native": p.get("priceNative"),
        "liquidity_usd": _num(liq.get("usd")),
        "volume_h24": _num(vol.get("h24")), "volume_h6": _num(vol.get("h6")),
        "volume_h1": _num(vol.get("h1")),
        "price_change_h24": _num(chg.get("h24")), "price_change_h6": _num(chg.get("h6")),
        "price_change_h1": _num(chg.get("h1")),
        "fdv": _num(p.get("fdv")), "market_cap": _num(p.get("marketCap")),
        "pair_created_at": _desde_ms(p.get("pairCreatedAt")),
    }


def poder_datos_dexscreener(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    q = params.get("query") or params.get("consulta") or params.get("buscar")
    if not isinstance(q, str) or not q.strip():
        return C._error("E_INVALID", "falta query: ej. SOL/USDC o direccion de token")
    q = q.strip()[:120]
    try:
        limite = max(1, min(int(params.get("limite") or 5), MAX_LIMITE))
    except Exception:
        limite = 5
    clave = (q.lower(), limite)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    url = BASE + "?" + urllib.parse.urlencode({"q": q})
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                    "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "DexScreener rate limit HTTP 429")
        return C._error("E_HTTP", "DexScreener HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "DexScreener: %s: %s" % (type(e).__name__, e))
    pairs = [_resumen(p) for p in (raw.get("pairs") or []) if isinstance(p, dict)]
    pairs.sort(key=lambda z: z.get("liquidity_usd") or 0, reverse=True)
    datos = {"query": q, "total_pairs_found": len(pairs), "total_returned": min(limite, len(pairs)),
             "pairs": pairs[:limite], "source": "DexScreener public API",
             "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False,
             "disclaimer": "Datos publicos DEX; liquidez y volumen pueden cambiar o ser no verificables. Solo lectura."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
