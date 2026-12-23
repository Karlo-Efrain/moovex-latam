"""Pruebas de gobernanza de costos y seleccion de herramientas."""
from __future__ import annotations

import json

import pytest

import main
import motor.llm as motor_llm
from motor import costos
from poderes import herramientas_llm as herramientas
from poderes import poder_consultar_llm as consultar


def _reply(content="", tool_calls=None, total=12, prompt=10, completion=2):
    return {"ok": True, "proveedor": "fake", "modelo": "fake-model",
            "content": content, "tool_calls": tool_calls or [],
            "usage": {"prompt_tokens": prompt, "completion_tokens": completion,
                      "total_tokens": total}, "latencia_ms": 1}


def _tool_call(nombre="listar_skills"):
    return {"id": "call_budget_1", "type": "function",
            "function": {"name": nombre, "arguments": "{}"}}


def test_configuracion_y_autorizacion():
    cfg = costos.configuracion()
    assert cfg["por_solicitud_por_defecto"] == 120000
    assert cfg["max_por_solicitud"] == 500000
    assert cfg["limite_diario"] == 2000000
    assert costos.normalizar_autorizacion(None)["limite"] == 120000
    assert costos.normalizar_autorizacion(50000)["limite"] == 50000
    for invalido in (0, -1, True, "abc", 500001):
        with pytest.raises(costos.PresupuestoError):
            costos.normalizar_autorizacion(invalido)


def test_no_llama_al_llm_si_presupuesto_diario_ya_no_alcanza(monkeypatch):
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_TOKENS", "100")
    called = []
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: called.append(1) or _reply(content="no"))
    res = consultar.poder_consultar_llm({"pregunta": "hola", "usar_cache": False})
    assert res["status"] == "error"
    assert res["error"]["code"] == "E_PRESUPUESTO"
    assert called == []


def test_registra_tokens_reales_y_devuelve_presupuesto(monkeypatch):
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: _reply(content="ok", total=42))
    res = consultar.poder_consultar_llm({"pregunta": "hola", "usar_cache": False})
    assert res["status"] == "ok", res
    p = res["data"]["presupuesto"]
    assert p["limite"] == 120000
    assert p["gastado"] == 42
    assert p["restante"] == 120000 - 42
    assert p["diario"]["consumido_hoy"] == 42
    assert p["origen"] == "por_defecto"
    assert costos.resumen_diario()["consumido_hoy"] == 42


def test_autorizacion_explicita_limita_y_queda_en_respuesta(monkeypatch):
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: _reply(content="ok"))
    res = consultar.poder_consultar_llm({"pregunta": "hola", "usar_cache": False,
                                         "autorizacion_tokens": 50000})
    assert res["status"] == "ok"
    assert res["data"]["presupuesto"]["limite"] == 50000
    assert res["data"]["presupuesto"]["origen"] == "explicita"
    assert res["data"]["presupuesto"]["autorizacion_explicita"] is True
    res = consultar.poder_consultar_llm({"pregunta": "hola", "usar_cache": False,
                                         "autorizacion_tokens": 1})
    assert res["status"] == "error" and res["error"]["code"] == "E_PRESUPUESTO"


def test_seleccion_limita_tools_y_rechaza_no_habilitada(monkeypatch):
    seen = []

    def fake_chat(messages, tools=None, **kwargs):
        seen.append([t["function"]["name"] for t in (tools or [])])
        if len(seen) == 1:
            return _reply(tool_calls=[_tool_call("datos_binance")], total=100)
        return _reply(content="fin", total=20)

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res = consultar.poder_consultar_llm({
        "pregunta": "consulta", "usar_cache": False, "usar_herramientas": True,
        "herramientas": ["listar_skills"]})
    assert res["status"] == "ok", res
    assert res["data"]["herramientas_habilitadas"] == ["listar_skills"]
    assert seen == [["listar_skills"], ["listar_skills"]]
    assert res["data"]["herramientas_usadas"][0]["status"] == "error"
    assert res["data"]["herramientas_usadas"][0]["error"]["code"] == "E_TOOL_NOT_FOUND"
    assert res["data"]["presupuesto"]["gastado"] == 120


def test_herramienta_no_permitida_es_invalida_antes_de_llamar(monkeypatch):
    called = []
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: called.append(1) or _reply())
    res = consultar.poder_consultar_llm({"pregunta": "x", "usar_herramientas": True,
                                         "herramientas": ["no_existe"], "usar_cache": False})
    assert res["status"] == "error" and res["error"]["code"] == "E_INVALID"
    assert called == []


def test_reserva_final_evita_iniciar_otra_ronda_y_sintetiza_sin_tools(monkeypatch):
    # La estimación se fija para probar la aritmética del presupuesto sin depender del prompt.
    monkeypatch.setattr(costos, "estimar_tokens_entrada",
                        lambda mensajes, herramientas=None: 1000 if herramientas else 500)
    p = costos.Presupuesto("req-presupuesto", autorizacion_tokens=6000, usar_herramientas=True)
    assert p.reserva_final == 1500
    calls = []

    def fake_chat(messages, tools=None, **kwargs):
        calls.append(tools)
        if len(calls) == 1:
            return _reply(tool_calls=[_tool_call()], total=3500, prompt=3000, completion=500)
        return _reply(content="respuesta final sintetizada", total=100)

    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    res, traza, usage, rondas = herramientas.resolver_con_herramientas(
        motor_llm, [{"role": "user", "content": "x"}], herramientas=["listar_skills"],
        presupuesto=p)
    assert res["ok"] is True
    assert len(calls) == 2
    assert calls[0] is not None and calls[1] is None
    assert res["content"] == "respuesta final sintetizada"
    assert usage["total_tokens"] == 3600
    assert p.gastado == 3600
    assert p.resumen()["restante"] == 2400
    assert p.rondas_herramientas == 1
    assert traza and traza[0]["herramienta"] == "listar_skills"


def test_prevision_y_metricas_no_consumen_tokens(monkeypatch):
    called = []
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: called.append(1) or _reply())
    body = main.PresupuestoBody(objetivo="Analizar BTC", usar_herramientas=True,
                                herramientas=["listar_skills", "datos_binance"])
    prev = main.presupuesto(body)
    assert prev["status"] == "ok"
    assert prev["estimado_entrada_tokens"] > 0
    assert prev["recomendado_autorizacion_tokens"] >= prev["total_estimado_tokens"]
    assert prev["herramientas_seleccionadas"] == ["listar_skills", "datos_binance"]
    assert {x["nombre"] for x in prev["herramientas_disponibles"]} == {
        "consultar_investigacion", "listar_skills", "listar_fundamentos",
        "estado_fundamento", "historico_activos", "datos_binance",
        "datos_coingecko", "datos_treasury", "datos_sec"}
    assert called == []
    assert main.metrics()["costos"]["hoy"]["consumido_hoy"] == 0


def test_objetivo_pasa_autorizacion_y_herramientas(monkeypatch):
    captured = {}

    def fake_inv(nombre, args):
        captured.update(args)
        return {"status": "ok", "request_id": "r1", "data": {
            "respuesta": "ok", "usage": {}, "usage_total": {}, "herramientas_usadas": [],
            "presupuesto": {"gastado": 0}, "request_id": "r1"}}

    monkeypatch.setattr(main, "_invocar", fake_inv)
    out = main._ejecutar_objetivo("hola", {
        "usar_herramientas": True, "herramientas": ["listar_skills"],
        "autorizacion_tokens": 55555, "request_id": "req-dispatch-1"})
    assert out["status"] == "ok"
    assert captured["herramientas"] == ["listar_skills"]
    assert captured["autorizacion_tokens"] == 55555
    assert captured["request_id"] == "req-dispatch-1"
    assert out["presupuesto"] == {"gastado": 0}
