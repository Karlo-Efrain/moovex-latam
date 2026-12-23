"""Poder datos_sec — datos publicos oficiales de la SEC (EDGAR).

API: data.sec.gov y www.sec.gov. Solo lectura, sin credenciales. Requiere un
User-Agent identificable (SEC_USER_AGENT; hay un valor por defecto).
Acciones: empresa (perfil + ultimos filings), hecho (concepto XBRL).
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

UA = os.environ.get("SEC_USER_AGENT", "").strip() or \
    "MOOVEX LATAM research contact@moovex.example"
CACHE_TTL_S = 300
_CACHE = {}
_TICKERS = {"ts": 0.0, "map": {}}


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                                "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def _ticker_map():
    now = time.monotonic()
    if _TICKERS["map"] and now - _TICKERS["ts"] < 86400:
        return _TICKERS["map"]
    raw = _get("https://www.sec.gov/files/company_tickers.json")
    mp = {}
    for _, v in (raw or {}).items():
        if isinstance(v, dict) and v.get("ticker") and v.get("cik_str") is not None:
            mp[str(v["ticker"]).upper()] = int(v["cik_str"])
    _TICKERS.update({"ts": now, "map": mp})
    return mp


def _resolver_cik(identificador):
    if identificador is None:
        return None, C._error("E_INVALID", "falta cik o ticker (identificador)")
    s = str(identificador).strip()
    if not s:
        return None, C._error("E_INVALID", "falta cik o ticker (identificador)")
    if s.isdigit():
        return int(s), None
    try:
        m = _ticker_map()
    except Exception as e:
        return None, C._error("E_NETWORK", "no se pudo cargar ticker->CIK: %s" % e)
    cik = m.get(s.upper())
    if cik is None:
        return None, C._error("E_NOT_FOUND", "ticker no encontrado en SEC: %s" % s)
    return cik, None


def _recientes(d, limite):
    rec = (d.get("filings") or {}).get("recent") or {}
    forms = rec.get("form") or []
    out = []
    for i in range(min(limite, len(forms))):
        row = {}
        for k in ("form", "filingDate", "reportDate", "acceptanceDateTime",
                  "accessionNumber", "primaryDocument", "primaryDocDescription", "items"):
            vals = rec.get(k) or []
            row[k] = vals[i] if i < len(vals) else None
        out.append(row)
    return out


def poder_datos_sec(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    accion = str(params.get("accion") or "empresa").strip().lower()
    if accion in ("perfil", "filings"):
        accion = "empresa"
    if accion in ("concepto", "concept"):
        accion = "hecho"
    if accion not in ("empresa", "hecho"):
        return C._error("E_INVALID", "accion debe ser empresa o hecho")
    ident = (params.get("identificador") or params.get("ticker") or params.get("cik")
             or params.get("simbolo"))
    cik, err = _resolver_cik(ident)
    if err:
        return err
    try:
        limite = max(1, min(int(params.get("limite") or 10), 50))
    except Exception:
        limite = 10
    now = time.monotonic()
    if accion == "empresa":
        clave = ("empresa", cik, limite)
        if clave in _CACHE and now - _CACHE[clave][0] <= CACHE_TTL_S:
            d = dict(_CACHE[clave][1]); d["cached"] = True
            return C._ok(d)
        try:
            d = _get("https://data.sec.gov/submissions/CIK%010d.json" % cik)
        except urllib.error.HTTPError as e:
            return C._error("E_HTTP", "SEC HTTP %s: %s" % (e.code, str(e)[:200]))
        except Exception as e:
            return C._error("E_NETWORK", "SEC: %s: %s" % (type(e).__name__, e))
        data = {
            "accion": "empresa", "cik": cik, "name": d.get("name"),
            "tickers": d.get("tickers") or [], "exchanges": d.get("exchanges") or [],
            "sic": d.get("sic"), "sicDescription": d.get("sicDescription"),
            "fiscalYearEnd": d.get("fiscalYearEnd"),
            "stateOfIncorporationDescription": d.get("stateOfIncorporationDescription"),
            "latest_filings": _recientes(d, limite),
            "source": "SEC EDGAR", "fetched_at": datetime.now(timezone.utc).isoformat(),
            "cached": False,
        }
    else:
        concepto = str(params.get("concepto") or "Revenues").strip()
        if not re.match(r"^[A-Za-z0-9_-]{1,80}$", concepto):
            return C._error("E_INVALID", "concepto XBRL invalido")
        tax = str(params.get("taxonomia") or "us-gaap").strip()
        if not re.match(r"^[A-Za-z0-9-]{1,30}$", tax):
            return C._error("E_INVALID", "taxonomia invalida")
        clave = ("hecho", cik, tax, concepto, limite)
        if clave in _CACHE and now - _CACHE[clave][0] <= CACHE_TTL_S:
            d = dict(_CACHE[clave][1]); d["cached"] = True
            return C._ok(d)
        url = ("https://data.sec.gov/api/xbrl/companyconcept/CIK%010d/%s/%s.json"
               % (cik, urllib.parse.quote(tax, safe=""), urllib.parse.quote(concepto, safe="")))
        try:
            d = _get(url)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return C._error("E_NOT_FOUND", "concepto no encontrado: %s/%s" % (tax, concepto))
            return C._error("E_HTTP", "SEC HTTP %s: %s" % (e.code, str(e)[:200]))
        except Exception as e:
            return C._error("E_NETWORK", "SEC: %s: %s" % (type(e).__name__, e))
        obs = []
        for unidad, facts in (d.get("units") or {}).items():
            if not isinstance(facts, list):
                continue
            for x in sorted(facts, key=lambda z: str(z.get("end") or ""), reverse=True)[:limite]:
                obs.append({"unit": unidad, "end": x.get("end"), "val": x.get("val"),
                            "fy": x.get("fy"), "fp": x.get("fp"), "form": x.get("form"),
                            "filed": x.get("filed"), "frame": x.get("frame")})
        data = {"accion": "hecho", "cik": cik, "taxonomia": tax, "concepto": concepto,
                "label": d.get("label"), "description": d.get("description"),
                "observations": obs, "source": "SEC EDGAR XBRL API",
                "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False}
    _CACHE[clave] = (now, data)
    if len(_CACHE) > 150:
        _CACHE.clear()
    return C._ok(data)
