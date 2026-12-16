"""Gestión de contactos — clientes, proveedores, organizaciones."""
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS contacts (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    organization TEXT,
    role TEXT,
    notes TEXT,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_contacts_org ON contacts(organization);
CREATE INDEX IF NOT EXISTS idx_contacts_email ON contacts(email);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def crear_contacto(name: str, email: str = None, phone: str = None,
                   organization: str = None, role: str = None,
                   notes: str = None) -> dict:
    cid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO contacts (id, name, email, phone, organization, role, notes, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (cid, name, email, phone, organization, role, notes,
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "contact_id": cid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def buscar_contactos(query: str) -> dict:
    try:
        with _conn() as c:
            rows = c.execute(
                "SELECT * FROM contacts WHERE name LIKE ? OR email LIKE ? OR organization LIKE ?",
                (f"%{query}%", f"%{query}%", f"%{query}%"),
            ).fetchall()
        return {"ok": True, "contacts": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_contactos(organization: str = None) -> dict:
    q = "SELECT * FROM contacts WHERE 1=1"
    params = []
    if organization:
        q += " AND organization=?"
        params.append(organization)
    q += " ORDER BY name"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "contacts": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}
