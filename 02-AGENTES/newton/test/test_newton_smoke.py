"""Smoke test de Newton — verifica endpoints básicos y descubrimiento."""

import json
import urllib.request

BASE = "http://127.0.0.1:5107"


def _get(path):
    with urllib.request.urlopen(BASE + path, timeout=5) as r:
        return json.loads(r.read())


def test_health():
    r = _get("/health")
    assert r["status"] == "ok"
    assert r["cerebro"] == "newton"
    assert r["rol"] == "orquestador"
    assert r["puerto"] == 5107


def test_poderes():
    r = _get("/poderes")
    for p in ("salud_cerebros", "delegar", "planificar"):
        assert p in r["poderes"]


def test_cerebros_descubre_einstein():
    r = _get("/cerebros")
    nombres = [c["nombre"] for c in r["data"]["cerebros"]]
    assert "einstein" in nombres
    assert "newton" in nombres
