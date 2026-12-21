"""Helpers de DR-STRANGE."""
from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
NOMBRE = "dr-strange"
FOUNDATIONS_REG = BASE / "DR_STRANGE_FOUNDATIONS_REGISTRY.json"
SKILLS_REG = BASE / "DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json"


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": NOMBRE, "data": data or {}, "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": NOMBRE,
            "error": {"code": code, "detail": detail}}
