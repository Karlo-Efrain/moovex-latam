#!/usr/bin/env python3
"""Test de integración: S.A.S.H.A. (:5103) responde y valida envelope."""

import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:5103"


def _post(path: str, body: dict) -> dict:
    """POST que devuelve el JSON tanto en 2xx como en 4xx/5xx."""
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        # El servidor respondió 4xx/5xx: leer el body igualmente
        return json.loads(e.read().decode("utf-8"))


def test_health():
    with urllib.request.urlopen(BASE + "/health", timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    assert data["status"] == "ok"
    assert "general_assistant" in data["skills"]


def test_envelope_valido():
    env = {
        "id": "pytest-1",
        "from": "moovnet",
        "to": "sasha",
        "ts": "2026-11-22T22:00:00-06:00",
        "type": "task.request",
        "payload": {"skill": "general_assistant", "prompt": "di ok"},
    }
    result = _post("/task", env)
    assert result["ok"] is True
    assert result["envelope_id"] == "pytest-1"


def test_envelope_actor_invalido():
    env = {
        "id": "pytest-bad",
        "from": "test",
        "to": "sasha",
        "ts": "2026-11-22T22:00:00-06:00",
        "type": "task.request",
        "payload": {"skill": "general_assistant", "prompt": "hola"},
    }
    result = _post("/task", env)
    assert result["ok"] is False
    assert "actor 'from' no válido" in result["error"]


if __name__ == "__main__":
    test_health()
    test_envelope_valido()
    test_envelope_actor_invalido()
    print("✅ 3/3 tests pasaron")
