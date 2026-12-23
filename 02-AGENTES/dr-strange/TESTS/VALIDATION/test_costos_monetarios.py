"""Pruebas de costos monetarios, migracion y endpoint /costos."""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone

from fastapi.testclient import TestClient

import main
import motor.llm as motor_llm
from motor import costos
from poderes import poder_consultar_llm as consultar


def test_calculo_gemini_con_tokens_cacheados():
    out = costos.calcular_costo("gemini", "gemini-3.5-flash-lite", {
        "prompt_tokens": 1_000_000, "completion_tokens": 100_000,
        "cached_tokens": 200_000,
    })
    # Referencia de lista: 800k*0.30 + 200k*0.03 + 100k*2.50 = 0.496 USD.
    # En la cuenta actual Gemini está en plan gratuito: costo facturable esperado 0.
    assert out["encontrada"] is True
    assert out["costo_usd"] == 0.0
    assert out["costo_referencia_usd"] == 0.496
    assert out["plan_comercial"] == "gratuito"
    assert out["tarifa_version"] == "2026-12-23.2"


def test_calculo_openai_corto_y_largo_contexto():
    corto = costos.calcular_costo("openai", "gpt-6-luna", {
        "prompt_tokens": 100_000, "completion_tokens": 10_000, "cached_tokens": 20_000})
    assert corto["costo_usd"] == 0.0132
    assert corto["costo_referencia_usd"] == 0.0132
    assert corto["plan_comercial"] == "pago"
    assert corto["tarifa_aplicada"]["contexto_largo"] is False
    largo = costos.calcular_costo("openai", "gpt-6-luna", {
        "prompt_tokens": 300_000, "completion_tokens": 100_000, "cached_tokens": 100_000})
    assert largo["costo_usd"] == 0.117
    assert largo["tarifa_aplicada"]["contexto_largo"] is True


def test_modelo_desconocido_no_se_cotiza_como_cero():
    out = costos.calcular_costo("desconocido", "modelo-x", {"prompt_tokens": 100})
    assert out["encontrada"] is False and out["costo_usd"] is None
    assert out["costo_referencia_usd"] is None
    p = costos.Presupuesto("req-sin-tarifa", usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": "desconocido", "modelo": "modelo-x",
                 "usage": {"prompt_tokens": 100, "completion_tokens": 0, "total_tokens": 100}})
    assert p.resumen()["llamadas_sin_tarifa"] == 1
    assert p.resumen()["costo_usd_estimado"] == 0.0
    assert costos.resumen_diario()["llamadas_sin_tarifa_hoy"] == 1


def test_registra_costo_estimado_y_resumen_por_modelo():
    p = costos.Presupuesto("req-costo-usd", usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": "gemini", "modelo": "gemini-3.5-flash-lite",
                 "usage": {"prompt_tokens": 1000, "completion_tokens": 500,
                           "total_tokens": 1500, "cached_tokens": 0}})
    assert p.resumen()["costo_usd_estimado"] == 0.0
    assert p.resumen()["costo_referencia_usd_estimado"] == 0.00155
    assert p.resumen()["moneda"] == "USD"
    diario = costos.resumen_diario()
    assert diario["costo_usd_estimado_hoy"] == 0.0
    assert diario["costo_referencia_usd_estimado_hoy"] == 0.00155
    assert diario["tarifa_version"] == "2026-12-23.2"
    por = costos.resumen_por_modelo_hoy()
    assert por[0]["modelo"] == "gemini-3.5-flash-lite"
    assert por[0]["costo_usd_estimado"] == 0.0
    assert por[0]["costo_referencia_usd_estimado"] == 0.00155
    assert por[0]["llamadas_sin_tarifa"] == 0


def test_migracion_base_antigua_recalcula_costo():
    db = costos.ruta_db()
    conn = sqlite3.connect(str(db))
    try:
        conn.execute("""CREATE TABLE costos_consumo (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ts_utc TEXT NOT NULL,
            request_id TEXT NOT NULL, fase TEXT, proveedor TEXT, modelo TEXT,
            prompt_tokens INTEGER NOT NULL DEFAULT 0,
            completion_tokens INTEGER NOT NULL DEFAULT 0,
            total_tokens INTEGER NOT NULL DEFAULT 0)""")
        conn.execute("INSERT INTO costos_consumo(ts_utc,request_id,fase,proveedor,modelo,"
                     "prompt_tokens,completion_tokens,total_tokens) VALUES(?,?,?,?,?,?,?,?)",
                     (datetime.now(timezone.utc).isoformat(), "req-viejo", "llm",
                      "gemini", "gemini-3.5-flash-lite", 1000, 500, 1500))
        conn.commit()
    finally:
        conn.close()
    diario = costos.resumen_diario()
    assert diario["costo_usd_estimado_hoy"] == 0.0
    assert diario["costo_referencia_usd_estimado_hoy"] == 0.00155
    assert diario["tarifa_version"] == "2026-12-23.2"
    conn = sqlite3.connect(str(db)); conn.row_factory = sqlite3.Row
    try:
        row = dict(conn.execute("SELECT * FROM costos_consumo").fetchone())
        assert row["tarifa_encontrada"] == 1
        assert "gemini-3.5-flash-lite" in row["tarifa_aplicada_json"]
    finally:
        conn.close()


def test_endpoint_costos_y_metrics():
    client = TestClient(main.app)
    r = client.get("/costos")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok" and data["moneda"] == "USD"
    assert data["tarifa_version"] == "2026-12-23.2"
    assert len(data["tarifas"]) == 3
    assert "costo_usd_estimado_hoy" in data["hoy"]
    assert "por_modelo_hoy" in data
    metrics = client.get("/metrics").json()
    assert metrics["costos"]["tarifa_version"] == "2026-12-23.2"
    assert "hoy" in metrics["costos"]


def test_presupuesto_usd_diario_bloquea_nueva_llamada(monkeypatch):
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_USD", "0.001")
    p = costos.Presupuesto("req-llena-usd", usar_herramientas=False)
    p.registrar({"ok": True, "proveedor": "openai", "modelo": "gpt-6-luna",
                 "usage": {"prompt_tokens": 10000, "completion_tokens": 2000,
                           "total_tokens": 12000}})
    diario = costos.resumen_diario()
    assert diario["limite_usd_diario"] == 0.001
    assert diario["costo_usd_estimado_hoy"] > 0.001
    assert diario["porcentaje_uso_usd_hoy"] > 100
    llamado = []
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: llamado.append(1))
    res = consultar.poder_consultar_llm({"pregunta": "x", "usar_cache": False})
    assert res["status"] == "error"
    assert res["error"]["code"] == "E_PRESUPUESTO"
    assert "USD" in res["error"]["detail"]
    assert llamado == []
