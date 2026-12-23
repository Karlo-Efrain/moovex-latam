"""Expediente forense persistente de SHERLOCK.

Solo escribe en su propio runtime SQLite. Las evidencias se hashean para
verificar integridad; este módulo no toca archivos ni servicios de terceros.
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

RUTA_DEFAULT = "/home/opc/moovex-runtime/data/sherlock-holmes/expedientes.sqlite3"
SCHEMA = """
CREATE TABLE IF NOT EXISTS casos (
 id TEXT PRIMARY KEY, creado_en TEXT NOT NULL, actualizado_en TEXT NOT NULL,
 titulo TEXT NOT NULL, objetivo TEXT NOT NULL, alcance TEXT, solicitante TEXT,
 estado TEXT NOT NULL DEFAULT 'abierto', severidad TEXT, confianza REAL,
 resumen TEXT
);
CREATE TABLE IF NOT EXISTS evidencias (
 id INTEGER PRIMARY KEY AUTOINCREMENT, caso_id TEXT NOT NULL,
 ts_utc TEXT NOT NULL, ts_evento TEXT, fuente TEXT NOT NULL, tipo TEXT,
 contenido TEXT NOT NULL, sha256 TEXT NOT NULL, referencia TEXT,
 FOREIGN KEY(caso_id) REFERENCES casos(id)
);
CREATE TABLE IF NOT EXISTS hallazgos (
 id INTEGER PRIMARY KEY AUTOINCREMENT, caso_id TEXT NOT NULL, ts_utc TEXT NOT NULL,
 categoria TEXT, severidad TEXT, afirmacion TEXT NOT NULL, estado TEXT NOT NULL,
 evidencia_ids TEXT
);
CREATE TABLE IF NOT EXISTS informes (
 id INTEGER PRIMARY KEY AUTOINCREMENT, caso_id TEXT NOT NULL, ts_utc TEXT NOT NULL,
 funcion_id TEXT, funcion TEXT, proveedor TEXT, modelo TEXT,
 contenido TEXT NOT NULL, usage_json TEXT
);
CREATE TABLE IF NOT EXISTS linea_tiempo (
 id INTEGER PRIMARY KEY AUTOINCREMENT, caso_id TEXT NOT NULL, ts_evento TEXT NOT NULL,
 fuente TEXT, evento TEXT NOT NULL, referencia TEXT
);
"""


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def ruta_db() -> Path:
    return Path(os.environ.get("SHERLOCK_DB", RUTA_DEFAULT))


def _conectar() -> sqlite3.Connection:
    ruta = ruta_db()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(ruta))
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def _nuevo_id(prefijo: str) -> str:
    return "%s-%s-%s" % (prefijo, datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S"),
                         secrets.token_hex(3))


def nuevo_caso(titulo: str, objetivo: str, alcance: str = "",
               solicitante: str = "externo") -> Dict[str, Any]:
    if not str(titulo or "").strip() or not str(objetivo or "").strip():
        raise ValueError("titulo y objetivo son obligatorios")
    cid = _nuevo_id("SHR-CASE")
    ts = _ahora()
    conn = _conectar()
    try:
        conn.execute("INSERT INTO casos(id,creado_en,actualizado_en,titulo,objetivo,"
                     "alcance,solicitante,estado) VALUES(?,?,?,?,?,?,?,?)",
                     (cid, ts, ts, titulo.strip(), objetivo.strip(), alcance or "",
                      solicitante or "externo", "abierto"))
        conn.execute("INSERT INTO linea_tiempo(caso_id,ts_evento,fuente,evento,referencia) "
                     "VALUES(?,?,?,?,?)", (cid, ts, "sherlock", "Caso abierto", "apertura"))
        conn.commit()
    finally:
        conn.close()
    return {"caso_id": cid, "creado_en": ts, "estado": "abierto", "titulo": titulo.strip()}


def agregar_evidencia(caso_id: str, fuente: str, contenido: Any,
                      tipo: str = "observacion", ts_evento: str | None = None,
                      referencia: str | None = None) -> Dict[str, Any]:
    if isinstance(contenido, str):
        texto = contenido
    else:
        texto = json.dumps(contenido, ensure_ascii=False, sort_keys=True)
    digest = hashlib.sha256(texto.encode("utf-8")).hexdigest()
    ts = _ahora()
    conn = _conectar()
    try:
        if not conn.execute("SELECT 1 FROM casos WHERE id=?", (caso_id,)).fetchone():
            raise ValueError("caso inexistente: %s" % caso_id)
        cur = conn.execute(
            "INSERT INTO evidencias(caso_id,ts_utc,ts_evento,fuente,tipo,contenido,"
            "sha256,referencia) VALUES(?,?,?,?,?,?,?,?)",
            (caso_id, ts, ts_evento, fuente, tipo, texto, digest, referencia))
        eid = cur.lastrowid
        conn.execute("UPDATE casos SET actualizado_en=? WHERE id=?", (ts, caso_id))
        conn.execute("INSERT INTO linea_tiempo(caso_id,ts_evento,fuente,evento,referencia) "
                     "VALUES(?,?,?,?,?)", (caso_id, ts_evento or ts, fuente,
                                             "Evidencia registrada", "EVI-%s" % eid))
        conn.commit()
    finally:
        conn.close()
    return {"evidencia_id": "EVI-%s" % eid, "caso_id": caso_id, "sha256": digest,
            "fuente": fuente, "tipo": tipo, "ts_utc": ts}


def registrar_informe(caso_id: str, funcion_id: str, funcion: str,
                      proveedor: str | None, modelo: str | None,
                      contenido: str, usage: dict | None = None) -> Dict[str, Any]:
    ts = _ahora()
    conn = _conectar()
    try:
        cur = conn.execute(
            "INSERT INTO informes(caso_id,ts_utc,funcion_id,funcion,proveedor,modelo,"
            "contenido,usage_json) VALUES(?,?,?,?,?,?,?,?)",
            (caso_id, ts, funcion_id, funcion, proveedor, modelo, contenido,
             json.dumps(usage or {}, ensure_ascii=False)))
        rid = cur.lastrowid
        conn.execute("UPDATE casos SET actualizado_en=? WHERE id=?", (ts, caso_id))
        conn.execute("INSERT INTO linea_tiempo(caso_id,ts_evento,fuente,evento,referencia) "
                     "VALUES(?,?,?,?,?)", (caso_id, ts, "sherlock",
                                             "Informe generado (%s)" % funcion_id, "INF-%s" % rid))
        conn.commit()
    finally:
        conn.close()
    return {"informe_id": "INF-%s" % rid, "caso_id": caso_id, "ts_utc": ts}


def listar_casos(limite: int = 20) -> List[Dict[str, Any]]:
    limite = max(1, min(int(limite), 100))
    conn = _conectar()
    try:
        rows = conn.execute("SELECT * FROM casos ORDER BY actualizado_en DESC LIMIT ?",
                            (limite,)).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def obtener_caso(caso_id: str, limite: int = 100) -> Dict[str, Any] | None:
    conn = _conectar()
    try:
        c = conn.execute("SELECT * FROM casos WHERE id=?", (caso_id,)).fetchone()
        if not c:
            return None
        ev = [dict(r) for r in conn.execute(
            "SELECT id,ts_utc,ts_evento,fuente,tipo,contenido,sha256,referencia "
            "FROM evidencias WHERE caso_id=? ORDER BY id LIMIT ?", (caso_id, limite)).fetchall()]
        inf = [dict(r) for r in conn.execute(
            "SELECT id,ts_utc,funcion_id,funcion,proveedor,modelo,contenido,usage_json "
            "FROM informes WHERE caso_id=? ORDER BY id LIMIT ?", (caso_id, limite)).fetchall()]
        tl = [dict(r) for r in conn.execute(
            "SELECT ts_evento,fuente,evento,referencia FROM linea_tiempo "
            "WHERE caso_id=? ORDER BY id LIMIT ?", (caso_id, limite)).fetchall()]
        for e in ev:
            e["evidencia_id"] = "EVI-%s" % e["id"]
            e["intacta"] = hashlib.sha256(e["contenido"].encode("utf-8")).hexdigest() == e["sha256"]
        return {"caso": dict(c), "evidencias": ev, "informes": inf, "linea_tiempo": tl}
    finally:
        conn.close()


def metricas() -> Dict[str, Any]:
    conn = _conectar()
    try:
        out = {}
        for t in ("casos", "evidencias", "hallazgos", "informes", "linea_tiempo"):
            out[t] = conn.execute("SELECT COUNT(*) FROM " + t).fetchone()[0]
        out["db"] = str(ruta_db())
        return out
    finally:
        conn.close()
