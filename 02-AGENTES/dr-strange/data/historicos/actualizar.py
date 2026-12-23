#!/usr/bin/env python3
"""Actualiza las series historicas de Dr-Strange sin duplicar registros.

Uso: python3 data/historicos/actualizar.py
Si alguna fuente falla, no reemplaza los archivos existentes y sale con codigo 1.
"""
from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

NOW = datetime.now(timezone.utc).isoformat()
UA = {"User-Agent": "MOOVEX-LATAM/3.0 research", "Accept": "application/json,*/*"}


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
        return json.loads(r.read().decode("utf-8"))


def load_series(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def merge_dated(path, new_data, key="date"):
    old = load_series(path)
    old_data = (old or {}).get("data") or []
    by = {}
    for r in old_data:
        if isinstance(r, dict) and r.get(key) is not None:
            by[str(r.get(key))] = r
    for r in new_data:
        if isinstance(r, dict) and r.get(key) is not None:
            by[str(r.get(key))] = r
    return [by[k] for k in sorted(by)]


def write_json(path, obj):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(path)


def main():
    # Todas las series se descargan primero en memoria: si falla una, no se
    # reemplaza ni se corrompe nada en disco.
    new = {}

    for sym in ("BTCUSDT", "ETHUSDT"):
        raw = get_json("https://data-api.binance.vision/api/v3/klines?symbol=%s&interval=1d&limit=500" % sym)
        rows = []
        for k in raw:
            rows.append({"date": datetime.fromtimestamp(k[0] / 1000, tz=timezone.utc).date().isoformat(),
                         "open": float(k[1]), "high": float(k[2]), "low": float(k[3]),
                         "close": float(k[4]), "volume": float(k[5]),
                         "quote_volume": float(k[7]), "trades": int(k[8])})
        path = H / "cripto" / ("binance_%s_1d.json" % sym)
        new[str(path.relative_to(H))] = merge_dated(path, rows)

    raw = get_json("https://api.frankfurter.dev/v1/2024-12-01..%s?base=USD&symbols=EUR"
                   % datetime.now(timezone.utc).date().isoformat())
    rows = [{"date": d, "rate": v.get("EUR")} for d, v in sorted(raw.get("rates", {}).items())]
    path = H / "forex" / "frankfurter_USD_EUR_diario.json"
    new[str(path.relative_to(H))] = merge_dated(path, rows)

    from poderes.datos.poder_datos_treasury import _parse_year
    rows = []
    for y in range(2024, datetime.now(timezone.utc).year + 1):
        rows.extend(_parse_year(y))
    by = {x["date"]: x for x in rows}
    rows = [by[k] for k in sorted(by)]
    path = H / "renta_fija" / "treasury_yield_curve_2024_2026.json"
    new[str(path.relative_to(H))] = merge_dated(path, rows)

    q = {"$where": "market_and_exchange_names = 'GOLD - COMMODITY EXCHANGE INC.'",
         "$order": "report_date_as_yyyy_mm_dd ASC", "$limit": "5000"}
    raw = get_json("https://publicreporting.cftc.gov/resource/6dca-aqww.json?" + urllib.parse.urlencode(q))
    def n(x):
        try:
            v = float(x); return int(v) if v.is_integer() else v
        except Exception:
            return None
    rows = []
    for x in raw:
        rows.append({"date": str(x.get("report_date_as_yyyy_mm_dd") or "")[:10],
                     "open_interest": n(x.get("open_interest_all")),
                     "noncommercial_long": n(x.get("noncomm_positions_long_all")),
                     "noncommercial_short": n(x.get("noncomm_positions_short_all")),
                     "commercial_long": n(x.get("comm_positions_long_all")),
                     "commercial_short": n(x.get("comm_positions_short_all"))})
    path = H / "posicionamiento" / "cftc_GOLD_cot_semanal.json"
    new[str(path.relative_to(H))] = merge_dated(path, rows)

    from poderes.datos.poder_datos_worldbank import poder_datos_worldbank
    wb = poder_datos_worldbank({"pais": "USA", "indicador": "NY.GDP.MKTP.CD", "limite": 100})
    if wb.get("status") != "ok":
        raise RuntimeError("WorldBank: %s" % wb.get("error"))
    rows = sorted([{"date": x["date"], "value": x["value"]} for x in wb["data"]["observations"]],
                  key=lambda z: z["date"])
    path = H / "macro" / "worldbank_USA_gdp_anual.json"
    new[str(path.relative_to(H))] = merge_dated(path, rows)

    from poderes.datos.poder_datos_sec import poder_datos_sec
    sec = poder_datos_sec({"identificador": "AAPL", "accion": "hecho",
                           "concepto": "RevenueFromContractWithCustomerExcludingAssessedTax",
                           "limite": 100})
    if sec.get("status") != "ok":
        raise RuntimeError("SEC: %s" % sec.get("error"))
    rows = []
    by = {}
    for o in sec["data"].get("observations", []):
        if o.get("unit") == "USD" and o.get("fp") == "FY" and o.get("form") == "10-K":
            by[o["end"]] = {"date": o["end"], "revenue_usd": o.get("val"),
                             "filed": o.get("filed"), "form": o.get("form")}
    rows = [by[k] for k in sorted(by)]
    path = H / "fundamentales" / "sec_AAPL_ingresos_anuales.json"
    new[str(path.relative_to(H))] = merge_dated(path, rows)

    old_index = load_series(H / "index.json") or {}
    old_by_file = {s.get("file"): s for s in old_index.get("series", []) if isinstance(s, dict)}
    assert len(new) == 7, new.keys()
    for rel, data in new.items():
        p = H / rel
        old = load_series(p)
        if not old:
            raise RuntimeError("falta archivo base para conservar metadatos: %s" % rel)
        old["data"] = data
        old["rows"] = len(data)
        old["fetched_at"] = NOW
        old["first"] = data[0] if data else None
        old["last"] = data[-1] if data else None
        write_json(p, old)

    series = []
    for rel in sorted(new.keys()):
        p = H / rel
        o = load_series(p) or {}
        # conservar metadatos descriptivos del archivo original
        meta = old_by_file.get(rel, {}).copy()
        meta.update({"file": rel, "rows": o.get("rows", 0),
                     "first_date": (o.get("data") or [{}])[0].get("date"),
                     "last_date": (o.get("data") or [{}])[-1].get("date"),
                     "fetched_at": NOW})
        series.append(meta)
    write_json(H / "index.json", {"schema": "moovex.dr-strange.historic-data-index.v1",
                                  "updated_at": NOW, "base": "data/historicos",
                                  "series": series,
                                  "notas": old_index.get("notas", [])})
    print("actualizados", len(new), "series", sum(len(v) for v in new.values()), "filas", NOW)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as e:
        print("ERROR actualizando historicos: %s: %s" % (type(e).__name__, e), file=sys.stderr)
        raise SystemExit(1)
