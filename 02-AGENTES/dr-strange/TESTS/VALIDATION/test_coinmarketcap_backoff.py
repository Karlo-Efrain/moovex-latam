"""Pruebas del backoff exponencial ya presente en datos_coinmarketcap."""
from __future__ import annotations

import io
import json
import urllib.error

from poderes.datos import poder_datos_coinmarketcap as cmc


class _Resp:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_429_reintenta_con_espera_exponencial(monkeypatch):
    llamadas = {"n": 0}
    esperas = []

    def fake_urlopen(req, timeout=25):
        llamadas["n"] += 1
        if llamadas["n"] < 3:
            raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", None, io.BytesIO(b""))
        return _Resp({"ok": True})

    monkeypatch.setattr(cmc.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(cmc.time, "sleep", lambda seconds: esperas.append(seconds))
    result = cmc._get("/test", {}, "https://example.invalid", {})
    assert result == {"ok": True}
    assert llamadas["n"] == 3
    assert esperas == [1, 2]


def test_retry_after_se_respeta_con_tope(monkeypatch):
    llamadas = {"n": 0}
    esperas = []

    def fake_urlopen(req, timeout=25):
        llamadas["n"] += 1
        if llamadas["n"] == 1:
            headers = {"Retry-After": "3"}
            raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", headers, io.BytesIO(b""))
        return _Resp({"ok": True})

    monkeypatch.setattr(cmc.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(cmc.time, "sleep", lambda seconds: esperas.append(seconds))
    assert cmc._get("/test", {}, "https://example.invalid", {}) == {"ok": True}
    assert esperas == [3]
