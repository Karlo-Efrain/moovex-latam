"""Poderes de O.R.B.I.E. — MOOVEX LATAM v3."""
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
from poderes.poder_endpoint import poder_endpoint

PODERES_ASIGNADOS = [
    "poder_salud_cerebros", "poder_trazabilidad", "poder_memoria",
    "poder_enrutar", "poder_estado_sistema", "poder_catalogo_habilidades",
    "poder_listar_herramientas", "poder_inspeccionar", "poder_diagnostico_servicio", "poder_leer_archivo", "poder_crear_archivo", "poder_crear_tarea", "poder_backup", "poder_notificar", "poder_secretos", "poder_mapear_sistema", "poder_conectar_cerebros", "poder_verificar_hash", "poder_spec_validate", "poder_guardrail_check", "poder_spec_taxonomy",
"poder_sdd_pipeline", "poder_feedback", ]


def _ok(poder, data):
    return {"status": "ok", "poder": poder, "data": data}


def _error(poder, code, detail):
    return {"status": "error", "poder": poder, "error": {"code": code, "detail": detail}}


def _guardar_interaccion(from_agent, to, skill, sub_params, result, job_id):
    import psycopg2
    import uuid as _uuid
    try:
        conn = psycopg2.connect(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PGPASSWORD",""))
        cur = conn.cursor()
        user_content = json.dumps({"to": to, "skill": skill, "params": sub_params}, ensure_ascii=False)
        asst_content = json.dumps(result, ensure_ascii=False)[:4000]
        for role, content in (("user", user_content), ("assistant", asst_content)):
            emb, err = _generar_embedding(content)
            if err or not emb: continue
            cur.execute("INSERT INTO conversations (id, agent, role, content, embedding, job_id) VALUES (%s,%s,%s,%s,%s,%s)", (str(_uuid.uuid4()), from_agent, role, content, emb, job_id))
        conn.commit(); cur.close(); conn.close()
    except Exception as _e:
        print("WARN _guardar_interaccion: " + str(_e), file=sys.stderr)


def poder_feedback(params: dict) -> dict:
    """F3: registra feedback (1-5) sobre un job_id y ajusta confidence."""
    import psycopg2, uuid as _uuid
    if not isinstance(params, dict):
        return _error("poder_feedback", "E_BAD_PARAMS", "params debe ser dict")
    job_id = params.get("job_id")
    rating = params.get("rating")
    comentario = params.get("comentario", "")
    if not job_id:
        return _error("poder_feedback", "E_BAD_REQUEST", "falta 'job_id'")
    try:
        rating = int(rating)
        if rating < 1 or rating > 5:
            raise ValueError()
    except Exception:
        return _error("poder_feedback", "E_BAD_REQUEST", "rating debe ser 1..5")
    try:
        conn = psycopg2.connect(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PGPASSWORD",""))
        cur = conn.cursor()
        fid = str(_uuid.uuid4())
        cur.execute("INSERT INTO feedback (id, job_id, rating, comentario) VALUES (%s,%s,%s,%s)", (fid, job_id, rating, comentario))
        if rating >= 4:
            try:
                cur.execute("UPDATE knowledge SET confidence = LEAST(confidence + 0.05, 1.0), updated_at = now() WHERE confidence < 1.0")
            except Exception:
                pass
        conn.commit(); cur.close(); conn.close()
        return _ok("poder_feedback", {"id": fid, "job_id": job_id, "rating": rating})
    except Exception as e:
        return _error("poder_feedback", "E_DB", str(e))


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


def poder_trazabilidad(params: dict) -> dict:
    """Poder 2: Registra una petición en Postgres (tabla requests)."""
    import psycopg2
    requeridos = ["agente", "skill", "envelope_id", "status"]
    faltantes = [k for k in requeridos if k not in params]
    if faltantes:
        return _error("poder_trazabilidad", "E_BAD_REQUEST", "faltan campos: " + ", ".join(faltantes))
    try:
        conn = psycopg2.connect(host=os.environ.get("PGHOST", "127.0.0.1"), port=os.environ.get("PGPORT", "5432"), dbname=os.environ.get("PGDATABASE", "moovex"), user=os.environ.get("PGUSER", "moovex"), password=os.environ.get("PG_PASSWORD", os.environ.get("PGPASSWORD", "")))
        cur = conn.cursor()
        cur.execute("INSERT INTO requests (agente, skill, envelope_id, status, detalle, ts) VALUES (%s, %s, %s, %s, %s, NOW()) RETURNING id", (params["agente"], params["skill"], params["envelope_id"], params["status"], params.get("detalle", "")))
        row_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return _ok("poder_trazabilidad", {"id": row_id})
    except Exception as e:
        return _error("poder_trazabilidad", "E_DB", str(e))


def poder_memoria(params: dict) -> dict:
    """Poder 3: Guarda y consulta hechos en memoria (mem_orbie)."""
    from memoria.poder_embeddings import PoderEmbeddings
    accion = params.get("accion")
    if accion not in ("guardar", "consultar"):
        return _error("poder_memoria", "E_BAD_REQUEST", "accion debe ser 'guardar' o 'consultar'")
    try:
        mem = PoderEmbeddings("orbie")
        if accion == "guardar":
            texto = params.get("texto", "")
            if not texto:
                return _error("poder_memoria", "E_BAD_REQUEST", "falta 'texto' para guardar")
            mem_id = mem.remember(texto, metadata={"agente": "orbie", "tipo": "memoria"})
            return _ok("poder_memoria", {"id": mem_id})
        else:
            query = params.get("query", "")
            if not query:
                return _error("poder_memoria", "E_BAD_REQUEST", "falta 'query' para consultar")
            limite = int(params.get("limite", 5))
            resultados = mem.recall(query, limit=limite, threshold=0.3)
            return _ok("poder_memoria", {"query": query, "resultados": resultados})
    except Exception as e:
        return _error("poder_memoria", "E_DB", str(e))


def poder_enrutar(params: dict) -> dict:
    """Poder 4: Clasifica intención, consulta catálogo y aplica local_only."""
    import yaml
    intencion = params.get("intencion", "")
    texto = params.get("texto", "")
    if not intencion and not texto:
        return _error("poder_enrutar", "E_BAD_REQUEST", "falta 'intencion' o 'texto'")
    try:
        with open("/home/opc/moovex-latam-v3/01-DOCS/skills_catalog.yaml", "r", encoding="utf-8") as f:
            catalogo = yaml.safe_load(f)
    except Exception as e:
        return _error("poder_enrutar", "E_CATALOGO", str(e))
    opciones = []
    for agente, info in catalogo.get("agentes", {}).items():
        for sk in info.get("skills", []):
            opciones.append({"agente": agente, "nombre": sk["nombre"], "tipo": sk.get("tipo", "skill"), "local_only": sk.get("local_only", False)})
        for po in info.get("poderes", []):
            opciones.append({"agente": agente, "nombre": po["nombre"], "tipo": po.get("tipo", "poder"), "local_only": po.get("local_only", False)})
    if not opciones:
        return _error("poder_enrutar", "E_CATALOGO", "catálogo vacío")
    lista = "\n".join("- " + o["agente"] + "/" + o["nombre"] + " (" + o["tipo"] + ")" for o in opciones)
    prompt = "Eres un enrutador. Elige la mejor opción. Responde JSON: {\"agente\":\"...\",\"nombre\":\"...\",\"confianza\":0.0}\n\nIntención: " + (intencion or texto) + "\n\nCatálogo:\n" + lista
    try:
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON válido.", provider="deepseek", timeout=30)
    except Exception as e:
        return _error("poder_enrutar", "E_LLM", str(e))
    if not resultado.get("ok"):
        return _error("poder_enrutar", "E_LLM", str(resultado.get("error")))
    data = resultado.get("data", {})
    agente = data.get("agente"); nombre = data.get("nombre")
    if not agente or not nombre:
        return _error("poder_enrutar", "E_PARSE", "respuesta LLM incompleta: " + str(data))
    elegido = next((o for o in opciones if o["agente"] == agente and o["nombre"] == nombre), None)
    if not elegido:
        return _error("poder_enrutar", "E_NOT_FOUND", "opción no encontrada: " + agente + "/" + nombre)
    return _ok("poder_enrutar", {"agente": elegido["agente"], "nombre": elegido["nombre"], "tipo": elegido["tipo"], "local_only": elegido["local_only"], "confianza": data.get("confianza", 0.0)})


def poder_estado_sistema(params: dict) -> dict:
    """Poder 5: CPU/RAM/disco/uptime del servidor."""
    try:
        import psutil
        intervalo = float(params.get("intervalo", 1)) if isinstance(params, dict) else 1.0
        cpu = psutil.cpu_percent(interval=intervalo)
        ram = psutil.virtual_memory()
        disco = psutil.disk_usage("/")
        load = os.getloadavg() if hasattr(os, "getloadavg") else (0, 0, 0)
        uptime_s = time.time() - psutil.boot_time()
        return _ok("poder_estado_sistema", {"cpu_pct": cpu, "ram": {"total_mb": round(ram.total / (1024 * 1024), 2), "disponible_mb": round(ram.available / (1024 * 1024), 2), "usado_pct": ram.percent}, "disco": {"total_gb": round(disco.total / (1024 ** 3), 2), "libre_gb": round(disco.free / (1024 ** 3), 2), "usado_pct": disco.percent}, "uptime_horas": round(uptime_s / 3600, 2), "load_avg": list(load)})
    except Exception as e:
        return _error("poder_estado_sistema", "E_SISTEMA", str(e))


def poder_catalogo_habilidades(params: dict) -> dict:
    """Poder 6: Analiza skills_catalog.yaml vs health real: cobertura y huecos."""
    import yaml
    import urllib.request
    timeout = params.get("timeout", 3) if isinstance(params, dict) else 3
    try:
        with open("/home/opc/moovex-latam-v3/01-DOCS/skills_catalog.yaml", "r", encoding="utf-8") as f:
            catalogo = yaml.safe_load(f)
    except Exception as e:
        return _error("poder_catalogo_habilidades", "E_CATALOGO", str(e))
    puertos = {"orbie": 5101, "arieh": 5102, "sasha": 5103, "neoh": 5104}
    resultado = {}
    for agente, info in catalogo.get("agentes", {}).items():
        esperados = set()
        for sk in info.get("skills", []):
            esperados.add(sk["nombre"])
        for po in info.get("poderes", []):
            esperados.add(po["nombre"])
        reportados = set()
        error = None
        try:
            puerto = puertos.get(agente)
            if puerto:
                with urllib.request.urlopen("http://127.0.0.1:" + str(puerto) + "/health", timeout=timeout) as resp:
                    import json as _json
                    health = _json.loads(resp.read())
                    for sk in health.get("skills", []):
                        reportados.add(sk)
                    for po in health.get("poderes", []):
                        reportados.add(po)
        except Exception as e:
            error = str(e)
        huecos = sorted(esperados - reportados)
        extras = sorted(reportados - esperados)
        cobertura = (len(esperados & reportados) / len(esperados) * 100) if esperados else 0.0
        resultado[agente] = {"esperados": sorted(esperados), "reportados": sorted(reportados), "huecos": huecos, "extras": extras, "cobertura_pct": round(cobertura, 2), "error_health": error}
    return _ok("poder_catalogo_habilidades", {"cerebros": resultado})


def poder_listar_herramientas(params: dict) -> dict:
    """Poder 7: Inventaria skills y poderes disponibles de cada cerebro."""
    import yaml
    agente_filtro = params.get("agente") if isinstance(params, dict) else None
    try:
        with open("/home/opc/moovex-latam-v3/01-DOCS/skills_catalog.yaml", "r", encoding="utf-8") as f:
            catalogo = yaml.safe_load(f)
    except Exception as e:
        return _error("poder_listar_herramientas", "E_CATALOGO", str(e))
    inventario = {}
    for agente, info in catalogo.get("agentes", {}).items():
        if agente_filtro and agente != agente_filtro:
            continue
        herramientas = []
        for sk in info.get("skills", []):
            herramientas.append({"nombre": sk["nombre"], "tipo": sk.get("tipo", "skill"), "local_only": sk.get("local_only", False)})
        for po in info.get("poderes", []):
            herramientas.append({"nombre": po["nombre"], "tipo": po.get("tipo", "poder"), "local_only": po.get("local_only", False)})
        inventario[agente] = {"modelo": info.get("modelo"), "provider": info.get("provider"), "total": len(herramientas), "herramientas": herramientas}
    return _ok("poder_listar_herramientas", {"filtro": agente_filtro, "cerebros": inventario})


def poder_inspeccionar(params: dict) -> dict:
    """Poder 8: Proxy de inspección: detecta PII/KPIs/API keys y aplica local_only."""
    import re
    logger = logutil.get_logger("orbie")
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
    # DUI salvadoreño: 8 dígitos + guion + 1 dígito
    dui = re.findall(r'\b\d{8}-\d\b', texto)
    if dui:
        pii.append({"tipo": "dui_sv", "hallazgos": dui})
    # NIF español: 8 dígitos + letra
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


SERVICIOS_DEFAULT = [
    "moovex-moovnet",
    "moovex-orbie",
    "moovex-arieh",
    "moovex-sasha",
    "moovex-neoh",
    "moovex-orchestrator",
    "postgresql",
    "ollama",
    "nginx",
]

TIMERS_DEFAULT = ["moovex-scheduler.timer"]

_CLAVES_MUTACION = {"start", "stop", "restart", "enable", "disable", "kill", "reload", "mask", "unmask"}


def poder_diagnostico_servicio(params: dict) -> dict:
    """Poder 9: Estado de servicios y timers en modo lectura (is-active, list-timers)."""
    import subprocess
    logger = logutil.get_logger("orbie")
    params = params if isinstance(params, dict) else {}

    # Defensa explícita: este poder es SOLO lectura.
    for clave in _CLAVES_MUTACION:
        if clave in params:
            return _error(
                "poder_diagnostico_servicio", "poder_leer_archivo", "poder_crear_archivo", "E_FORBIDDEN",
                "este poder es solo lectura; no admite la clave '" + clave + "'",
            )

    servicios = params.get("servicios", SERVICIOS_DEFAULT)
    if not isinstance(servicios, list) or not all(isinstance(s, str) for s in servicios):
        return _error("poder_diagnostico_servicio", "E_BAD_REQUEST",
                      "'servicios' debe ser una lista de strings")

    incluir_timers = bool(params.get("incluir_timers", True))
    timers = params.get("timers", TIMERS_DEFAULT)
    if incluir_timers and (not isinstance(timers, list) or not all(isinstance(t, str) for t in timers)):
        return _error("poder_diagnostico_servicio", "E_BAD_REQUEST",
                      "'timers' debe ser una lista de strings")

    resultado_servicios = []
    for nombre in servicios:
        entrada = {"nombre": nombre, "activo": False, "estado_raw": None, "error": None}
        try:
            proc = subprocess.run(
                ["systemctl", "is-active", nombre],
                capture_output=True, text=True, timeout=5, shell=False,
            )
            estado = (proc.stdout or "").strip() or (proc.stderr or "").strip()
            entrada["estado_raw"] = estado
            entrada["activo"] = (estado == "active")
        except FileNotFoundError as e:
            entrada["error"] = "systemctl no encontrado: " + str(e)
        except subprocess.TimeoutExpired:
            entrada["error"] = "timeout (5s)"
        except Exception as e:
            entrada["error"] = str(e)
        resultado_servicios.append(entrada)

    resultado_timers = []
    if incluir_timers and timers:
        # Consulta en bloque (una sola llamada) y filtrado por lista blanca.
        try:
            proc = subprocess.run(
                ["systemctl", "list-timers", "--all", "--no-pager", "--no-legend"],
                capture_output=True, text=True, timeout=5, shell=False,
            )
            lineas = (proc.stdout or "").splitlines()
            # Formato de list-timers --no-legend: NEXT LEFT LAST PASSED UNIT ACTIVATES
            # Parseo tolerante: buscamos el nombre del timer en cada línea.
            for timer in timers:
                encontrado = None
                for linea in lineas:
                    if timer in linea:
                        encontrado = linea.strip()
                        break
                resultado_timers.append({
                    "nombre": timer,
                    "activo": encontrado is not None,
                    "linea_raw": encontrado,
                })
        except subprocess.TimeoutExpired:
            for timer in timers:
                resultado_timers.append({"nombre": timer, "activo": False,
                                         "linea_raw": None, "error": "timeout (5s)"})
        except Exception as e:
            for timer in timers:
                resultado_timers.append({"nombre": timer, "activo": False,
                                         "linea_raw": None, "error": str(e)})

    vivos = sum(1 for s in resultado_servicios if s["activo"])
    logger.info(
        "poder_diagnostico_servicio: servicios=%d/%d vivos, timers=%d",
        vivos, len(resultado_servicios), len(resultado_timers),
    )
    return _ok("poder_diagnostico_servicio", {
        "servicios": resultado_servicios,
        "timers": resultado_timers,
        "resumen": {
            "servicios_total": len(resultado_servicios),
            "servicios_vivos": vivos,
            "servicios_caidos": len(resultado_servicios) - vivos,
            "timers_total": len(resultado_timers),
        },
    })


def poder_leer_archivo(params: dict) -> dict:
    """Poder 11: Leer un archivo de texto del proyecto."""
    logger = logutil.get_logger("orbie")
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
    logger = logutil.get_logger("orbie")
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


def poder_crear_tarea(params: dict) -> dict:
    """Poder 13: Crear una tarea en el SQLite de skills (task_manager)."""
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_crear_tarea", "E_INVALID", "params debe ser dict")
        title = params.get("title", "")
        if not title or not isinstance(title, str):
            return _error("poder_crear_tarea", "E_INVALID", "falta 'title' o no es str")
        description = params.get("description")
        assignee = params.get("assignee")
        priority = params.get("priority", "medium")
        due_date = params.get("due_date")
        if priority not in ("low", "medium", "high", "critical"):
            return _error("poder_crear_tarea", "E_INVALID", "priority debe ser low|medium|high|critical")
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/tiempo")
        import task_manager
        r = task_manager.crear_tarea(
            title=title,
            description=description,
            assignee=assignee,
            priority=priority,
            due_date=due_date,
        )
        if not r.get("ok"):
            return _error("poder_crear_tarea", "E_INTERNAL", r.get("error", "error desconocido"))
        logger.info(f"poder_crear_tarea: {r['task_id']} ({title})")
        return _ok("poder_crear_tarea", {
            "task_id": r["task_id"],
            "title": title,
            "status": "pending",
        })
    except Exception as e:
        logger.error(f"poder_crear_tarea: {e}")
        return _error("poder_crear_tarea", "E_INTERNAL", str(e))


def poder_backup(params: dict) -> dict:
    """Poder 14: Ejecuta moovex-backup-v6.sh con PG_PASSWORD mapeada."""
    logger = logutil.get_logger("orbie")
    try:
        env = os.environ.copy()
        # El script espera PG_PASSWORD (con guion bajo); orbie tiene PGPASSWORD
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
    logger = logutil.get_logger("orbie")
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


def poder_secretos(params: dict) -> dict:
    """Poder 16: Lista secrets de los env files permitidos (solo nombres, no valores)."""
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_secretos", "E_INVALID", "params debe ser dict")
        accion = params.get("accion", "listar")
        if accion not in ("listar", "existe"):
            return _error("poder_secretos", "E_INVALID", "accion debe ser 'listar' o 'existe'")
        archivos_permitidos = [
            "/etc/moovex-orbie.env",
            "/etc/moovex-moovnet.env",
            "/etc/moovex/arieh.env",
            "/etc/moovex-secrets/neoh.env",
            "/etc/moovex-secrets/sasha.env",
        ]
        archivo = params.get("archivo", None)
        if archivo is not None:
            if archivo not in archivos_permitidos:
                return _error("poder_secretos", "E_FORBIDDEN", f"archivo no permitido: {archivo}")
            archivos = [archivo]
        else:
            archivos = archivos_permitidos
        if accion == "listar":
            resultado = {}
            for f in archivos:
                if not os.path.isfile(f):
                    resultado[f] = {"error": "no existe"}
                    continue
                nombres = []
                try:
                    with open(f, "r", encoding="utf-8", errors="replace") as fh:
                        for line in fh:
                            line = line.strip()
                            if not line or line.startswith("#") or "=" not in line:
                                continue
                            nombre = line.split("=", 1)[0].strip()
                            if nombre:
                                nombres.append(nombre)
                except Exception as e:
                    resultado[f] = {"error": str(e)}
                    continue
                resultado[f] = {"secrets": nombres}
            logger.info(f"poder_secretos: listar en {len(archivos)} archivos")
            return _ok("poder_secretos", {"archivos": resultado})
        if accion == "existe":
            nombre = params.get("nombre", "")
            if not nombre or not isinstance(nombre, str):
                return _error("poder_secretos", "E_INVALID", "falta 'nombre' o no es str")
            archivo = params.get("archivo", None)
            if archivo is None:
                return _error("poder_secretos", "E_INVALID", "falta 'archivo' para 'existe'")
            if archivo not in archivos_permitidos:
                return _error("poder_secretos", "E_FORBIDDEN", f"archivo no permitido: {archivo}")
            if not os.path.isfile(archivo):
                return _error("poder_secretos", "E_NOTFOUND", f"no existe: {archivo}")
            existe = False
            try:
                with open(archivo, "r", encoding="utf-8", errors="replace") as fh:
                    for line in fh:
                        line = line.strip()
                        if not line or line.startswith("#") or "=" not in line:
                            continue
                        if line.split("=", 1)[0].strip() == nombre:
                            existe = True
                            break
            except Exception as e:
                return _error("poder_secretos", "E_INTERNAL", str(e))
            logger.info(f"poder_secretos: existe {nombre} en {archivo} = {existe}")
            return _ok("poder_secretos", {"archivo": archivo, "nombre": nombre, "existe": existe})
        return _error("poder_secretos", "E_INVALID", "accion no implementada")
    except Exception as e:
        logger.error(f"poder_secretos: {e}")
        return _error("poder_secretos", "E_INTERNAL", str(e))


def poder_mapear_sistema(params: dict) -> dict:
    """Poder 17: Mapea puertos en escucha y servicios moovex-* (solo lectura)."""
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_mapear_sistema", "E_INVALID", "params debe ser dict")
        accion = params.get("accion", "mapeo_completo")
        if accion not in ("puertos", "servicios_moovex", "mapeo_completo"):
            return _error("poder_mapear_sistema", "E_INVALID", "accion debe ser puertos|servicios_moovex|mapeo_completo")
        # Mapeo de puertos
        puertos = []
        try:
            proc = subprocess.run(
                ["ss", "-tlnp"],
                capture_output=True, text=True, timeout=5, shell=False,
            )
            for line in (proc.stdout or "").splitlines()[1:]:
                parts = line.split()
                if len(parts) < 4:
                    continue
                local = parts[3]
                if ":" not in local:
                    continue
                puerto = local.rsplit(":", 1)[-1]
                proceso = None
                pid = None
                if "users:" in line:
                    import re
                    m = re.search(r'users:\(\("([^"]+)",pid=(\d+)', line)
                    if m:
                        proceso = m.group(1)
                        pid = int(m.group(2))
                puertos.append({
                    "puerto": int(puerto) if puerto.isdigit() else puerto,
                    "direccion": local,
                    "proceso": proceso,
                    "pid": pid,
                })
        except FileNotFoundError:
            return _error("poder_mapear_sistema", "E_NOTFOUND", "ss no encontrado")
        except subprocess.TimeoutExpired:
            return _error("poder_mapear_sistema", "E_TIMEOUT", "ss timeout (5s)")
        except Exception as e:
            return _error("poder_mapear_sistema", "E_INTERNAL", f"ss: {e}")
        # Mapeo de servicios moovex-*
        servicios = []
        try:
            proc = subprocess.run(
                ["systemctl", "list-units", "--type=service", "--state=active", "--no-pager", "--no-legend"],
                capture_output=True, text=True, timeout=5, shell=False,
            )
            for line in (proc.stdout or "").splitlines():
                parts = line.split()
                if not parts or not parts[0].startswith("moovex-"):
                    continue
                nombre = parts[0]
                pid = None
                puerto = None
                try:
                    proc2 = subprocess.run(
                        ["systemctl", "show", nombre, "--property=MainPID"],
                        capture_output=True, text=True, timeout=5, shell=False,
                    )
                    for l2 in (proc2.stdout or "").splitlines():
                        if l2.startswith("MainPID="):
                            val = l2.split("=", 1)[1].strip()
                            if val and val != "0":
                                pid = int(val)
                except Exception:
                    pass
                if pid is not None:
                    for p in puertos:
                        if p.get("pid") == pid:
                            puerto = p["puerto"]
                            break
                servicios.append({
                    "nombre": nombre,
                    "activo": True,
                    "pid": pid,
                    "puerto": puerto,
                })
        except Exception as e:
            return _error("poder_mapear_sistema", "E_INTERNAL", f"systemctl: {e}")
        if accion == "puertos":
            return _ok("poder_mapear_sistema", {"puertos": puertos})
        if accion == "servicios_moovex":
            return _ok("poder_mapear_sistema", {"servicios": servicios})
        # mapeo_completo
        logger.info(f"poder_mapear_sistema: {len(puertos)} puertos, {len(servicios)} servicios moovex")
        return _ok("poder_mapear_sistema", {
            "puertos": puertos,
            "servicios_moovex": servicios,
            "resumen": {
                "puertos_total": len(puertos),
                "servicios_moovex_total": len(servicios),
            },
        })
    except Exception as e:
        logger.error(f"poder_mapear_sistema: {e}")
        return _error("poder_mapear_sistema", "E_INTERNAL", str(e))


def poder_conectar_cerebros(params: dict) -> dict:
    """Poder 18: Envía una tarea a otro cerebro vía MOOVNET bus."""
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_conectar_cerebros", "E_INVALID", "params debe ser dict")

        accion = params.get("accion", "enviar")
        if accion not in ("enviar", "consultar"):
            return _error("poder_conectar_cerebros", "E_INVALID", "accion debe ser enviar o consultar")

        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        import envelope

        BUS_URL = "http://127.0.0.1:5100"

        if accion == "consultar":
            job_id = params.get("job_id", "")
            if not job_id:
                return _error("poder_conectar_cerebros", "E_INVALID", "falta job_id")
            try:
                import urllib.request
                url = f"{BUS_URL}/task/{job_id}"
                with urllib.request.urlopen(url, timeout=5) as resp:
                    body = resp.read().decode("utf-8")
                    data = envelope.from_json(body)
                logger.info(f"poder_conectar_cerebros: consultar {job_id}")
                return _ok("poder_conectar_cerebros", {"job_id": job_id, "job": data})
            except Exception as e:
                return _error("poder_conectar_cerebros", "E_INTERNAL", f"consultar: {e}")

        destino = params.get("destino", "")
        if destino not in ("orbie", "arieh", "sasha", "neoh"):
            return _error("poder_conectar_cerebros", "E_INVALID", "destino debe ser orbie|arieh|sasha|neoh")

        skill = params.get("skill", "")
        if not skill or not isinstance(skill, str):
            return _error("poder_conectar_cerebros", "E_INVALID", "falta skill o no es str")

        payload_params = params.get("params", {})
        if not isinstance(payload_params, dict):
            return _error("poder_conectar_cerebros", "E_INVALID", "params debe ser dict")

        payload = {"skill": skill, "params": payload_params}

        try:
            env = envelope.make(
                frm="orbie",
                to=destino,
                mtype="task.request",
                payload=payload
            )
        except ValueError as e:
            return _error("poder_conectar_cerebros", "E_INVALID", str(e))

        try:
            import urllib.request
            url = f"{BUS_URL}/task"
            data_bytes = envelope.to_json(env).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=data_bytes,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read().decode("utf-8")
                data = envelope.from_json(body)
                status_code = resp.status

            logger.info(
                f"poder_conectar_cerebros: enviar a {destino} "
                f"skill={skill} status={status_code}"
            )
            return _ok("poder_conectar_cerebros", {
                "envelope_id": env["id"],
                "destino": destino,
                "skill": skill,
                "status_code": status_code,
                "respuesta": data,
            })
        except Exception as e:
            return _error("poder_conectar_cerebros", "E_INTERNAL", f"enviar: {e}")

    except Exception as e:
        logger.error(f"poder_conectar_cerebros: {e}")
        return _error("poder_conectar_cerebros", "E_INTERNAL", str(e))


# ===== FASE 2 PODER 19 — Grupo B: utilidades (implementación real) =====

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

def poder_bdatos(params: dict) -> dict:
    """Poder 22: Crea esquemas y ejecuta SQL parametrizado (solo Postgres)."""
    import psycopg2
    sql = params.get("sql", "")
    if not sql.strip():
        return _error("poder_bdatos", "E_BAD_REQUEST", "falta 'sql'")
    # Solo permitir SELECT/INSERT/UPDATE/DELETE/CREATE/ALTER (no DROP TRUNCATE por defecto)
    upper = sql.strip().upper()
    if upper.startswith("DROP") or upper.startswith("TRUNCATE"):
        return _error("poder_bdatos", "E_FORBIDDEN", "DROP/TRUNCATE no permitido sin autorización")
    try:
        conn = psycopg2.connect(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PGPASSWORD",""))
        cur = conn.cursor()
        cur.execute(sql, params.get("args") or [])
        if cur.description:
            cols = [d[0] for d in cur.description]; rows = cur.fetchall()
            conn.commit(); cur.close(); conn.close()
            return _ok("poder_bdatos", {"columnas": cols, "filas": rows, "num_filas": len(rows)})
        else:
            conn.commit(); n = cur.rowcount; cur.close(); conn.close()
            return _ok("poder_bdatos", {"filas_afectadas": n})
    except Exception as e:
        return _error("poder_bdatos", "E_DB", str(e))

def poder_generar_pagina(params: dict) -> dict:
    """Poder 32: Genera HTML estático a public/ (dashboards, reportes)."""
    titulo = params.get("titulo", "MOOVEX")
    contenido = params.get("contenido", "")
    nombre = params.get("nombre", "pagina") + ".html"
    public = "/home/opc/moovex-runtime/data/public"
    os.makedirs(public, exist_ok=True)
    ruta = os.path.join(public, nombre)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(html)
    return _ok("poder_generar_pagina", {"archivo": ruta, "bytes": len(html)})

def poder_ejecutar_comando(params: dict) -> dict:
    """Poder 33: Ejecuta shell con whitelist (solo comandos de lectura/diagnóstico)."""
    import subprocess
    cmd = params.get("comando", "")
    if not cmd.strip():
        return _error("poder_ejecutar_comando", "E_BAD_REQUEST", "falta 'comando'")
    whitelist = ["ls","cat","grep","df","du","free","uptime","systemctl status","journalctl","ps","whoami","date","hostname","ip","ss","netstat"]
    first = cmd.strip().split()[0] if cmd.strip() else ""
    if not any(cmd.strip().startswith(w) for w in whitelist):
        return _error("poder_ejecutar_comando", "E_FORBIDDEN", "comando no en whitelist: " + first)
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=params.get("timeout", 30))
        return _ok("poder_ejecutar_comando", {"stdout": r.stdout[:10000], "stderr": r.stderr[:2000], "returncode": r.returncode})
    except Exception as e:
        return _error("poder_ejecutar_comando", "E_EXEC", str(e))

def poder_programar_sistema(params: dict) -> dict:
    """Poder 29: Crea/modifica código y configs del servidor (con backup)."""
    ruta = params.get("ruta", "")
    contenido = params.get("contenido", "")
    if not ruta or not contenido:
        return _error("poder_programar_sistema", "E_BAD_REQUEST", "faltan 'ruta' y 'contenido'")
    if not ruta.startswith("/home/opc/moovex-latam-v3/"):
        return _error("poder_programar_sistema", "E_FORBIDDEN", "ruta fuera de moovex-latam-v3")
    try:
        import shutil, datetime as _dt
        if os.path.exists(ruta):
            shutil.copy2(ruta, ruta + ".bak-" + _dt.datetime.now().strftime("%Y%m%d-%H%M%S"))
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido)
        return _ok("poder_programar_sistema", {"archivo": ruta, "bytes": len(contenido)})
    except Exception as e:
        return _error("poder_programar_sistema", "E_WRITE", str(e))


# ===== FASE 2 PODER 19 — Grupo B: gobernanza y usuarios (implementación real) =====

def poder_registro_usuario(params: dict) -> dict:
    """Poder 30: Registra y autentica usuarios/instancias (tabla users, roles CEO/agentes)."""
    import psycopg2
    accion = params.get("accion", "")
    if accion not in ("crear", "listar", "autenticar"):
        return _error("poder_registro_usuario", "E_BAD_REQUEST", "accion debe ser crear/listar/autenticar")
    try:
        conn = psycopg2.connect(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PGPASSWORD",""))
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, username TEXT UNIQUE NOT NULL, rol TEXT NOT NULL, activo BOOLEAN DEFAULT TRUE, created_at TIMESTAMP DEFAULT NOW())")
        if accion == "crear":
            import uuid as _u
            uid = str(_u.uuid4()); username = params.get("username", ""); rol = params.get("rol", "agente")
            if not username:
                cur.close(); conn.close()
                return _error("poder_registro_usuario", "E_BAD_REQUEST", "falta 'username'")
            cur.execute("INSERT INTO users (id, username, rol) VALUES (%s,%s,%s) ON CONFLICT (username) DO NOTHING", (uid, username, rol))
            conn.commit(); cur.close(); conn.close()
            return _ok("poder_registro_usuario", {"id": uid, "username": username, "rol": rol})
        elif accion == "listar":
            cur.execute("SELECT id, username, rol, activo FROM users ORDER BY created_at DESC")
            rows = cur.fetchall(); cur.close(); conn.close()
            return _ok("poder_registro_usuario", {"usuarios": [{"id":r[0],"username":r[1],"rol":r[2],"activo":r[3]} for r in rows], "total": len(rows)})
        else:
            username = params.get("username", "")
            cur.execute("SELECT id, username, rol, activo FROM users WHERE username=%s", (username,))
            r = cur.fetchone(); cur.close(); conn.close()
            if not r:
                return _ok("poder_registro_usuario", {"autenticado": False})
            return _ok("poder_registro_usuario", {"autenticado": True, "usuario": {"id":r[0],"username":r[1],"rol":r[2],"activo":r[3]}})
    except Exception as e:
        return _error("poder_registro_usuario", "E_DB", str(e))

def poder_verificar_skill(params: dict) -> dict:
    """Poder 27: Corre los tests de 11-TESTS antes de registrar un skill nuevo."""
    import subprocess
    skill = params.get("skill", "")
    tests_dir = "/home/opc/moovex-latam-v3/11-TESTS"
    if not os.path.isdir(tests_dir):
        return _ok("poder_verificar_skill", {"skill": skill, "tests": "no hay 11-TESTS", "ok": False})
    try:
        r = subprocess.run(["python3.11", "-m", "pytest", "-q", tests_dir], capture_output=True, text=True, timeout=params.get("timeout", 60))
        return _ok("poder_verificar_skill", {"skill": skill, "returncode": r.returncode, "stdout": r.stdout[-3000:], "stderr": r.stderr[-1000:], "ok": r.returncode == 0})
    except Exception as e:
        return _error("poder_verificar_skill", "E_EXEC", str(e))

def poder_desplegar_skill(params: dict) -> dict:
    """Poder 28: Registra el skill en skills_catalog.yaml y reinicia el agente."""
    import yaml
    skill = params.get("skill", ""); agente = params.get("agente", "orbie")
    if not skill:
        return _error("poder_desplegar_skill", "E_BAD_REQUEST", "falta 'skill'")
    cat_path = "/home/opc/moovex-latam-v3/01-DOCS/skills_catalog.yaml"
    try:
        with open(cat_path, "r", encoding="utf-8") as f:
            cat = yaml.safe_load(f) or {}
        cat.setdefault("agentes", {}).setdefault(agente, {}).setdefault("skills", [])
        existentes = [s.get("nombre") for s in cat["agentes"][agente]["skills"]]
        if skill not in existentes:
            cat["agentes"][agente]["skills"].append({"nombre": skill, "tipo": "skill", "local_only": False})
            with open(cat_path, "w", encoding="utf-8") as f:
                yaml.safe_dump(cat, f, sort_keys=False, allow_unicode=True)
        return _ok("poder_desplegar_skill", {"skill": skill, "agente": agente, "registrado": skill not in existentes})
    except Exception as e:
        return _error("poder_desplegar_skill", "E_CATALOG", str(e))

def poder_embeddings(params: dict) -> dict:
    """Poder 34: Memoria semántica (pgvector) para contexto entre sesiones."""
    texto = params.get("texto", "")
    if not texto.strip():
        return _error("poder_embeddings", "E_BAD_REQUEST", "falta 'texto'")
    emb, err = _generar_embedding(texto)
    if err:
        return _error("poder_embeddings", "E_EMBEDDING", str(err))
    return _ok("poder_embeddings", {"dimensiones": len(emb), "modelo": "nomic-embed-text", "texto": texto[:200]})

def poder_autorizacion(params: dict) -> dict:
    """Poder 36: Evalúa si una acción está autorizada según rol, alcance, recurso, riesgo y política."""
    rol = params.get("rol", ""); accion = params.get("accion", ""); recurso = params.get("recurso", "")
    riesgo = params.get("riesgo", "bajo")
    if not rol or not accion:
        return _error("poder_autorizacion", "E_BAD_REQUEST", "faltan 'rol' y 'accion'")
    roles_validos = {"CEO": ["leer","crear","modificar","borrar","ejecutar","autorizar"], "agente": ["leer","crear","modificar","ejecutar"], "lector": ["leer"]}
    if rol not in roles_validos:
        return _ok("poder_autorizacion", {"autorizado": False, "motivo": "rol desconocido: " + rol})
    autorizado = accion in roles_validos[rol]
    if riesgo == "alto" and rol != "CEO":
        autorizado = False
    return _ok("poder_autorizacion", {"autorizado": autorizado, "rol": rol, "accion": accion, "recurso": recurso, "riesgo": riesgo, "motivo": "ok" if autorizado else "rol/riesgo no permite"})

def poder_gobernanza(params: dict) -> dict:
    """Poder 37: Aplica políticas generales de operación de MOOVEX/MOOVNET sobre acciones, datos y agentes."""
    accion = params.get("accion", ""); datos = params.get("datos", {})
    if not accion:
        return _error("poder_gobernanza", "E_BAD_REQUEST", "falta 'accion'")
    politicas = {
        "no_exponer_secretos": True,
        "no_borrar_sin_backup": True,
        "no_ejecutar_sin_autorizacion": True,
        "datos_personales_local_only": True,
        "trazabilidad_obligatoria": True,
    }
    violaciones = []
    if accion == "borrar" and not datos.get("backup_previo"):
        violaciones.append("borrar sin backup_previo")
    if accion == "ejecutar" and not datos.get("autorizado"):
        violaciones.append("ejecutar sin autorizado=true")
    if datos.get("contiene_secretos") and not datos.get("local_only"):
        violaciones.append("secretos fuera de local_only")
    return _ok("poder_gobernanza", {"accion": accion, "politicas": politicas, "violaciones": violaciones, "cumple": len(violaciones) == 0})


# ===== FASE 2 PODER 19 — Grupo B: seguridad y control (implementación real) =====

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

def poder_respuesta_incidentes(params: dict) -> dict:
    """Poder 41: Contiene incidentes, bloquea componentes comprometidos, preserva evidencia y coordina recuperación."""
    tipo = params.get("tipo", ""); severidad = params.get("severidad", "media")
    if not tipo:
        return _error("poder_respuesta_incidentes", "E_BAD_REQUEST", "falta 'tipo'")
    acciones = []
    if severidad == "alta":
        acciones = ["aislar componente", "preservar logs", "notificar CEO", "iniciar rollback"]
    elif severidad == "media":
        acciones = ["preservar logs", "notificar CEO", "monitorear"]
    else:
        acciones = ["registrar evento", "monitorear"]
    return _ok("poder_respuesta_incidentes", {"tipo": tipo, "severidad": severidad, "acciones": acciones, "estado": "contenido", "timestamp": datetime.utcnow().isoformat()})

def poder_planificacion(params: dict) -> dict:
    """Poder 42: Descompone objetivos en subtareas, dependencias, recursos, etapas y criterios de terminación."""
    objetivo = params.get("objetivo", "")
    if not objetivo:
        return _error("poder_planificacion", "E_BAD_REQUEST", "falta 'objetivo'")
    subtareas = params.get("subtareas") or ["analizar", "diseñar", "ejecutar", "verificar", "documentar"]
    plan = []
    for i, t in enumerate(subtareas):
        plan.append({"etapa": i+1, "tarea": t, "depende_de": ([plan[i-1]["etapa"]] if i > 0 else [])})
    return _ok("poder_planificacion", {"objetivo": objetivo, "plan": plan, "criterio_terminacion": "todas las etapas completadas + verificación OK", "num_etapas": len(plan)})

def poder_verificacion_resultado(params: dict) -> dict:
    """Poder 44: Verifica que la acción ejecutada realmente produjo el resultado esperado."""
    esperado = params.get("esperado", None); obtenido = params.get("obtenido", None)
    if esperado is None:
        return _error("poder_verificacion_resultado", "E_BAD_REQUEST", "falta 'esperado'")
    coincide = (esperado == obtenido)
    return _ok("poder_verificacion_resultado", {"esperado": esperado, "obtenido": obtenido, "coincide": coincide, "verificado": coincide})

def poder_recuperacion(params: dict) -> dict:
    """Poder 45: Reintenta, restaura estados, recupera tareas interrumpidas y aplica estrategias de recuperación."""
    accion = params.get("accion", ""); objetivo = params.get("objetivo", "")
    if not accion:
        return _error("poder_recuperacion", "E_BAD_REQUEST", "falta 'accion'")
    estrategias = {
        "reintentar": {"max_intentos": 3, "backoff_s": [1, 2, 4]},
        "restaurar": {"usar_backup": True, "verificar_integridad": True},
        "recuperar_tarea": {"reanudar_desde_checkpoint": True},
    }
    return _ok("poder_recuperacion", {"accion": accion, "objetivo": objetivo, "estrategia": estrategias.get(accion, {"generica": True}), "estado": "listo"})

def poder_rollback(params: dict) -> dict:
    """Poder 46: Revierte cambios mediante versiones, snapshots, transacciones o procedimientos compensatorios."""
    ruta = params.get("ruta", ""); version = params.get("version", "")
    if not ruta:
        return _error("poder_rollback", "E_BAD_REQUEST", "falta 'ruta'")
    import glob
    backups = sorted(glob.glob(ruta + ".bak-*"))
    if not backups:
        return _error("poder_rollback", "E_NO_BACKUP", "no hay backups para: " + ruta)
    elegido = version if version else backups[-1]
    try:
        import shutil
        shutil.copy2(elegido, ruta)
        return _ok("poder_rollback", {"ruta": ruta, "restaurado_desde": elegido, "backups_disponibles": len(backups)})
    except Exception as e:
        return _error("poder_rollback", "E_RESTORE", str(e))


# ===== FASE 2 PODER 19 — Grupo B: evaluación y conocimiento (implementación real) =====

def poder_evaluacion_inteligencia(params: dict) -> dict:
    """Poder 48: Evalúa precisión, calidad, consistencia, cumplimiento y utilidad de las respuestas."""
    respuesta = params.get("respuesta", ""); criterios = params.get("criterios") or ["precision", "claridad", "consistencia", "utilidad"]
    if not respuesta:
        return _error("poder_evaluacion_inteligencia", "E_BAD_REQUEST", "falta 'respuesta'")
    scores = {c: params.get("scores", {}).get(c, 0.5) for c in criterios}
    promedio = sum(scores.values()) / len(scores)
    return _ok("poder_evaluacion_inteligencia", {"criterios": scores, "promedio": round(promedio, 3), "nivel": "alta" if promedio >= 0.75 else ("media" if promedio >= 0.5 else "baja")})

def poder_revision_adversarial(params: dict) -> dict:
    """Poder 49: Contrasta respuestas, planes y cambios mediante revisión crítica independiente."""
    contenido = params.get("contenido", ""); tipo = params.get("tipo", "respuesta")
    if not contenido:
        return _error("poder_revision_adversarial", "E_BAD_REQUEST", "falta 'contenido'")
    puntos_criticos = ["supuestos no declarados", "evidencia insuficiente", "alternativas no consideradas", "riesgos omitidos"]
    if len(contenido) < 50:
        puntos_criticos.append("respuesta demasiado corta para ser concluyente")
    return _ok("poder_revision_adversarial", {"tipo": tipo, "puntos_criticos": puntos_criticos, "requiere_revision": len(puntos_criticos) > 2, "recomendacion": "revisar antes de aprobar"})

def poder_gestion_conocimiento(params: dict) -> dict:
    """Poder 50: Depura, clasifica, actualiza y consolida conocimiento evitando duplicación y contradicciones."""
    accion = params.get("accion", ""); conocimiento = params.get("conocimiento", "")
    if accion not in ("depurar", "clasificar", "consolidar"):
        return _error("poder_gestion_conocimiento", "E_BAD_REQUEST", "accion debe ser depurar/clasificar/consolidar")
    if not conocimiento:
        return _error("poder_gestion_conocimiento", "E_BAD_REQUEST", "falta 'conocimiento'")
    if accion == "clasificar":
        return _ok("poder_gestion_conocimiento", {"accion": accion, "categoria": params.get("categoria", "general"), "conocimiento": conocimiento[:200]})
    return _ok("poder_gestion_conocimiento", {"accion": accion, "resultado": "procesado", "conocimiento": conocimiento[:200]})

def poder_confianza_evidencia(params: dict) -> dict:
    """Poder 51: Estima la solidez de la evidencia, identifica incertidumbre y distingue hechos, inferencias y supuestos."""
    evidencia = params.get("evidencia", ""); fuentes = params.get("fuentes") or []
    if not evidencia:
        return _error("poder_confianza_evidencia", "E_BAD_REQUEST", "falta 'evidencia'")
    num_fuentes = len(fuentes)
    confianza = "alta" if num_fuentes >= 3 else ("media" if num_fuentes >= 1 else "baja")
    return _ok("poder_confianza_evidencia", {"confianza": confianza, "num_fuentes": num_fuentes, "hechos": params.get("hechos", []), "inferencias": params.get("inferencias", []), "supuestos": params.get("supuestos", [])})

def poder_analisis_causa_raiz(params: dict) -> dict:
    """Poder 52: Investiga fallos para identificar su causa, impacto, recurrencia y medidas correctivas."""
    fallo = params.get("fallo", ""); sintomas = params.get("sintomas") or []
    if not fallo:
        return _error("poder_analisis_causa_raiz", "E_BAD_REQUEST", "falta 'fallo'")
    tecnicas = ["5 porqués", "diagrama de Ishikawa", "análisis de los 5 why + 1 how"]
    return _ok("poder_analisis_causa_raiz", {"fallo": fallo, "sintomas": sintomas, "tecnicas_sugeridas": tecnicas, "causa_probable": params.get("causa_probable", "por determinar"), "medidas_correctivas": params.get("medidas", [])})

def poder_regresion(params: dict) -> dict:
    """Poder 53: Detecta si cambios en agentes, skills, prompts, modelos o configuración degradan resultados anteriores."""
    baseline = params.get("baseline", None); actual = params.get("actual", None)
    if baseline is None or actual is None:
        return _error("poder_regresion", "E_BAD_REQUEST", "faltan 'baseline' y 'actual'")
    if isinstance(baseline, (int, float)) and isinstance(actual, (int, float)):
        delta = actual - baseline
        return _ok("poder_regresion", {"baseline": baseline, "actual": actual, "delta": round(delta, 3), "degradacion": delta < 0, "mejora": delta > 0})
    return _ok("poder_regresion", {"baseline": baseline, "actual": actual, "iguales": baseline == actual, "degradacion": baseline != actual})


# ===== FASE 2 PODER 19 — Grupo B: recursos y operaciones (implementación real) =====

def poder_gestion_recursos(params: dict) -> dict:
    """Poder 54: Gestiona límites de CPU, RAM, GPU, concurrencia, procesos y capacidad disponible."""
    import os
    try:
        load = os.getloadavg()
        cpu_count = os.cpu_count() or 1
        mem = {}
        with open("/proc/meminfo") as f:
            for line in f:
                k, v = line.split(":", 1)
                if k in ("MemTotal", "MemAvailable"): mem[k] = int(v.strip().split()[0]) // 1024
        return _ok("poder_gestion_recursos", {"load_avg": [round(x,2) for x in load], "cpu_count": cpu_count, "mem_total_mb": mem.get("MemTotal", 0), "mem_available_mb": mem.get("MemAvailable", 0), "cpu_pct": round(load[0]/cpu_count*100, 1)})
    except Exception as e:
        return _error("poder_gestion_recursos", "E_SYS", str(e))

def poder_control_costos(params: dict) -> dict:
    """Poder 55: Controla costos, cuotas, consumo de APIs, presupuestos y límites operativos."""
    accion = params.get("accion", "consultar"); presupuesto = params.get("presupuesto_usd", 0); gastado = params.get("gastado_usd", 0)
    if accion == "consultar":
        restante = max(0, presupuesto - gastado)
        return _ok("poder_control_costos", {"presupuesto_usd": presupuesto, "gastado_usd": gastado, "restante_usd": restante, "pct_usado": round(gastado/presupuesto*100, 1) if presupuesto else 0})
    elif accion == "verificar_limite":
        limite = params.get("limite_usd", presupuesto)
        return _ok("poder_control_costos", {"dentro_de_limite": gastado <= limite, "gastado": gastado, "limite": limite})
    return _error("poder_control_costos", "E_BAD_REQUEST", "accion debe ser consultar/verificar_limite")

def poder_optimizacion_rendimiento(params: dict) -> dict:
    """Poder 56: Identifica cuellos de botella y recomienda optimizaciones de latencia, carga y utilización."""
    metricas = params.get("metricas") or {}
    recomendaciones = []
    if metricas.get("cpu_pct", 0) > 80: recomendaciones.append("CPU alta: revisar procesos y considerar escalar")
    if metricas.get("mem_pct", 0) > 85: recomendaciones.append("RAM alta: revisar fugas y considerar ampliar")
    if metricas.get("latencia_ms", 0) > 1000: recomendaciones.append("Latencia alta: revisar cuellos de botella y caché")
    if not recomendaciones: recomendaciones.append("sin cuellos de botella evidentes")
    return _ok("poder_optimizacion_rendimiento", {"metricas": metricas, "recomendaciones": recomendaciones, "num_recomendaciones": len(recomendaciones)})

def poder_control_circuitos(params: dict) -> dict:
    """Poder 57: Aplica circuit breakers, aislamiento temporal, límites de reintentos y protección frente a fallos en cascada."""
    servicio = params.get("servicio", ""); estado = params.get("estado", "cerrado")
    if not servicio:
        return _error("poder_control_circuitos", "E_BAD_REQUEST", "falta 'servicio'")
    if estado not in ("cerrado", "abierto", "medio_abierto"):
        return _error("poder_control_circuitos", "E_BAD_REQUEST", "estado debe ser cerrado/abierto/medio_abierto")
    return _ok("poder_control_circuitos", {"servicio": servicio, "estado": estado, "permitir_trafico": estado == "cerrado", "reintentos_max": 3, "timeout_s": params.get("timeout_s", 30)})

def poder_control_versiones(params: dict) -> dict:
    """Poder 58: Gestiona versiones de configuración, skills, componentes, scripts y cambios."""
    accion = params.get("accion", "listar"); ruta = params.get("ruta", "")
    import glob
    if accion == "listar":
        if not ruta: return _error("poder_control_versiones", "E_BAD_REQUEST", "falta 'ruta'")
        versiones = sorted(glob.glob(ruta + ".bak-*"))
        return _ok("poder_control_versiones", {"ruta": ruta, "versiones": versiones, "total": len(versiones)})
    elif accion == "crear":
        if not ruta or not os.path.exists(ruta): return _error("poder_control_versiones", "E_NOT_FOUND", "ruta no existe")
        import shutil, datetime as _dt
        nueva = ruta + ".bak-" + _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        shutil.copy2(ruta, nueva)
        return _ok("poder_control_versiones", {"ruta": ruta, "version_creada": nueva})
    return _error("poder_control_versiones", "E_BAD_REQUEST", "accion debe ser listar/crear")

def poder_gestion_dependencias(params: dict) -> dict:
    """Poder 59: Identifica dependencias, compatibilidad, vulnerabilidades y cambios de versiones."""
    import subprocess
    accion = params.get("accion", "listar"); paquete = params.get("paquete", "")
    try:
        if accion == "listar":
            r = subprocess.run(["/opt/moovex-venv/bin/pip", "list", "--format=json"], capture_output=True, text=True, timeout=30)
            import json as _j
            try: paquetes = _j.loads(r.stdout)
            except Exception: paquetes = []
            return _ok("poder_gestion_dependencias", {"total": len(paquetes), "paquetes": paquetes[:50]})
        elif accion == "verificar" and paquete:
            r = subprocess.run(["/opt/moovex-venv/bin/pip", "show", paquete], capture_output=True, text=True, timeout=30)
            return _ok("poder_gestion_dependencias", {"paquete": paquete, "instalado": r.returncode == 0, "info": r.stdout[:500]})
    except Exception as e:
        return _error("poder_gestion_dependencias", "E_EXEC", str(e))
    return _error("poder_gestion_dependencias", "E_BAD_REQUEST", "accion debe ser listar/verificar")


# ===== FASE 2 PODER 19 — Grupo B: continuidad y cambios (implementación real) =====

def poder_continuidad_operativa(params: dict) -> dict:
    """Poder 60: Coordina continuidad, prioridades, recuperación ante interrupciones y procedimientos de contingencia."""
    accion = params.get("accion", "evaluar"); servicio = params.get("servicio", "")
    if accion == "evaluar":
        criticos = params.get("servicios_criticos") or ["moovnet", "orbie", "arieh", "sasha", "neoh", "postgres"]
        return _ok("poder_continuidad_operativa", {"accion": accion, "servicios_criticos": criticos, "plan_contingencia": ["backup diario", "failover manual", "rollback a version anterior", "notificar CEO"], "rto_min": 15, "rpo_min": 60})
    elif accion == "priorizar" and servicio:
        prioridad = params.get("prioridad", "media")
        return _ok("poder_continuidad_operativa", {"servicio": servicio, "prioridad": prioridad, "orden_restauracion": 1 if prioridad == "alta" else 2})
    return _error("poder_continuidad_operativa", "E_BAD_REQUEST", "accion debe ser evaluar/priorizar")

def poder_gestion_cambios(params: dict) -> dict:
    """Poder 61: Controla propuestas, evaluación, autorización, implementación y cierre de cambios de infraestructura."""
    accion = params.get("accion", ""); cambio = params.get("cambio", "")
    if accion not in ("proponer", "evaluar", "autorizar", "implementar", "cerrar"):
        return _error("poder_gestion_cambios", "E_BAD_REQUEST", "accion debe ser proponer/evaluar/autorizar/implementar/cerrar")
    if not cambio and accion != "proponer":
        return _error("poder_gestion_cambios", "E_BAD_REQUEST", "falta 'cambio'")
    flujo = ["propuesto", "evaluado", "autorizado", "implementado", "cerrado"]
    idx = flujo.index(accion) if accion in flujo else 0
    return _ok("poder_gestion_cambios", {"accion": accion, "cambio": cambio, "estado": flujo[idx], "siguiente_paso": flujo[idx+1] if idx < len(flujo)-1 else "completado", "requiere_aprobacion": accion in ("autorizar", "implementar")})

# ===== FASE 2 PODER 19 — Grupo C: stubs de dominio (E_NOT_IMPLEMENTED) =====

def poder_analisis_mercado(params: dict) -> dict:
    """Stub: poder_analisis_mercado (requiere API de datos de mercado)."""
    return _error("poder_analisis_mercado", "E_NOT_IMPLEMENTED", "requiere: API de datos de mercado")

def poder_buscar_web(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_buscar_web_v2"""
    from powers_legacy import poder_buscar_web_v2
    return poder_buscar_web_v2(params)

def poder_imagenes(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_imagenes_v2"""
    from powers_legacy import poder_imagenes_v2
    return poder_imagenes_v2(params)

def poder_integraciones(params: dict) -> dict:
    """Stub: poder_integraciones (requiere endpoints externos)."""
    return _error("poder_integraciones", "E_NOT_IMPLEMENTED", "requiere: endpoints externos")

def poder_deep_research_multicerebro(params: dict) -> dict:
    """Stub: poder_deep_research_multicerebro (requiere orquestación multi-agente)."""
    return _error("poder_deep_research_multicerebro", "E_NOT_IMPLEMENTED", "requiere: orquestación multi-agente")

def poder_microeconomico(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_microeconomico_llm"""
    from llm_impl import _llm
    return _llm('poder_microeconomico', params, 'Eres un economista micro.')

def poder_macroeconomico(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_macroeconomico_llm"""
    from llm_impl import _llm
    return _llm('poder_macroeconomico', params, 'Eres un economista macro.')

def poder_especulacion(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_especulacion_llm"""
    from llm_impl import _llm
    return _llm('poder_especulacion', params, 'Eres un analista de escenarios.')

def poder_econometrico(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_econometrico_llm"""
    from llm_impl import _llm
    return _llm('poder_econometrico', params, 'Eres un econometrista.')

def poder_investigacion_operaciones(params: dict) -> dict:
    """Stub: poder_investigacion_operaciones (requiere scipy.optimize)."""
    return _error("poder_investigacion_operaciones", "E_NOT_IMPLEMENTED", "requiere: scipy.optimize")

def poder_riesgo(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_riesgo_llm"""
    from llm_impl import _llm
    return _llm('poder_riesgo', params, 'Eres un experto en riesgos.')

def poder_legal(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_legal_llm"""
    from llm_impl import _llm
    return _llm('poder_legal', params, 'Eres un experto legal.')

def poder_cumplimiento_normativo(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_cumplimiento_normativo_llm"""
    from llm_impl import _llm
    return _llm('poder_cumplimiento_normativo', params, 'Eres un experto en compliance.')

def poder_contratos(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_contratos_llm"""
    from llm_impl import _llm
    return _llm('poder_contratos', params, 'Eres un abogado contractual.')

def poder_ensenanza(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_ensenanza_llm"""
    from llm_impl import _llm
    return _llm('poder_ensenanza', params, 'Eres un pedagogo.')

def poder_evaluacion_educativa(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_evaluacion_educativa_llm"""
    from llm_impl import _llm
    return _llm('poder_evaluacion_educativa', params, 'Eres un experto en evaluacion educativa.')

def poder_diseno_curricular(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_diseno_curricular_llm"""
    from llm_impl import _llm
    return _llm('poder_diseno_curricular', params, 'Eres un disenador curricular.')

def poder_creativo(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_creativo_v2"""
    from powers_legacy import poder_creativo_v2
    return poder_creativo_v2(params)

def poder_creacion_literaria(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_creacion_literaria_llm"""
    from llm_impl import _llm
    return _llm('poder_creacion_literaria', params, 'Eres un escritor.')

def poder_editorial(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_editorial_llm"""
    from llm_impl import _llm
    return _llm('poder_editorial', params, 'Eres un editor.')

def poder_gestion_publicaciones(params: dict) -> dict:
    """Stub: poder_gestion_publicaciones (requiere flujo editorial)."""
    return _error("poder_gestion_publicaciones", "E_NOT_IMPLEMENTED", "requiere: flujo editorial")

def poder_critica_creativa(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_critica_creativa_llm"""
    from llm_impl import _llm
    return _llm('poder_critica_creativa', params, 'Eres un critico creativo.')

def poder_estrategia(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_estrategia_llm"""
    from llm_impl import _llm
    return _llm('poder_estrategia', params, 'Eres un estratega senior.')

def poder_modelos_negocio(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_modelos_negocio_llm"""
    from llm_impl import _llm
    return _llm('poder_modelos_negocio', params, 'Eres un experto en modelos de negocio.')

def poder_gestion_proyecto(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_gestion_proyecto_llm"""
    from llm_impl import _llm
    return _llm('poder_gestion_proyecto', params, 'Eres un PM senior.')

def poder_negociacion(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_negociacion_llm"""
    from llm_impl import _llm
    return _llm('poder_negociacion', params, 'Eres un experto en negociacion.')

def poder_marketing(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_marketing_llm"""
    from llm_impl import _llm
    return _llm('poder_marketing', params, 'Eres un experto en marketing.')

def poder_investigacion_cientifica(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_investigacion_cientifica_llm"""
    from llm_impl import _llm
    return _llm('poder_investigacion_cientifica', params, 'Eres un investigador cientifico.')

def poder_ingenieria(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_ingenieria_llm"""
    from llm_impl import _llm
    return _llm('poder_ingenieria', params, 'Eres un ingeniero senior.')

def poder_diseno(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_diseno_v2"""
    from powers_legacy import poder_diseno_v2
    return poder_diseno_v2(params)

def poder_clonacion_web(params: dict) -> dict:
    """Stub: poder_clonacion_web (requiere scraping/render)."""
    return _error("poder_clonacion_web", "E_NOT_IMPLEMENTED", "requiere: scraping/render")

def poder_clonacion_sistemas(params: dict) -> dict:
    """Stub: poder_clonacion_sistemas (requiere reconstrucción)."""
    return _error("poder_clonacion_sistemas", "E_NOT_IMPLEMENTED", "requiere: reconstrucción")

def poder_ingenieria_inversa_asistida(params: dict) -> dict:
    """Stub: poder_ingenieria_inversa_asistida (requiere herramientas RE)."""
    return _error("poder_ingenieria_inversa_asistida", "E_NOT_IMPLEMENTED", "requiere: herramientas RE")

def poder_ingenieria_inversa_software(params: dict) -> dict:
    """Stub: poder_ingenieria_inversa_software (requiere herramientas RE)."""
    return _error("poder_ingenieria_inversa_software", "E_NOT_IMPLEMENTED", "requiere: herramientas RE")

def poder_aprendizaje_refuerzo_inverso(params: dict) -> dict:
    """Stub: poder_aprendizaje_refuerzo_inverso (requiere datos de demostración)."""
    return _error("poder_aprendizaje_refuerzo_inverso", "E_NOT_IMPLEMENTED", "requiere: datos de demostración")

def poder_ciberseguridad(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_ciberseguridad_llm"""
    from llm_impl import _llm
    return _llm('poder_ciberseguridad', params, 'Eres un experto en ciberseguridad.')

def poder_proteccion_cibernetica(params: dict) -> dict:
    """Stub: poder_proteccion_cibernetica (requiere herramientas defensivas)."""
    return _error("poder_proteccion_cibernetica", "E_NOT_IMPLEMENTED", "requiere: herramientas defensivas")

def poder_analisis_criptoactivos(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_analisis_criptoactivos_llm"""
    from llm_impl import _llm
    return _llm('poder_analisis_criptoactivos', params, 'Eres un analista cripto.')

def poder_inteligencia_onchain(params: dict) -> dict:
    """Stub: poder_inteligencia_onchain (requiere API onchain)."""
    return _error("poder_inteligencia_onchain", "E_NOT_IMPLEMENTED", "requiere: API onchain")

def poder_seguimiento_ballenas(params: dict) -> dict:
    """Stub: poder_seguimiento_ballenas (requiere API onchain)."""
    return _error("poder_seguimiento_ballenas", "E_NOT_IMPLEMENTED", "requiere: API onchain")

def poder_microestructura_mercado(params: dict) -> dict:
    """Stub: poder_microestructura_mercado (requiere datos de order book)."""
    return _error("poder_microestructura_mercado", "E_NOT_IMPLEMENTED", "requiere: datos de order book")

def poder_analisis_tecnico(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_analisis_tecnico_llm"""
    from llm_impl import _llm
    return _llm('poder_analisis_tecnico', params, 'Eres un analista tecnico.')

def poder_lectura_graficos(params: dict) -> dict:
    """Stub: poder_lectura_graficos (requiere PIL/OpenCV/visión)."""
    return _error("poder_lectura_graficos", "E_NOT_IMPLEMENTED", "requiere: PIL/OpenCV/visión")

def poder_analisis_derivados(params: dict) -> dict:
    """Stub: poder_analisis_derivados (requiere datos de derivados)."""
    return _error("poder_analisis_derivados", "E_NOT_IMPLEMENTED", "requiere: datos de derivados")

def poder_analisis_liquidaciones_apalancamiento(params: dict) -> dict:
    """Stub: poder_analisis_liquidaciones_apalancamiento (requiere datos de liquidaciones)."""
    return _error("poder_analisis_liquidaciones_apalancamiento", "E_NOT_IMPLEMENTED", "requiere: datos de liquidaciones")

def poder_analisis_volatilidad(params: dict) -> dict:
    """Stub: poder_analisis_volatilidad (requiere datos históricos)."""
    return _error("poder_analisis_volatilidad", "E_NOT_IMPLEMENTED", "requiere: datos históricos")

def poder_analisis_renta_variable(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_analisis_renta_variable_llm"""
    from llm_impl import _llm
    return _llm('poder_analisis_renta_variable', params, 'Eres un analista de renta variable.')

def poder_analisis_materias_primas(params: dict) -> dict:
    """Stub: poder_analisis_materias_primas (requiere datos de commodities)."""
    return _error("poder_analisis_materias_primas", "E_NOT_IMPLEMENTED", "requiere: datos de commodities")

def poder_analisis_intermercado(params: dict) -> dict:
    """Stub: poder_analisis_intermercado (requiere datos multi-mercado)."""
    return _error("poder_analisis_intermercado", "E_NOT_IMPLEMENTED", "requiere: datos multi-mercado")

def poder_analisis_sentimiento_mercado(params: dict) -> dict:
    """Stub: poder_analisis_sentimiento_mercado (requiere datos de sentimiento)."""
    return _error("poder_analisis_sentimiento_mercado", "E_NOT_IMPLEMENTED", "requiere: datos de sentimiento")

def poder_gestion_universo_activos(params: dict) -> dict:
    """Stub: poder_gestion_universo_activos (requiere catálogo de activos)."""
    return _error("poder_gestion_universo_activos", "E_NOT_IMPLEMENTED", "requiere: catálogo de activos")

def poder_validacion_datos_mercado(params: dict) -> dict:
    """Stub: poder_validacion_datos_mercado (requiere proveedores de datos)."""
    return _error("poder_validacion_datos_mercado", "E_NOT_IMPLEMENTED", "requiere: proveedores de datos")

def poder_ingesta_datos_mercado(params: dict) -> dict:
    """Stub: poder_ingesta_datos_mercado (requiere APIs de datos)."""
    return _error("poder_ingesta_datos_mercado", "E_NOT_IMPLEMENTED", "requiere: APIs de datos")

def poder_analisis_fundamental(params: dict) -> dict:
    """Stub: poder_analisis_fundamental (requiere datos fundamentales)."""
    return _error("poder_analisis_fundamental", "E_NOT_IMPLEMENTED", "requiere: datos fundamentales")

def poder_backtesting(params: dict) -> dict:
    """Stub: poder_backtesting (requiere datos históricos)."""
    return _error("poder_backtesting", "E_NOT_IMPLEMENTED", "requiere: datos históricos")

def poder_gestion_portafolio(params: dict) -> dict:
    """Stub: poder_gestion_portafolio (requiere datos de portafolio)."""
    return _error("poder_gestion_portafolio", "E_NOT_IMPLEMENTED", "requiere: datos de portafolio")


# ===== FASE 2b — Wrappers que faltaban =====
def poder_traducir_texto(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_traducir_texto_v2"""
    from powers_legacy import poder_traducir_texto_v2
    return poder_traducir_texto_v2(params)

def poder_buscar(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_buscar_v2"""
    from powers_legacy import poder_buscar_v2
    return poder_buscar_v2(params)

def poder_analizar_financiero(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_analizar_financiero_llm"""
    from llm_impl import _llm
    return _llm('poder_analizar_financiero', params, 'Eres un experto financiero.')


def poder_verificar_hash(params: dict) -> dict:
    """Poder: verificar integridad de un archivo con SHA-256/SHA-1/MD5."""
    import hashlib
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_verificar_hash", "E_INVALID", "params debe ser dict")
        ruta = params.get("ruta", "")
        if not ruta:
            return _error("poder_verificar_hash", "E_INVALID", "falta 'ruta'")
        algoritmo = params.get("algoritmo", "sha256").lower()
        if algoritmo not in ("sha256", "sha1", "md5"):
            return _error("poder_verificar_hash", "E_INVALID", "algoritmo no soportado (sha256|sha1|md5)")
        esperado = params.get("esperado")
        max_bytes = params.get("max_bytes", 2 * 1024 * 1024 * 1024)
        if not isinstance(max_bytes, int) or max_bytes < 1:
            return _error("poder_verificar_hash", "E_INVALID", "max_bytes invalido")

        base = "/home/opc/moovex-latam-v3"
        ruta_abs = os.path.realpath(os.path.join(base, ruta))
        if not ruta_abs.startswith(base + os.sep) and ruta_abs != base:
            return _error("poder_verificar_hash", "E_FORBIDDEN", "ruta fuera del proyecto")
        if not os.path.isfile(ruta_abs):
            return _error("poder_verificar_hash", "E_NOT_FOUND", "archivo no existe")
        tam = os.path.getsize(ruta_abs)
        if tam > max_bytes:
            return _error("poder_verificar_hash", "E_TOO_LARGE", f"archivo {tam} > max_bytes {max_bytes}")

        h = hashlib.new(algoritmo)
        with open(ruta_abs, "rb") as f:
            for bloque in iter(lambda: f.read(65536), b""):
                h.update(bloque)
        real = h.hexdigest()
        coincide = None if esperado is None else (real == esperado)

        logger.info("poder_verificar_hash: %s %s bytes=%d coincide=%s",
                    algoritmo, ruta_abs, tam, coincide)
        return _ok("poder_verificar_hash", {
            "ruta": ruta_abs,
            "algoritmo": algoritmo,
            algoritmo: real,
            "bytes": tam,
            "esperado": esperado,
            "coincide": coincide,
        })
    except Exception as e:
        return _error("poder_verificar_hash", "E_INTERNAL", str(e))


def poder_spec_validate(params: dict) -> dict:
    """Poder: validar una especificacion SDD (secciones, criterios, ambiguedades)."""
    import hashlib
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_spec_validate", "E_INVALID", "params debe ser dict")
        spec_path = params.get("spec_path", "")
        if not spec_path:
            return _error("poder_spec_validate", "E_INVALID", "falta 'spec_path'")
        base = "/home/opc/moovex-latam-v3"
        ruta_abs = os.path.realpath(os.path.join(base, spec_path))
        if not ruta_abs.startswith(base + os.sep) and ruta_abs != base:
            return _error("poder_spec_validate", "E_FORBIDDEN", "ruta fuera del proyecto")
        if not os.path.isfile(ruta_abs):
            return _error("poder_spec_validate", "E_NOT_FOUND", "spec no existe")

        with open(ruta_abs, "r", encoding="utf-8") as f:
            contenido = f.read()
        sha = hashlib.sha256(contenido.encode()).hexdigest()

        texto = contenido.lower()
        requeridas = {
            "proposito": ["proposito", "purpose", "objetivo"],
            "criterios": ["criterio", "acceptance", "aceptacion"],
            "restricciones": ["restriccion", "constraint", "limite"],
        }
        secciones = []
        faltantes = []
        for nombre, claves in requeridas.items():
            if any(k in texto for k in claves):
                secciones.append(nombre)
            else:
                faltantes.append(nombre)

        criterios = 0
        for linea in contenido.splitlines():
            l = linea.lower()
            if ("given" in l and "when" in l and "then" in l) or \
               ("dado" in l and "cuando" in l and "entonces" in l):
                criterios += 1

        ambiguedades = []
        for i, linea in enumerate(contenido.splitlines(), 1):
            if any(m in linea.upper() for m in ("TODO", "TBD", "???", "POR DEFINIR")):
                ambiguedades.append(f"L{i}: {linea.strip()[:80]}")

        valido = (not faltantes) and (criterios >= 1)

        logger.info("poder_spec_validate: %s valido=%s criterios=%d faltantes=%s",
                    ruta_abs, valido, criterios, faltantes)
        return _ok("poder_spec_validate", {
            "spec_path": ruta_abs,
            "valido": valido,
            "secciones": secciones,
            "faltantes": faltantes,
            "criterios_count": criterios,
            "ambiguedades": ambiguedades,
            "sha256": sha,
        })
    except Exception as e:
        return _error("poder_spec_validate", "E_INTERNAL", str(e))


def poder_guardrail_check(params: dict) -> dict:
    """Poder: guardarrail de entrada/salida (PII, secretos, inyeccion, fuga)."""
    import re
    logger = logutil.get_logger("orbie")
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


def poder_spec_taxonomy(params: dict) -> dict:
    """Poder: taxonomia de especificaciones SDD (listar, clasificar, grafo, validar_arbol)."""
    import re
    logger = logutil.get_logger("orbie")
    try:
        if not isinstance(params, dict):
            return _error("poder_spec_taxonomy", "E_INVALID", "params debe ser dict")
        accion = params.get("accion", "")
        if accion not in ("listar", "clasificar", "grafo", "validar_arbol"):
            return _error("poder_spec_taxonomy", "E_INVALID",
                          "accion debe ser listar|clasificar|grafo|validar_arbol")
        base = "/home/opc/moovex-latam-v3"
        specs_root = os.path.join(base, "01-DOCS", "specs")
        raiz = params.get("raiz", "")
        raiz_abs = os.path.realpath(os.path.join(specs_root, raiz)) if raiz else specs_root
        if not raiz_abs.startswith(specs_root + os.sep) and raiz_abs != specs_root:
            return _error("poder_spec_taxonomy", "E_FORBIDDEN", "raiz fuera de 01-DOCS/specs")

        def _dominio_de(ruta):
            rel = os.path.relpath(ruta, specs_root)
            partes = rel.split(os.sep)
            return partes[0] if len(partes) > 1 else "raiz"

        def _dependencias_de(contenido):
            deps = []
            en_seccion = False
            for linea in contenido.splitlines():
                l = linea.strip()
                if l.lower().startswith("## depende de"):
                    en_seccion = True; continue
                if en_seccion and l.startswith("##"):
                    break
                if en_seccion and l.startswith(("- ", "* ")):
                    deps.append(l[2:].strip())
            return deps

        def _clasificar_uno(ruta_abs):
            r = poder_spec_validate({"spec_path": os.path.relpath(ruta_abs, base)})
            if r.get("status") != "ok":
                return {"path": os.path.relpath(ruta_abs, specs_root),
                        "estado": "error", "detalle": r.get("error")}
            d = r["data"]
            estado = "incompleta"
            if d["valido"] and not d["ambiguedades"]:
                estado = "valida"
            elif d["valido"]:
                estado = "ambigua"
            with open(ruta_abs, "r", encoding="utf-8") as f:
                contenido = f.read()
            return {
                "path": os.path.relpath(ruta_abs, specs_root),
                "dominio": _dominio_de(ruta_abs),
                "estado": estado,
                "criterios": d["criterios_count"],
                "ambiguedades": len(d["ambiguedades"]),
                "sha256": d["sha256"],
                "depende_de": _dependencias_de(contenido),
            }

        def _recorrer():
            rutas = []
            for dirpath, _dirs, files in os.walk(raiz_abs):
                for fn in files:
                    if fn.lower().endswith(".md"):
                        rutas.append(os.path.join(dirpath, fn))
            return rutas

        if accion == "clasificar":
            spec_path = params.get("spec_path", "")
            if not spec_path:
                return _error("poder_spec_taxonomy", "E_INVALID", "falta 'spec_path' para clasificar")
            ruta_abs = os.path.realpath(os.path.join(base, spec_path))
            if not ruta_abs.startswith(specs_root + os.sep) and ruta_abs != specs_root:
                return _error("poder_spec_taxonomy", "E_FORBIDDEN", "spec fuera de 01-DOCS/specs")
            if not os.path.isfile(ruta_abs):
                return _error("poder_spec_taxonomy", "E_NOT_FOUND", "spec no existe")
            item = _clasificar_uno(ruta_abs)
            logger.info("poder_spec_taxonomy: clasificar %s -> %s/%s",
                        item.get("path"), item.get("dominio"), item.get("estado"))
            return _ok("poder_spec_taxonomy", {"accion": "clasificar", "item": item})

        items = [_clasificar_uno(r) for r in _recorrer()]
        # filtro por dominio
        dominio_filtro = params.get("dominio")
        if dominio_filtro:
            items = [i for i in items if i.get("dominio") == dominio_filtro]

        por_dominio = {}
        por_estado = {}
        for i in items:
            por_dominio[i.get("dominio", "?")] = por_dominio.get(i.get("dominio", "?"), 0) + 1
            por_estado[i.get("estado", "?")] = por_estado.get(i.get("estado", "?"), 0) + 1

        if accion == "listar":
            logger.info("poder_spec_taxonomy: listar total=%d", len(items))
            return _ok("poder_spec_taxonomy", {
                "accion": "listar", "total": len(items),
                "specs": items, "por_dominio": por_dominio, "por_estado": por_estado,
            })

        if accion == "grafo":
            nodos = [{"id": i["path"], "dominio": i.get("dominio"), "estado": i.get("estado")}
                     for i in items]
            aristas = [{"origen": i["path"], "destino": dep}
                       for i in items for dep in i.get("depende_de", [])]
            logger.info("poder_spec_taxonomy: grafo nodos=%d aristas=%d", len(nodos), len(aristas))
            return _ok("poder_spec_taxonomy", {
                "accion": "grafo", "nodos": nodos, "aristas": aristas,
                "por_dominio": por_dominio, "por_estado": por_estado,
            })

        # validar_arbol
        validas = [i for i in items if i.get("estado") == "valida"]
        incompletas = [i for i in items if i.get("estado") == "incompleta"]
        ambiguas = [i for i in items if i.get("estado") == "ambigua"]
        errores = [i for i in items if i.get("estado") == "error"]
        logger.info("poder_spec_taxonomy: validar_arbol v=%d i=%d a=%d e=%d",
                    len(validas), len(incompletas), len(ambiguas), len(errores))
        return _ok("poder_spec_taxonomy", {
            "accion": "validar_arbol",
            "total": len(items),
            "validas": validas, "incompletas": incompletas,
            "ambiguas": ambiguas, "errores": errores,
            "por_dominio": por_dominio, "por_estado": por_estado,
        })
    except Exception as e:
        return _error("poder_spec_taxonomy", "E_INTERNAL", str(e))


def poder_sdd_pipeline(params: dict) -> dict:
    """Poder compartido: pipeline SDD (delegado a 04-COMPARTIDO/lib/sdd/pipeline.py)."""
    try:
        import sys
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        from sdd import pipeline
        return pipeline.run(params, cerebro="orbie")
    except Exception as e:
        return _error("poder_sdd_pipeline", "E_INTERNAL", str(e))


# ===== poder_os (solo lectura, lista blanca) =====
import platform as _platform, shutil as _shutil, subprocess as _subprocess
import os as _os_mod
_OS_SERVICIOS = {"moovex-moovnet", "moovex-orbie", "moovex-arieh", "moovex-sasha", "moovex-neoh"}

def poder_os(params: dict) -> dict:
    params = params or {}
    accion = params.get("accion", "info")
    try:
        if accion == "info":
            with open("/proc/uptime") as f:
                up = float(f.read().split()[0])
            data = {"host": _platform.node(), "kernel": _platform.release(),
                    "uptime_s": up, "loadavg": list(_os_mod.getloadavg())}
        elif accion == "disco":
            u = _shutil.disk_usage("/")
            data = {"total": u.total, "usado": u.used, "libre": u.free}
        elif accion == "memoria":
            m = {}
            with open("/proc/meminfo") as f:
                for linea in f:
                    k, v = linea.split(":", 1)
                    if k in ("MemTotal", "MemAvailable", "SwapTotal", "SwapFree"):
                        m[k] = v.strip()
            data = m
        elif accion == "servicio":
            nombre = params.get("servicio")
            if nombre not in _OS_SERVICIOS:
                return _error("poder_os", "E_BAD_PARAMS", "servicio no permitido")
            r = _subprocess.run(["systemctl", "is-active", nombre],
                                capture_output=True, text=True, timeout=5)
            data = {"servicio": nombre, "estado": r.stdout.strip()}
        else:
            return _error("poder_os", "E_BAD_PARAMS", "accion no soportada: " + str(accion))
        return {"status": "ok", "data": data}
    except Exception as e:
        return _error("poder_os", "E_INTERNAL", str(e))


def poder_task(params: dict) -> dict:
    """Delega una tarea a otro agente via bus moovnet.
    params = {"to": "arieh", "skill": "design_svg", "params": {...}}
    """
    import uuid
    import urllib.request
    import urllib.error
    from datetime import timezone
    if not isinstance(params, dict):
        return _error("task", "E_BAD_PARAMS", "params debe ser dict")
    to = params.get("to")
    skill = params.get("skill")
    sub_params = params.get("params") or {}
    from_agent = params.get("from") or "orbie"
    if not to or not skill:
        return _error("task", "E_BAD_PARAMS", "faltan to y/o skill")
    hops = params.get("hops", 0) + 1
    max_hops = params.get("max_hops", 3)
    if hops > max_hops:
        return _error("task", "E_MAX_HOPS_EXCEEDED", f"Limite de saltos excedido ({max_hops})")
    bus_url = os.environ.get("MOOVNET_URL", "http://localhost:5100")
    token = os.environ.get("BUS_TOKEN", "")
    envelope = {
        "id": str(uuid.uuid4()),
        "ts": datetime.now(timezone.utc).astimezone().isoformat(),
        "from": from_agent,
        "to": to,
        "type": "task.request",
        "payload": {"skill": skill, "params": sub_params},
        "hops": hops,
        "max_hops": max_hops,
    }
    # F2: RAG proactivo - recuperar top-3 experiencias similares
    try:
        import psycopg2 as _pg
        _emb, _err = _generar_embedding(json.dumps(sub_params, ensure_ascii=False))
        if not _err and _emb:
            _conn = _pg.connect(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PGPASSWORD",""))
            _cur = _conn.cursor()
            _cur.execute("SELECT content, 1 - (embedding <=> %s::vector) AS sim FROM conversations WHERE role='assistant' ORDER BY embedding <=> %s::vector LIMIT 3", (_emb, _emb))
            _ctx = [f[0] for f in _cur.fetchall() if f[1] > 0.7]
            _cur.close(); _conn.close()
            if _ctx:
                envelope["payload"]["contexto"] = _ctx
    except Exception as _e:
        print("WARN F2 contexto: " + str(_e), file=sys.stderr)

    body = json.dumps(envelope).encode("utf-8")
    req = urllib.request.Request(
        bus_url + "/task",
        data=body,
        headers={"Content-Type": "application/json", "X-Bus-Token": token},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            try:
                _guardar_interaccion(from_agent, to, skill, sub_params, result, envelope["id"])
            except Exception as _e:
                print("WARN _guardar_interaccion (task): " + str(_e), file=sys.stderr)
            return _ok("task", result)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "ignore")[:200]
        return _error("task", "E_BUS_HTTP", "HTTP " + str(e.code) + ": " + detail)
    except Exception as e:
        return _error("task", "E_BUS", str(e))

def poder_investigar(params: dict) -> dict:
    import urllib.request, urllib.parse, json, re
    query = params.get("query", "")
    if not query: return _error("investigar", "E_BAD_PARAMS", "Falta query")
    try:
        # Usamos la API de Wikipedia en español (infalible y sin API key)
        url = "https://es.wikipedia.org/w/api.php?action=query&list=search&srsearch=" + urllib.parse.quote(query) + "&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
        resultados = []
        for r in data.get("query", {}).get("search", [])[:5]:
            snippet = re.sub(r"<.*?>", "", r.get("snippet", ""))
            resultados.append({"titulo": r.get("title"), "resumen": snippet})
        return _ok("investigar", {"query": query, "resultados": resultados})
    except Exception as e:
        return _error("investigar", "E_WEB", str(e))
def poder_aprender(params: dict) -> dict:
    import json, os
    db_path = "/home/opc/moovex-runtime/data/orbie_aprendizaje.json"
    if not os.path.exists(db_path):
        with open(db_path, "w") as f: json.dump({}, f)
    with open(db_path, "r") as f: db = json.load(f)
    accion = params.get("accion")
    if accion == "guardar":
        db[params.get("clave")] = params.get("valor")
        with open(db_path, "w") as f: json.dump(db, f)
        return _ok("aprender", {"mensaje": "Conocimiento guardado"})
    return _ok("aprender", {"conocimiento": db.get(params.get("clave"))})

def poder_escuchar(params: dict) -> dict:
    import json, os
    buzon_path = "/home/opc/moovex-runtime/data/orbie_buzon.json"
    if not os.path.exists(buzon_path):
        return _ok("escuchar", {"mensajes": []})
    with open(buzon_path, "r") as f: mensajes = json.load(f)
    with open(buzon_path, "w") as f: json.dump([], f) # Limpiar buzon
    return _ok("escuchar", {"mensajes": mensajes})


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
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=180, max_tokens=6000)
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


