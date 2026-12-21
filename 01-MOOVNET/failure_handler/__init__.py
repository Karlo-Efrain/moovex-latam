"""Manejo de fallos del pipeline MOOVNET.

Registra errores de etapa y decide si una etapa se puede reintentar.
"""
from __future__ import annotations

import json
import os
import time
import uuid
from pathlib import Path

ROOT = Path("/home/opc/moovex-latam-v3")
DIR = Path(os.environ.get("MOOVNET_FAILURE_DIR",
                          "/home/opc/moovex-runtime/data/failures"))

# Codigos que SI se reintentan (transitorios)
REINTENTABLE = {"timeout", "rate_limit", "server", "connection"}


def registrar(etapa: str, error: dict, job_id: str | None = None) -> dict:
    """Guarda un fallo en JSONL y devuelve el registro."""
    DIR.mkdir(parents=True, exist_ok=True)
    rec = {
        "id": str(uuid.uuid4()),
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime()),
        "job_id": job_id,
        "etapa": etapa,
        "codigo": (error or {}).get("code") or (error or {}).get("codigo"),
        "detalle": (error or {}).get("detail") or (error or {}).get("detalle"),
        "reintentable": _reintentable(error),
    }
    with open(DIR / "failures.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def _reintentable(error: dict) -> bool:
    if not isinstance(error, dict):
        return False
    code = str(error.get("code") or error.get("codigo") or "").lower()
    if error.get("reintentable") is not None:
        return bool(error["reintentable"])
    return any(c in code for c in REINTENTABLE)


def leer(limite: int = 100) -> list[dict]:
    """Lee los ultimos fallos registrados."""
    fp = DIR / "failures.jsonl"
    if not fp.is_file():
        return []
    rows = []
    for linea in fp.read_text(encoding="utf-8").splitlines()[-limite:]:
        try:
            rows.append(json.loads(linea))
        except ValueError:
            continue
    return rows


def debe_reintentar(error: dict, intento: int, max_intentos: int = 3) -> bool:
    """True si el error es transitorio y aun queda margen de reintentos."""
    return _reintentable(error) and intento < max_intentos
