"""Aislamiento de la base de costos para toda la suite de validacion."""
from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def _costos_aislados(tmp_path, monkeypatch):
    monkeypatch.setenv("DR_STRANGE_COST_DB", str(tmp_path / "costos_test.sqlite3"))
    monkeypatch.setenv("DR_STRANGE_COST_DEFAULT_TOKENS", "120000")
    monkeypatch.setenv("DR_STRANGE_COST_MAX_TOKENS", "500000")
    monkeypatch.setenv("DR_STRANGE_COST_DAILY_TOKENS", "2000000")
    monkeypatch.setenv("DR_STRANGE_COST_SOFT_ALERT_PCT", "80")
    monkeypatch.setenv("DR_STRANGE_COST_FINAL_RESERVE_PCT", "25")
