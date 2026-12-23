"""Pruebas del motor de alertas y su exposición HTTP."""
from __future__ import annotations

import json
import urllib.request
from datetime import datetime, timedelta, timezone

import motor.llm as motor_llm
from fastapi.testclient import TestClient

import main
from motor import alertas, costos
from poderes import invocar


class _HealthResponse:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return b'{"status":"ok"}'


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_MEMORY_DB", str(tmp_path / "memoria.sqlite3"))
    monkeypatch.setenv("MOOVEX_BOT_STATUS_PATH", str(tmp_path / "bot.json"))
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: _HealthResponse())
    monkeypatch.setattr(motor_llm, "config", lambda: {"cadena": [
        {"proveedor": "gemini", "clave_presente": True},
        {"proveedor": "openai", "clave_presente": True},
        {"proveedor": "groq", "clave_presente": True},
    ]})


def _g(accion, **kw):
    return invocar("gestionar_aprendizaje", {"accion": accion, **kw})


def _decision_y_seguimiento(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: {
        "ok": True, "proveedor": "fake", "modelo": "fake", "content": "ok",
        "tool_calls": [], "latencia_ms": 1,
        "usage": {"prompt_tokens": 8, "completion_tokens": 2, "total_tokens": 10},
    })
    rid = "alerta-req-001"
    assert invocar("consultar_llm", {"pregunta": "x", "usar_cache": False,
                                     "request_id": rid})["status"] == "ok"
    due = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()
    seg = _g("programar_seguimiento", request_id=rid, revisar_despues_utc=due,
             metrica="retorno", nota="vencido de prueba")
    assert seg["status"] == "ok", seg
    return rid, seg["data"]["seguimiento_id"]


def test_seguimiento_vencido_genera_un_solo_alerta_y_se_resuelve(tmp_path, monkeypatch):
    rid, sid = _decision_y_seguimiento(tmp_path, monkeypatch)
    out = alertas.revisar()
    assert out["status"] == "ok"
    abiertas = alertas.listar("abierta")["alertas"]
    ours = [a for a in abiertas if a["clave"] == "seguimiento_vencido:" + sid]
    assert len(ours) == 1 and ours[0]["severidad"] == "warning"
    assert ours[0]["contexto"]["request_id"] == rid

    # Segunda revisión: no duplica la alerta abierta.
    alertas.revisar()
    abiertas = [a for a in alertas.listar("abierta")["alertas"]
                if a["clave"] == "seguimiento_vencido:" + sid]
    assert len(abiertas) == 1

    resultado = _g("registrar_resultado", request_id=rid, metrica="retorno",
                   valor_observado=1, fuente="test")
    assert resultado["status"] == "ok"
    cerrado = _g("cerrar_seguimiento", seguimiento_id=sid,
                 resultado_id=resultado["data"]["resultado_id"], notas="revisado")
    assert cerrado["status"] == "ok" and cerrado["data"]["estado"] == "atendido"
    alertas.revisar()
    resueltas = [a for a in alertas.listar("resuelta")["alertas"]
                 if a["clave"] == "seguimiento_vencido:" + sid]
    assert len(resueltas) == 1


def test_umbral_suave_de_costo_diario_genera_alerta(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_TOKENS", "1000")
    p = costos.Presupuesto("req-alerta-costo", autorizacion_tokens=1000, usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": "fake", "modelo": "fake",
                 "usage": {"prompt_tokens": 700, "completion_tokens": 100, "total_tokens": 800}})
    alertas.revisar()
    abiertas = alertas.listar("abierta")["alertas"]
    ours = [a for a in abiertas if a["tipo"] == "costo_diario"]
    assert len(ours) == 1 and ours[0]["severidad"] == "warning"
    assert ours[0]["contexto"]["porcentaje"] == 80.0


def test_alertas_de_llm_sin_claves_y_servicio_caido(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(motor_llm, "config", lambda: {"cadena": [
        {"proveedor": "gemini", "clave_presente": False},
        {"proveedor": "openai", "clave_presente": False},
        {"proveedor": "groq", "clave_presente": False},
    ]})
    monkeypatch.setattr("urllib.request.urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("caido")))
    alertas.revisar()
    keys = {a["clave"] for a in alertas.listar("abierta")["alertas"]}
    assert "llm_sin_claves" in keys
    assert "servicio_sin_respuesta" in keys
    by_key = {a["clave"]: a for a in alertas.listar("abierta")["alertas"]}
    assert by_key["llm_sin_claves"]["severidad"] == "critical"
    assert by_key["servicio_sin_respuesta"]["severidad"] == "critical"


def test_endpoints_alertas_y_metrics(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    alertas.revisar()
    client = TestClient(main.app)
    r = client.get("/alertas")
    assert r.status_code == 200 and r.json()["status"] == "ok"
    assert "alertas" in r.json()
    r = client.get("/metrics")
    assert r.status_code == 200
    assert "alertas" in r.json()
    r = client.get("/alertas?estado=otro")
    assert r.status_code == 400


def test_umbral_de_costo_usd_genera_alertas(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_USD", "0.001")
    p = costos.Presupuesto("req-alerta-usd", usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": "gemini", "modelo": "gemini-3.5-flash-lite",
                 "usage": {"prompt_tokens": 1000, "completion_tokens": 500,
                           "total_tokens": 1500}})
    alertas.revisar()
    ours = [a for a in alertas.listar("abierta")["alertas"] if a["tipo"] == "costo_usd_diario"]
    assert {a["clave"].rsplit(":", 1)[-1] for a in ours} == {"suave", "limite"}
    assert {a["severidad"] for a in ours} == {"warning", "critical"}
