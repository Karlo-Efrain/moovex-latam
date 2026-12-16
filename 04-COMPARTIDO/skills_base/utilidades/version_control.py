"""Control de versiones — snapshots de archivos, configuración, resultados."""
import hashlib
import os
import shutil
import sqlite3
import uuid
from datetime import datetime

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/workspace/db/skills.sqlite"
SNAPSHOT_DIR = "/home/opc/moovex-latam-v3/09-DATA/workspace/snapshots"

SCHEMA = """
CREATE TABLE IF NOT EXISTS versions (
    id TEXT PRIMARY KEY,
    artifact_path TEXT NOT NULL,
    hash TEXT NOT NULL,
    size_bytes INTEGER,
    snapshot_path TEXT,
    note TEXT,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_versions_artifact ON versions(artifact_path);
"""

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)
    with sqlite3.connect(DB_PATH) as c:
        c.executescript(SCHEMA)

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def _hash_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def snapshot(artifact_path: str, note: str = None) -> dict:
    """Guarda una copia de un archivo con hash y metadata."""
    if not os.path.exists(artifact_path):
        return {"ok": False, "error": f"no existe: {artifact_path}"}
    try:
        h = _hash_file(artifact_path)
        size = os.path.getsize(artifact_path)
        vid = str(uuid.uuid4())
        ext = os.path.splitext(artifact_path)[1]
        snap_name = f"{vid}{ext}"
        snap_path = os.path.join(SNAPSHOT_DIR, snap_name)
        shutil.copy2(artifact_path, snap_path)
        with _conn() as c:
            c.execute(
                "INSERT INTO versions (id, artifact_path, hash, size_bytes, snapshot_path, note, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (vid, artifact_path, h, size, snap_path, note,
                 datetime.utcnow().isoformat(timespec="seconds")),
            )
        return {"ok": True, "version_id": vid, "hash": h, "snapshot": snap_path}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_versiones(artifact_path: str = None) -> dict:
    q = "SELECT * FROM versions WHERE 1=1"
    params = []
    if artifact_path:
        q += " AND artifact_path=?"
        params.append(artifact_path)
    q += " ORDER BY created_at DESC"
    try:
        with _conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "versions": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def restaurar(version_id: str, destino: str = None) -> dict:
    """Restaura un snapshot a su ruta original (o destino)."""
    try:
        with _conn() as c:
            row = c.execute("SELECT * FROM versions WHERE id=?", (version_id,)).fetchone()
        if not row:
            return {"ok": False, "error": f"versión no encontrada: {version_id}"}
        destino = destino or row["artifact_path"]
        shutil.copy2(row["snapshot_path"], destino)
        return {"ok": True, "restaurado_a": destino, "hash": row["hash"]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def verificar_integridad(artifact_path: str) -> dict:
    """Verifica que el hash actual del archivo coincida con la última versión."""
    if not os.path.exists(artifact_path):
        return {"ok": False, "error": f"no existe: {artifact_path}"}
    try:
        h_actual = _hash_file(artifact_path)
        with _conn() as c:
            row = c.execute(
                "SELECT hash FROM versions WHERE artifact_path=? ORDER BY created_at DESC LIMIT 1",
                (artifact_path,),
            ).fetchone()
        if not row:
            return {"ok": True, "hash": h_actual, "versionado": False}
        return {"ok": True, "hash_actual": h_actual, "hash_versionado": row["hash"],
                "match": h_actual == row["hash"]}
    except Exception as e:
        return {"ok": False, "error": str(e)}
