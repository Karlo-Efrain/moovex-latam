"""Aislamiento de costos y logs para toda la suite de validacion."""
from __future__ import annotations

import os
import tempfile

import pytest

# Debe ocurrir antes de importar main/motor.registro en los módulos de prueba:
# los tests de aprendizaje/autenticación generan E_NOT_ALLOWED a propósito y no
# deben ensuciar la auditoría de producción.
os.environ["DR_STRANGE_LOG_DIR"] = tempfile.mkdtemp(prefix="dr-strange-tests-logs-")


@pytest.fixture(autouse=True)
def _costos_aislados(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_COST_DB", str(tmp_path / "costos_test.sqlite3"))
    monkeypatch.setenv("DR_STRANGE_COST_DEFAULT_TOKENS", "120000")
    monkeypatch.setenv("DR_STRANGE_COST_MAX_TOKENS", "500000")
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_TOKENS", "2000000")
    monkeypatch.setenv("DR_STRANGE_COST_SOFT_ALERT_PCT", "80")
    monkeypatch.setenv("DR_STRANGE_COST_FINAL_RESERVE_PCT", "25")
