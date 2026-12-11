"""Poderes legacy de Orbis + wrappers LLM. Fase 2b Poder 19."""
import sys, os
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base')
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/orbis_legacy')
sys.path.insert(0, '/home/opc/moovex-latam-v3/30-INTEGRACIONES')
sys.path.insert(0, '/home/opc/moovex-latam-v3/02-AGENTES/orbie/poderes')
from powers import _ok, _error

# ===== A) Wrappers de poderes legacy =====
def poder_imagenes_v2(params):
    try:
        from image_processor import redimensionar_imagen
        from image_optimizer import optimizar_imagen_webp
        accion = params.get('accion', 'redimensionar')
        ruta = params.get('ruta', '')
        if accion == 'optimizar':
            r = optimizar_imagen_webp(ruta, params.get('calidad', 80))
        else:
            r = redimensionar_imagen(ruta, params.get('ancho', 800), params.get('alto', 600))
        return _ok('poder_imagenes', {'resultado': r})
    except Exception as e:
        return _error('poder_imagenes', 'E_LEGACY', str(e))

def poder_diseno_v2(params):
    try:
        from svg_generator import generar_logo_svg
        from web_designer import generar_pagina_web, generar_paleta_colores
        accion = params.get('accion', 'logo')
        if accion == 'logo':
            r = generar_logo_svg(params.get('texto', 'MOOVEX'))
        elif accion == 'pagina':
            r = generar_pagina_web(params.get('titulo', 'MOOVEX'), params.get('descripcion', ''))
        else:
            r = generar_paleta_colores(params.get('tema', 'aleatorio'))
        return _ok('poder_diseno', {'resultado': r})
    except Exception as e:
        return _error('poder_diseno', 'E_LEGACY', str(e))

def poder_creativo_v2(params):
    try:
        from animator import generar_animacion_css
        accion = params.get('accion', 'animacion')
        if accion == 'reel':
            try:
                from reel_creator import crear_reel
                r = crear_reel(params.get('texto', ''))
            except ImportError as ie:
                return _error('poder_creativo', 'E_DEP', 'reel requiere moviepy: ' + str(ie))
        else:
            r = generar_animacion_css(params.get('tipo', 'pulso'))
        return _ok('poder_creativo', {'resultado': r})
    except Exception as e:
        return _error('poder_creativo', 'E_LEGACY', str(e))

def poder_traducir_texto_v2(params):
    try:
        from translator import traducir_texto
        r = traducir_texto(params.get('texto', ''), params.get('idioma', 'en'))
        return _ok('poder_traducir_texto', {'resultado': r})
    except Exception as e:
        return _error('poder_traducir_texto', 'E_LEGACY', str(e))

def poder_analizar_codigo_v2(params):
    try:
        from code_analyzer import analizar_codigo
        from code_debugger import depurar_codigo
        accion = params.get('accion', 'analizar')
        if accion == 'depurar':
            r = depurar_codigo(params.get('ruta', ''))
        else:
            r = analizar_codigo(params.get('ruta', ''))
        return _ok('poder_analizar_codigo', {'resultado': r})
    except Exception as e:
        return _error('poder_analizar_codigo', 'E_LEGACY', str(e))

def poder_programar_sistema_v2(params):
    try:
        from code_generator import generar_codigo
        from app_generator import generar_app
        accion = params.get('accion', 'codigo')
        if accion == 'app':
            r = generar_app(params.get('nombre', 'app'))
        else:
            r = generar_codigo(params.get('descripcion', ''), params.get('lenguaje', 'python'))
        return _ok('poder_programar_sistema', {'resultado': r})
    except Exception as e:
        return _error('poder_programar_sistema', 'E_LEGACY', str(e))

def poder_gestion_cambios_v2(params):
    try:
        from cron_manager import crear_tarea, listar_tareas
        accion = params.get('accion', 'listar')
        if accion == 'crear':
            r = crear_tarea(params.get('comando', ''), params.get('horario', 'daily'))
        else:
            r = listar_tareas()
        return _ok('poder_gestion_cambios', {'resultado': r})
    except Exception as e:
        return _error('poder_gestion_cambios', 'E_LEGACY', str(e))

def poder_bdatos_v2(params):
    try:
        from database_manager import consultar_datos
        r = consultar_datos(params.get('db', ''), params.get('tabla', ''), params.get('condicion', ''))
        return _ok('poder_bdatos', {'resultado': r})
    except Exception as e:
        return _error('poder_bdatos', 'E_LEGACY', str(e))

def poder_seguridad_ejecucion_v2(params):
    try:
        from data_shield import detectar_datos_sensibles, anonimizar_texto
        accion = params.get('accion', 'detectar')
        if accion == 'anonimizar':
            r = anonimizar_texto(params.get('texto', ''))
        else:
            r = detectar_datos_sensibles(params.get('texto', ''))
        return _ok('poder_seguridad_ejecucion', {'resultado': r})
    except Exception as e:
        return _error('poder_seguridad_ejecucion', 'E_LEGACY', str(e))

def poder_gestion_conocimiento_v2(params):
    try:
        from almanac_memory import consultar_evento
        r = consultar_evento(params.get('fecha', ''))
        return _ok('poder_gestion_conocimiento', {'resultado': r})
    except Exception as e:
        return _error('poder_gestion_conocimiento', 'E_LEGACY', str(e))

def poder_leer_archivo_v2(params):
    try:
        from book_reader import leer_libro
        r = leer_libro(params.get('ruta', ''), params.get('paginas', 10))
        return _ok('poder_leer_archivo', {'resultado': r})
    except Exception as e:
        return _error('poder_leer_archivo', 'E_LEGACY', str(e))

def poder_buscar_web_v2(params):
    try:
        from maps_tools import generar_mapa
        from weather_tools import consultar_clima
        accion = params.get('accion', 'clima')
        if accion == 'mapa':
            r = generar_mapa(params.get('lat', 0), params.get('lon', 0))
        else:
            r = consultar_clima(params.get('ciudad', ''))
        return _ok('poder_buscar_web', {'resultado': r})
    except Exception as e:
        return _error('poder_buscar_web', 'E_LEGACY', str(e))

def poder_memoria_v2(params):
    try:
        from memory import obtener_historial
        r = obtener_historial(params.get('dias', 0))
        return _ok('poder_memoria', {'resultado': r})
    except Exception as e:
        return _error('poder_memoria', 'E_LEGACY', str(e))

def poder_mapear_sistema_v2(params):
    try:
        from system_awareness import mapear_sistema
        r = mapear_sistema()
        return _ok('poder_mapear_sistema', {'resultado': r})
    except Exception as e:
        return _error('poder_mapear_sistema', 'E_LEGACY', str(e))

def poder_estado_sistema_v2(params):
    try:
        from system_monitor import estado_sistema
        r = estado_sistema()
        return _ok('poder_estado_sistema', {'resultado': r})
    except Exception as e:
        return _error('poder_estado_sistema', 'E_LEGACY', str(e))

def poder_buscar_v2(params):
    try:
        from semantic_search import buscar_en_documentos
        r = buscar_en_documentos(params.get('palabra', ''))
        return _ok('poder_buscar', {'resultado': r})
    except Exception as e:
        return _error('poder_buscar', 'E_LEGACY', str(e))

def poder_ejecutar_comando_v2(params):
    try:
        from command_executor import ejecutar_comando
        from script_runner import ejecutar_script
        accion = params.get('accion', 'comando')
        if accion == 'script':
            r = ejecutar_script(params.get('nombre', ''), params.get('lenguaje', 'python'))
        else:
            r = ejecutar_comando(params.get('comando', ''), params.get('confirmado', False))
        return _ok('poder_ejecutar_comando', {'resultado': r})
    except Exception as e:
        return _error('poder_ejecutar_comando', 'E_LEGACY', str(e))

def poder_crear_archivo_v2(params):
    try:
        from file_manager import crear_archivo
        r = crear_archivo(params.get('ruta', ''), params.get('contenido', ''))
        return _ok('poder_crear_archivo', {'resultado': r})
    except Exception as e:
        return _error('poder_crear_archivo', 'E_LEGACY', str(e))

# ===== B) Wrappers LLM (stubs de dominio) =====
def _llm(poder, params, contexto):
    try:
        from premium_router import enrutar_premium
        prompt = params.get('texto') or params.get('consulta') or str(params)
        r = enrutar_premium(prompt, contexto=contexto)
        if r:
            return _ok(poder, {'analisis': r})
        return _error(poder, 'E_LLM', 'sin respuesta')
    except Exception as e:
        return _error(poder, 'E_LLM', str(e))

def poder_legal_llm(params): return _llm('poder_legal', params, 'Eres un experto legal.')
def poder_analizar_financiero_llm(params): return _llm('poder_analizar_financiero', params, 'Eres un experto financiero.')
def poder_marketing_llm(params): return _llm('poder_marketing', params, 'Eres un experto en marketing.')
def poder_estrategia_llm(params): return _llm('poder_estrategia', params, 'Eres un estratega senior.')
def poder_negociacion_llm(params): return _llm('poder_negociacion', params, 'Eres un experto en negociacion.')
def poder_modelos_negocio_llm(params): return _llm('poder_modelos_negocio', params, 'Eres un experto en modelos de negocio.')
def poder_gestion_proyecto_llm(params): return _llm('poder_gestion_proyecto', params, 'Eres un PM senior.')
def poder_microeconomico_llm(params): return _llm('poder_microeconomico', params, 'Eres un economista micro.')
def poder_macroeconomico_llm(params): return _llm('poder_macroeconomico', params, 'Eres un economista macro.')
def poder_especulacion_llm(params): return _llm('poder_especulacion', params, 'Eres un analista de escenarios.')
def poder_econometrico_llm(params): return _llm('poder_econometrico', params, 'Eres un econometrista.')
def poder_riesgo_llm(params): return _llm('poder_riesgo', params, 'Eres un experto en riesgos.')
def poder_cumplimiento_normativo_llm(params): return _llm('poder_cumplimiento_normativo', params, 'Eres un experto en compliance.')
def poder_contratos_llm(params): return _llm('poder_contratos', params, 'Eres un abogado contractual.')
def poder_ensenanza_llm(params): return _llm('poder_ensenanza', params, 'Eres un pedagogo.')
def poder_evaluacion_educativa_llm(params): return _llm('poder_evaluacion_educativa', params, 'Eres un experto en evaluacion educativa.')
def poder_diseno_curricular_llm(params): return _llm('poder_diseno_curricular', params, 'Eres un disenador curricular.')
def poder_creativo_llm(params): return _llm('poder_creativo', params, 'Eres un creativo senior.')
def poder_creacion_literaria_llm(params): return _llm('poder_creacion_literaria', params, 'Eres un escritor.')
def poder_editorial_llm(params): return _llm('poder_editorial', params, 'Eres un editor.')
def poder_critica_creativa_llm(params): return _llm('poder_critica_creativa', params, 'Eres un critico creativo.')
def poder_investigacion_cientifica_llm(params): return _llm('poder_investigacion_cientifica', params, 'Eres un investigador cientifico.')
def poder_ingenieria_llm(params): return _llm('poder_ingenieria', params, 'Eres un ingeniero senior.')
def poder_diseno_llm(params): return _llm('poder_diseno', params, 'Eres un disenador senior.')
def poder_ciberseguridad_llm(params): return _llm('poder_ciberseguridad', params, 'Eres un experto en ciberseguridad.')
def poder_analisis_criptoactivos_llm(params): return _llm('poder_analisis_criptoactivos', params, 'Eres un analista cripto.')
def poder_analisis_tecnico_llm(params): return _llm('poder_analisis_tecnico', params, 'Eres un analista tecnico.')
def poder_analisis_renta_variable_llm(params): return _llm('poder_analisis_renta_variable', params, 'Eres un analista de renta variable.')
