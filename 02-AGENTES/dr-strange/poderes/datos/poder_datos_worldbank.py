"""Poder datos_worldbank — indicadores oficiales del Banco Mundial.

API v2 abierta, sin credenciales. Cache 5 minutos.
Ejemplo: pais=USA, indicador=NY.GDP.MKTP.CD (PIB en USD corrientes).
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

BASE = "https://api.worldbank.org/v2/country/%s/indicator/%s?format=json&per_page=%d"
CACHE_TTL_S = 300
_CACHE = {}


def poder_datos_worldbank(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    pais = str(params.get("pais") or params.get("country") or "").strip().upper()
    ind = str(params.get("indicador") or params.get("indicator") or "").strip()
    if not re.match(r"^[A-Za-z0-9;_-]{2,40}$", pais):
        return C._error("E_INVALID", "falta pais/region: ej. USA, SLV o USA;CHN")
    if not re.match(r"^[A-Za-z0-9._-]{2,60}$", ind):
        return C._error("E_INVALID", "falta indicador: ej. NY.GDP.MKTP.CD, FP.CPI.TOTL.ZG")
    try:
        limite = max(1, min(int(params.get("limite") or 10), 100))
    except Exception:
        limite = 10
    clave = (pais, ind, limite)
    now = time.monotonic()
    cached = _CACHE.get(clave)
    if cached and now - cached[0] <= CACHE_TTL_S:
        d = dict(cached[1]); d["cached"] = True
        return C._ok(d)
    url = BASE % (urllib.parse.quote(pais, safe=";"), urllib.parse.quote(ind, safe=""),
                   max(100, limite))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                    "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return C._error("E_RATE_LIMIT", "World Bank rate limit HTTP 429")
        return C._error("E_HTTP", "World Bank HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "World Bank: %s: %s" % (type(e).__name__, e))
    if not isinstance(raw, list) or not raw:
        return C._error("E_FORMAT", "respuesta World Bank inesperada")
    meta = raw[0] if isinstance(raw[0], dict) else {}
    arr = raw[1] if len(raw) > 1 and isinstance(raw[1], list) else []
    if not arr:
        return C._error("E_NOT_FOUND", "sin datos para %s / %s" % (pais, ind))
    obs = [{"date": str(x.get("date")), "value": x.get("value"),
            "country": (x.get("country") or {}).get("value"),
            "country_iso3": x.get("countryiso3code"),
            "indicator": (x.get("indicator") or {}).get("value")}
           for x in arr if isinstance(x, dict) and x.get("value") is not None]
    obs.sort(key=lambda z: z.get("date") or "", reverse=True)
    if not obs:
        return C._error("E_EMPTY", "indicador sin valores para %s" % pais)
    datos = {"query": {"pais": pais, "indicador": ind}, "observations": obs[:limite],
             "total": meta.get("total"), "lastupdated": meta.get("lastupdated"),
             "source": "World Bank Indicators API v2", "fetched_at": datetime.now(timezone.utc).isoformat(),
             "cached": False,
             "disclaimer": "Indicadores publicos del Banco Mundial; anuales o con rezago. Solo lectura."}
    _CACHE[clave] = (now, datos)
    if len(_CACHE) > 100:
        _CACHE.clear()
    return C._ok(datos)
