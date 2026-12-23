"""Pruebas del tool-calling de consultar_investigacion dentro de consultar_llm."""
from __future__ import annotations

import json

import motor.llm as motor_llm
from poderes import herramientas_llm as herramientas
from poderes import poder_consultar_llm as modulo


def _reply(content="", tool_calls=None, prompt=10, completion=2, total=12, proveedor="fake"):
    return {
        "ok": True,
        "proveedor": proveedor,
        "modelo": "fake-model",
        "content": content,
        "tool_calls": tool_calls or [],
        "usage": {"prompt_tokens": prompt, "completion_tokens": completion, "total_tokens": total},
        "latencia_ms": 1,
    }


def test_bucle_de_herramienta_lee_research_y_devuelve_respuesta_final(monkeypatch):
    llamadas = []
    call = {
        "id": "call_research_1",
        "type": "function",
        "function": {
            "name": "consultar_investigacion",
            "arguments": json.dumps({"id": "H-BTC-VENTANAS-HORARIAS-001"}),
        },
    }

    def fake_chat(messages, tools=None, **kwargs):
        llamadas.append({"messages": json.loads(json.dumps(messages)), "tools": tools})
        if len(llamadas) == 1:
            return _reply(tool_calls=[call], prompt=100, completion=10, total=110)
        return _reply(content="respuesta final con evidencia", prompt=200, completion=20, total=220)

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res = modulo.poder_consultar_llm(
        {"pregunta": "Consulta H-BTC-VENTANAS-HORARIAS-001", "usar_herramientas": True}
    )
    assert res["status"] == "ok", res
    data = res["data"]
    assert data["respuesta"] == "respuesta final con evidencia"
    assert data["usar_herramientas"] is True
    assert data["rondas_llm"] == 2
    assert len(data["herramientas_usadas"]) == 1
    assert data["herramientas_usadas"][0]["herramienta"] == "consultar_investigacion"
    assert data["herramientas_usadas"][0]["argumentos"]["id"] == "H-BTC-VENTANAS-HORARIAS-001"
    assert data["herramientas_usadas"][0]["status"] == "ok"
    assert data["usage_total"]["prompt_tokens"] == 300
    assert data["usage_total"]["completion_tokens"] == 30
    assert data["usage_total"]["total_tokens"] == 330
    assert len(llamadas) == 2
    assert llamadas[0]["tools"][0]["function"]["name"] == "consultar_investigacion"
    assert "HERRAMIENTAS DE SOLO LECTURA DISPONIBLES" in llamadas[0]["messages"][0]["content"]
    tool_message = [m for m in llamadas[1]["messages"] if m.get("role") == "tool"][0]
    tool_data = json.loads(tool_message["content"])
    assert tool_data["status"] == "ok"
    assert tool_data["data"]["item"]["id"] == "H-BTC-VENTANAS-HORARIAS-001"
    assert tool_data["data"]["item"]["restricciones_uso"]["es_hecho_validado"] is False
    assert "NO ES UN HECHO VALIDADO" in tool_message["content"]


def test_sin_bandera_conserva_flujo_directo(monkeypatch):
    llamadas = []

    def fake_chat(messages, tools=None, **kwargs):
        llamadas.append({"messages": messages, "tools": tools})
        return _reply(content="respuesta directa")

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res = modulo.poder_consultar_llm({"pregunta": "pregunta directa", "usar_cache": False})
    assert res["status"] == "ok"
    data = res["data"]
    assert data["usar_herramientas"] is False
    assert data["herramientas_usadas"] == []
    assert data["rondas_llm"] == 1
    assert llamadas[0]["tools"] is None


def test_limite_de_rondas_evita_bucle_infinito(monkeypatch):
    contador = {"n": 0}
    call = {
        "id": "call_repeat",
        "type": "function",
        "function": {"name": "consultar_investigacion", "arguments": "{}"},
    }

    def fake_chat(messages, tools=None, **kwargs):
        contador["n"] += 1
        return _reply(tool_calls=[call])

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res = modulo.poder_consultar_llm({"pregunta": "loop", "usar_herramientas": True})
    assert contador["n"] == herramientas.MAX_RONDAS_HERRAMIENTAS
    assert res["status"] == "error"
    assert res["error"]["code"] == "E_LLM"


def test_herramienta_desconocida_devuelve_error_a_la_traza(monkeypatch):
    traza = []

    def fake_chat(messages, tools=None, **kwargs):
        tool_msgs = [m for m in messages if m.get("role") == "tool"]
        if not tool_msgs:
            return _reply(tool_calls=[{
                "id": "call_bad", "type": "function",
                "function": {"name": "otra_herramienta", "arguments": "{}"},
            }])
        traza.append(json.loads(tool_msgs[-1]["content"]))
        return _reply(content="fin")

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res = modulo.poder_consultar_llm({"pregunta": "x", "usar_herramientas": True})
    assert res["status"] == "ok"
    assert res["data"]["herramientas_usadas"][0]["status"] == "error"
    assert res["data"]["herramientas_usadas"][0]["error"]["code"] == "E_TOOL_NOT_FOUND"
    assert traza[0]["status"] == "error"
