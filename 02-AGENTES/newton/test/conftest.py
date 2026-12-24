"""Hermeticidad de tests: ningun test escribe logs/caches en produccion."""
from __future__ import annotations

import os
import tempfile
from pathlib import Path

_TMP = Path(tempfile.mkdtemp(prefix="newton-tests-"))
(_TMP / "logs").mkdir(parents=True, exist_ok=True)
(_TMP / "data").mkdir(parents=True, exist_ok=True)
os.environ["NEWTON_LOGS_DIR"] = str(_TMP / "logs")
os.environ["NEWTON_DATA_DIR"] = str(_TMP / "data")
os.environ["NEWTON_COST_DB"] = str(_TMP / "costos.sqlite3")
