#!/usr/bin/env python3
"""Test de integración: N.E.O.H. (:5104) responde con Groq y valida envelope."""

import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:5104"


def _post(path: str, body: dict) -> dict:
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return json.loads(e.read().decode("utf-8"))


def test_health():
    with urllib.request.urlopen(BASE + "/health", timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    assert data["status"] == "ok"
    assert "analyze_text" in data["skills"]


def test_envelope_valido():
    env = {
        "id": "pytest-neoh-1",
        "from": "moovnet",
        "to": "neoh",
        "ts": "2026-11-23T01:00:00-06:00",
        "type": "task.request",
        "payload": {"skill": "analyze_text", "text": "Texto de prueba corto para analizar."},
    }
    result = _post("/task", env)
    assert result["ok"] is True
    assert result["envelope_id"] == "pytest-neoh-1"
    assert result["result"]["ok"] is True


def test_envelope_actor_invalido():
    env = {
        "id": "pytest-neoh-bad",
        "from": "test",
        "to": "neoh",
        "ts": "2026-11-23T01:00:00-06:00",
        "type": "task.request",
        "payload": {"skill": "analyze_text", "text": "hola"},
    }
    result = _post("/task", env)
    assert result["ok"] is False
    assert "actor 'from' no válido" in result["error"]


if __name__ == "__main__":
    test_health()
    test_envelope_valido()
    test_envelope_actor_invalido()
    print("✅ 3/3 tests pasaron")
