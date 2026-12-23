"""Pruebas del ciclo de feedback causal y aprendizaje gobernado."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import motor.llm as motor_llm
from poderes import invocar


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_MEMORY_DB", str(tmp_path / "memoria.sqlite3"))
    monkeypatch.setenv("MOOVEX_BOT_STATUS_PATH", str(tmp_path / "bot_status.json"))
    (tmp_path / "bot_status.json").write_text(json.dumps({
        "last_poll_ms": 123456789, "mode": "PAPER_ONLY", "symbol": "BTCUSDT",
        "equity": 10000.0, "cash": 10000.0, "realized_pnl": 0.0,
        "closed_trades": 0, "last_error": None, "open_position": None,
    }), encoding="utf-8")
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: {
        "ok": True, "proveedor": "fake", "modelo": "fake", "content": "ok",
        "tool_calls": [], "latencia_ms": 1,
        "usage": {"prompt_tokens": 8, "completion_tokens": 2, "total_tokens": 10},
    })
    resp = invocar("consultar_llm", {"pregunta": "decisión de prueba", "usar_cache": False})
    assert resp["status"] == "ok"
    return resp["request_id"]


def _g(accion, **kw):
    return invocar("gestionar_aprendizaje", {"accion": accion, **kw})


def _registrar_resultado(rid, valor=112.0, metrica="retorno_7d"):
    out = _g("registrar_resultado", request_id=rid, metrica=metrica,
             valor_observado=valor, unidad="%", fuente="prueba_paper",
             horizonte="7d", actor="humano")
    assert out["status"] == "ok", out
    return out["data"]["resultado_id"]


def _registrar_evaluacion(resultado_id, grado="cuasi_experimental",
                          contrafactual=100.0):
    out = _g("registrar_evaluacion", resultado_id=resultado_id,
             metodo_contrafactual="línea base pre-decisión",
             valor_contrafactual=contrafactual, grado_evidencia=grado,
             confounders=["volatilidad"], supuestos=["sin cambios macro"],
             actor="humano")
    assert out["status"] == "ok", out
    return out["data"]


def test_flujo_completo_resultado_causal_leccion(tmp_path, monkeypatch):
    rid = _setup(tmp_path, monkeypatch)
    resultado_id = _registrar_resultado(rid)
    ev = _registrar_evaluacion(resultado_id)
    assert ev["estado"] == "pendiente_revision"
    assert ev["causal_claim_allowed"] == 0
    assert ev["efecto_estimado"] == 12.0

    # No se puede convertir en lección antes de revisar y validar el causal.
    out = _g("proponer_leccion", evaluacion_id=ev["evaluacion_id"],
             titulo="x", enunciado="y")
    assert out["status"] == "error"
    assert out["error"]["code"] == "E_NOT_ALLOWED"

    # Un actor no autorizado no puede validar.
    out = _g("revisar_evaluacion", evaluacion_id=ev["evaluacion_id"],
             decision="validar", revisor="cualquiera", notas="revisión")
    assert out["error"]["code"] == "E_NOT_ALLOWED"

    out = _g("revisar_evaluacion", evaluacion_id=ev["evaluacion_id"],
             decision="validar", revisor="humano",
             notas="revisión metodológica: contrafactual documentado")
    assert out["status"] == "ok"
    assert out["data"]["estado"] == "validada"
    assert out["data"]["causal_claim_allowed"] == 1

    out = _g("proponer_leccion", evaluacion_id=ev["evaluacion_id"],
             titulo="Lección de prueba", enunciado="El sesgo X mejora Y",
             alcance="estrategia", propuesta_de_cambio="probar en backtest",
             confianza=0.6, actor="dr-strange")
    assert out["status"] == "ok"
    lec = out["data"]
    assert lec["estado"] == "propuesta"

    out = _g("revisar_leccion", leccion_id=lec["leccion_id"],
             decision="aprobar_para_experimentacion", revisor="einstein",
             notas="válida para backtest, no para producción")
    assert out["status"] == "ok"
    assert out["data"]["estado"] == "aprobada_para_experimentacion"
    assert out["data"]["estado"] != "activa"

    memoria = invocar("consultar_memoria", {"limite": 5})
    assert memoria["status"] == "ok"
    ap = memoria["data"]["aprendizaje"]
    assert ap["conteos"] == {"resultados": 1, "evaluaciones_causales": 1, "lecciones": 1, "seguimientos": 0}
    assert ap["evaluaciones_causales"][0]["estado"] == "validada"
    assert ap["lecciones"][0]["estado"] == "aprobada_para_experimentacion"
    assert ap["politica"]["una_leccion_aprobada_no_se_aplica_automaticamente"] is True


def test_asociacion_no_puede_validarse_como_causal(tmp_path, monkeypatch):
    rid = _setup(tmp_path, monkeypatch)
    resultado_id = _registrar_resultado(rid, metrica="precio")
    ev = _registrar_evaluacion(resultado_id, grado="asociativo")
    out = _g("revisar_evaluacion", evaluacion_id=ev["evaluacion_id"],
             decision="validar", revisor="humano", notas="correlación observada")
    assert out["status"] == "error"
    assert out["error"]["code"] == "E_NOT_ALLOWED"


def test_resultado_requiere_request_existente_y_datos_validos(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    out = _g("registrar_resultado", request_id="no-existe", metrica="x",
             valor_observado=1, fuente="prueba")
    assert out["error"]["code"] == "E_NOT_FOUND"
    out = _g("registrar_resultado", request_id="no-existe", metrica="x",
             valor_observado="no-numero", fuente="prueba")
    assert out["error"]["code"] == "E_INVALID"
    out = _g("accion_inexistente")
    assert out["error"]["code"] == "E_INVALID"


def test_evaluacion_requiere_contrafactual_supuestos_y_revisar(tmp_path, monkeypatch):
    rid = _setup(tmp_path, monkeypatch)
    resultado_id = _registrar_resultado(rid)
    out = _g("registrar_evaluacion", resultado_id=resultado_id,
             metodo_contrafactual="baseline", valor_contrafactual=100,
             supuestos=[], grado_evidencia="cuasi_experimental")
    assert out["error"]["code"] == "E_INVALID"
    ev = _registrar_evaluacion(resultado_id)
    out = _g("revisar_evaluacion", evaluacion_id=ev["evaluacion_id"],
             decision="validar", revisor="humano", notas="")
    assert out["error"]["code"] == "E_INVALID"


def test_seguimiento_pendiente_vencido_y_cierre(tmp_path, monkeypatch):
    rid = _setup(tmp_path, monkeypatch)
    futuro = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
    out = _g("programar_seguimiento", request_id=rid,
             revisar_despues_utc=futuro, metrica="retorno_7d",
             nota="revisar resultado a 7 días", actor="humano")
    assert out["status"] == "ok", out
    sid = out["data"]["seguimiento_id"]
    assert out["data"]["estado"] == "pendiente"

    ap = invocar("consultar_memoria", {"limite": 5})["data"]["aprendizaje"]
    seg = [x for x in ap["seguimientos"] if x["seguimiento_id"] == sid][0]
    assert seg["vencido"] is False
    assert ap["conteos"]["seguimientos"] == 1

    result_id = _registrar_resultado(rid)
    out = _g("cerrar_seguimiento", seguimiento_id=sid,
             resultado_id=result_id, notas="resultado revisado", actor="humano")
    assert out["status"] == "ok", out
    assert out["data"]["estado"] == "atendido"
    assert out["data"]["resultado_id"] == result_id
    out = _g("cerrar_seguimiento", seguimiento_id=sid)
    assert out["error"]["code"] == "E_NOT_ALLOWED"

    # Un seguimiento con fecha pasada queda vencido, sin cambiar de estado.
    pasado = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()
    out = _g("programar_seguimiento", request_id=rid, revisar_despues_utc=pasado,
             metrica="otro", actor="humano")
    sid2 = out["data"]["seguimiento_id"]
    ap = invocar("consultar_memoria", {"limite": 5})["data"]["aprendizaje"]
    seg2 = [x for x in ap["seguimientos"] if x["seguimiento_id"] == sid2][0]
    assert seg2["estado"] == "pendiente"
    assert seg2["vencido"] is True
