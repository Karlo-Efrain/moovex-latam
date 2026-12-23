"""Pruebas de salud y metricas de la API de DR-STRANGE."""
from __future__ import annotations

import json

import main


def _json_response(resp):
    return json.loads(resp.body.decode("utf-8"))


def test_root_lee_catalogo_real_del_registry():
    r = main.root()
    assert r["fundamentos"] == 14
    assert r["skills"] == 31
    assert r["skills"] != 152


def test_health_detalle_incluye_llm_y_research(monkeypatch):
    monkeypatch.setattr("motor.llm.config", lambda: {
        "cadena": [
            {"proveedor": "gemini", "clave_presente": True},
            {"proveedor": "openai", "clave_presente": True},
            {"proveedor": "groq", "clave_presente": True},
        ]
    })
    resp = main.health_detalle()
    data = _json_response(resp)
    assert resp.status_code == 200
    assert data["status"] == "ok"
    assert data["comprobaciones"]["llm"]["ok"] is True
    assert data["comprobaciones"]["llm"]["proveedores_con_clave"] == 3
    assert data["comprobaciones"]["llm"]["cadena_completa"] is True
    assert data["comprobaciones"]["research"]["ok"] is True


def test_health_detalle_falla_si_no_hay_ningun_proveedor(monkeypatch):
    monkeypatch.setattr("motor.llm.config", lambda: {
        "cadena": [
            {"proveedor": "gemini", "clave_presente": False},
            {"proveedor": "openai", "clave_presente": False},
            {"proveedor": "groq", "clave_presente": False},
        ]
    })
    resp = main.health_detalle()
    data = _json_response(resp)
    assert resp.status_code == 503
    assert data["status"] == "degradado"
    assert data["comprobaciones"]["llm"]["ok"] is False
    assert data["comprobaciones"]["llm"]["proveedores_con_clave"] == 0


def test_health_detalle_alcanza_con_fallback_si_primario_no_tiene_clave(monkeypatch):
    monkeypatch.setattr("motor.llm.config", lambda: {
        "cadena": [
            {"proveedor": "gemini", "clave_presente": False},
            {"proveedor": "openai", "clave_presente": True},
        ]
    })
    resp = main.health_detalle()
    data = _json_response(resp)
    assert resp.status_code == 200
    assert data["comprobaciones"]["llm"]["ok"] is True
    assert data["comprobaciones"]["llm"]["primario_con_clave"] is False
    assert data["comprobaciones"]["llm"]["cadena_completa"] is False
