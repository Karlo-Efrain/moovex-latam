"""Gestión de fuentes — identificar, clasificar y rastrear fuentes utilizadas."""
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    id TEXT PRIMARY KEY,
    url TEXT,
    title TEXT,
    source_type TEXT NOT NULL,
    reliability REAL DEFAULT 0.5,
    accessed_at TEXT NOT NULL,
    metadata TEXT
);
CREATE INDEX IF NOT EXISTS idx_sources_type ON sources(source_type);
CREATE INDEX IF NOT EXISTS idx_sources_url ON sources(url);
"""

SOURCE_TYPES = ("web", "pdf", "libro", "api", "database", "persona", "otro")

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def registrar(source_type: str, url: str = None, title: str = None,
              reliability: float = 0.5, metadata: dict = None) -> dict:
    """Registra una fuente. reliability: 0.0-1.0."""
    if source_type not in SOURCE_TYPES:
        return {"ok": False, "error": f"source_type inválido. Válidos: {SOURCE_TYPES}"}
    if not 0.0 <= reliability <= 1.0:
        return {"ok": False, "error": f"reliability fuera de rango 0-1: {reliability}"}
    sid = str(uuid.uuid4())
    import json
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO sources (id, url, title, source_type, reliability, accessed_at, metadata) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (sid, url, title, source_type, reliability,
                 datetime.utcnow().isoformat(timespec="seconds"),
                 json.dumps(metadata or {})),
            )
        return {"ok": True, "source_id": sid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def buscar(query: str = None, source_type: str = None,
           min_reliability: float = 0.0) -> dict:
    q = "SELECT * FROM sources WHERE reliability >= ?"
    params = [min_reliability]
    if source_type:
        q += " AND source_type=?"
        params.append(source_type)
    if query:
        q += " AND (title LIKE ? OR url LIKE ?)"
        params.extend([f"%{query}%", f"%{query}%"])
    q += " ORDER BY reliability DESC, accessed_at DESC"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "fuentes": [dict(r) for r in rows], "total": len(rows)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_por_tipo() -> dict:
    try:
        with _conn() as c:
            rows = c.execute("SELECT source_type, COUNT(*) as n FROM sources GROUP BY source_type").fetchall()
        return {"ok": True, "por_tipo": {r["source_type"]: r["n"] for r in rows}}
    except Exception as e:
        return {"ok": False, "error": str(e)}
