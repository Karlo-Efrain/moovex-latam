"""Implementacion de los 6 wrappers legacy de ORBIE.

Fase 2b. Autocontenida:
- No importa de powers.py (evita ciclo con powers_legacy).
- Copia _ok/_error localmente.
- Resuelve los modulos legacy igual que powers_legacy.py.

Los 6 wrappers son: imagenes, diseno, creativo, traducir_texto,
buscar_web, buscar.
"""
import sys

sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base')
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/orbis_legacy')
sys.path.insert(0, '/home/opc/moovex-latam-v3/30-INTEGRACIONES')


def _ok(poder, data):
    return {"status": "ok", "poder": poder, "data": data}


def _error(poder, code, detail):
    return {"status": "error", "poder": poder, "error": {"code": code, "detail": detail}}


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


def poder_buscar_v2(params):
    try:
        from semantic_search import buscar_en_documentos
        r = buscar_en_documentos(params.get('palabra', ''))
        return _ok('poder_buscar', {'resultado': r})
    except Exception as e:
        return _error('poder_buscar', 'E_LEGACY', str(e))
