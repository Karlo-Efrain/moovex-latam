"""Registro JSONL de eventos forenses de SHERLOCK (solo su propio runtime)."""
from __future__ import annotations

import json
import threading
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
LOGS = BASE / "logs"
LOGS.mkdir(parents=True, exist_ok=True)
_LOCK = threading.Lock()


def registrar(tipo: str, data: dict, archivo: str = "eventos") -> None:
    linea = {"ts_utc": datetime.now(timezone.utc).isoformat(),
             "tipo": tipo, "data": data}
    ruta = LOGS / ("%s.jsonl" % archivo)
    with _LOCK:
        with ruta.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(linea, ensure_ascii=False) + "\n")
