"""Pruebas de autenticacion Bearer y separacion de roles de gobernanza."""
from __future__ import annotations

from fastapi.testclient import TestClient

import main
from motor import auth


client = TestClient(main.app)
TOKENS = {
    "operador": "test-operador-token-001",
    "revisor_humano": "test-humano-token-001",
    "revisor_einstein": "test-einstein-token-001",
}


def _setup(monkeypatch):
    monkeypatch.setenv("DR_STRANGE_OPERATOR_TOKEN", TOKENS["operador"])
    monkeypatch.setenv("DR_STRANGE_HUMAN_REVIEWER_TOKEN", TOKENS["revisor_humano"])
    monkeypatch.setenv("DR_STRANGE_EINSTEIN_REVIEWER_TOKEN", TOKENS["revisor_einstein"])


def _post(args, token=None, extra_headers=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if extra_headers:
        headers.update(extra_headers)
    return client.post("/invocar", json={"nombre": "gestionar_aprendizaje", "args": args},
                       headers=headers)


def test_sin_token_o_token_invalido_rechaza_escritura(monkeypatch):
    _setup(monkeypatch)
    assert _post({"accion": "registrar_resultado"}).status_code == 401
    assert _post({"accion": "registrar_resultado"}, token="token-falso").status_code == 401
    assert _post({"accion": "registrar_resultado", "_rol_autenticado": "revisor_humano"}).status_code == 401


def test_operador_escribe_pero_no_revisa(monkeypatch):
    _setup(monkeypatch)
    # Pasa autenticacion y llega a la validacion del poder (falta request_id).
    r = _post({"accion": "registrar_resultado"}, token=TOKENS["operador"])
    assert r.status_code == 200
    assert r.json()["error"]["code"] == "E_INVALID"

    r = _post({"accion": "revisar_leccion", "leccion_id": "no-existe"},
              token=TOKENS["operador"])
    assert r.status_code == 403


def test_revisor_humano_solo_revisa_y_no_se_suplanta_revisor(monkeypatch):
    _setup(monkeypatch)
    r = _post({"accion": "registrar_resultado", "request_id": "no-existe"},
              token=TOKENS["revisor_humano"])
    assert r.status_code == 403
    r = _post({"accion": "revisar_leccion", "leccion_id": "no-existe",
               "decision": "aprobar_para_experimentacion",
               "revisor": "einstein", "notas": "x"}, token=TOKENS["revisor_humano"])
    assert r.status_code == 200
    # El payload pedia einstein, pero el rol deriva del token: humano.
    assert r.json()["error"]["code"] == "E_NOT_FOUND"


def test_revisor_einstein_puede_revisar_y_lectura_sigue_abierta(monkeypatch):
    _setup(monkeypatch)
    r = _post({"accion": "revisar_evaluacion", "evaluacion_id": "no-existe",
               "decision": "validar", "notas": "x"}, token=TOKENS["revisor_einstein"])
    assert r.status_code == 200
    assert r.json()["error"]["code"] == "E_NOT_FOUND"
    assert client.get("/health").status_code == 200
    assert client.get("/alertas").status_code == 200


def test_funciones_de_autenticacion(monkeypatch):
    _setup(monkeypatch)
    assert auth.autenticar(TOKENS["operador"]) == "operador"
    assert auth.autenticar(TOKENS["revisor_humano"]) == "revisor_humano"
    assert auth.autenticar("no") is None
    assert auth.autorizar("operador", "registrar_tesis") is True
    assert auth.autorizar("operador", "revisar_leccion") is False
    assert auth.autorizar("revisor_humano", "revisar_leccion") is True
    assert auth.autorizar("revisor_humano", "registrar_tesis") is False
    assert auth.revisor_de_rol("revisor_einstein") == "einstein"
