"""Poderes de N.E.O.H. — MOOVEX LATAM v3."""

import json
import os
import sys
import time
from datetime import datetime

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil
import logutil
import llm_client

PODERES_ASIGNADOS = [
    "poder_salud_cerebros", "poder_leer_archivo",
    "poder_memoria", "poder_crear_archivo",
"poder_sdd_pipeline", ]


def _ok(poder, data):
    return {"status": "ok", "poder": poder, "data": data}


def _error(poder, code, detail):
    return {"status": "error", "poder": poder, "error": {"code": code, "detail": detail}}


def _generar_embedding(texto):
    """Genera embedding de 768 dim con nomic-embed-text (Ollama)."""
    try:
        resp, err = httputil.post_json(
            "http://127.0.0.1:11434/api/embeddings",
            {"model": "nomic-embed-text", "prompt": texto},
            timeout=30,
        )
        if err:
            return None, err
        return resp.get("embedding"), None
    except Exception as e:
        return None, {"code": "E_EMBEDDING", "detail": str(e)}


def poder_memoria(params: dict) -> dict:
    """Poder 3: Guarda y consulta hechos en memoria compartida (pgvector)."""
    import psycopg2
    accion = params.get("accion") if isinstance(params, dict) else None
    if accion not in ("guardar", "consultar"):
        return _error("poder_memoria", "E_BAD_REQUEST", "accion debe ser 'guardar' o 'consultar'")
    try:
        conn = psycopg2.connect(
            host=os.environ.get("PGHOST", "127.0.0.1"),
            port=os.environ.get("PGPORT", "5432"),
            dbname=os.environ.get("PGDATABASE", "moovex"),
            user=os.environ.get("PGUSER", "moovex"),
            password=os.environ.get("PGPASSWORD", ""),
        )
        cur = conn.cursor()
        if accion == "guardar":
            texto = params.get("texto", "")
            if not texto:
                cur.close(); conn.close()
                return _error("poder_memoria", "E_BAD_REQUEST", "falta 'texto' para guardar")
            emb, err = _generar_embedding(texto)
            if err:
                cur.close(); conn.close()
                return _error("poder_memoria", "E_EMBEDDING", str(err))
            import uuid as _uuid
            doc_id = str(_uuid.uuid4())
            chunk_id = str(_uuid.uuid4())
            file_id = "memoria-" + doc_id
            filename = "memoria-" + datetime.utcnow().strftime("%Y%m%d%H%M%S") + ".txt"
            cur.execute(
                "INSERT INTO documents (id, file_id, filename, mime, metadata) "
                "VALUES (%s, %s, %s, %s, %s)",
                (doc_id, file_id, filename, "text/plain",
                 json.dumps({"tipo": "memoria", "agente": "neoh"})),
            )
            cur.execute(
                "INSERT INTO chunks (id, document_id, chunk_index, content, token_count) "
                "VALUES (%s, %s, %s, %s, %s)",
                (chunk_id, doc_id, 0, texto, len(texto.split())),
            )
            cur.execute(
                "INSERT INTO chunk_embeddings (chunk_id, embedding, model) "
                "VALUES (%s, %s, %s)",
                (chunk_id, emb, "nomic-embed-text"),
            )
            conn.commit()
            cur.close(); conn.close()
            return _ok("poder_memoria", {"id": doc_id, "chunk_id": chunk_id})
        else:
            query = params.get("query", "")
            if not query:
                cur.close(); conn.close()
                return _error("poder_memoria", "E_BAD_REQUEST", "falta 'query' para consultar")
            limite = int(params.get("limite", 5))
            emb, err = _generar_embedding(query)
            if err:
                cur.close(); conn.close()
                return _error("poder_memoria", "E_EMBEDDING", str(err))
            cur.execute(
                "SELECT c.content, 1 - (e.embedding <=> %s::vector) AS similitud "
                "FROM chunk_embeddings e JOIN chunks c ON c.id = e.chunk_id "
                "ORDER BY e.embedding <=> %s::vector LIMIT %s",
                (emb, emb, limite),
            )
            filas = cur.fetchall()
            cur.close(); conn.close()
            return _ok("poder_memoria", {
                "query": query,
                "resultados": [{"content": f[0], "similitud": round(float(f[1]), 4)} for f in filas],
            })
    except Exception as e:
        return _error("poder_memoria", "E_DB", str(e))


def _generar_embedding(texto):
    """Genera embedding de 768 dim con nomic-embed-text (Ollama)."""
    try:
        resp, err = httputil.post_json(
            "http://127.0.0.1:11434/api/embeddings",
            {"model": "nomic-embed-text", "prompt": texto},
            timeout=30,
        )
        if err:
            return None, err
        return resp.get("embedding"), None
    except Exception as e:
        return None, {"code": "E_EMBEDDING", "detail": str(e)}


def poder_salud_cerebros(params: dict) -> dict:
    """Poder 1: Ping /health a :5100-:5104, Ollama y nginx."""
    timeout = params.get("timeout", 3) if isinstance(params, dict) else 3
    servicios = [
        ("moovnet", "http://127.0.0.1:5100/health"),
        ("orbie", "http://127.0.0.1:5101/health"),
        ("arieh", "http://127.0.0.1:5102/health"),
        ("sasha", "http://127.0.0.1:5103/health"),
        ("neoh", "http://127.0.0.1:5104/health"),
        ("ollama", "http://127.0.0.1:11434/api/tags"),
        ("nginx", "http://127.0.0.1:8083/"),
    ]
    resultados = []
    for nombre, url in servicios:
        t0 = time.time()
        try:
            import urllib.request
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                latencia = round((time.time() - t0) * 1000, 2)
                resultados.append({"servicio": nombre, "vivo": True, "status_http": resp.status, "latencia_ms": latencia})
        except Exception as e:
            latencia = round((time.time() - t0) * 1000, 2)
            resultados.append({"servicio": nombre, "vivo": False, "error": str(e), "latencia_ms": latencia})
    vivos = sum(1 for r in resultados if r["vivo"])
    return _ok("poder_salud_cerebros", {"total": len(servicios), "vivos": vivos, "caidos": len(servicios) - vivos, "servicios": resultados})


def poder_leer_archivo(params: dict) -> dict:
    """Poder 11: Leer un archivo de texto del proyecto."""
    logger = logutil.get_logger("neoh")
    try:
        if not isinstance(params, dict):
            return _error("poder_leer_archivo", "E_INVALID", "params debe ser dict")
        ruta = params.get("ruta", "")
        if not ruta:
            return _error("poder_leer_archivo", "E_INVALID", "falta 'ruta'")
        max_bytes = params.get("max_bytes", 200000)
        if not isinstance(max_bytes, int) or max_bytes < 1 or max_bytes > 2000000:
            return _error("poder_leer_archivo", "E_INVALID", "max_bytes fuera de rango (1-2000000)")
        base = "/home/opc/moovex-latam-v3"
        ruta_abs = os.path.realpath(os.path.join(base, ruta))
        if not ruta_abs.startswith(base + os.sep) and ruta_abs != base:
            return _error("poder_leer_archivo", "E_FORBIDDEN", "ruta fuera del proyecto")
        if not os.path.isfile(ruta_abs):
            return _error("poder_leer_archivo", "E_NOTFOUND", f"no existe: {ruta}")
        with open(ruta_abs, "rb") as f:
            contenido = f.read(max_bytes)
        texto = contenido.decode("utf-8", errors="replace")
        logger.info(f"poder_leer_archivo: {ruta_abs} ({len(contenido)} B)")
        return _ok("poder_leer_archivo", {
            "ruta": ruta_abs,
            "bytes_leidos": len(contenido),
            "contenido": texto,
        })
    except Exception as e:
        logger.error(f"poder_leer_archivo: {e}")
        return _error("poder_leer_archivo", "E_INTERNAL", str(e))


def poder_crear_archivo(params: dict) -> dict:
    """Poder 12: Crear o sobrescribir un archivo de texto en el proyecto."""
    logger = logutil.get_logger("neoh")
    try:
        if not isinstance(params, dict):
            return _error("poder_crear_archivo", "E_INVALID", "params debe ser dict")
        ruta = params.get("ruta", "")
        contenido = params.get("contenido", None)
        modo = params.get("modo", "w")
        if not ruta:
            return _error("poder_crear_archivo", "E_INVALID", "falta 'ruta'")
        if contenido is None:
            return _error("poder_crear_archivo", "E_INVALID", "falta 'contenido'")
        if modo not in ("w", "a"):
            return _error("poder_crear_archivo", "E_INVALID", "modo debe ser 'w' o 'a'")
        if not isinstance(contenido, str):
            return _error("poder_crear_archivo", "E_INVALID", "contenido debe ser str")
        if len(contenido) > 1000000:
            return _error("poder_crear_archivo", "E_INVALID", "contenido > 1 MB")
        base = "/home/opc/moovex-latam-v3"
        ruta_abs = os.path.realpath(os.path.join(base, ruta))
        if not ruta_abs.startswith(base + os.sep) and ruta_abs != base:
            return _error("poder_crear_archivo", "E_FORBIDDEN", "ruta fuera del proyecto")
        os.makedirs(os.path.dirname(ruta_abs), exist_ok=True)
        with open(ruta_abs, modo, encoding="utf-8") as f:
            f.write(contenido)
        bytes_escritos = len(contenido.encode("utf-8"))
        logger.info(f"poder_crear_archivo: {ruta_abs} ({bytes_escritos} B, modo={modo})")
        return _ok("poder_crear_archivo", {
            "ruta": ruta_abs,
            "bytes_escritos": bytes_escritos,
            "modo": modo,
        })
    except Exception as e:
        logger.error(f"poder_crear_archivo: {e}")
        return _error("poder_crear_archivo", "E_INTERNAL", str(e))


def poder_sdd_pipeline(params: dict) -> dict:
    """Poder compartido: pipeline SDD (delegado a 04-COMPARTIDO/lib/sdd/pipeline.py)."""
    try:
        import sys
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        from sdd import pipeline
        return pipeline.run(params, cerebro="neoh")
    except Exception as e:
        return _error("poder_sdd_pipeline", "E_INTERNAL", str(e))
