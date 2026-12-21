"""Auditoria local de eventos del bus/pipeline (JSONL).

El bus ya usa logutil (''audit'' channel). Este modulo es el registro
estructurado por evento para trazabilidad y consulta rapida.
"""
from __future__ import annotations

import json
import os
import time
import uuid
from pathlib import Path

DIR = Path(os.environ.get("MOOVNET_AUDIT_DIR",
                          "/home/opc/moovex-runtime/logs/audit_events"))


def registrar(evento: str, datos: dict | None = None,
              actor: str = "moovnet") -> dict:
    """Guarda un evento en el JSONL de auditoria."""
    DIR.mkdir(parents=True, exist_ok=True)
    rec = {
        "id": str(uuid.uuid4()),
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime()),
        "evento": evento,
        "actor": actor,
        "datos": datos or {},
    }
    with open(DIR / "events.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def leer(limite: int = 200, evento: str | None = None) -> list[dict]:
    """Lee los ultimos eventos (opcional filtrar por `evento`)."""
    fp = DIR / "events.jsonl"
    if not fp.is_file():
        return []
    out = []
    for linea in fp.read_text(encoding="utf-8").splitlines()[-limite:]:
        try:
            rec = json.loads(linea)
        except ValueError:
            continue
        if evento and rec.get("evento") != evento:
            continue
        out.append(rec)
    return out
