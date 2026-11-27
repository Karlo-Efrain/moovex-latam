"""Poderes de A.R.I.E.H. — MOOVEX LATAM v3."""

import json
import os
import sys
import time
import subprocess
from datetime import datetime

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil
import logutil
import llm_client

PODERES_ASIGNADOS = [
    "poder_memoria",
    "poder_inspeccionar", "poder_leer_archivo", "poder_crear_archivo", "poder_backup", "poder_notificar",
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
                 json.dumps({"tipo": "memoria", "agente": "arieh"})),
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


def poder_inspeccionar(params: dict) -> dict:
    """Poder 8: Proxy de inspección: detecta PII/KPIs/API keys y aplica local_only."""
    import re
    logger = logutil.get_logger("arieh")
    texto = params.get("texto", "") if isinstance(params, dict) else ""
    if not texto:
        return _error("poder_inspeccionar", "E_BAD_REQUEST", "falta 'texto'")
    aplicar = params.get("aplicar_local_only", True) if isinstance(params, dict) else True

    # --- PII ---
    pii = []
    emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', texto)
    if emails:
        pii.append({"tipo": "email", "hallazgos": emails})
    telefonos = re.findall(r'\+?\d[\d\s\-]{7,}\d', texto)
    if telefonos:
        pii.append({"tipo": "telefono", "hallazgos": telefonos})
    tarjetas = re.findall(r'\b(?:\d[ -]*?){13,16}\b', texto)
    if tarjetas:
        pii.append({"tipo": "tarjeta", "hallazgos": tarjetas})
    dui = re.findall(r'\b\d{8}-\d\b', texto)
    if dui:
        pii.append({"tipo": "dui_sv", "hallazgos": dui})
    nif = re.findall(r'\b\d{8}[A-Z]\b', texto)
    if nif:
        pii.append({"tipo": "nif_es", "hallazgos": nif})

    # --- KPIs (sin duplicados) ---
    kpis_palabras = [
        "ingreso", "ebitda", "margen", "roi", "beneficio",
        "facturacion", "coste", "churn", "ltv", "cac",
        "crecimiento", "rentabilidad", "cash flow", "deuda",
    ]
    texto_lower = texto.lower()
    kpis = [kpi for kpi in kpis_palabras if kpi in texto_lower]

    # --- API keys (solo prefijos conocidos, sin patrón genérico) ---
    api_keys = []
    patrones = {
        "openai":    r'sk-[A-Za-z0-9]{20,}',
        "deepseek":  r'sk-[A-Za-z0-9]{20,}',
        "gemini":    r'AIza[0-9A-Za-z\-_]{30,}',
        "groq":      r'gsk_[A-Za-z0-9]{20,}',
        "github":    r'ghp_[A-Za-z0-9]{30,}',
        "slack":     r'xoxb-[A-Za-z0-9\-]{20,}',
        "aws":       r'AKIA[0-9A-Z]{16}',
        "stripe":    r'sk_live_[A-Za-z0-9]{20,}',
    }
    for nombre, patron in patrones.items():
        for e in re.findall(patron, texto):
            api_keys.append({"tipo": nombre, "preview": e[:8] + "..."})

    local_only = bool(aplicar and (pii or api_keys))

    logger.info(
        "poder_inspeccionar: pii=%d kpis=%d api_keys=%d local_only=%s",
        len(pii), len(kpis), len(api_keys), local_only,
    )
    return _ok("poder_inspeccionar", {
        "pii": pii,
        "kpis": kpis,
        "api_keys": api_keys,
        "local_only": local_only,
        "aplicar_local_only": aplicar,
    })


def poder_leer_archivo(params: dict) -> dict:
    """Poder 11: Leer un archivo de texto del proyecto."""
    logger = logutil.get_logger("arieh")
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
    logger = logutil.get_logger("arieh")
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


def poder_backup(params: dict) -> dict:
    """Poder 14: Ejecuta moovex-backup-v6.sh con PG_PASSWORD mapeada."""
    logger = logutil.get_logger("arieh")
    try:
        env = os.environ.copy()
        # El script espera PG_PASSWORD (con guion bajo); arieh tiene PGPASSWORD
        if "PGPASSWORD" in env and "PG_PASSWORD" not in env:
            env["PG_PASSWORD"] = env["PGPASSWORD"]
        r = subprocess.run(
            ["/home/opc/moovex-latam-v3/08-SCRIPTS/moovex-backup-v6.sh"],
            capture_output=True, text=True, timeout=600, env=env,
        )
        if r.returncode != 0:
            return _error("poder_backup", "E_INTERNAL", f"exit {r.returncode}: {r.stderr[:200]}")
        ruta = None
        for line in r.stdout.splitlines():
            if "Backup completado:" in line:
                ruta = line.split("Backup completado:")[-1].strip()
        logger.info(f"poder_backup: {ruta}")
        return _ok("poder_backup", {
            "ruta": ruta,
            "salida": r.stdout[-500:],
        })
    except subprocess.TimeoutExpired:
        return _error("poder_backup", "E_TIMEOUT", "backup > 10 min")
    except Exception as e:
        logger.error(f"poder_backup: {e}")
        return _error("poder_backup", "E_INTERNAL", str(e))


def poder_notificar(params: dict) -> dict:
    """Poder 15: Encola una notificación en SQLite (no envía; eso lo hará un worker)."""
    logger = logutil.get_logger("arieh")
    try:
        if not isinstance(params, dict):
            return _error("poder_notificar", "E_INVALID", "params debe ser dict")
        channel = params.get("channel", "")
        body = params.get("body", "")
        recipient = params.get("recipient")
        subject = params.get("subject")
        if channel not in ("telegram", "email", "internal"):
            return _error("poder_notificar", "E_INVALID", "channel debe ser telegram|email|internal")
        if not body or not isinstance(body, str):
            return _error("poder_notificar", "E_INVALID", "falta 'body' o no es str")
        if len(body) > 100000:
            return _error("poder_notificar", "E_INVALID", "body > 100 KB")
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/comunicacion")
        import notification_manager
        r = notification_manager.crear_notificacion(
            channel=channel,
            body=body,
            recipient=recipient,
            subject=subject,
        )
        if not r.get("ok"):
            return _error("poder_notificar", "E_INTERNAL", r.get("error", "error desconocido"))
        logger.info(f"poder_notificar: {r['notification_id']} ({channel})")
        return _ok("poder_notificar", {
            "notification_id": r["notification_id"],
            "channel": channel,
            "status": "pending",
        })
    except Exception as e:
        logger.error(f"poder_notificar: {e}")
        return _error("poder_notificar", "E_INTERNAL", str(e))


def poder_sdd_pipeline(params: dict) -> dict:
    """Poder compartido: pipeline SDD (delegado a 04-COMPARTIDO/lib/sdd/pipeline.py)."""
    try:
        import sys
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        from sdd import pipeline
        return pipeline.run(params, cerebro="arieh")
    except Exception as e:
        return _error("poder_sdd_pipeline", "E_INTERNAL", str(e))
