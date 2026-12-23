from fastapi.testclient import TestClient

import main
from motor import expediente, forense
from motor import llm as motor_llm
from poderes import poder_investigar


def test_catalogo_30_funciones_6_departamentos_y_3_agentes():
    cat = forense.catalogo()
    assert cat["total"] == 30
    assert len(cat["departamentos"]) == 6
    assert all(len(d["funciones"]) == 5 for d in cat["departamentos"])
    fs = forense.funciones()
    assert len(fs) == 30 and len({f["nombre"] for f in fs}) == 30
    assert {a["id"] for a in forense.AGENTES} == {"sherlock", "watson", "moriarty"}
    assert forense.buscar_funcion("root_cause_investigation")["agente_responsable"] == "sherlock"
    assert forense.buscar_funcion("SHR-F16")["agente_responsable"] == "moriarty"


def test_expediente_crea_evidencia_y_sha256_intacto():
    c = expediente.nuevo_caso("Incidente de prueba", "Reconstruir una anomalía")
    ev = expediente.agregar_evidencia(c["caso_id"], "log_prueba", {"evento": "fallo"}, "log")
    data = expediente.obtener_caso(c["caso_id"])
    assert data["caso"]["objetivo"] == "Reconstruir una anomalía"
    assert data["evidencias"][0]["evidencia_id"] == ev["evidencia_id"]
    assert data["evidencias"][0]["intacta"] is True
    assert len(ev["sha256"]) == 64


def test_logs_solo_autorizados_sin_traversal(tmp_path, monkeypatch):
    d = tmp_path / "logs"; d.mkdir()
    (d / "prueba.jsonl").write_text('{"a":1}\n{"a":2}\n', encoding="utf-8")
    monkeypatch.setitem(forense._PERMISOS_LECTURA, "prueba", d)
    out = forense.leer_logs("prueba", "prueba.jsonl", limite=10)
    assert out["devueltas"] == 2 and out["solo_lectura"] is True
    import pytest
    with pytest.raises(ValueError):
        forense.leer_logs("prueba", "../x.jsonl")
    with pytest.raises(ValueError):
        forense.leer_logs("no-autorizado", "x")


def test_endpoints_salud_catalogo_y_expediente():
    client = TestClient(main.app)
    h = client.get("/health/detalle").json()
    assert h["status"] == "ok" and h["comprobaciones"]["funciones"]["n"] == 30
    assert h["comprobaciones"]["agentes"]["n"] == 3
    assert client.get("/funciones").json()["data"]["total"] == 30
    assert len(client.get("/agentes").json()["data"]["agentes"]) == 3
    r = client.post("/invocar", json={"nombre": "expediente", "args": {
        "accion": "nuevo_caso", "titulo": "T", "objetivo": "O"}})
    assert r.status_code == 200 and r.json()["status"] == "ok"
    cid = r.json()["data"]["caso_id"]
    assert client.get("/casos/" + cid).json()["data"]["caso"]["titulo"] == "T"


def test_investigar_usa_llm_y_deja_informe(monkeypatch):
    def fake_chat(messages, **kw):
        assert "Moriarty" in messages[0]["content"]
        return {"ok": True, "proveedor": "fake", "modelo": "fake-model",
                "content": "HECHOS: uno. HIPOTESIS: dos. SOSPECHAS: tres.", "usage": {"total_tokens": 7}}
    monkeypatch.setattr(motor_llm, "chat", fake_chat)
    out = poder_investigar.ejecutar({"funcion": "root_cause_investigation",
                                     "objetivo": "Investigar un fallo",
                                     "evidencia": {"error": "traceback"}})
    assert out["status"] == "ok"
    d = out["data"]
    assert d["funcion_id"] == "SHR-F04" and d["real_execution"] is False
    caso = expediente.obtener_caso(d["caso_id"])
    assert len(caso["informes"]) == 1 and len(caso["evidencias"]) == 1
