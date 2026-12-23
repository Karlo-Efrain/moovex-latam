"""Memoria de decisiones v1 de DR-STRANGE.

Registra consultas de alto nivel (consultar_llm / ejecutar_skill), tokens,
herramientas y snapshots del bot paper. No modifica las decisiones ni entrena
modelos. La base vive en runtime, no en el repositorio.
"""
from __future__ import annotations

import json
import logging
import os
import sqlite3
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

DEFAULT_DB_PATH = "/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3"
DEFAULT_BOT_STATUS_PATH = "/home/opc/moovex-runtime/data/trading-bot/status.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS decisiones (
    request_id TEXT PRIMARY KEY,
    ts_utc TEXT NOT NULL,
    tipo TEXT NOT NULL,
    skill_id TEXT,
    input_excerpt TEXT,
    output_excerpt TEXT,
    provider TEXT,
    model TEXT,
    prompt_tokens INTEGER NOT NULL DEFAULT 0,
    completion_tokens INTEGER NOT NULL DEFAULT 0,
    total_tokens INTEGER NOT NULL DEFAULT 0,
    rounds INTEGER NOT NULL DEFAULT 1,
    herramientas_json TEXT NOT NULL DEFAULT '[]',
    status TEXT NOT NULL,
    error_code TEXT,
    latency_ms INTEGER
);
CREATE INDEX IF NOT EXISTS ix_decisiones_ts ON decisiones(ts_utc);
CREATE TABLE IF NOT EXISTS feedback_bot (
    last_poll_ms INTEGER PRIMARY KEY,
    captured_at_utc TEXT NOT NULL,
    mode TEXT,
    symbol TEXT,
    equity REAL,
    cash REAL,
    realized_pnl REAL,
    closed_trades INTEGER,
    last_error TEXT,
    open_position_json TEXT
);
"""


def nuevo_request_id() -> str:
    return uuid.uuid4().hex


def ruta_db() -> Path:
    raw = os.environ.get("DR_STRANGE_MEMORY_DB") or DEFAULT_DB_PATH
    return Path(raw).expanduser()


def _ruta_status_bot() -> Path:
    raw = os.environ.get("MOOVEX_BOT_STATUS_PATH") or DEFAULT_BOT_STATUS_PATH
    return Path(raw).expanduser()


def _conectar() -> sqlite3.Connection:
    db = ruta_db()
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db), timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript(SCHEMA)
    return conn


def _excerpt(valor: Any, max_chars: int = 500) -> str:
    if isinstance(valor, str):
        text = valor
    else:
        try:
            text = json.dumps(valor, ensure_ascii=False, sort_keys=True)
        except Exception:
            text = str(valor)
    text = " ".join(text.split())
    return text[:max_chars]


def _entero(valor: Any) -> int:
    try:
        return int(valor or 0)
    except Exception:
        return 0


def _capturar_feedback_bot(conn: sqlite3.Connection) -> bool:
    """Guarda una foto del estado paper si cambió el último polling."""
    try:
        path = _ruta_status_bot()
        if not path.is_file():
            return False
        x = json.loads(path.read_text(encoding="utf-8"))
        last_poll = _entero(x.get("last_poll_ms"))
        if last_poll <= 0:
            return False
        captured = datetime.now(timezone.utc).isoformat()
        conn.execute(
            "INSERT OR IGNORE INTO feedback_bot(last_poll_ms,captured_at_utc,mode,symbol,equity,cash,"
            "realized_pnl,closed_trades,last_error,open_position_json) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (
                last_poll,
                captured,
                x.get("mode"),
                x.get("symbol"),
                x.get("equity"),
                x.get("cash"),
                x.get("realized_pnl"),
                _entero(x.get("closed_trades")),
                x.get("last_error"),
                json.dumps(x.get("open_position"), ensure_ascii=False),
            ),
        )
        conn.commit()
        return True
    except Exception as exc:
        logger.warning("memoria: no se pudo capturar feedback del bot: %s", exc)
        return False


def registrar_invocacion(
    nombre: str,
    params: Dict[str, Any],
    resultado: Dict[str, Any],
    request_id: str,
) -> bool:
    """Persiste una invocación de alto nivel y captura el feedback operativo."""
    try:
        data = resultado.get("data") if isinstance(resultado.get("data"), dict) else {}
        # Un acierto de caché no llama al proveedor ni vuelve a consumir tokens.
        usage = {} if data.get("cache") else (data.get("usage_total") or data.get("usage") or {})
        err = resultado.get("error") or {}
        status = "ok" if resultado.get("status") == "ok" else "error"
        input_text = (
            params.get("pregunta") or params.get("prompt")
            or params.get("entrada") or params.get("datos") or params.get("consulta")
        )
        output_text = data.get("respuesta") or data.get("resultado") or ""
        tools = []
        for item in data.get("herramientas_usadas") or []:
            if isinstance(item, dict):
                tools.append({
                    "herramienta": item.get("herramienta"),
                    "argumentos": item.get("argumentos"),
                    "status": item.get("status"),
                })
        ts = datetime.now(timezone.utc).isoformat()
        with _conectar() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO decisiones(request_id,ts_utc,tipo,skill_id,input_excerpt,"
                "output_excerpt,provider,model,prompt_tokens,completion_tokens,total_tokens,rounds,"
                "herramientas_json,status,error_code,latency_ms) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    request_id,
                    ts,
                    nombre,
                    data.get("skill_id") or params.get("skill_id"),
                    _excerpt(input_text),
                    _excerpt(output_text),
                    data.get("proveedor"),
                    data.get("modelo"),
                    _entero(usage.get("prompt_tokens")),
                    _entero(usage.get("completion_tokens")),
                    _entero(usage.get("total_tokens")),
                    _entero(data.get("rondas_llm") or 1),
                    json.dumps(tools, ensure_ascii=False),
                    status,
                    err.get("code"),
                    _entero(data.get("latencia_ms")),
                ),
            )
            conn.commit()
            _capturar_feedback_bot(conn)
        return True
    except Exception as exc:
        logger.warning("memoria: no se pudo registrar %s: %s", nombre, exc)
        return False


def _fila_a_decision(row: sqlite3.Row) -> Dict[str, Any]:
    item = dict(row)
    try:
        item["herramientas"] = json.loads(item.pop("herramientas_json", "[]") or "[]")
    except Exception:
        item["herramientas"] = []
        item.pop("herramientas_json", None)
    return item


def consultar(
    limite: int = 20,
    tipo: Optional[str] = None,
    request_id: Optional[str] = None,
) -> Dict[str, Any]:
    """Lectura de memoria. Solo devuelve extractos y métricas; no prompts completos."""
    limite = max(1, min(int(limite), 100))
    conn = _conectar()
    try:
        where = []
        args: List[Any] = []
        if tipo:
            where.append("tipo=?")
            args.append(tipo)
        if request_id:
            where.append("request_id=?")
            args.append(request_id)
        sql = "SELECT * FROM decisiones"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY ts_utc DESC LIMIT ?"
        args.append(limite)
        rows = conn.execute(sql, tuple(args)).fetchall()
        decisiones = [_fila_a_decision(r) for r in rows]
        agg = conn.execute(
            "SELECT COUNT(*) AS n, COALESCE(SUM(total_tokens),0) AS tokens, "
            "COALESCE(SUM(CASE WHEN status='ok' THEN 1 ELSE 0 END),0) AS ok_n, "
            "COALESCE(SUM(CASE WHEN status='error' THEN 1 ELSE 0 END),0) AS err_n "
            "FROM decisiones"
        ).fetchone()
        fb_rows = conn.execute(
            "SELECT * FROM feedback_bot ORDER BY last_poll_ms DESC LIMIT 5"
        ).fetchall()
        feedback = []
        for row in fb_rows:
            f = dict(row)
            try:
                f["open_position"] = json.loads(f.pop("open_position_json", "null"))
            except Exception:
                f["open_position"] = None
            feedback.append(f)
        return {
            "memoria_db": str(ruta_db()),
            "total_decisiones": _entero(agg["n"]),
            "decisiones_ok": _entero(agg["ok_n"]),
            "decisiones_error": _entero(agg["err_n"]),
            "tokens_totales_registrados": _entero(agg["tokens"]),
            "decisiones": decisiones,
            "feedback_bot": feedback,
            "total_feedback_snapshots": len(feedback),
            "nota": "Memoria v1: registro de decisiones y snapshot del bot. No es aprendizaje automático, ni evaluación causal, ni recomendación.",
        }
    finally:
        conn.close()
