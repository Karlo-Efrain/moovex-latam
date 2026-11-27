"""Notificaciones internas — registro en SQLite + envío opcional a Telegram/email."""
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS notifications (
    id TEXT PRIMARY KEY,
    channel TEXT NOT NULL,
    recipient TEXT,
    subject TEXT,
    body TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL,
    sent_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_notif_status ON notifications(status);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def crear_notificacion(channel: str, body: str, recipient: str = None,
                       subject: str = None) -> dict:
    """channel: telegram|email|internal."""
    nid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO notifications (id, channel, recipient, subject, body, status, created_at) "
                "VALUES (?, ?, ?, ?, ?, 'pending', ?)",
                (nid, channel, recipient, subject, body,
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "notification_id": nid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_notificaciones(status: str = None) -> dict:
    q = "SELECT * FROM notifications WHERE 1=1"
    params = []
    if status:
        q += " AND status=?"
        params.append(status)
    q += " ORDER BY created_at DESC"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "notifications": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def marcar_enviada(notification_id: str) -> dict:
    try:
        with _conn() as c:
            c.execute(
                "UPDATE notifications SET status='sent', sent_at=? WHERE id=?",
                (datetime.utcnow().isoformat(timespec="seconds"), notification_id),
            )
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}
