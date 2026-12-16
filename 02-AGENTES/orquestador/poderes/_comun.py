"""Helper comun de orquestador."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
NOMBRE = "orquestador"


def _ok(data: dict | None = None, mensaje: str = "") -> dict:
    return {"status": "ok", "cerebro": NOMBRE, "data": data or {}, "mensaje": mensaje}


def _error(code: str, detail: str) -> dict:
    return {"status": "error", "cerebro": NOMBRE, "error": {"code": code, "detail": detail}}
