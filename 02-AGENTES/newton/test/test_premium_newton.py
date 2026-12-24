"""Pruebas de la capa premium: proveedores gratuitos, diagnostico y hermetismo."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from poderes import _llm_comun as C
from poderes import poder_premium
import diagnostico
import costos
import trazabilidad
from fastapi.testclient import TestClient
import main


def test_cadena_prioriza_gratuitos_y_excluye_deepseek_por_defecto(monkeypatch):
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENAI_API_KEY", "DEEPSEEK_API_KEY"):
        monkeypatch.setenv(k, "dummy-" + k)
    monkeypatch.delenv("NEWTON_INCLUIR_DEEPSEEK", raising=False)
    activos = C.proveedores_activos()
    assert [p["proveedor"] for p in activos] == ["gemini", "groq", "openai"]
    assert [p["plan"] for p in activos] == ["gratuito", "gratuito", "pago"]
    assert C.proveedores_configurados() == ["gemini", "groq", "openai"]
    monkeypatch.setenv("NEWTON_INCLUIR_DEEPSEEK", "1")
    assert C.proveedores_activos()[-1]["proveedor"] == "deepseek"


def test_llm_analizar_usa_gemini_y_solo_cae_a_groq_si_falla(monkeypatch):
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENAI_API_KEY", "DEEPSEEK_API_KEY"):
        monkeypatch.setenv(k, "dummy-" + k)
    monkeypatch.delenv("NEWTON_INCLUIR_DEEPSEEK", raising=False)
    calls = []

    def fake_call(url, key, model, prompt, timeout_s=0, max_tokens=0, user_agent=""):
        calls.append(url)
        if url == C.GEMINI_URL:
            return False, "rate limit simulado"
        return True, '{"ok": true}'

    monkeypatch.setattr(C, "llm_call", fake_call)
    r = C.llm_analizar("test", timeout_s=1, max_tokens=100)
    assert r["status"] == "ok"
    assert r["data"]["proveedor"] == "groq"
    assert calls == [C.GEMINI_URL, C.GROQ_URL]
    assert r["data"]["intentos"] == [{"proveedor": "gemini", "error": "rate limit simulado"}]


def test_diagnostico_separa_controlados_de_fallos_reales(tmp_path, monkeypatch):
    logs = tmp_path / "logs"; logs.mkdir()
    monkeypatch.setattr(C, "LOGS_DIR", logs)
    now = datetime.now(timezone.utc)
    filas = [
        {"ts": (now - timedelta(hours=2)).isoformat(), "estado": "error", "error": "E_VALIDATION"},
        {"ts": (now - timedelta(hours=1)).isoformat(), "estado": "error", "error": "E_INTERNAL"},
        {"ts": (now - timedelta(minutes=30)).isoformat(), "estado": "error", "error": "E_CONFIG"},
        {"ts": (now - timedelta(days=3)).isoformat(), "estado": "error", "error": "E_INTERNAL"},
        {"ts": (now - timedelta(minutes=5)).isoformat(), "estado": "ok"},
    ]
    (logs / "test.jsonl").write_text("\n".join(json.dumps(x) for x in filas) + "\n", encoding="utf-8")
    d = diagnostico.resumen_ventanas()["resumen"]
    assert d["errores_24h"] == 3
    assert d["fallos_reales_24h"] == 2
    assert d["errores_controlados_24h"] == 1
    assert d["errores_historicos_totales"] == 4
    assert d["fallos_reales_historicos"] == 3
    assert d["ultimo_error"]["codigo"] == "E_CONFIG"


def test_logs_de_test_no_estan_en_directorio_de_produccion():
    prod = Path(__file__).resolve().parents[1] / "logs"
    assert Path(C.LOGS_DIR).resolve() != prod.resolve()
    assert str(C.LOGS_DIR).startswith("/tmp/newton-tests-")


_CEREBROS_FAKE = [
    {"nombre": "sherlock-holmes", "puerto": 5109, "estado": "available",
     "rol": "Detective forense digital", "skills": ["root_cause_investigation", "evidence_collection_engine"],
     "capacidades": ["investigar", "forense", "expediente"]},
    {"nombre": "dr-strange", "puerto": 5108, "estado": "available",
     "rol": "Inteligencia financiera", "skills": ["investment_decision_intelligence_orchestrator"],
     "capacidades": ["ejecutar_skill", "gestionar_aprendizaje"]},
]


def test_centro_mando_ordenado_y_con_proveedores(monkeypatch):
    monkeypatch.setattr(poder_premium, "descubrir_cerebros", lambda: _CEREBROS_FAKE)
    monkeypatch.setenv("GEMINI_API_KEY", "x"); monkeypatch.setenv("GROQ_API_KEY", "x")
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    monkeypatch.delenv("NEWTON_INCLUIR_DEEPSEEK", raising=False)
    r = poder_premium.poder_centro_mando({})
    assert r["status"] == "ok"
    d = r["data"]
    assert d["nivel"] == "premium"
    assert [p["plan"] for p in d["proveedores"]] == ["gratuito", "gratuito", "pago"]
    assert {c["nombre"]: c["skills"] for c in d["cerebros"]} == {"sherlock-holmes": 2, "dr-strange": 1}


def test_buscar_cerebro_por_capacidad_recomienda_coincidente(monkeypatch):
    monkeypatch.setattr(poder_premium, "descubrir_cerebros", lambda: _CEREBROS_FAKE)
    r = poder_premium.poder_buscar_cerebro({"requisito": "root cause investigation"})
    assert r["status"] == "ok"
    assert r["data"]["recomendado"] == "sherlock-holmes"
    assert r["data"]["candidatos"][0]["skills_coincidentes"] == ["root_cause_investigation"]
    invalido = poder_premium.poder_buscar_cerebro({"requisito": "x"})
    assert invalido["status"] == "error" and invalido["error"]["code"] == "E_INVALID"


def test_costos_gratis_vs_pago_y_registro_ledger(tmp_path, monkeypatch):
    monkeypatch.setenv("NEWTON_COST_DB", str(tmp_path / "costos.sqlite3"))
    g = costos.calcular_costo("gemini", "gemini-3.5-flash-lite",
                               {"prompt_tokens": 1_000_000, "completion_tokens": 100_000,
                                "cached_tokens": 200_000})
    assert g["costo_usd"] == 0.0 and g["costo_referencia_usd"] == 0.496
    assert g["plan_comercial"] == "gratuito"
    corto = costos.calcular_costo("openai", "gpt-6-luna",
                                  {"prompt_tokens": 100_000, "completion_tokens": 10_000,
                                   "cached_tokens": 20_000})
    assert corto["costo_usd"] == 0.0132
    largo = costos.calcular_costo("openai", "gpt-6-luna",
                                  {"prompt_tokens": 300_000, "completion_tokens": 100_000,
                                   "cached_tokens": 100_000})
    assert largo["costo_usd"] == 0.117
    costos.registrar("gemini", "gemini-3.5-flash-lite",
                     {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120},
                     request_id="req-cost-1", etapa="prueba")
    r = costos.resumen_diario()
    assert r["costo_usd_estimado_hoy"] == 0.0
    assert r["costo_referencia_usd_estimado_hoy"] > 0
    assert r["llamadas_hoy"] == 1 and r["tokens_hoy"] == 120


def test_presupuesto_agotado_bloquea_openai(tmp_path, monkeypatch):
    monkeypatch.setenv("NEWTON_COST_DB", str(tmp_path / "costos.sqlite3"))
    monkeypatch.setenv("NEWTON_COST_DAILY_USD", "0.001")
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "DEEPSEEK_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "dummy-openai")
    costos.registrar("openai", "gpt-6-luna",
                     {"prompt_tokens": 1_000_000, "completion_tokens": 0}, request_id="x")
    called = []
    monkeypatch.setattr(C, "llm_call", lambda *a, **k: called.append(1))
    r = C.llm_analizar("test")
    assert called == []
    assert r["status"] == "error"
    assert "PRESUPUESTO_USD_DIARIO" in str(r)


def test_request_id_se_propaga_en_cabecera_logs_y_ledger(tmp_path, monkeypatch):
    monkeypatch.setenv("NEWTON_COST_DB", str(tmp_path / "costos.sqlite3"))
    client = TestClient(main.app)
    r = client.get("/health", headers={"X-Request-ID": "req-trace-abc"})
    assert r.headers.get("X-Request-ID") == "req-trace-abc"
    rid, token = trazabilidad.set_request_id("req-trace-abc")
    try:
        log = tmp_path / "x.jsonl"
        C.log_append(log, {"evento": "prueba"})
        assert json.loads(log.read_text(encoding="utf-8"))["request_id"] == "req-trace-abc"
        monkeypatch.setenv("GEMINI_API_KEY", "dummy")
        for k in ("GROQ_API_KEY", "OPENAI_API_KEY", "DEEPSEEK_API_KEY"):
            monkeypatch.delenv(k, raising=False)
        monkeypatch.delenv("NEWTON_INCLUIR_DEEPSEEK", raising=False)
        monkeypatch.setattr(C, "llm_call", lambda *a, **k: (
            True, C._TextoConUso('{"ok":true}', {"prompt_tokens": 1000, "completion_tokens": 50,
                                                  "total_tokens": 1050, "cached_tokens": 0})))
        out = C.llm_analizar("test", max_tokens=100, etapa="agent_selection")
        assert out["status"] == "ok" and out["data"]["proveedor"] == "gemini"
        assert out["data"]["usage"]["total_tokens"] == 1050
        conn = costos._conectar()
        row = dict(conn.execute("SELECT * FROM costos_consumo ORDER BY id DESC LIMIT 1").fetchone())
        conn.close()
        assert row["request_id"] == "req-trace-abc"
        assert row["etapa"] == "agent_selection"
        assert row["costo_usd"] == 0.0 and row["costo_referencia_usd"] > 0
        assert row["plan_comercial"] == "gratuito"
    finally:
        trazabilidad.reset(token)
