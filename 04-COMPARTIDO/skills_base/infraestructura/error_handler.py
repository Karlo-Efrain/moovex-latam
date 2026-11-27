"""Manejo de errores — detectar, clasificar, recuperar, comunicar."""
import json
import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS errors (
    id TEXT PRIMARY KEY,
    code TEXT NOT NULL,
    message TEXT NOT NULL,
    context TEXT,
    severity TEXT DEFAULT 'medium',
    resolved INTEGER DEFAULT 0,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_errors_code ON errors(code);
"""

# Clasificación por código
ERROR_CODES = {
    "E_BAD_REQUEST":    {"severity": "low",    "retriable": False, "recovery": "corregir_input"},
    "E_UNAUTHORIZED":   {"severity": "high",   "retriable": False, "recovery": "escalar_seguridad"},
    "E_TIMEOUT":        {"severity": "medium", "retriable": True,  "recovery": "reintentar_con_backoff"},
    "E_AGENT_DOWN":     {"severity": "medium", "retriable": True,  "recovery": "fallback_agente"},
    "E_QUALITY_GATE":   {"severity": "medium", "retriable": True,  "recovery": "reintentar_o_escalar"},
    "E_RATE_LIMIT":     {"severity": "low",    "retriable": True,  "recovery": "esperar_y_reintentar"},
    "E_INTERNAL":       {"severity": "high",   "retriable": False, "recovery": "escalar_humano"},
    "E_LLM_REFUSAL":    {"severity": "medium", "retriable": False, "recovery": "reformular_prompt"},
    "E_JSON_INVALID":   {"severity": "low",    "retriable": True,  "recovery": "reintentar_con_json_mode"},
    "E_NOT_FOUND":      {"severity": "low",    "retriable": False, "recovery": "verificar_recurso"},
}

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def clasificar(code: str) -> dict:
    """Clasifica un código de error. Devuelve severidad, si es retriable, y recuperación."""
    info = ERROR_CODES.get(code)
    if not info:
        return {"ok": False, "error": f"código desconocido: {code}. Conocidos: {list(ERROR_CODES.keys())}"}
    return {"ok": True, "code": code, **info}

def registrar(code: str, message: str, context: dict = None) -> dict:
    """Registra un error en SQLite."""
    info = clasificar(code)
    if not info["ok"]:
        info = {"severity": "medium", "retriable": False, "recovery": "escalar_humano"}
    eid = str(uuid.uuid4())
    try:
        with _conn() as c:
            c.execute(
                "INSERT INTO errors (id, code, message, context, severity, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (eid, code, message, json.dumps(context or {}),
                 info.get("severity", "medium"),
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "error_id": eid, **info}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_errores(code: str = None, resolved: bool = None) -> dict:
    q = "SELECT * FROM errors WHERE 1=1"
    params = []
    if code:
        q += " AND code=?"
        params.append(code)
    if resolved is not None:
        q += " AND resolved=?"
        params.append(1 if resolved else 0)
    q += " ORDER BY created_at DESC"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "errors": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def marcar_resuelto(error_id: str) -> dict:
    try:
        with _conn() as c:
            c.execute("UPDATE errors SET resolved=1 WHERE id=?", (error_id,))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def recuperar(code: str, intentos: int = 0) -> dict:
    """Sugiere una estrategia de recuperación según el código y los intentos previos."""
    info = clasificar(code)
    if not info["ok"]:
        return info
    if not info["retriable"]:
        return {"ok": True, "accion": info["recovery"], "puede_reintentar": False,
                "razon": "no retriable"}
    if intentos >= 3:
        return {"ok": True, "accion": "escalar_humano", "puede_reintentar": False,
                "razon": "límite de reintentos alcanzado"}
    return {"ok": True, "accion": info["recovery"], "puede_reintentar": True,
            "intentos_restantes": 3 - intentos}
