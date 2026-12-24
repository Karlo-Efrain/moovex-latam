"""Pruebas de la capa premium: proveedores gratuitos, diagnostico y hermetismo."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from poderes import _llm_comun as C
from poderes import poder_premium
import diagnostico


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
