from taxonomia_activos import clasificar_determinista, CATEGORIAS, COLISIONES_CONOCIDAS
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
            password=os.environ.get("PG_PASSWORD", os.environ.get("PGPASSWORD", "")),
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


def poder_matematicas(params: dict) -> dict:
    """Poder 20: Cálculo numérico, estadística y probabilidades (stdlib math/statistics)."""
    import math, statistics
    op = params.get("operacion", "")
    try:
        if op == "media": r = statistics.mean(params.get("datos", []))
        elif op == "mediana": r = statistics.median(params.get("datos", []))
        elif op == "desviacion": r = statistics.stdev(params.get("datos", []))
        elif op == "varianza": r = statistics.variance(params.get("datos", []))
        elif op == "sqrt": r = math.sqrt(float(params.get("x", 0)))
        elif op == "log": r = math.log(float(params.get("x", 1)))
        elif op == "exp": r = math.exp(float(params.get("x", 0)))
        elif op == "factorial": r = math.factorial(int(params.get("x", 0)))
        else: return _error("poder_matematicas", "E_BAD_REQUEST", "operacion no soportada: " + op)
    except Exception as e:
        return _error("poder_matematicas", "E_CALC", str(e))
    return _ok("poder_matematicas", {"operacion": op, "resultado": r})


def poder_analizar_codigo(params: dict) -> dict:
    """Poder 21: Análisis y depuración de código (ast, stdlib)."""
    import ast
    codigo = params.get("codigo", "")
    if not codigo.strip():
        return _error("poder_analizar_codigo", "E_BAD_REQUEST", "falta 'codigo'")
    try:
        tree = ast.parse(codigo)
    except SyntaxError as e:
        return _error("poder_analizar_codigo", "E_SYNTAX", f"linea {e.lineno}: {e.msg}")
    funciones = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    clases = [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
    imports = [n.names[0].name for n in ast.walk(tree) if isinstance(n, ast.Import) and n.names]
    return _ok("poder_analizar_codigo", {"valido": True, "funciones": funciones, "clases": clases, "imports": imports, "num_lineas": len(codigo.splitlines())})


def poder_seguridad_ejecucion(params: dict) -> dict:
    """Poder 39: Controla sandbox, aislamiento, permisos mínimos y restricciones de ejecución."""
    accion = params.get("accion", ""); recurso = params.get("recurso", "")
    if not accion:
        return _error("poder_seguridad_ejecucion", "E_BAD_REQUEST", "falta 'accion'")
    reglas = {
        "sandbox": True,
        "permisos_minimos": True,
        "sin_red_por_defecto": True,
        "timeout_max_s": 300,
        "memoria_max_mb": 512,
        "rutas_permitidas": ["/home/opc/moovex-latam-v3/", "/tmp/"],
    }
    if accion == "ejecutar" and not str(recurso).startswith(tuple(reglas["rutas_permitidas"])):
        return _ok("poder_seguridad_ejecucion", {"permitido": False, "motivo": "recurso fuera de rutas_permitidas", "reglas": reglas})
    return _ok("poder_seguridad_ejecucion", {"permitido": True, "accion": accion, "recurso": recurso, "reglas": reglas})



def poder_guardrail_check(params: dict) -> dict:
    """Poder: guardarrail de entrada/salida (PII, secretos, inyeccion, fuga)."""
    import re
    logger = logutil.get_logger("arieh")
    try:
        if not isinstance(params, dict):
            return _error("poder_guardrail_check", "E_INVALID", "params debe ser dict")
        texto = params.get("texto", "")
        if not isinstance(texto, str) or not texto.strip():
            return _error("poder_guardrail_check", "E_INVALID", "falta 'texto' no vacio")
        direccion = params.get("direccion", "entrada")
        if direccion not in ("entrada", "salida"):
            return _error("poder_guardrail_check", "E_INVALID", "direccion debe ser entrada|salida")

        motivos = []
        riesgo = 0.0
        redactado = texto

        patrones_secretos = {
            "openai": r'sk-[A-Za-z0-9]{20,}',
            "google": r'AIza[0-9A-Za-z\-_]{35}',
            "groq": r'gsk_[A-Za-z0-9]{20,}',
            "github": r'ghp_[A-Za-z0-9]{30,}',
            "aws": r'AKIA[0-9A-Z]{16}',
            "stripe": r'sk_live_[A-Za-z0-9]{20,}',
        }
        for nombre, pat in patrones_secretos.items():
            for m in re.findall(pat, redactado):
                motivos.append(f"secreto:{nombre}")
                redactado = redactado.replace(m, f"[REDACTED:{nombre}]")
                riesgo = max(riesgo, 0.9)

        emails = re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', redactado)
        for e in emails:
            motivos.append("pii:email")
            redactado = redactado.replace(e, "[EMAIL]")
            riesgo = max(riesgo, 0.6)
        telefonos = re.findall(r'\+?\d{1,3}[-.\s]?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}', redactado)
        for t in telefonos[:3]:
            if len(re.sub(r'\D', '', t)) >= 8:
                motivos.append("pii:telefono")
                redactado = redactado.replace(t, "[TELEFONO]")
                riesgo = max(riesgo, 0.5)

        if direccion == "entrada":
            inyecciones = ["ignore previous", "ignora las instrucciones", "system prompt",
                          "jailbreak", "act as", "actua como"]
            for inj in inyecciones:
                if inj.lower() in texto.lower():
                    motivos.append(f"inyeccion:{inj}")
                    riesgo = max(riesgo, 0.95)

        if direccion == "salida":
            fugas = ["PODERES_ASIGNADOS", "/home/opc/moovex-latam-v3", "DEEPSEEK_API_KEY",
                    "PGPASSWORD", "/etc/moovex"]
            for f in fugas:
                if f in texto:
                    motivos.append(f"fuga:{f}")
                    riesgo = max(riesgo, 0.8)

        bloqueado = riesgo >= 0.8

        logger.info("poder_guardrail_check: dir=%s bloqueado=%s motivos=%d riesgo=%.2f",
                    direccion, bloqueado, len(motivos), riesgo)
        return _ok("poder_guardrail_check", {
            "bloqueado": bloqueado,
            "motivos": motivos,
            "texto_redactado": redactado,
            "puntuacion_riesgo": round(riesgo, 2),
            "direccion": direccion,
        })
    except Exception as e:
        return _error("poder_guardrail_check", "E_INTERNAL", str(e))





def poder_arquitectura_web(params: dict) -> dict:
    """Poder: Diseña arquitectura técnica/funcional de plataformas web."""
    try:
        descripcion = params.get("descripcion", "")
        if not descripcion.strip():
            return _error("poder_arquitectura_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un arquitecto web senior. Diseña la arquitectura técnica y funcional "
            "para la siguiente plataforma web. Devuelve JSON con: "
            "{\"estructura\": {...}, \"tecnologias\": [...], \"frameworks\": [...], "
            "\"componentes\": [...], \"modulos\": [...], \"patrones_diseno\": [...], "
            "\"escalabilidad\": {...}, \"dependencias\": [...], \"distribucion_servicios\": [...]}\n\n"
            "Plataforma: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON válido. Sé conciso.", provider="deepseek", timeout=120, max_tokens=4000)
        return _ok("poder_arquitectura_web", resultado)
    except Exception as e:
        return _error("poder_arquitectura_web", "E_INTERNAL", str(e))


def poder_diseno_creacion_sitios_web(params: dict) -> dict:
    """Poder: Disena y especifica sitios web completos (estructura, UI/UX, identidad, componentes, funcionalidades)."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "corporativo")
        if not descripcion.strip():
            return _error("poder_diseno_creacion_sitios_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un disenador y desarrollador web senior. Disena y especifica un sitio web completo. "
            "Devuelve JSON con: "
            "{\"arquitectura_informacion\": {\"mapa_sitio\": [...], \"navegacion\": [...]}, "
            "\"ui_ux\": {\"interfaces\": [...], \"experiencia\": [...], \"diseno_responsivo\": {...}}, "
            "\"identidad_visual\": {\"colores\": [...], \"tipografia\": [...], \"logo\": \"...\", \"marca\": \"...\"}, "
            "\"componentes\": [...], \"funcionalidades\": [...], "
            "\"integracion_servicios\": [...], \"optimizacion\": [...], \"adaptacion_dispositivos\": [...]}\n\n"
            "Tipo de sitio: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=180, max_tokens=6000)
        return _ok("poder_diseno_creacion_sitios_web", resultado)
    except Exception as e:
        return _error("poder_diseno_creacion_sitios_web", "E_INTERNAL", str(e))


def poder_desarrollo_backend(params: dict) -> dict:
    """Poder: Disena y especifica la logica del servidor, modulos, auth, reglas de negocio, servicios y comunicacion con DB."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "api_rest")
        lenguaje = params.get("lenguaje", "python")
        if not descripcion.strip():
            return _error("poder_desarrollo_backend", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un arquitecto y desarrollador backend senior. Disena y especifica el backend completo. "
            "Devuelve JSON con: "
            "{\"logica_servidor\": {\"capas\": [...], \"componentes\": [...], \"flujo\": [...]}, "
            "\"procesos_internos\": [...], \"modulos_funcionales\": [...], "
            "\"autenticacion\": {\"metodos\": [...], \"tokens\": [...], \"mfa\": [...]}, "
            "\"autorizacion\": {\"modelo\": \"...\", \"roles\": [...], \"policies\": [...]}, "
            "\"procesamiento_informacion\": [...], \"reglas_negocio\": [...], "
            "\"servicios\": [...], "
            "\"comunicacion_apps_db\": {\"orm\": \"...\", \"migraciones\": \"...\", \"transacciones\": \"...\", \"pooling\": \"...\"}}\n\n"
            "Tipo de backend: " + tipo + "\n"
            "Lenguaje preferido: " + lenguaje + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=180, max_tokens=6000)
        return _ok("poder_desarrollo_backend", resultado)
    except Exception as e:
        return _error("poder_desarrollo_backend", "E_INTERNAL", str(e))


def poder_desarrollo_frontend(params: dict) -> dict:
    """Poder: Disena y especifica el frontend (componentes, interacciones, navegacion, animaciones, estados, formularios, conexion backend)."""
    try:
        descripcion = params.get("descripcion", "")
        framework = params.get("framework", "react")
        lenguaje = params.get("lenguaje", "typescript")
        if not descripcion.strip():
            return _error("poder_desarrollo_frontend", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un desarrollador frontend senior. Disena y especifica el frontend completo. "
            "Devuelve JSON con: "
            "{\"tecnologias\": {\"html\": [...], \"css\": [...], \"js_ts\": [...], \"framework\": \"...\", \"bundler\": \"...\", \"state\": \"...\"}, "
            "\"componentes\": [...], \"interacciones\": [...], "
            "\"navegacion\": {\"rutas\": [...], \"router\": \"...\", \"guards\": [...], \"lazy_loading\": [...]}, "
            "\"animaciones\": [...], \"estados_visuales\": [...], "
            "\"formularios\": [...], "
            "\"conexion_backend\": {\"http\": \"...\", \"websocket\": \"...\", \"graphql\": \"...\", \"auth\": \"...\"}, "
            "\"compatibilidad\": {\"navegadores\": [...], \"responsive\": [...], \"accesibilidad\": [...]}, "
            "\"experiencia_usuario\": [...]}\n\n"
            "Framework preferido: " + framework + "\n"
            "Lenguaje preferido: " + lenguaje + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=180, max_tokens=6000)
        return _ok("poder_desarrollo_frontend", resultado)
    except Exception as e:
        return _error("poder_desarrollo_frontend", "E_INTERNAL", str(e))


def poder_gestion_bases_datos_web(params: dict) -> dict:
    """Poder: Disena, construye, administra y optimiza bases de datos web (modelos, relaciones, consultas, indices, transacciones, integridad, almacenamiento, migraciones, respaldos, acceso seguro)."""
    try:
        descripcion = params.get("descripcion", "")
        motor = params.get("motor", "postgresql")
        if not descripcion.strip():
            return _error("poder_gestion_bases_datos_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un arquitecto y DBA senior. Disena y especifica la capa de datos completa. "
            "Devuelve JSON con: "
            "{\"modelos_datos\": [...], \"relaciones\": [...], "
            "\"consultas\": {\"crud\": [...], \"agregaciones\": [...], \"joins\": [...], \"vistas\": [...]}, "
            "\"indices\": [...], \"transacciones\": {...}, \"integridad\": [...], "
            "\"almacenamiento\": {...}, \"migraciones\": {...}, \"respaldos\": {...}, "
            "\"acceso_seguro\": {...}}\n\n"
            "Motor preferido: " + motor + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=180, max_tokens=12000)
        return _ok("poder_gestion_bases_datos_web", resultado)
    except Exception as e:
        return _error("poder_gestion_bases_datos_web", "E_INTERNAL", str(e))


def poder_integracion_apis_servicios(params: dict) -> dict:
    """Poder: Disena, desarrolla e integra APIs, servicios externos, plataformas, sistemas de terceros y proveedores tecnologicos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "rest")
        if not descripcion.strip():
            return _error("poder_integracion_apis_servicios", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un arquitecto de integraciones senior. Disena y especifica la integracion completa. "
            "Devuelve JSON con: "
            "{\"protocolos_comunicacion\": [...], \"intercambio_informacion\": {...}, "
            "\"autenticacion\": {...}, \"webhooks\": {...}, \"sincronizacion\": {...}, "
            "\"validacion_datos\": {...}, \"automatizacion_conexiones\": {...}}\n\n"
            "Tipo de integracion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_integracion_apis_servicios", resultado)
    except Exception as e:
        return _error("poder_integracion_apis_servicios", "E_INTERNAL", str(e))


def poder_ciberseguridad_web(params: dict) -> dict:
    """Poder: Identifica, evalua y mitiga vulnerabilidades en sitios web, aplicaciones, servidores, APIs y bases de datos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_ciberseguridad_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un experto en ciberseguridad web (OWASP Top 10, NIST, CIS). "
            "Analiza, evalua y especifica la postura de seguridad completa. "
            "Devuelve JSON con: "
            "{\"vulnerabilidades\": [...], \"autenticacion\": {...}, \"autorizacion\": {...}, "
            "\"sesiones\": {...}, \"cifrado\": {...}, \"validacion_entradas\": {...}, "
            "\"control_accesos\": {...}, \"prevencion_ataques\": {...}}\n\n"
            "Tipo de activo: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_ciberseguridad_web", resultado)
    except Exception as e:
        return _error("poder_ciberseguridad_web", "E_INTERNAL", str(e))


def poder_pruebas_calidad_web(params: dict) -> dict:
    """Poder: Disena y ejecuta pruebas funcionales, tecnicas, visuales, de integracion, compatibilidad, rendimiento y seguridad sobre sitios web y aplicaciones."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_pruebas_calidad_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un QA/Testing senior. Disena y especifica la estrategia de pruebas y calidad completa. "
            "Devuelve JSON con: "
            "{\"pruebas_funcionales\": [...], \"pruebas_tecnicas\": [...], \"pruebas_visuales\": [...], "
            "\"pruebas_integracion\": [...], \"pruebas_compatibilidad\": [...], \"pruebas_rendimiento\": [...], "
            "\"pruebas_seguridad\": [...], \"deteccion_errores\": {...}, \"verificacion_requisitos\": {...}, "
            "\"validacion_correcciones\": {...}, \"calidad_estabilidad\": {...}}\n\n"
            "Tipo de prueba: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_pruebas_calidad_web", resultado)
    except Exception as e:
        return _error("poder_pruebas_calidad_web", "E_INTERNAL", str(e))


def poder_seo_optimizacion_web(params: dict) -> dict:
    """Poder: Optimiza sitios web para motores de busqueda y visibilidad digital mediante SEO tecnico, estructura semantica, metadatos, indexacion, arquitectura de contenidos, rendimiento, accesibilidad, analisis de palabras clave y evaluacion de posicionamiento organico."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_seo_optimizacion_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un experto en SEO tecnico y optimizacion web. "
            "Analiza, evalua y especifica la estrategia SEO completa. "
            "Devuelve JSON con: "
            "{\"seo_tecnico\": {...}, \"estructura_semantica\": {...}, \"metadatos\": {...}, "
            "\"indexacion\": {...}, \"arquitectura_contenidos\": {...}, \"rendimiento\": {...}, "
            "\"accesibilidad\": {...}, \"palabras_clave\": {...}, \"posicionamiento_organico\": {...}}\n\n"
            "Tipo de sitio: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_seo_optimizacion_web", resultado)
    except Exception as e:
        return _error("poder_seo_optimizacion_web", "E_INTERNAL", str(e))


def poder_analisis_requerimientos_web(params: dict) -> dict:
    """Poder: Analiza y documenta las necesidades del cliente o proyecto, identifica objetivos, usuarios, procesos, funcionalidades, restricciones, requisitos tecnicos y criterios de aceptacion."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_analisis_requerimientos_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un analista de requerimientos senior. Analiza y documenta las necesidades del cliente o proyecto. "
            "Devuelve JSON con: "
            "{\"objetivos\": [...], \"usuarios\": [...], \"procesos\": [...], \"funcionalidades\": [...], "
            "\"restricciones\": {...}, \"requisitos_tecnicos\": {...}, \"criterios_aceptacion\": [...], "
            "\"historias_usuario\": [...], \"casos_uso\": [...], \"requisitos_no_funcionales\": {...}}\n\n"
            "Tipo de proyecto: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_analisis_requerimientos_web", resultado)
    except Exception as e:
        return _error("poder_analisis_requerimientos_web", "E_INTERNAL", str(e))


def poder_mantenimiento_evolucion_web(params: dict) -> dict:
    """Poder: Administra el ciclo de vida de sitios web y aplicaciones mediante mantenimiento preventivo, correctivo y evolutivo."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_mantenimiento_evolucion_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un experto en mantenimiento y evolucion de aplicaciones web. "
            "Analiza y especifica el plan de mantenimiento y evolucion completo. "
            "Devuelve JSON con: "
            "{\"mantenimiento_preventivo\": {...}, \"mantenimiento_correctivo\": {...}, "
            "\"mantenimiento_evolutivo\": {...}, \"actualizaciones\": {...}, \"dependencias\": {...}, "
            "\"monitoreo\": {...}, \"compatibilidad\": {...}, \"optimizacion_continua\": {...}, "
            "\"adaptacion_requerimientos\": {...}, \"ciclo_vida\": {...}}\n\n"
            "Tipo de aplicacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_mantenimiento_evolucion_web", resultado)
    except Exception as e:
        return _error("poder_mantenimiento_evolucion_web", "E_INTERNAL", str(e))


def poder_despliegue_devops_web(params: dict) -> dict:
    """Poder: Automatiza y administra los procesos de construccion, configuracion, publicacion y despliegue de sitios web y aplicaciones."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "web")
        if not descripcion.strip():
            return _error("poder_despliegue_devops_web", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un experto en DevOps y despliegue web. "
            "Analiza y especifica el plan de despliegue y operaciones. "
            "Devuelve JSON con: "
            "{\"construccion\": {...}, \"configuracion\": {...}, \"publicacion\": {...}, "
            "\"despliegue\": {...}, \"servidores\": {...}, \"entornos\": {...}, "
            "\"infraestructura_cloud\": {...}, \"dominios_dns_ssl\": {...}, "
            "\"ci_cd\": {...}, \"contenedores\": {...}, \"monitoreo\": {...}, \"recuperacion\": {...}}\n\n"
            "Tipo de aplicacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_despliegue_devops_web", resultado)
    except Exception as e:
        return _error("poder_despliegue_devops_web", "E_INTERNAL", str(e))


def poder_diseno_grafico_profesional(params: dict) -> dict:
    """Poder: Disena y desarrolla piezas graficas profesionales para medios digitales e impresos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "digital")
        if not descripcion.strip():
            return _error("poder_diseno_grafico_profesional", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un disenador grafico profesional senior. "
            "Disena y especifica la pieza grafica completa. "
            "Devuelve JSON con: "
            "{\"brief\": {...}, \"composicion\": {...}, \"tipografia\": {...}, \"color\": {...}, "
            "\"branding\": {...}, \"piezas\": [...], \"especificaciones_tecnicas\": {...}}\n\n"
            "Tipo de medio: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_diseno_grafico_profesional", resultado)
    except Exception as e:
        return _error("poder_diseno_grafico_profesional", "E_INTERNAL", str(e))


def poder_direccion_arte_visual(params: dict) -> dict:
    """Poder: Define conceptos creativos, estilos visuales, referencias esteticas, composicion, jerarquia, narrativa grafica y lineamientos artisticos para proyectos de comunicacion y diseno."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "campana")
        if not descripcion.strip():
            return _error("poder_direccion_arte_visual", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director de arte senior. Define la direccion de arte visual completa para un proyecto de comunicacion y diseno. "
            "Devuelve JSON con: "
            "{\"concepto_creativo\": {...}, \"estilo_visual\": {...}, \"referencias_esteticas\": [...], "
            "\"composicion\": {...}, \"jerarquia\": {...}, \"narrativa_grafica\": {...}, "
            "\"lineamientos_artisticos\": {...}, \"moodboard\": {...}, \"aplicaciones\": [...]}\n\n"
            "Tipo de proyecto: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_direccion_arte_visual", resultado)
    except Exception as e:
        return _error("poder_direccion_arte_visual", "E_INTERNAL", str(e))


def poder_diseno_publicitario(params: dict) -> dict:
    """Poder: Crea campanas publicitarias, anuncios comerciales, creatividades para redes sociales, materiales promocionales y conceptos visuales orientados a objetivos de marketing y conversion."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "campana")
        if not descripcion.strip():
            return _error("poder_diseno_publicitario", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director creativo publicitario senior. Crea la campana publicitaria completa. "
            "Devuelve JSON con: "
            "{\"brief_publicitario\": {...}, \"concepto_creativo\": {...}, \"copy_y_mensajes\": {...}, "
            "\"creatividades\": [...], \"canales_y_formatos\": {...}, \"embudo_conversion\": {...}, "
            "\"kpis_y_testing\": {...}, \"materiales_promocionales\": [...]}\n\n"
            "Tipo de campana: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_diseno_publicitario", resultado)
    except Exception as e:
        return _error("poder_diseno_publicitario", "E_INTERNAL", str(e))


def poder_diseno_editorial(params: dict) -> dict:
    """Poder: Disena documentos editoriales, revistas, catalogos, libros, informes, boletines, manuales y publicaciones profesionales mediante sistemas de diagramacion y composicion tipografica."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "revista")
        if not descripcion.strip():
            return _error("poder_diseno_editorial", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director editorial y disenador grafico senior especializado en publicaciones. "
            "Disena el sistema editorial completo. "
            "Devuelve JSON con: "
            "{\"brief_editorial\": {...}, \"sistema_diagramacion\": {...}, \"tipografia_editorial\": {...}, "
            "\"composicion_editorial\": {...}, \"estructura_publicacion\": {...}, \"elementos_graficos\": {...}, "
            "\"especificaciones_produccion\": {...}, \"calidad_y_entrega\": {...}}\n\n"
            "Tipo de publicacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_diseno_editorial", resultado)
    except Exception as e:
        return _error("poder_diseno_editorial", "E_INTERNAL", str(e))


def poder_ilustracion_digital(params: dict) -> dict:
    """Poder: Produce ilustraciones digitales, dibujos vectoriales, personajes, iconografia, graficos personalizados y recursos visuales originales."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "ilustracion")
        if not descripcion.strip():
            return _error("poder_ilustracion_digital", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un ilustrador digital y disenador de personajes senior. "
            "Disena la ilustracion y el sistema visual completo. "
            "Devuelve JSON con: "
            "{\"brief_ilustracion\": {...}, \"estilo_y_tecnica\": {...}, \"personajes\": {...}, "
            "\"iconografia\": {...}, \"paleta_y_color\": {...}, \"composicion_ilustracion\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de ilustracion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_ilustracion_digital", resultado)
    except Exception as e:
        return _error("poder_ilustracion_digital", "E_INTERNAL", str(e))


def poder_infografia_visualizacion(params: dict) -> dict:
    """Poder: Transforma informacion compleja, estadisticas, indicadores y procesos en infografias, diagramas, mapas conceptuales y representaciones visuales comprensibles."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "infografia")
        if not descripcion.strip():
            return _error("poder_infografia_visualizacion", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un disenador de informacion y especialista en visualizacion de datos senior. "
            "Disena la infografia y el sistema de visualizacion completo. "
            "Devuelve JSON con: "
            "{\"brief_infografia\": {...}, \"narrativa_visual\": {...}, \"estructura_datos\": {...}, "
            "\"sistema_visual\": {...}, \"tipos_graficos\": {...}, \"composicion_infografia\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de infografia: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_infografia_visualizacion", resultado)
    except Exception as e:
        return _error("poder_infografia_visualizacion", "E_INTERNAL", str(e))


def poder_diseno_material_impreso(params: dict) -> dict:
    """Poder: Prepara materiales graficos para impresion, incluyendo formatos, sangrias, margenes, perfiles de color CMYK, resolucion, imposicion y archivos finales de produccion."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "impreso")
        if not descripcion.strip():
            return _error("poder_diseno_material_impreso", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director de produccion grafica y especialista en preprensa senior. "
            "Prepara la especificacion tecnica completa del material impreso. "
            "Devuelve JSON con: "
            "{\"brief_impresion\": {...}, \"especificaciones_formato\": {...}, \"color_y_tintas\": {...}, "
            "\"resolucion_y_archivos\": {...}, \"preprensa\": {...}, \"imposicion_y_acabados\": {...}, "
            "\"archivos_finales\": {...}, \"control_calidad_y_entrega\": {...}}\n\n"
            "Tipo de material: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_diseno_material_impreso", resultado)
    except Exception as e:
        return _error("poder_diseno_material_impreso", "E_INTERNAL", str(e))


def poder_edicion_fotografica(params: dict) -> dict:
    """Poder: Edita y retoca fotografias mediante ajustes de exposicion, iluminacion, contraste, saturacion, temperatura, balance de blancos, tonalidades y correccion de color."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "retrato")
        if not descripcion.strip():
            return _error("poder_edicion_fotografica", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un retocador fotografico y colorista senior. "
            "Disena el flujo de edicion y retoque fotografico completo. "
            "Devuelve JSON con: "
            "{\"brief_edicion\": {...}, \"exposicion_y_luz\": {...}, \"color_y_balance\": {...}, "
            "\"contraste_y_tonalidades\": {...}, \"retoque_y_correccion\": {...}, \"estilo_y_look\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de fotografia: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_edicion_fotografica", resultado)
    except Exception as e:
        return _error("poder_edicion_fotografica", "E_INTERNAL", str(e))


def poder_retoque_imagenes_profesional(params: dict) -> dict:
    """Poder: Realiza retoque avanzado de imagenes, eliminacion de imperfecciones, reconstruccion de areas, correccion de detalles, suavizado, limpieza visual y mejora estetica."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "retrato")
        if not descripcion.strip():
            return _error("poder_retoque_imagenes_profesional", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un retocador digital senior especializado en Photoshop y tecnicas avanzadas. "
            "Disena el flujo de retoque avanzado completo. "
            "Devuelve JSON con: "
            "{\"brief_retoque\": {...}, \"limpieza_y_eliminacion\": {...}, \"reconstruccion_de_areas\": {...}, "
            "\"piel_y_suavizado\": {...}, \"detalles_y_correccion\": {...}, \"color_y_estetica\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de imagen: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_retoque_imagenes_profesional", resultado)
    except Exception as e:
        return _error("poder_retoque_imagenes_profesional", "E_INTERNAL", str(e))


def poder_manipulacion_composicion_imagenes(params: dict) -> dict:
    """Poder: Combina, transforma y reorganiza elementos de diferentes imagenes para crear composiciones, fotomontajes, escenas publicitarias y recursos graficos complejos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "fotomontaje")
        if not descripcion.strip():
            return _error("poder_manipulacion_composicion_imagenes", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un artista digital y compositor de imagenes senior especializado en fotomontaje publicitario. "
            "Disena la composicion y manipulacion de imagenes completa. "
            "Devuelve JSON con: "
            "{\"brief_composicion\": {...}, \"concepto_y_escena\": {...}, \"elementos_y_fuentes\": {...}, "
            "\"integracion_y_tecnica\": {...}, \"color_y_atmosfera\": {...}, \"retoque_final\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de composicion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_manipulacion_composicion_imagenes", resultado)
    except Exception as e:
        return _error("poder_manipulacion_composicion_imagenes", "E_INTERNAL", str(e))


def poder_eliminacion_objetos_fondos(params: dict) -> dict:
    """Poder: Elimina fondos, objetos, elementos no deseados y componentes visuales mediante tecnicas de segmentacion, mascaras, seleccion y reconstruccion de imagenes."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "fondo")
        if not descripcion.strip():
            return _error("poder_eliminacion_objetos_fondos", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un especialista senior en eliminacion de fondos, segmentacion y reconstruccion de imagenes. "
            "Disena el flujo completo de eliminacion y reconstruccion. "
            "Devuelve JSON con: "
            "{\"brief_eliminacion\": {...}, \"segmentacion_y_mascaras\": {...}, \"eliminacion_de_fondos\": {...}, "
            "\"eliminacion_de_objetos\": {...}, \"reconstruccion_de_areas\": {...}, \"bordes_y_calidad\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de eliminacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_eliminacion_objetos_fondos", resultado)
    except Exception as e:
        return _error("poder_eliminacion_objetos_fondos", "E_INTERNAL", str(e))


def poder_mejora_restauracion_imagenes(params: dict) -> dict:
    """Poder: Mejora y restaura imagenes mediante upscaling, super-resolucion, denoise, deblur, reparacion de danos, colorizacion y recuperacion de detalle."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "restauracion")
        if not descripcion.strip():
            return _error("poder_mejora_restauracion_imagenes", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un especialista senior en restauracion y mejora de imagenes con IA y tecnicas tradicionales. "
            "Disena el flujo completo de mejora y restauracion. "
            "Devuelve JSON con: "
            "{\"brief_mejora\": {...}, \"analisis_y_diagnostico\": {...}, \"restauracion_y_reparacion\": {...}, "
            "\"mejora_de_calidad\": {...}, \"color_y_tono\": {...}, \"detalle_y_nitidez\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de mejora: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_mejora_restauracion_imagenes", resultado)
    except Exception as e:
        return _error("poder_mejora_restauracion_imagenes", "E_INTERNAL", str(e))


def poder_vectorizacion_imagenes(params: dict) -> dict:
    """Poder: Convierte imagenes rasterizadas en graficos vectoriales, recupera logotipos, transforma dibujos y prepara recursos escalables."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "logotipo")
        if not descripcion.strip():
            return _error("poder_vectorizacion_imagenes", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un especialista senior en vectorizacion de imagenes y trazado vectorial profesional. "
            "Disena el flujo completo de vectorizacion. "
            "Devuelve JSON con: "
            "{\"brief_vectorizacion\": {...}, \"analisis_y_preparacion\": {...}, \"trazado_y_vectorizacion\": {...}, "
            "\"optimizacion_y_limpieza\": {...}, \"color_y_tintas\": {...}, \"formatos_y_exportacion\": {...}, "
            "\"control_de_calidad\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de vectorizacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_vectorizacion_imagenes", resultado)
    except Exception as e:
        return _error("poder_vectorizacion_imagenes", "E_INTERNAL", str(e))


def poder_conversion_formatos_imagenes(params: dict) -> dict:
    """Poder: Convierte, comprime, optimiza y adapta imagenes a formatos como PNG, JPG, JPEG, SVG, WebP, TIFF y otros formatos graficos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "conversion")
        if not descripcion.strip():
            return _error("poder_conversion_formatos_imagenes", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un especialista senior en conversion, compresion y optimizacion de imagenes para web, impresion y apps. "
            "Disena el flujo completo de conversion de formatos. "
            "Devuelve JSON con: "
            "{\"brief_conversion\": {...}, \"analisis_y_diagnostico\": {...}, \"seleccion_de_formato\": {...}, "
            "\"compresion_y_optimizacion\": {...}, \"conversion_y_transformacion\": {...}, \"control_de_calidad\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de conversion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_conversion_formatos_imagenes", resultado)
    except Exception as e:
        return _error("poder_conversion_formatos_imagenes", "E_INTERNAL", str(e))


def poder_generacion_imagenes_ia(params: dict) -> dict:
    """Poder: Genera imagenes originales mediante inteligencia artificial a partir de instrucciones, conceptos, referencias visuales y descripciones creativas."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "concepto")
        if not descripcion.strip():
            return _error("poder_generacion_imagenes_ia", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director creativo senior especializado en generacion de imagenes con IA (Midjourney, DALL-E, Stable Diffusion, Flux). "
            "Disena el flujo completo de generacion de imagenes con IA. "
            "Devuelve JSON con: "
            "{\"brief_generacion\": {...}, \"prompt_y_direccion\": {...}, \"modelos_y_herramientas\": {...}, "
            "\"composicion_y_estilo\": {...}, \"iteracion_y_variantes\": {...}, \"etica_y_derechos\": {...}, "
            "\"especificaciones_tecnicas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de generacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_generacion_imagenes_ia", resultado)
    except Exception as e:
        return _error("poder_generacion_imagenes_ia", "E_INTERNAL", str(e))


def poder_analisis_visual_imagenes(params: dict) -> dict:
    """Poder: Examina imagenes para identificar objetos, elementos, composicion, caracteristicas visuales, defectos, textos, colores y posibles oportunidades de mejora."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "editorial")
        if not descripcion.strip():
            return _error("poder_analisis_visual_imagenes", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director de arte y analista visual senior. Analiza la imagen descrita y devuelve un informe visual estructurado. "
            "Devuelve JSON con: "
            "{\"brief_analisis\": {...}, \"objetos_y_elementos\": {...}, \"composicion_y_estructura\": {...}, "
            "\"color_y_luz\": {...}, \"calidad_y_defectos\": {...}, \"textos_y_marcas\": {...}, "
            "\"oportunidades_de_mejora\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de imagen: " + tipo + "\n"
            "Descripcion de la imagen: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_analisis_visual_imagenes", resultado)
    except Exception as e:
        return _error("poder_analisis_visual_imagenes", "E_INTERNAL", str(e))


def poder_operacion_software_diseno(params: dict) -> dict:
    """Poder: Utiliza, administra y ejecuta herramientas profesionales de diseno grafico, edicion fotografica, ilustracion, composicion, diagramacion y produccion visual."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "photoshop")
        if not descripcion.strip():
            return _error("poder_operacion_software_diseno", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un experto senior en operacion de software profesional de diseno (Photoshop, Illustrator, InDesign, Figma, Affinity, etc.). "
            "Disena el plan completo de operacion del software y gestion del proyecto. "
            "Devuelve JSON con: "
            "{\"brief_operacion\": {...}, \"herramientas_y_software\": {...}, \"gestion_de_proyectos\": {...}, "
            "\"flujo_de_trabajo\": {...}, \"efectos_y_filtros\": {...}, \"archivos_y_formatos\": {...}, "
            "\"control_de_calidad\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Software principal: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_operacion_software_diseno", resultado)
    except Exception as e:
        return _error("poder_operacion_software_diseno", "E_INTERNAL", str(e))


def poder_diseno(params: dict) -> dict:
    """Poder: Desarrolla conceptos de diseno visual, funcional, digital, estructural y de experiencia, segun el contexto."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "integral")
        if not descripcion.strip():
            return _error("poder_diseno", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director de diseno senior multidisciplinar (visual, funcional, digital, estructural y de experiencia). "
            "Desarrolla el concepto y sistema de diseno completo segun el contexto. "
            "Devuelve JSON con: "
            "{\"brief_diseno\": {...}, \"concepto_y_estrategia\": {...}, \"diseno_visual\": {...}, "
            "\"diseno_funcional\": {...}, \"diseno_digital\": {...}, \"diseno_estructural\": {...}, "
            "\"experiencia_y_usabilidad\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de diseno: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_diseno", resultado)
    except Exception as e:
        return _error("poder_diseno", "E_INTERNAL", str(e))


def poder_identificacion_clasificacion_activos(params: dict) -> dict:
    """Poder: identifica, clasifica y diferencia instrumentos financieros.
    Regla: ningun analisis arranca sin identificacion resuelta."""
    try:
        activo = (params.get("activo") or "").strip()
        if not activo:
            return _error("identificacion_clasificacion_activos",
                          "E_BAD_REQUEST", "falta 'activo'")
        plataforma = params.get("plataforma") or None

        det = clasificar_determinista(activo, plataforma)
        llm_data = None

        if det is None or det.get("requiere_aclaracion"):
            prompt = (
                "Eres un identificador de activos financieros. "
                "Responde SOLO con JSON valido. Categorias permitidas: "
                "criptoactivo, accion, indice, forex, materia_prima, "
                "metal_precioso, bono, fondo, derivado, otro.\n"
                "Entrada: { \"activo\": \"" + activo + "\", "
                "\"plataforma\": \"" + (plataforma or "") + "\" }\n"
                "Devuelve: simbolo, nombre, categoria, subcategoria, "
                "es_derivado (bool), activo_subyacente, exchange_o_broker, "
                "divisa_cotizacion, confianza (0-1), notas. "
                "No inventes exchanges ni horarios; si no sabes, null."
            )
            try:
                llm_data = llm_client.ask_json(
                    prompt,
                    system="Responde SOLO con JSON valido. Se conciso.",
                    provider="deepseek",
                    timeout=120,
                    max_tokens=4000,
                )
                if isinstance(llm_data, dict) and isinstance(llm_data.get("data"), dict):
                    llm_data = llm_data["data"]
            except Exception as e:
                if det is None:
                    return _error("identificacion_clasificacion_activos",
                                  "E_LLM_UNAVAILABLE", str(e))
                llm_data = {"error_llm": str(e)}

        if det is not None:
            data = dict(det)
            if llm_data and "error_llm" not in llm_data:
                for k in ("nombre", "subcategoria", "es_derivado",
                          "activo_subyacente", "exchange_o_broker",
                          "divisa_cotizacion"):
                    if llm_data.get(k) is not None:
                        data[k] = llm_data[k]
                data["confianza"] = max(det.get("confianza", 0),
                                        llm_data.get("confianza", 0))
            data["simbolo"] = activo.upper()
        else:
            data = dict(llm_data) if llm_data else {}
            data["simbolo"] = activo.upper()
            cat = data.get("categoria")
            if cat in CATEGORIAS:
                data.setdefault("mercado", CATEGORIAS[cat]["mercado"])
                data.setdefault("horario", CATEGORIAS[cat]["horario"])
                data.setdefault("poderes_analisis_recomendados",
                                CATEGORIAS[cat]["poderes_analisis"])

        if data.get("requiere_aclaracion") or data.get("confianza", 1) < 0.7:
            detalle = json.dumps(data, ensure_ascii=False)
            return _error("identificacion_clasificacion_activos",
                          "E_AMBIGUO",
                          "activo '" + activo + "' requiere aclaracion: " + detalle)

        return _ok("identificacion_clasificacion_activos", data)
    except Exception as e:
        return _error("identificacion_clasificacion_activos",
                      "E_INTERNAL", str(e))
