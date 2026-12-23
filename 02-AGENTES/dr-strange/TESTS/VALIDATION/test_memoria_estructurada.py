"""Pruebas de tesis, evidencia congelada, incidentes y mandato."""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

import motor.llm as motor_llm
from motor import memoria
from poderes import invocar


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_MEMORY_DB", str(tmp_path / "memoria.sqlite3"))
    monkeypatch.setenv("MOOVEX_BOT_STATUS_PATH", str(tmp_path / "bot.json"))
    (tmp_path / "bot.json").write_text(json.dumps({
        "last_poll_ms": 123456789, "mode": "PAPER_ONLY", "symbol": "BTCUSDT",
        "equity": 10000.0, "cash": 10000.0, "realized_pnl": 0.0,
        "closed_trades": 0, "last_error": None, "open_position": None,
    }), encoding="utf-8")


def _g(nombre_accion, **kw):
    return invocar("gestionar_aprendizaje", {"accion": nombre_accion, **kw})


def _tesis(**kw):
    base = dict(
        request_id="req-tesis-001",
        pregunta="¿Asignar 10% a BTC a 7 días?",
        horizonte="7 días",
        alternativas=["no actuar", "asignar 10%", "asignar 5%"],
        escenarios=[{"nombre": "base", "probabilidad": 0.5}],
        supuestos=["liquidez normal", "sin restricción regulatoria"],
        invalidacion=["cierre diario bajo soporte", "sanción inesperada"],
        metrica="retorno_7d relativo a línea base",
        resultado_esperado="retorno positivo frente a no actuar",
        confianza=0.6,
        actor="humano",
    )
    base.update(kw)
    return _g("registrar_tesis", **base)


def _fecha(delta):
    return (datetime.now(timezone.utc) + delta).isoformat()


def test_tesis_y_evidencia_quedan_vinculadas_a_la_decision(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    t = _tesis()
    assert t["status"] == "ok", t
    tesis = t["data"]
    assert tesis["request_id"] == "req-tesis-001"
    assert tesis["estado"] == "registrada"
    assert tesis["alternativas"] == ["no actuar", "asignar 10%", "asignar 5%"]
    assert tesis["supuestos"]
    assert tesis["invalidacion"]

    ev = _g("congelar_evidencia", request_id="req-tesis-001", fuente="binance",
            endpoint="https://api.binance.com/ticker/BTCUSDT",
            valor={"price": 47043.06, "volume": 123.4},
            fetched_at=_fecha(timedelta(minutes=-5)),
            vigencia_hasta=_fecha(timedelta(hours=2)),
            limitaciones=["precio de referencia", "puede estar retrasado"],
            actor="humano")
    assert ev["status"] == "ok", ev
    evd = ev["data"]
    assert evd["request_id"] == "req-tesis-001"
    assert len(evd["hash_contenido"]) == 64
    assert evd["hash_valido"] is True
    assert evd["vigente"] is True
    assert evd["valor"]["price"] == 47043.06

    # Una decision posterior puede usar el mismo request_id preregistrado.
    monkeypatch.setattr(motor_llm, "chat", lambda *a, **k: {
        "ok": True, "proveedor": "fake", "modelo": "fake-model", "content": "ok",
        "tool_calls": [], "latencia_ms": 1,
        "usage": {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12},
    })
    res = invocar("consultar_llm", {"pregunta": "¿Asignar 10% a BTC a 7 días?",
                                    "usar_cache": False, "request_id": "req-tesis-001"})
    assert res["status"] == "ok", res
    assert res["request_id"] == "req-tesis-001"

    mem = invocar("consultar_memoria", {"request_id": "req-tesis-001", "limite": 5})
    assert mem["status"] == "ok", mem
    est = mem["data"]["memoria_estructurada"]
    assert len(est["tesis"]) == 1
    assert len(est["evidencias"]) == 1
    assert est["tesis"][0]["invalidacion"]
    assert est["evidencias"][0]["hash_valido"] is True
    assert mem["data"]["total_decisiones"] == 1


def test_evidencia_vencida_y_hash_alterado_se_detectan(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    assert _tesis(request_id="req-exp-001")["status"] == "ok"
    ev = _g("congelar_evidencia", request_id="req-exp-001", fuente="fuente",
            valor={"x": 1}, fetched_at=_fecha(timedelta(days=-2)),
            vigencia_hasta=_fecha(timedelta(hours=-1)), limitaciones=["vencida"])
    assert ev["status"] == "ok", ev
    assert ev["data"]["vigente"] is False
    assert ev["data"]["hash_valido"] is True

    # Alterar el valor en SQLite invalida el hash; la evidencia no es mutable silenciosa.
    conn = sqlite3.connect(str(memoria.ruta_db()))
    try:
        conn.execute("UPDATE evidencias_congeladas SET valor_json=? WHERE evidencia_id=?",
                     (json.dumps({"x": 999}), ev["data"]["evidencia_id"]))
        conn.commit()
    finally:
        conn.close()
    mem = invocar("consultar_memoria", {"request_id": "req-exp-001"})["data"]["memoria_estructurada"]
    assert mem["evidencias"][0]["hash_valido"] is False


def test_incidente_abierto_cerrado_y_cierre_unico(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    out = _g("registrar_incidente", tipo="E_LLM", severidad="error",
             descripcion="fallaron los tres proveedores", causa_probable="entorno ausente",
             accion_remediacion="revisar carga de env", actor="humano")
    assert out["status"] == "ok", out
    inc = out["data"]
    assert inc["estado"] == "abierto" and inc["severidad"] == "error"
    out = _g("cerrar_incidente", incidente_id=inc["incidente_id"],
             resolucion="cargador de env corregido y probado", actor="humano")
    assert out["status"] == "ok" and out["data"]["estado"] == "resuelto"
    out = _g("cerrar_incidente", incidente_id=inc["incidente_id"], resolucion="otra vez")
    assert out["error"]["code"] == "E_NOT_ALLOWED"
    out = _g("registrar_incidente", tipo="x", severidad="rojo", descripcion="x")
    assert out["error"]["code"] == "E_INVALID"


def test_mandato_vigente_y_revocado(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    out = _g("registrar_mandato", nombre="mandato-prueba", horizonte="5 años",
             moneda_base="USD", tolerancia_drawdown_pct=20,
             liquidez_requerida_pct=10, activos_permitidos=["BTC", "ETH", "BONOS"],
             activos_prohibidos=["apalancamiento mayor a 2x"],
             restricciones=["no superar 10% por activo"], autorizado_por="humano")
    assert out["status"] == "ok", out
    m = out["data"]
    assert m["estado"] == "vigente" and m["activos_permitidos"] == ["BTC", "ETH", "BONOS"]
    out = _g("revocar_mandato", mandato_id=m["mandato_id"], actor="humano",
             motivo="cambio de objetivo")
    assert out["status"] == "ok" and out["data"]["estado"] == "revocado"
    out = _g("revocar_mandato", mandato_id=m["mandato_id"], actor="humano")
    assert out["error"]["code"] == "E_NOT_ALLOWED"
    mem = invocar("consultar_memoria", {"limite": 5})["data"]["memoria_estructurada"]
    assert mem["mandatos"][0]["vigente"] is False


def test_evidencia_sin_request_fracasa(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    out = _g("congelar_evidencia", request_id="no-existe", fuente="x", valor={"x": 1},
             vigencia_hasta=_fecha(timedelta(hours=1)))
    assert out["error"]["code"] == "E_NOT_FOUND"
