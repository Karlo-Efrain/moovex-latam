"""Gestión de aprendizaje — mejoras controladas desde resultados y feedback."""
import json
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS lessons (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    lesson TEXT NOT NULL,
    evidence TEXT,
    confidence REAL DEFAULT 0.5,
    applied_count INTEGER DEFAULT 0,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_lessons_category ON lessons(category);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def extraer_leccion(job_id: str, exito: bool, contexto: dict = None) -> dict:
    """Extrae una lección de un job completado. No la guarda aún."""
    if exito:
        leccion = f"Job {job_id} completado con éxito"
        categoria = "success"
    else:
        leccion = f"Job {job_id} falló"
        categoria = "failure"
    if contexto:
        if "error" in contexto:
            leccion += f" — error: {contexto['error'].get('code', 'desconocido')}"
        if "modelo" in contexto:
            leccion += f" — modelo: {contexto['modelo']}"
    return {"ok": True, "categoria": categoria, "leccion": leccion,
            "confianza": 0.5 if not contexto else 0.7}

def guardar_leccion(categoria: str, leccion: str, evidencia: str = None,
                    confianza: float = 0.5) -> dict:
    """Guarda una lección aprendida."""
    lid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO lessons (id, category, lesson, evidence, confidence, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (lid, categoria, leccion, evidencia, confianza,
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "lesson_id": lid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_lecciones(categoria: str = None, min_confianza: float = 0.0) -> dict:
    q = "SELECT * FROM lessons WHERE confidence >= ?"
    params = [min_confianza]
    if categoria:
        q += " AND category=?"
        params.append(categoria)
    q += " ORDER BY confidence DESC, created_at DESC"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "lecciones": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def aplicar_leccion(lesson_id: str) -> dict:
    """Incrementa el contador de aplicaciones de una lección."""
    try:
        with _conn() as c:
            c.execute("UPDATE lessons SET applied_count = applied_count + 1 WHERE id=?", (lesson_id,))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def resumen_aprendizaje() -> dict:
    """Resumen de lecciones por categoría y confianza."""
    try:
        with _conn() as c:
            total = c.execute("SELECT COUNT(*) FROM lessons").fetchone()[0]
            por_cat = c.execute("SELECT category, COUNT(*) as n FROM lessons GROUP BY category").fetchall()
            alta_conf = c.execute("SELECT COUNT(*) FROM lessons WHERE confidence >= 0.7").fetchone()[0]
        return {"ok": True, "total": total,
                "por_categoria": {r["category"]: r["n"] for r in por_cat},
                "alta_confianza": alta_conf}
    except Exception as e:
        return {"ok": False, "error": str(e)}
