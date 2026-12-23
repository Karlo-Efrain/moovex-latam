"""Pruebas del registro gobernado y de herramientas en ejecutar_skill."""
from __future__ import annotations

import json

import motor.llm as motor_llm
from poderes import herramientas_llm as h
from poderes import poder_ejecutar_skill as ejecutar


def test_allowlist_inicial_de_nueve_herramientas_solo_lectura():
    nombres = {x["function"]["name"] for x in h.HERRAMIENTAS_DEFINICIONES}
    assert nombres == {
        "consultar_investigacion", "listar_skills", "listar_fundamentos",
        "estado_fundamento", "historico_activos", "datos_binance",
        "datos_coingecko", "datos_treasury", "datos_sec",
    }
    assert "ejecutar_skill" not in h.PERMITIDAS
    assert "consultar_llm" not in h.PERMITIDAS
    for item in h.HERRAMIENTAS_DEFINICIONES:
        assert item["type"] == "function"
        assert item["function"]["parameters"]["type"] == "object"
        assert item["function"]["description"]


def test_despacho_real_de_investigacion_y_catalogo():
    r1 = h.ejecutar_herramienta("consultar_investigacion", json.dumps({"q": "ventanas"}))
    assert r1["status"] == "ok"
    assert r1["data"]["items"][0]["id"] == "H-BTC-VENTANAS-HORARIAS-001"
    assert r1["data"]["items"][0]["restricciones_uso"]["es_hecho_validado"] is False
    r2 = h.ejecutar_herramienta("listar_skills", json.dumps({"fundamento_id": "DRS-01"}))
    assert r2["status"] == "ok"
    assert r2["data"]["total"] == 7
    r3 = h.ejecutar_herramienta("listar_fundamentos", "{}")
    assert r3["status"] == "ok"


def test_bloquea_poderes_que_escriben_o_son_peligrosos():
    for nombre in ("ejecutar_skill", "consultar_llm", "no_existe", "datos_binance "):
        out = h.ejecutar_herramienta(nombre, "{}")
        assert out["status"] == "error"
        assert out["error"]["code"] == "E_TOOL_NOT_FOUND"


def test_argumentos_invalidos_grandes_o_no_objeto():
    for raw in ("{no-json", "[]", json.dumps({"x": "a" * (h.MAX_ARGUMENTOS_BYTES + 10)})):
        out = h.ejecutar_herramienta("listar_fundamentos", raw)
        assert out["status"] == "error"
        assert out["error"]["code"] == "E_INVALID"


def _reply(content="", tool_calls=None):
    return {
        "ok": True, "proveedor": "fake", "modelo": "fake-model",
        "content": content, "tool_calls": tool_calls or [],
        "usage": {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12},
        "latencia_ms": 1,
    }


def test_ejecutar_skill_usa_herramientas_por_defecto(monkeypatch):
    calls = []
    tool_call = {
        "id": "call_cat", "type": "function",
        "function": {"name": "listar_skills", "arguments": "{\"fundamento_id\":\"DRS-01\"}"},
    }

    def fake_chat(messages, tools=None, **kwargs):
        calls.append(tools)
        if len(calls) == 1:
            return _reply(tool_calls=[tool_call])
        return _reply(content="resultado simulado con catálogo")

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    out = ejecutar.poder_ejecutar_skill({
        "skill_id": "DRS-05-014",
        "entrada": "Prueba unitaria: explica conceptualmente la idempotencia.",
    })
    assert out["status"] == "ok", out
    data = out["data"]
    assert data["usar_herramientas"] is True
    assert data["rondas_llm"] == 2
    assert data["herramientas_usadas"][0]["herramienta"] == "listar_skills"
    assert data["herramientas_usadas"][0]["status"] == "ok"
    assert data["resultado"] == "resultado simulado con catálogo"
    assert isinstance(calls[0], list) and len(calls[0]) == 9


def test_ejecutar_skill_modo_directo_conserva_compatibilidad(monkeypatch):
    calls = []

    def fake_chat(messages, tools=None, **kwargs):
        calls.append(tools)
        return _reply(content="resultado directo")

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    out = ejecutar.poder_ejecutar_skill({
        "skill_id": "DRS-05-014",
        "entrada": "Prueba unitaria sin herramientas.",
        "usar_herramientas": False,
    })
    assert out["status"] == "ok", out
    assert out["data"]["usar_herramientas"] is False
    assert out["data"]["herramientas_usadas"] == []
    assert out["data"]["resultado"] == "resultado directo"
    assert calls == [None]
