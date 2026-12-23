"""Pruebas del arnes de smoke de conectores (sin red)."""
from __future__ import annotations

from smoke_conectores import CASOS, evaluar_resultado, run_smoke


def _ok(case):
    data = {k: ["dato"] for k in case.get("required_keys", [])}
    return {"status": "ok", "cerebro": "dr-strange", "data": data}


def test_son_catorce_casos_con_args_y_contrato():
    assert len(CASOS) == 14
    nombres = [c["poder"] for c in CASOS]
    assert len(set(nombres)) == 14
    for c in CASOS:
        assert c["poder"].startswith("datos_")
        assert isinstance(c["args"], dict)
        assert c["required_keys"]


def test_todos_ok_si_invocador_devuelve_contrato():
    reporte = run_smoke(invoker=lambda nombre, args: _ok(next(c for c in CASOS if c["poder"] == nombre)))
    assert reporte["total"] == 14
    assert reporte["passed"] == 14
    assert reporte["failed"] == 0
    assert reporte["exit_code"] == 0


def test_error_transitorio_es_warning_no_falla_por_defecto():
    def invoker(nombre, args):
        if nombre == "datos_binance":
            return {"status": "error", "error": {"code": "E_RATE_LIMIT", "detail": "429"}}
        return _ok(next(c for c in CASOS if c["poder"] == nombre))

    normal = run_smoke(invoker=invoker)
    assert normal["warnings"] == 1 and normal["exit_code"] == 0
    strict = run_smoke(invoker=invoker, strict=True)
    assert strict["warnings"] == 1 and strict["exit_code"] == 1


def test_error_no_transitorio_y_contrato_roto_fallan():
    def invoker(nombre, args):
        if nombre == "datos_coinmarketcap":
            return {"status": "error", "error": {"code": "E_INTERNAL", "detail": "roto"}}
        if nombre == "datos_treasury":
            return {"status": "ok", "data": {"source": "x"}}  # falta observations
        return _ok(next(c for c in CASOS if c["poder"] == nombre))

    reporte = run_smoke(invoker=invoker)
    assert reporte["failed"] == 2 and reporte["exit_code"] == 1
    fallidos = {x["poder"]: x["codigo"] for x in reporte["result"] if x["estado"] == "failed"}
    assert fallidos["datos_coinmarketcap"] == "E_INTERNAL"
    assert fallidos["datos_treasury"] == "CONTRACT_KEYS"


def test_error_de_red_no_se_confunde_con_exito():
    caso = CASOS[0]
    r = evaluar_resultado(caso, {"status": "error", "error": {"code": "E_NETWORK", "detail": "dns"}})
    assert r["estado"] == "warning"
