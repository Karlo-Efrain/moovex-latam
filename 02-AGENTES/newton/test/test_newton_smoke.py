"""Smoke test de Newton — verifica endpoints básicos y descubrimiento."""

import json
import os
import urllib.request

BASE = "http://127.0.0.1:5107"


def _headers():
    """Si NEWTON_TOKEN esta en el entorno (o en /etc/moovex-einstein.env),
    manda X-Newton-Token. Sin token configurado no agrega header."""
    token = os.environ.get("NEWTON_TOKEN", "").strip()
    if not token:
        try:
            for l in open("/etc/moovex-einstein.env", encoding="utf-8"):
                if l.startswith("NEWTON_TOKEN="):
                    token = l.split("=", 1)[1].strip()
                    break
        except Exception:
            token = ""
    return {"X-Newton-Token": token} if token else {}


def _get(path):
    req = urllib.request.Request(BASE + path, headers=_headers())
    with urllib.request.urlopen(req, timeout=5) as r:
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
