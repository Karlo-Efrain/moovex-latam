"""Rastreo de procedencia — de dónde vienen los datos y cómo se transformaron."""
import json
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS provenance (
    id TEXT PRIMARY KEY,
    data_id TEXT NOT NULL,
    source TEXT NOT NULL,
    source_type TEXT,
    transformation TEXT,
    parent_ids TEXT,
    metadata TEXT,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_prov_data ON provenance(data_id);
CREATE INDEX IF NOT EXISTS idx_prov_source ON provenance(source);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def registrar(data_id: str, source: str, source_type: str = "api",
              transformation: str = None, parent_ids: list = None,
              metadata: dict = None) -> dict:
    """Registra la procedencia de un dato."""
    pid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO provenance (id, data_id, source, source_type, transformation, parent_ids, metadata, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (pid, data_id, source, source_type, transformation,
                 json.dumps(parent_ids or []), json.dumps(metadata or {}),
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "provenance_id": pid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def consultar(data_id: str) -> dict:
    """Consulta la cadena de procedencia de un dato."""
    try:
        with _conn() as c:
            rows = c.execute("SELECT * FROM provenance WHERE data_id=? ORDER BY created_at",
                             (data_id,)).fetchall()
        result = []
        for r in rows:
            d = dict(r)
            d["parent_ids"] = json.loads(d["parent_ids"] or "[]")
            d["metadata"] = json.loads(d["metadata"] or "{}")
            result.append(d)
        return {"ok": True, "data_id": data_id, "chain": result, "count": len(result)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def rastrear_origen(data_id: str) -> dict:
    """Rastrea el origen último de un dato (sigue la cadena de parent_ids)."""
    try:
        with _conn() as c:
            row = c.execute("SELECT * FROM provenance WHERE data_id=? ORDER BY created_at LIMIT 1",
                            (data_id,)).fetchone()
        if not row:
            return {"ok": False, "error": f"sin procedencia para {data_id}"}
        return {"ok": True, "origen": row["source"], "source_type": row["source_type"],
                "registrado": row["created_at"]}
    except Exception as e:
        return {"ok": False, "error": str(e)}
