"""Poderes de S.A.S.H.A. — MOOVEX LATAM v3."""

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
    "poder_memoria",
    "poder_buscar", "poder_leer_archivo", "poder_crear_archivo",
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
                 json.dumps({"tipo": "memoria", "agente": "sasha"})),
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


RUTAS_DEFAULT = ["01-DOCS", "02-AGENTES", "04-COMPARTIDO"]
BASE_DIR = "/home/opc/moovex-latam-v3"

_CLAVES_MUTACION = {"escribir", "write", "borrar", "delete", "modificar", "patch", "append"}


def poder_buscar(params: dict) -> dict:
    """Poder 10: Busca patrones en repositorios, docs y código (solo lectura)."""
    import subprocess
    logger = logutil.get_logger("sasha")
    params = params if isinstance(params, dict) else {}

    # Defensa explícita: este poder es SOLO lectura.
    for clave in _CLAVES_MUTACION:
        if clave in params:
            return _error(
                "poder_buscar", "poder_leer_archivo", "poder_crear_archivo", "E_FORBIDDEN",
                "este poder es solo lectura; no admite la clave '" + clave + "'",
            )

    patron = params.get("patron", "")
    if not patron or not isinstance(patron, str):
        return _error("poder_buscar", "E_BAD_REQUEST", "falta 'patron' (string)")

    rutas = params.get("rutas", RUTAS_DEFAULT)
    if not isinstance(rutas, list) or not all(isinstance(r, str) for r in rutas):
        return _error("poder_buscar", "E_BAD_REQUEST", "'rutas' debe ser lista de strings")

    extensiones = params.get("extensiones", None)
    if extensiones is not None and (not isinstance(extensiones, list) or not all(isinstance(e, str) for e in extensiones)):
        return _error("poder_buscar", "E_BAD_REQUEST", "'extensiones' debe ser lista de strings o None")

    max_resultados = int(params.get("max_resultados", 50))
    if max_resultados <= 0 or max_resultados > 500:
        return _error("poder_buscar", "E_BAD_REQUEST", "'max_resultados' debe estar entre 1 y 500")

    case_sensitive = bool(params.get("case_sensitive", False))

    # Resolver rutas relativas contra BASE_DIR; rechazar absolutas fuera de BASE_DIR.
    rutas_abs = []
    for r in rutas:
        p = r if os.path.isabs(r) else os.path.join(BASE_DIR, r)
        p = os.path.realpath(p)
        if not p.startswith(os.path.realpath(BASE_DIR)):
            return _error("poder_buscar", "E_FORBIDDEN",
                          "ruta fuera de BASE_DIR: " + r)
        if not os.path.exists(p):
            return _error("poder_buscar", "E_NOT_FOUND", "ruta no existe: " + r)
        rutas_abs.append(p)

    # Construir comando grep. -r recursivo, -n número de línea, -I ignora binarios.
    cmd = ["grep", "-rnI", "--color=never"]
    if not case_sensitive:
        cmd.append("-i")
    if extensiones:
        for ext in extensiones:
            e = ext if ext.startswith(".") else "." + ext
            cmd.append("--include=*" + e)
    cmd.append("--")
    cmd.append(patron)
    cmd.extend(rutas_abs)

    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, timeout=10, shell=False,
        )
        # grep devuelve 0 si encontró, 1 si no encontró, >1 si error.
        if proc.returncode > 1:
            return _error("poder_buscar", "E_GREP",
                          "grep falló (rc=" + str(proc.returncode) + "): " + (proc.stderr or "").strip())
        lineas = (proc.stdout or "").splitlines()
        resultados = []
        for linea in lineas[:max_resultados]:
            # Formato: archivo:linea:texto
            partes = linea.split(":", 2)
            if len(partes) < 3:
                continue
            archivo, num_linea, texto = partes
            resultados.append({
                "archivo": archivo.replace(BASE_DIR + "/", ""),
                "linea": int(num_linea) if num_linea.isdigit() else num_linea,
                "texto": texto.strip(),
            })
        truncado = len(lineas) > max_resultados
    except FileNotFoundError:
        return _error("poder_buscar", "E_NO_GREP", "grep no encontrado en el sistema")
    except subprocess.TimeoutExpired:
        return _error("poder_buscar", "E_TIMEOUT", "grep excedió 10s")
    except Exception as e:
        return _error("poder_buscar", "E_UNEXPECTED", str(e))

    logger.info(
        "poder_buscar: patron=%r rutas=%d resultados=%d truncado=%s",
        patron, len(rutas_abs), len(resultados), truncado,
    )
    return _ok("poder_buscar", {
        "patron": patron,
        "resultados": resultados,
        "total": len(resultados),
        "truncado": truncado,
        "rutas": [r.replace(BASE_DIR + "/", "") for r in rutas_abs],
        "extensiones": extensiones,
        "case_sensitive": case_sensitive,
    })


def poder_leer_archivo(params: dict) -> dict:
    """Poder 11: Leer un archivo de texto del proyecto."""
    logger = logutil.get_logger("sasha")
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
        return _ok("poder_leer_archivo", "poder_crear_archivo", {
            "ruta": ruta_abs,
            "bytes_leidos": len(contenido),
            "contenido": texto,
        })
    except Exception as e:
        logger.error(f"poder_leer_archivo: {e}")
        return _error("poder_leer_archivo", "E_INTERNAL", str(e))


def poder_crear_archivo(params: dict) -> dict:
    """Poder 12: Crear o sobrescribir un archivo de texto en el proyecto."""
    logger = logutil.get_logger("sasha")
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
        return pipeline.run(params, cerebro="sasha")
    except Exception as e:
        return _error("poder_sdd_pipeline", "E_INTERNAL", str(e))


def poder_sdd_pipeline(params: dict) -> dict:
    """Poder compartido: pipeline SDD (delegado a 04-COMPARTIDO/lib/sdd/pipeline.py)."""
    try:
        import sys
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        from sdd import pipeline
        return pipeline.run(params, cerebro="sasha")
    except Exception as e:
        return _error("poder_sdd_pipeline", "E_INTERNAL", str(e))
