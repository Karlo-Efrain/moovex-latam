#!/usr/bin/env python3
"""Smoke test en vivo de los 14 conectores publicos de DR-STRANGE.

Uso:
  python3 smoke_conectores.py [--strict] [--json-out PATH] [--only a,b]

Salida:
  0 = sin fallos de contrato; advertencias externas transitorias permitidas
  1 = hubo fallo de contrato o (con --strict) cualquier advertencia

Solo hace llamadas de lectura y usa los mismos poderes que el cerebro.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


CASOS: List[Dict[str, Any]] = [
    {
        "poder": "datos_tradingview",
        "args": {"simbolos": ["BINANCE:BTCUSDT"]},
        "required_keys": ["quotes", "missing", "source"],
        "nonempty_keys": ["quotes"],
    },
    {
        "poder": "datos_coingecko",
        "args": {"accion": "precios", "ids": ["bitcoin"], "vs": ["usd"]},
        "required_keys": ["precios", "source"],
        "nonempty_keys": ["precios"],
    },
    {
        "poder": "datos_binance",
        "args": {"accion": "ticker", "simbolos": ["BTCUSDT"]},
        "required_keys": ["quotes", "missing", "source"],
        "nonempty_keys": ["quotes"],
    },
    {
        "poder": "datos_coinbase",
        "args": {"accion": "ticker", "productos": ["BTC-USD"]},
        "required_keys": ["quotes", "missing", "source"],
        "nonempty_keys": ["quotes"],
    },
    {
        "poder": "datos_treasury",
        "args": {"ultimos": 1},
        "required_keys": ["observations", "source"],
        "nonempty_keys": ["observations"],
    },
    {
        "poder": "datos_sec",
        "args": {"accion": "empresa", "identificador": "AAPL", "limite": 1},
        "required_keys": ["cik", "latest_filings", "source"],
        "nonempty_keys": ["latest_filings"],
    },
    {
        "poder": "datos_kraken",
        "args": {"pares": ["XBTUSD"]},
        "required_keys": ["quotes", "missing", "source"],
        "nonempty_keys": ["quotes"],
    },
    {
        "poder": "datos_cftc",
        "args": {"mercado": "GOLD", "limite": 1},
        "required_keys": ["observations", "source"],
        "nonempty_keys": ["observations"],
    },
    {
        "poder": "datos_defillama",
        "args": {"accion": "tvl_global", "limite": 2},
        "required_keys": ["observations", "source"],
        "nonempty_keys": ["observations"],
    },
    {
        "poder": "datos_worldbank",
        "args": {"pais": "USA", "indicador": "NY.GDP.MKTP.CD", "limite": 1},
        "required_keys": ["observations", "source"],
        "nonempty_keys": ["observations"],
    },
    {
        "poder": "datos_coinmetrics",
        "args": {"assets": ["btc"], "metricas": ["PriceUSD"], "limite": 2},
        "required_keys": ["data", "source"],
        "nonempty_keys": ["data"],
    },
    {
        "poder": "datos_red_bitcoin",
        "args": {},
        "required_keys": ["mempool_space", "blockstream", "source"],
        "nonempty_keys": ["mempool_space", "blockstream"],
    },
    {
        "poder": "datos_dexscreener",
        "args": {"query": "SOL/USDC", "limite": 1},
        "required_keys": ["pairs", "source"],
        "nonempty_keys": ["pairs"],
    },
    {
        "poder": "datos_coinmarketcap",
        "args": {"accion": "precios", "simbolos": ["BTC"]},
        "required_keys": ["data", "source"],
        "nonempty_keys": ["data"],
    },
]

TRANSIENTES = {"E_RATE_LIMIT", "E_NETWORK", "E_TIMEOUT", "E_EMPTY"}


def _vacio(valor: Any) -> bool:
    if valor is None:
        return True
    if isinstance(valor, (list, dict, str)):
        return len(valor) == 0
    return False


def evaluar_resultado(caso: Dict[str, Any], resultado: Any) -> Dict[str, Any]:
    """Evalua un resultado del invocador. Devuelve estado passed/warning/failed."""
    if not isinstance(resultado, dict):
        return {"estado": "failed", "codigo": "CONTRACT_NON_DICT",
                "detalle": "el invocador no devolvio un dict"}
    if resultado.get("status") == "error":
        err = resultado.get("error") or {}
        codigo = err.get("code") or "UNKNOWN"
        detalle = str(err.get("detail", ""))[:400]
        if codigo in TRANSIENTES:
            return {"estado": "warning", "codigo": codigo,
                    "detalle": "fuente externa transitoria: " + detalle}
        return {"estado": "failed", "codigo": codigo,
                "detalle": "error no transitorio: " + detalle}
    if resultado.get("status") != "ok":
        return {"estado": "failed", "codigo": "CONTRACT_STATUS",
                "detalle": "status inesperado: %r" % resultado.get("status")}
    data = resultado.get("data")
    if not isinstance(data, dict) or not data:
        return {"estado": "failed", "codigo": "CONTRACT_DATA",
                "detalle": "data ausente, vacío o no es objeto"}
    faltantes = [k for k in caso.get("required_keys", []) if k not in data]
    if faltantes:
        return {"estado": "failed", "codigo": "CONTRACT_KEYS",
                "detalle": "faltan claves: %s" % ", ".join(faltantes)}
    vacios = [k for k in caso.get("nonempty_keys", []) if _vacio(data.get(k))]
    if vacios:
        return {"estado": "failed", "codigo": "CONTRACT_EMPTY",
                "detalle": "claves requeridas vacías: %s" % ", ".join(vacios)}
    return {"estado": "passed", "codigo": None, "detalle": "ok"}


def run_smoke(
    invoker: Optional[Callable[[str, Dict[str, Any]], Any]] = None,
    strict: bool = False,
    only: Optional[List[str]] = None,
) -> Dict[str, Any]:
    if invoker is None:
        from poderes import invocar as invoker  # type: ignore
    casos = CASOS
    if only:
        wanted = {x.strip() for x in only if x.strip()}
        casos = [c for c in CASOS if c["poder"] in wanted]
    resultados = []
    for caso in casos:
        t0 = time.monotonic()
        try:
            respuesta = invoker(caso["poder"], caso["args"])
            evaluacion = evaluar_resultado(caso, respuesta)
        except Exception as exc:
            evaluacion = {"estado": "failed", "codigo": type(exc).__name__,
                          "detalle": "excepción no capturada: %s" % str(exc)[:300]}
        elapsed_ms = int((time.monotonic() - t0) * 1000)
        resultados.append({
            "poder": caso["poder"], "args": caso["args"],
            "estado": evaluacion["estado"], "codigo": evaluacion["codigo"],
            "detalle": evaluacion["detalle"], "latencia_ms": elapsed_ms,
        })
    passed = sum(1 for x in resultados if x["estado"] == "passed")
    warnings = sum(1 for x in resultados if x["estado"] == "warning")
    failed = sum(1 for x in resultados if x["estado"] == "failed")
    resultado = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "tipo": "smoke_conectores_publicos",
        "strict": bool(strict),
        "total": len(resultados), "passed": passed, "warnings": warnings, "failed": failed,
        "result": resultados,
    }
    resultado["exit_code"] = 1 if failed > 0 or (strict and warnings > 0) else 0
    return resultado


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test de conectores publicos de DR-STRANGE")
    parser.add_argument("--strict", action="store_true", help="las advertencias transitorias también fallan")
    parser.add_argument("--json-out", default=None, help="path para reporte JSON")
    parser.add_argument("--only", default=None, help="lista separada por comas de poderes")
    args = parser.parse_args()
    only = args.only.split(",") if args.only else None
    reporte = run_smoke(strict=args.strict, only=only)
    for x in reporte["result"]:
        print("[%s] %s %s" % (x["estado"].upper(), x["poder"], x["detalle"]))
    print("TOTAL: %d passed=%d warnings=%d failed=%d" % (
        reporte["total"], reporte["passed"], reporte["warnings"], reporte["failed"]))
    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(reporte, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("REPORT: %s" % out)
    return reporte["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
