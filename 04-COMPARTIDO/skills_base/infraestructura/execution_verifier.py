"""Verificación de ejecución — comprobar que una acción realmente ocurrió."""
import hashlib
import os
import time
import urllib.request
import json

def verificar_archivo(path: str, hash_esperado: str = None) -> dict:
    """Verifica que un archivo exista y (opcionalmente) coincida con un hash."""
    if not os.path.exists(path):
        return {"ok": False, "error": f"archivo no existe: {path}"}
    size = os.path.getsize(path)
    if hash_esperado:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        actual = h.hexdigest()
        return {"ok": actual == hash_esperado, "hash_actual": actual,
                "hash_esperado": hash_esperado, "size_bytes": size}
    return {"ok": True, "size_bytes": size, "existe": True}

def verificar_endpoint(url: str, timeout: int = 5, metodo: str = "GET") -> dict:
    """Verifica que un endpoint HTTP responda."""
    try:
        req = urllib.request.Request(url, method=metodo)
        t0 = time.time()
        with urllib.request.urlopen(req, timeout=timeout) as r:
            latency = int((time.time() - t0) * 1000)
            body = r.read()[:200]
            return {"ok": True, "status": r.status, "latency_ms": latency,
                    "body_preview": body.decode("utf-8", errors="replace")}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def verificar_registro_db(db_path: str, tabla: str, condicion: str) -> dict:
    """Verifica que exista al menos un registro en una tabla SQLite."""
    if not os.path.exists(db_path):
        return {"ok": False, "error": f"DB no existe: {db_path}"}
    try:
        import sqlite3
        with sqlite3.connect(db_path) as c:
            cur = c.execute(f"SELECT COUNT(*) FROM {tabla} WHERE {condicion}")
            count = cur.fetchone()[0]
        return {"ok": count > 0, "count": count, "tabla": tabla, "condicion": condicion}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def verificar_paso(resultado: dict, esperado_ok: bool = True) -> dict:
    """Verifica que el resultado de un paso tenga ok=True (o False si se espera error)."""
    if not isinstance(resultado, dict):
        return {"ok": False, "error": "resultado no es dict"}
    tiene_ok = "ok" in resultado
    if not tiene_ok:
        return {"ok": False, "error": "resultado sin campo 'ok'"}
    cumple = resultado["ok"] == esperado_ok
    return {"ok": cumple, "esperado": esperado_ok, "obtenido": resultado["ok"]}
