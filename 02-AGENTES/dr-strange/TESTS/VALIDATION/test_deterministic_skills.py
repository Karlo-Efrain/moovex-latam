"""A-02: skills deterministas de DR-STRANGE, sin LLM ni red."""
import json

import pytest

from poderes import poder_ejecutar_skill as es


def test_metricas_deterministas_sin_llm(monkeypatch):
    def prohibido(*a, **k):
        raise AssertionError("no debe llamarse al LLM")
    monkeypatch.setattr("motor.llm.chat", prohibido)
    r = es.poder_ejecutar_skill({"skill_id": "DRS-10-001",
                                 "precios": [100, 110, 100]})
    assert r["status"] == "ok"
    out = r["data"]
    assert out["determinista"] is True
    assert out["proveedor"] == "deterministico" and out["rondas_llm"] == 0
    assert out["usage_total"]["total_tokens"] == 0
    res = out["resultado"]
    assert res["n_observaciones"] == 3
    assert res["retorno_total_pct"] == 0.0
    assert res["max_drawdown_pct"] == pytest.approx(-9.09090909, abs=1e-6)
    assert res["volatilidad_log_anualizada_pct"] > 0
    assert res["sma20"] is None and res["rsi14_wilder"] is None


def test_posicion_determinista_sin_llm(monkeypatch):
    def prohibido(*a, **k):
        raise AssertionError("no debe llamarse al LLM")
    monkeypatch.setattr("motor.llm.chat", prohibido)
    r = es.poder_ejecutar_skill({"skill_id": "DRS-10-002", "capital": 10000,
                                 "precio_entrada": 100, "precio_stop": 95,
                                 "riesgo_pct": 1, "max_exposicion_pct": 25})
    assert r["status"] == "ok"
    res = r["data"]["resultado"]
    assert res["riesgo_usd_presupuestado"] == 100.0
    assert res["unidades"] == 20.0
    assert res["valor_posicion"] == 2000.0
    assert res["perdida_maxima_en_stop"] == 100.0
    assert res["exposicion_pct"] == 20.0
    assert res["riesgo_efectivo_pct"] == 1.0
    assert r["data"]["proveedor"] == "deterministico"


def test_determinista_rechaza_stop_invalido():
    r = es.poder_ejecutar_skill({"skill_id": "DRS-10-002", "capital": 1000,
                                 "precio_entrada": 100, "precio_stop": 100})
    assert r["status"] == "error" and r["error"]["code"] == "E_INVALID"


def test_logs_de_tests_no_apuntan_a_produccion():
    from pathlib import Path
    import motor.registro as registro
    produccion = (Path(__file__).resolve().parents[2] / "logs").resolve()
    assert Path(registro.LOGS).resolve() != produccion
    assert "dr-strange-tests-logs-" in str(registro.LOGS)
