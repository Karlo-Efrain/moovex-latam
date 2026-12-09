from .taxonomia_activos import clasificar_determinista, CATEGORIAS, COLISIONES_CONOCIDAS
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


def poder_memoria(params: dict) -> dict:
    """Poder 3: Guarda y consulta hechos en memoria (mem_neoh)."""
    from memoria.poder_embeddings import PoderEmbeddings
    accion = params.get("accion")
    if accion not in ("guardar", "consultar"):
        return _error("poder_memoria", "E_BAD_REQUEST", "accion debe ser 'guardar' o 'consultar'")
    try:
        mem = PoderEmbeddings("neoh")
        if accion == "guardar":
            texto = params.get("texto", "")
            if not texto:
                return _error("poder_memoria", "E_BAD_REQUEST", "falta 'texto' para guardar")
            mem_id = mem.remember(texto, metadata={"agente": "neoh", "tipo": "memoria"})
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
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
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
            "Analiza y especifica el plan de mantenimiento y evolucion. "
            "Devuelve JSON con SOLO estos 5 campos: "
            "{\"mantenimiento_preventivo\": {...}, \"mantenimiento_correctivo\": {...}, "
            "\"mantenimiento_evolutivo\": {...}, \"monitoreo\": {...}, \"actualizaciones\": {...}}\n\n"
            "Tipo de aplicacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso.", provider="deepseek", timeout=300, max_tokens=8000)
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
            "Devuelve JSON con SOLO estos 6 campos: "
            "{\"construccion\": {...}, \"configuracion\": {...}, \"despliegue\": {...}, "
            "\"infraestructura_cloud\": {...}, \"ci_cd\": {...}, \"monitoreo\": {...}}\n\n"
            "Tipo de aplicacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso.", provider="deepseek", timeout=300, max_tokens=8000)
        return _ok("poder_despliegue_devops_web", resultado)
    except Exception as e:
        return _error("poder_despliegue_devops_web", "E_INTERNAL", str(e))


def poder_diseno_grafico_profesional(params: dict) -> dict:
    """Poder: Analiza y especifica el diseno grafico profesional para campanas, carteles, folletos, banners, infografias y branding."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "digital")
        if not descripcion.strip():
            return _error("poder_diseno_grafico_profesional", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un director de arte y disenador grafico senior. "
            "Analiza y especifica el diseno grafico profesional completo. "
            "Devuelve JSON con: "
            "{\"brief\": {...}, \"composicion\": {...}, \"tipografia\": {...}, \"color\": {...}, "
            "\"branding\": {...}, \"piezas\": [...], \"especificaciones_tecnicas\": {...}}\n\n"
            "Tipo de diseno: " + tipo + "\n"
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


def poder_optimizacion_portafolios(params: dict) -> dict:
    """Poder: Optimiza carteras mediante diversificacion, correlaciones, frontera eficiente, modelos de Markowitz y asignacion ajustada al riesgo."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "markowitz")
        if not descripcion.strip():
            return _error("poder_optimizacion_portafolios", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un portfolio manager y quant senior especializado en optimizacion de carteras. "
            "Disena la optimizacion de portafolio completa. "
            "Devuelve JSON con: "
            "{\"brief_cartera\": {...}, \"analisis_y_datos\": {...}, \"modelo_y_metodologia\": {...}, "
            "\"construccion_y_optimizacion\": {...}, \"metricas_y_riesgo\": {...}, \"escenarios_y_backtesting\": {...}, "
            "\"rebalanceo_y_ejecucion\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de optimizacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_optimizacion_portafolios", resultado)
    except Exception as e:
        return _error("poder_optimizacion_portafolios", "E_INTERNAL", str(e))


def poder_asignacion_activos(params: dict) -> dict:
    """Poder: Disena la distribucion de capital entre acciones, bonos, fondos, materias primas, divisas, criptomonedas y efectivo, considerando objetivos y tolerancia al riesgo."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "estrategica")
        if not descripcion.strip():
            return _error("poder_asignacion_activos", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un asesor de inversion y estratega de asset allocation senior. "
            "Disena la asignacion de activos completa considerando objetivos y tolerancia al riesgo. "
            "Devuelve JSON con: "
            "{\"brief_asignacion\": {...}, \"perfil_y_tolerancia\": {...}, \"clases_de_activos\": {...}, "
            "\"asignacion_estrategica\": {...}, \"asignacion_tactica\": {...}, \"diversificacion_y_correlaciones\": {...}, "
            "\"metricas_y_seguimiento\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de asignacion: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_asignacion_activos", resultado)
    except Exception as e:
        return _error("poder_asignacion_activos", "E_INTERNAL", str(e))


def poder_analisis_divisas(params: dict) -> dict:
    """Poder: Estudia mercados Forex, pares de divisas, tipos de cambio, diferenciales de tasas, flujos internacionales y correlaciones monetarias."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "analisis")
        if not descripcion.strip():
            return _error("poder_analisis_divisas", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un estratega senior de mercados Forex y divisas. "
            "Realiza el analisis completo de divisas y mercado Forex. "
            "Devuelve JSON con: "
            "{\"brief_divisas\": {...}, \"pares_y_mercados\": {...}, \"tipos_de_cambio\": {...}, "
            "\"tasas_y_diferenciales\": {...}, \"flujos_y_posicionamiento\": {...}, \"correlaciones_monetarias\": {...}, "
            "\"escenarios_y_riesgos\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de analisis: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_analisis_divisas", resultado)
    except Exception as e:
        return _error("poder_analisis_divisas", "E_INTERNAL", str(e))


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


def poder_inteligencia_financiera(params: dict) -> dict:
    """Poder: Investiga movimientos de capital, grandes instituciones, fondos, bancos centrales, gestores de activos y flujos de inversion internacionales."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "flujos")
        if not descripcion.strip():
            return _error("poder_inteligencia_financiera", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un analista senior de inteligencia financiera y flujos de capital globales. "
            "Investiga y estructura el panorama completo de inteligencia financiera. "
            "Devuelve JSON con: "
            "{\"brief_inteligencia\": {...}, \"instituciones_y_actores\": {...}, \"flujos_de_capital\": {...}, "
            "\"bancos_centrales\": {...}, \"gestores_y_fondos\": {...}, \"senales_y_alertas\": {...}, "
            "\"escenarios_y_oportunidades\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de inteligencia: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_inteligencia_financiera", resultado)
    except Exception as e:
        return _error("poder_inteligencia_financiera", "E_INTERNAL", str(e))


def poder_analisis_ciclos_economicos(params: dict) -> dict:
    """Poder: Identifica fases de expansion, desaceleracion, recesion y recuperacion; analiza ciclos de liquidez, credito, activos y mercados."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "macro")
        if not descripcion.strip():
            return _error("poder_analisis_ciclos_economicos", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un macro strategist senior especializado en ciclos economicos. "
            "Analiza la fase del ciclo y los ciclos de liquidez, credito, activos y mercados. "
            "Devuelve JSON con: "
            "{\"brief_ciclos\": {...}, \"fase_actual\": {...}, \"ciclos_de_liquidez\": {...}, "
            "\"ciclos_de_credito\": {...}, \"ciclos_de_activos\": {...}, \"ciclos_de_mercados\": {...}, "
            "\"indicadores_y_senales\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de analisis: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_analisis_ciclos_economicos", resultado)
    except Exception as e:
        return _error("poder_analisis_ciclos_economicos", "E_INTERNAL", str(e))


def poder_estrategias_cuantitativas(params: dict) -> dict:
    """Poder: Disena y evalua estrategias cuantitativas, indicadores, modelos estadisticos, senales y sistemas de evaluacion de activos."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "sistematica")
        if not descripcion.strip():
            return _error("poder_estrategias_cuantitativas", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un quant researcher y portfolio manager senior. "
            "Disena y evalua la estrategia cuantitativa completa. "
            "Devuelve JSON con: "
            "{\"brief_quant\": {...}, \"datos_y_features\": {...}, \"modelos_estadisticos\": {...}, "
            "\"senales_y_estrategias\": {...}, \"backtesting\": {...}, \"evaluacion_y_metricas\": {...}, "
            "\"riesgos_y_limites\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de estrategia: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_estrategias_cuantitativas", resultado)
    except Exception as e:
        return _error("poder_estrategias_cuantitativas", "E_INTERNAL", str(e))


def poder_inteligencia_onchain(params: dict) -> dict:
    """Poder: Analiza MVRV, SOPR, HODL Waves, edad de monedas, exchange inflows/outflows, actividad de direcciones, realized cap y metricas de acumulacion y distribucion."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "bitcoin")
        if not descripcion.strip():
            return _error("poder_inteligencia_onchain", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un analista senior on-chain especializado en criptoactivos. "
            "Analiza la inteligencia on-chain completa de la red descrita. "
            "Devuelve JSON con: "
            "{\"brief_onchain\": {...}, \"metricas_core\": {...}, \"hodl_waves_y_edad\": {...}, "
            "\"flujos_exchange\": {...}, \"actividad_direcciones\": {...}, \"acumulacion_distribucion\": {...}, "
            "\"senales_y_alertas\": {...}, \"entregables_y_aplicaciones\": {...}}\n\n"
            "Tipo de red: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_inteligencia_onchain", resultado)
    except Exception as e:
        return _error("poder_inteligencia_onchain", "E_INTERNAL", str(e))


def poder_analisis_flujos_correlaciones_crypto(params: dict) -> dict:
    """Poder: Estudia CVD, DXY, liquidez global, M2, BTC.D, ETH/BTC, TOTAL, TOTAL2 y TOTAL3; identifica correlaciones, desacoplamientos y rotaciones de capital."""
    try:
        descripcion = params.get("descripcion", "")
        tipo = params.get("tipo", "crypto_macro")
        if not descripcion.strip():
            return _error("poder_analisis_flujos_correlaciones_crypto", "E_BAD_REQUEST", "falta 'descripcion'")
        prompt = (
            "Eres un analista senior de flujos de capital y correlaciones en criptoactivos y macro. "
            "Analiza los flujos, correlaciones, desacoplamientos y rotaciones de capital en el ecosistema crypto. "
            "Devuelve JSON con: "
            "{\"brief_flujos_crypto\": {...}, \"metricas_de_flujo\": {...}, \"macro_y_liquidez\": {...}, "
            "\"dominancia_y_pares\": {...}, \"correlaciones\": {...}, \"desacoplamientos\": {...}, "
            "\"rotaciones_de_capital\": {...}, \"senales_y_entregables\": {...}}\n\n"
            "Tipo de analisis: " + tipo + "\n"
            "Descripcion: " + descripcion
        )
        resultado = llm_client.ask_json(prompt, system="Responde SOLO con JSON valido. Se conciso pero completo.", provider="deepseek", timeout=300, max_tokens=12000)
        return _ok("poder_analisis_flujos_correlaciones_crypto", resultado)
    except Exception as e:
        return _error("poder_analisis_flujos_correlaciones_crypto", "E_INTERNAL", str(e))
