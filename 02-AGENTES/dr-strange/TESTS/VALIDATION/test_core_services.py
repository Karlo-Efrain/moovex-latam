"""Pruebas de los 12 servicios CORE v1 y sus capacidades reales."""
from __future__ import annotations

from fastapi.testclient import TestClient

import main
import motor.llm as motor_llm
from CORE.TRANSVERSAL_SERVICES import core_services as core


CADENA_FAKE = {"cadena": [
    {"proveedor": "gemini", "modelo": "gemini-3.5-flash-lite", "clave_presente": True},
    {"proveedor": "openai", "modelo": "gpt-6-luna", "clave_presente": True},
    {"proveedor": "groq", "modelo": "openai/gpt-oss-120b", "clave_presente": True},
]}


def _entorno(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_MEMORY_DB", str(tmp_path / "memoria.sqlite3"))
    monkeypatch.setenv("DR_STRANGE_OPERATOR_TOKEN", "test-operator")
    monkeypatch.setenv("DR_STRANGE_HUMAN_REVIEWER_TOKEN", "test-human")
    monkeypatch.setenv("DR_STRANGE_EINSTEIN_REVIEWER_TOKEN", "test-einstein")
    monkeypatch.setattr(motor_llm, "config", lambda: CADENA_FAKE)


def test_estado_general_doce_servicios_operativos(tmp_path, monkeypatch):
    _entorno(tmp_path, monkeypatch)
    out = core.estado_general()
    assert out["version"] == "core_services_v1"
    assert out["total"] == 12 and out["operativos"] == 12 and out["ok"] is True
    ids = {s["id"] for s in out["servicios"]}
    assert ids == set(core.SERVICIOS)
    assert all(s["estado"] == "operativo_v1" for s in out["servicios"])
    by = {s["id"]: s for s in out["servicios"]}
    assert by["skill_registry"]["total"] == 34
    assert by["knowledge_engine"]["hipotesis"] == 2
    assert by["correlation_engine"]["series"] >= 2
    assert by["security_engine"]["roles_con_token"] == {
        "operador": True, "revisor_humano": True, "revisor_einstein": True}


def test_correlacion_cripto_real():
    out = core.correlacion_cripto()
    assert out["ok"] is True
    assert set(out["series"]) == {"BTCUSDT", "ETHUSDT"}
    assert out["pares"] and out["pares"][0]["observaciones"] >= 400
    assert -1 <= out["pares"][0]["correlacion_retornos"] <= 1


def test_report_engine_genera_markdown():
    text = core.generar_reporte_markdown()
    assert "# DR-STRANGE — Reporte CORE v1" in text
    assert "Financial Memory" in text
    assert "Alert Engine" in text
    assert "Servicios operativos:" in text


def test_endpoints_core_y_reporte(tmp_path, monkeypatch):
    _entorno(tmp_path, monkeypatch)
    client = TestClient(main.app)
    r = client.get("/core")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok" and data["total"] == 12 and data["operativos"] == 12
    assert all(s["ok"] for s in data["servicios"])
    rep = client.get("/core/reporte")
    assert rep.status_code == 200
    assert "Reporte CORE v1" in rep.text
    assert "Data Quality Engine" in rep.text
