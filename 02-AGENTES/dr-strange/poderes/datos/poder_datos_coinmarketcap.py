"""Poder datos_coinmarketcap — datos publicos de CoinMarketCap.

Sin clave usa la Keyless Public API: https://pro-api.coinmarketcap.com/public-api
Si existe COINMARKETCAP_API_KEY o CMC_PRO_API_KEY usa el endpoint keyed y envia
X-CMC_PRO_API_KEY. Solo lectura. Acciones: precios, listado, global,
miedo_codicia, altseason, indice.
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

PUBLIC_BASE = "https://pro-api.coinmarketcap.com/public-api"
KEYED_BASE = "https://pro-api.coinmarketcap.com"
CACHE_TTL_S = 30
MAX_LIMITE = 100
_CACHE = {}
_COOLDOWN_UNTIL = 0.0
_RE_SYM = re.compile(r"^[A-Za-z0-9$]{1,20}$")
_RE_SLUG = re.compile(r"^[a-z0-9-]{1,80}$")
_RE_ID = re.compile(r"^[0-9]{1,12}$")


def _lista(valor):
    if isinstance(valor, str):
        return [x.strip() for x in valor.split(",") if x.strip()]
    if isinstance(valor, (list, tuple)):
        return [str(x).strip() for x in valor if str(x).strip()]
    return []


def _base_headers():
    key = (os.environ.get("COINMARKETCAP_API_KEY") or os.environ.get("CMC_PRO_API_KEY") or "").strip()
    if key:
        return KEYED_BASE, {"Accept": "application/json", "X-CMC_PRO_API_KEY": key}
    return PUBLIC_BASE, {"Accept": "application/json"}


def _get(path, params, base, headers):
    url = base + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={**headers, "User-Agent": "MOOVEX-LATAM/3.0 read-only"})
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = e
            if e.code != 429 or attempt == 2:
                raise
            wait = 2 ** attempt
            try:
                ra = e.headers.get("Retry-After") if e.headers else None
                if ra and ra.strip().isdigit():
                    wait = min(max(int(ra.strip()), 1), 30)
            except Exception:
                pass
            time.sleep(wait)
    raise last


def _ok_response(raw):
    status = (raw or {}).get("status") or {}
    if status.get("error_code") not in (None, 0, "0"):
        return C._error("E_CMC", str(status.get("error_message") or status.get("error_code"))[:300])
    return None


def _precios(params, base, headers, clave):
    simbolos = _lista(params.get("simbolos") or params.get("symbols"))
    slugs = _lista(params.get("slugs") or params.get("screens") or params.get("cripto_ids"))
    ids = _lista(params.get("ids") or params.get("cripto_ids_numericos"))
    simbolos = [s.upper() for s in simbolos if _RE_SYM.match(s)]
    slugs = [s.lower() for s in slugs if _RE_SLUG.match(s)]
    ids = [s for s in ids if _RE_ID.match(s)]
    if not (simbolos or slugs or ids):
        return C._error("E_INVALID", "falta simbolos (BTC,ETH), slugs (bitcoin) o ids")
    monedas = _lista(params.get("convert") or params.get("moneda") or "USD")
    monedas = [m.upper() for m in monedas if re.match(r"^[A-Z0-9]{2,8}$", m)] or ["USD"]
    q = {"convert": ",".join(monedas)}
    if simbolos:
        q["symbol"] = ",".join(simbolos[:50])
    elif slugs:
        q["slug"] = ",".join(slugs[:50])
    else:
        q["id"] = ",".join(ids[:50])
    raw = _get("/v2/simple/price", q, base, headers)
    err = _ok_response(raw); 
    if err:
        return err
    items = []
    for row in (raw.get("data") or []):
        quote = {}
        for x in (row.get("quotes") or []):
            if x.get("symbol") in monedas:
                quote[x["symbol"]] = x.get("price")
        # compatibilidad con la forma de diccionario
        if not quote and isinstance(row.get("quote"), dict):
            for m in monedas:
                if m in row["quote"]:
                    quote[m] = (row["quote"][m] or {}).get("price")
        items.append({"id": row.get("id"), "name": row.get("name"), "symbol": row.get("symbol"),
                      "slug": row.get("slug"), "prices": quote})
    return C._ok({"items": items, "requested": {"symbols": simbolos, "slugs": slugs, "ids": ids},
                  "convert": monedas})


def poder_datos_coinmarketcap(params):
    global _COOLDOWN_UNTIL
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "precios").strip().lower()
    if accion in ("precio", "price", "simple"):
        accion = "precios"
    if accion in ("listings", "listar", "lista"):
        accion = "listado"
    if accion in ("fear", "miedo", "miedo_y_codicia", "miedo_codicia"):
        accion = "miedo_codicia"
    if accion in ("altcoin", "altcoin_season", "altseason"):
        accion = "altseason"
    if accion in ("index", "indice", "cmc100"):
        accion = "indice"
    if accion not in ("precios", "listado", "global", "miedo_codicia", "altseason", "indice"):
        return C._error("E_INVALID", "accion no valida: precios, listado, global, miedo_codicia, altseason, indice")
    monedas = _lista(params.get("convert") or params.get("moneda") or "USD")
    monedas = [m.upper() for m in monedas if re.match(r"^[A-Z0-9]{2,8}$", m)] or ["USD"]
    try:
        limite = max(1, min(int(params.get("limite") or 10), MAX_LIMITE))
    except Exception:
        limite = 10
    params["_limite"] = limite
    clave = (accion, tuple(monedas), limite, params.get("indice") or "", params.get("start") or "",
             tuple(_lista(params.get("simbolos") or params.get("symbols"))),
             tuple(_lista(params.get("slugs") or params.get("screens") or params.get("cripto_ids"))),
             tuple(_lista(params.get("ids"))))
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    if time.monotonic() < _COOLDOWN_UNTIL:
        return C._error("E_RATE_LIMIT", "CoinMarketCap en enfriamiento por 429 previo; reintentar en %d s"
                        % max(1, int(_COOLDOWN_UNTIL - time.monotonic())))
    base, headers = _base_headers()
    try:
        if accion == "precios":
            resp = _precios(params, base, headers, clave)
            if resp.get("status") != "ok":
                return resp
            data = resp.get("data")
            path = "/v2/simple/price"
        else:
            if accion == "listado":
                start = max(1, min(int(params.get("start") or 1), 5000))
                raw = _get("/v3/cryptocurrency/listings/latest",
                           {"start": str(start), "limit": str(limite), "convert": monedas[0]}, base, headers)
                err = _ok_response(raw)
                if err: return err
                rows = []
                for x in (raw.get("data") or []):
                    q = ((x.get("quote") or {}).get(monedas[0]) or {})
                    rows.append({"id": x.get("id"), "name": x.get("name"), "symbol": x.get("symbol"),
                                 "slug": x.get("slug"), "cmc_rank": x.get("cmc_rank"),
                                 "circulating_supply": x.get("circulating_supply"),
                                 "total_supply": x.get("total_supply"), "max_supply": x.get("max_supply"),
                                 "last_updated": x.get("last_updated"), "quote": q})
                data = rows; path = "/v3/cryptocurrency/listings/latest"
            elif accion == "global":
                raw = _get("/v1/global-metrics/quotes/latest", {"convert": monedas[0]}, base, headers)
                err = _ok_response(raw)
                if err: return err
                data = raw.get("data") or {}; path = "/v1/global-metrics/quotes/latest"
            elif accion == "miedo_codicia":
                raw = _get("/v3/fear-and-greed/latest", {}, base, headers)
                err = _ok_response(raw)
                if err: return err
                data = raw.get("data") or {}; path = "/v3/fear-and-greed/latest"
            elif accion == "altseason":
                raw = _get("/v1/altcoin-season-index/latest", {}, base, headers)
                err = _ok_response(raw)
                if err: return err
                data = raw.get("data") or {}; path = "/v1/altcoin-season-index/latest"
            else:
                idx = str(params.get("indice") or "cmc100").lower()
                if idx not in ("cmc100", "cmc20"):
                    return C._error("E_INVALID", "indice debe ser cmc100 o cmc20")
                raw = _get("/v3/index/%s-latest" % idx, {}, base, headers)
                err = _ok_response(raw)
                if err: return err
                data = raw.get("data") or {}; path = "/v3/index/%s-latest" % idx
    except urllib.error.HTTPError as e:
        if e.code == 429:
            _COOLDOWN_UNTIL = time.monotonic() + 60
            return C._error("E_RATE_LIMIT", "CoinMarketCap rate limit HTTP 429")
        body = ""
        try: body = e.read().decode("utf-8", "replace")[:300]
        except Exception: pass
        return C._error("E_HTTP", "CoinMarketCap HTTP %s: %s" % (e.code, body))
    except Exception as e:
        return C._error("E_NETWORK", "CoinMarketCap: %s: %s" % (type(e).__name__, e))
    datos = {"accion": accion, "data": data, "convert": monedas[0], "source": "CoinMarketCap",
             "mode": "keyless" if base == PUBLIC_BASE else "api_key",
             "endpoint": path, "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False,
             "disclaimer": "Datos publicos de CoinMarketCap; pueden tener retraso. Solo lectura."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
