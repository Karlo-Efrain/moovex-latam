"""Transferencia de conocimiento entre agentes — sin perder contexto esencial."""
import json
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS transfers (
    id TEXT PRIMARY KEY,
    from_agent TEXT NOT NULL,
    to_agent TEXT NOT NULL,
    job_id TEXT,
    summary TEXT,
    context TEXT,
    artifacts TEXT,
    status TEXT DEFAULT 'pending',
    created_at TEXT NOT NULL,
    received_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_transfers_to ON transfers(to_agent);
CREATE INDEX IF NOT EXISTS idx_transfers_status ON transfers(status);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def enviar(from_agent: str, to_agent: str, summary: str,
           job_id: str = None, context: dict = None, artifacts: list = None) -> dict:
    """Envía un paquete de conocimiento de un agente a otro."""
    tid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO transfers (id, from_agent, to_agent, job_id, summary, context, artifacts, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (tid, from_agent, to_agent, job_id, summary,
                 json.dumps(context or {}), json.dumps(artifacts or []),
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "transfer_id": tid, "to_agent": to_agent}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def recibir_pendientes(to_agent: str) -> dict:
    """Lista las transferencias pendientes para un agente."""
    try:
        with _conn() as c:
            rows = c.execute(
                "SELECT * FROM transfers WHERE to_agent=? AND status='pending' ORDER BY created_at",
                (to_agent,),
            ).fetchall()
        result = []
        for r in rows:
            d = dict(r)
            d["context"] = json.loads(d["context"] or "{}")
            d["artifacts"] = json.loads(d["artifacts"] or "[]")
            result.append(d)
        return {"ok": True, "transferencias": result, "total": len(result)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def confirmar(transfer_id: str) -> dict:
    try:
        with _conn() as c:
            c.execute("UPDATE transfers SET status='received', received_at=? WHERE id=?",
                      (datetime.utcnow().isoformat(timespec="seconds"), transfer_id))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def historial(job_id: str = None, limit: int = 50) -> dict:
    q = "SELECT * FROM transfers WHERE 1=1"
    params = []
    if job_id:
        q += " AND job_id=?"
        params.append(job_id)
    q += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "historial": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}
