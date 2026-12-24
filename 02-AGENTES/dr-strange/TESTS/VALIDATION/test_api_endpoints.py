"""Pruebas HTTP de los endpoints publicos de DR-STRANGE."""
from __future__ import annotations

import motor.llm as motor_llm
from fastapi.testclient import TestClient

import main


client = TestClient(main.app)


def test_metrics_expone_catalogo_y_costos():
    r = client.get("/metrics")
    assert r.status_code == 200
    data = r.json()
    assert data["fundamentos"] == 14
    assert data["skills"] == 36
    assert "llm" in data and len(data["llm"]["cadena"]) == 3
    assert "costos" in data
    assert data["costos"]["limites"]["por_solicitud_por_defecto"] == 120000
    assert data["costos"]["hoy"]["limite_diario"] == 2000000
    assert data["costos"]["hoy"]["consumido_hoy"] == 0


def test_presupuesto_http_prevé_sin_llamar_al_llm(monkeypatch):
    called = []
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: called.append(1))
    r = client.post("/presupuesto", json={
        "objetivo": "Analizar BTC con dos herramientas",
        "usar_herramientas": True,
        "herramientas": ["listar_skills", "datos_binance"],
    })
    assert r.status_code == 200, r.text
    data = r.json()
    assert data["status"] == "ok"
    assert data["tipo"] == "prevision_presupuesto_tokens"
    assert data["estimado_entrada_tokens"] > 0
    assert data["total_estimado_tokens"] >= data["estimado_entrada_tokens"]
    assert data["recomendado_autorizacion_tokens"] >= data["total_estimado_tokens"]
    assert data["herramientas_seleccionadas"] == ["listar_skills", "datos_binance"]
    assert "consultar_investigacion" in {
        x["nombre"] for x in data["herramientas_disponibles"]}
    assert called == []


def test_presupuesto_http_rechaza_herramienta_desconocida():
    r = client.post("/presupuesto", json={
        "objetivo": "x", "usar_herramientas": True, "herramientas": ["no_existe"]})
    assert r.status_code == 400
    body = r.json()
    assert body["status"] == "error"
    assert body["error"]["code"] == "E_INVALID"


def test_objetivo_http_pasa_herramientas_y_autorizacion(monkeypatch):
    captured = {}

    def fake_invocar(nombre, args):
        captured["nombre"] = nombre
        captured["args"] = args
        return {
            "status": "ok", "request_id": "req-http-1",
            "data": {
                "respuesta": "respuesta simulada", "proveedor": "fake",
                "modelo": "fake-model", "usage": {"total_tokens": 25},
                "usage_total": {"total_tokens": 25},
                "herramientas_usadas": [{"herramienta": "listar_skills", "status": "ok"}],
                "herramientas_habilitadas": ["listar_skills"],
                "presupuesto": {"limite": 60000, "gastado": 25},
                "request_id": "req-http-1",
            },
        }

    monkeypatch.setattr(main, "_invocar", fake_invocar)
    r = client.post("/objetivo", json={
        "objetivo": "Consulta el catalogo de skills",
        "usar_herramientas": True,
        "herramientas": ["listar_skills"],
        "autorizacion_tokens": 60000,
        "request_id": "req-http-1",
    })
    assert r.status_code == 200, r.text
    out = r.json()
    assert out["status"] == "ok"
    assert out["request_id"] == "req-http-1"
    assert out["presupuesto"]["limite"] == 60000
    assert out["herramientas_habilitadas"] == ["listar_skills"]
    assert captured["nombre"] == "consultar_llm"
    assert captured["args"]["pregunta"] == "Consulta el catalogo de skills"
    assert captured["args"]["usar_herramientas"] is True
    assert captured["args"]["herramientas"] == ["listar_skills"]
    assert captured["args"]["autorizacion_tokens"] == 60000
    assert captured["args"]["request_id"] == "req-http-1"


def test_objetivo_http_sin_herramientas_tambien_usa_autorizacion(monkeypatch):
    captured = {}

    def fake_invocar(nombre, args):
        captured.update(args)
        return {"status": "ok", "request_id": "req-http-2", "data": {
            "respuesta": "ok", "usage": {}, "usage_total": {},
            "herramientas_usadas": [], "presupuesto": {"gastado": 0}}}

    monkeypatch.setattr(main, "_invocar", fake_invocar)
    r = client.post("/objetivo", json={
        "objetivo": "Pregunta directa", "usar_herramientas": False,
        "autorizacion_tokens": 20000,
    })
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert captured["usar_herramientas"] is False
    assert captured["autorizacion_tokens"] == 20000
    assert "herramientas" not in captured
