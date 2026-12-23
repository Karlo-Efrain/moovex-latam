"""Poder datos_treasury — curva de rendimientos diaria oficial de EE.UU.

Fuente: U.S. Department of the Treasury (Daily Treasury Par Yield Curve Rates).
Solo lectura, sin credenciales. Cache 5 minutos.
"""
from __future__ import annotations

import csv
import io
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from .. import _comun as C

BASE = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
        "daily-treasury-rates.csv/%d/all?type=daily_treasury_yield_curve"
        "&field_tdr_date_value=%d&page&_format=csv")
CACHE_TTL_S = 300
_CACHE = {}


def _parse_year(year):
    url = BASE % (year, year)
    req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-LATAM/3.0 read-only",
                                                "Accept": "text/csv,*/*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    rows = []
    for raw in csv.DictReader(io.StringIO(text)):
        try:
            date = datetime.strptime(raw.get("Date", ""), "%m/%d/%Y").date()
        except Exception:
            continue
        tenors = {}
        for key, val in raw.items():
            if key == "Date" or val is None:
                continue
            try:
                tenors[key.strip().lower().replace(" ", "_").replace(".", "_")] = float(val)
            except Exception:
                tenors[key.strip().lower().replace(" ", "_").replace(".", "_")] = None
        rows.append({"date": date.isoformat(), "tenors": tenors})
    rows.sort(key=lambda x: x["date"], reverse=True)
    return rows


def poder_datos_treasury(params):
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    try:
        ultimos = max(1, min(int(params.get("ultimos") or 1), 30))
    except Exception:
        ultimos = 1
    now = time.monotonic()
    cached = _CACHE.get(("treasury",))
    if cached and now - cached[0] <= CACHE_TTL_S:
        rows = cached[1]
        d = {"source": "U.S. Department of the Treasury",
             "dataset": "Daily Treasury Par Yield Curve Rates",
             "observations": rows[:ultimos], "ultimos": ultimos,
             "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": True,
             "disclaimer": "Curva oficial diaria; puede tener rezago. Solo lectura."}
        return C._ok(d)
    try:
        year = datetime.now(timezone.utc).year
        rows = _parse_year(year)
        if not rows:
            rows = _parse_year(year - 1)
    except urllib.error.HTTPError as e:
        return C._error("E_HTTP", "Treasury HTTP %s: %s" % (e.code, str(e)[:200]))
    except Exception as e:
        return C._error("E_NETWORK", "Treasury: %s: %s" % (type(e).__name__, e))
    if not rows:
        return C._error("E_EMPTY", "Treasury no devolvio observaciones")
    _CACHE[("treasury",)] = (now, rows)
    return C._ok({"source": "U.S. Department of the Treasury",
                  "dataset": "Daily Treasury Par Yield Curve Rates",
                  "observations": rows[:ultimos], "ultimos": ultimos,
                  "fetched_at": datetime.now(timezone.utc).isoformat(), "cached": False,
                  "disclaimer": "Curva oficial diaria; puede tener rezago. Solo lectura."})
