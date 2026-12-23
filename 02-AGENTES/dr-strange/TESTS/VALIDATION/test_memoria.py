"""Pruebas de la memoria de decisiones v1."""
from __future__ import annotations

import json

import motor.llm as motor_llm
from poderes import invocar
from poderes import poder_consultar_memoria as memoria_power


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_MEMORY_DB", str(tmp_path / "memoria.sqlite3"))
    monkeypatch.setenv("MOOVEX_BOT_STATUS_PATH", str(tmp_path / "bot_status.json"))
    (tmp_path / "bot_status.json").write_text(json.dumps({
        "last_poll_ms": 123456789,
        "mode": "PAPER_ONLY", "symbol": "BTCUSDT", "equity": 10001.5,
        "cash": 9000.25, "realized_pnl": 1.5, "closed_trades": 1,
        "last_error": None, "open_position": None,
    }), encoding="utf-8")


def _reply_ok(*args, **kwargs):
    return {"ok": True, "proveedor": "fake", "modelo": "fake-model",
            "content": "respuesta de prueba", "tool_calls": [],
            "usage": {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12},
            "latencia_ms": 1}


def test_registra_consulta_y_feedback_bot(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(motor_llm, "chat", _reply_ok)
    resp = invocar("consultar_llm", {"pregunta": "Prueba de memoria", "usar_cache": False})
    assert resp["status"] == "ok"
    assert resp["data"]["request_id"] == resp["request_id"]
    rid = resp["request_id"]

    got = memoria_power.poder_consultar_memoria({"limite": 5})
    assert got["status"] == "ok"
    data = got["data"]
    assert data["total_decisiones"] == 1
    assert data["tokens_totales_registrados"] == 12
    d = data["decisiones"][0]
    assert d["request_id"] == rid
    assert d["tipo"] == "consultar_llm"
    assert d["status"] == "ok"
    assert d["total_tokens"] == 12
    assert "Prueba de memoria" in d["input_excerpt"]
    assert data["decisiones_ok"] == 1
    assert data["feedback_bot"][0]["equity"] == 10001.5
    assert data["feedback_bot"][0]["symbol"] == "BTCUSDT"


def test_request_id_respeta_valor_proporcionado(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(motor_llm, "chat", _reply_ok)
    resp = invocar("consultar_llm", {"pregunta": "x", "usar_cache": False,
                                     "request_id": "req-fija-001"})
    assert resp["request_id"] == "req-fija-001"
    assert resp["data"]["request_id"] == "req-fija-001"
    assert memoria_power.poder_consultar_memoria({"request_id": "req-fija-001"})["data"]["total_decisiones"] == 1


def test_registra_error_sin_romper_respuesta(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: {
        "ok": False, "tipo": "all_failed", "error": "todos los proveedores fallaron"})
    resp = invocar("consultar_llm", {"pregunta": "fallo", "usar_cache": False})
    assert resp["status"] == "error"
    assert resp["error"]["code"] == "E_LLM"
    assert resp["request_id"]
    data = memoria_power.poder_consultar_memoria({})["data"]
    assert data["total_decisiones"] == 1
    assert data["decisiones_error"] == 1
    assert data["decisiones"][0]["status"] == "error"
    assert data["decisiones"][0]["error_code"] == "E_LLM"


def test_parametros_de_memoria_invalidos():
    for params in ({"limite": 0}, {"limite": 101}, {"limite": "abc"},
                   {"tipo": 5}, {"request_id": []}, 5):
        out = memoria_power.poder_consultar_memoria(params)
        assert out["status"] == "error"
        assert out["error"]["code"] == "E_INVALID"
