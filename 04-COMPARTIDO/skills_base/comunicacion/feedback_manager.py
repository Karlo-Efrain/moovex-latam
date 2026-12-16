"""Feedback de usuarios — recibir, clasificar, procesar correcciones y evaluaciones."""
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS feedback (
    id TEXT PRIMARY KEY,
    source TEXT NOT NULL,
    target TEXT,
    rating INTEGER,
    category TEXT NOT NULL,
    comment TEXT,
    processed INTEGER DEFAULT 0,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_feedback_category ON feedback(category);
CREATE INDEX IF NOT EXISTS idx_feedback_processed ON feedback(processed);
"""

CATEGORIES = ("bug", "mejora", "queja", "elogio", "pregunta", "otro")

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def recibir(source: str, comment: str, target: str = None, rating: int = None,
            category: str = "otro") -> dict:
    """Registra un feedback. rating: 1-5. category: bug|mejora|queja|elogio|pregunta|otro."""
    if category not in CATEGORIES:
        return {"ok": False, "error": f"categoría inválida: {category}"}
    if rating is not None and (rating < 1 or rating > 5):
        return {"ok": False, "error": f"rating fuera de rango 1-5: {rating}"}
    fid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO feedback (id, source, target, rating, category, comment, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (fid, source, target, rating, category, comment,
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "feedback_id": fid, "category": category}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar(category: str = None, processed: bool = None, limit: int = 100) -> dict:
    q = "SELECT * FROM feedback WHERE 1=1"
    params = []
    if category:
        q += " AND category=?"
        params.append(category)
    if processed is not None:
        q += " AND processed=?"
        params.append(1 if processed else 0)
    q += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "feedback": [dict(r) for r in rows], "total": len(rows)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def marcar_procesado(feedback_id: str) -> dict:
    try:
        with _conn() as c:
            c.execute("UPDATE feedback SET processed=1 WHERE id=?", (feedback_id,))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def resumen() -> dict:
    """Resumen de feedback por categoría y rating promedio."""
    try:
        with _conn() as c:
            por_cat = c.execute("SELECT category, COUNT(*) as n FROM feedback GROUP BY category").fetchall()
            rating = c.execute("SELECT AVG(rating) FROM feedback WHERE rating IS NOT NULL").fetchone()[0]
            total = c.execute("SELECT COUNT(*) FROM feedback").fetchone()[0]
            pendientes = c.execute("SELECT COUNT(*) FROM feedback WHERE processed=0").fetchone()[0]
        return {"ok": True, "total": total, "pendientes": pendientes,
                "por_categoria": {r["category"]: r["n"] for r in por_cat},
                "rating_promedio": round(rating, 2) if rating else None}
    except Exception as e:
        return {"ok": False, "error": str(e)}
