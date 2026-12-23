"""Ejecucion real del codigo de las tres skills nuevas con LLM simulado."""
from __future__ import annotations

import pytest

import motor.llm as motor_llm
from poderes import poder_ejecutar_skill as ejecutar
from poderes import poder_listar_skills as catalogo


NUEVAS = ("DRS-12-000", "DRS-13-000", "DRS-14-000")


def test_catalogo_lista_las_tres_nuevas():
    salida = catalogo.poder_listar_skills({})
    assert salida["status"] == "ok"
    ids = {x["skill_id"] for x in salida["data"]["skills"]}
    assert salida["data"]["total"] == 34
    assert all(x in ids for x in NUEVAS)


@pytest.mark.parametrize("skill_id", NUEVAS)
def test_skill_nueva_se_resuelve_y_ejecuta(skill_id, monkeypatch):
    def fake_chat(messages, tools=None, **kwargs):
        assert tools is None
        return {"ok": True, "proveedor": "fake", "modelo": "fake-model",
                "content": "Ejecucion simulada de " + skill_id,
                "tool_calls": [], "latencia_ms": 1,
                "usage": {"prompt_tokens": 30, "completion_tokens": 5, "total_tokens": 35}}

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    salida = ejecutar.poder_ejecutar_skill({
        "skill_id": skill_id,
        "entrada": "Prueba automatica de cobertura: responde en una frase.",
        "usar_herramientas": False,
        "autorizacion_tokens": 30000,
    })
    assert salida["status"] == "ok", salida
    data = salida["data"]
    assert data["skill_id"] == skill_id
    assert data["resultado"] == "Ejecucion simulada de " + skill_id
    assert data["documento_chars"] > 10000
    assert data["documento_truncado"] is False
    assert data["usar_herramientas"] is False
    assert data["rondas_llm"] == 1
    assert data["usage_total"]["total_tokens"] == 35
    assert data["presupuesto"]["limite"] == 30000
    assert data["presupuesto"]["gastado"] == 35
