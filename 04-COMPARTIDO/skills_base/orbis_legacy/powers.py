import os
import re
from datetime import datetime

def poder_modificar_pagina(texto):
    match = re.search(r'[/\w\-\.]+\.html', texto)
    archivo = match.group(0) if match else "index.html"
    if not archivo.startswith('/'): archivo = f'/home/opc/moovex-latam/{archivo}'
    if "contenido:" in texto.lower():
        nuevo_contenido = texto.split("contenido:")[1].strip()
        with open(archivo, "w", encoding="utf-8") as f: f.write(nuevo_contenido)
        return f"✅ Página '{archivo}' modificada exitosamente."
    return "⚠️ Formato: modifica la pagina 'index.html' contenido: <html>...</html>"

def poder_estado_sistema(texto):
    import psutil
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent
    return f"📊 **Estado del Sistema:**\n- CPU: {cpu}%\n- RAM: {ram}%\n- Disco: {disco}%"

def poder_memoria(texto, historial):
    total = len(historial)
    return f"🧠 Sí, recuerdo. Hoy hemos hablado {total} veces."

# PODER 4: LECTURA DE ARCHIVOS
def poder_leer_archivo(texto):
    import re
    match = re.search(r'[/\w\-\.]+\.(md|txt|json|py|html|css|js|pdf|sqlite)', texto)
    if not match:
        return "⚠️ No detecté una ruta de archivo válida."
    ruta = match.group(0)
    if not ruta.startswith('/'):
        ruta = f'/home/opc/moovex-latam/cerebros/orbis/{ruta}'
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            contenido = f.read()
        return f"📄 Contenido del archivo {ruta}:\n\n{contenido[:2000]}"
    except Exception as e:
        return f"❌ Error al leer el archivo: {str(e)}"

# PODER 5: BÚSQUEDA SEMÁNTICA
def poder_buscar(texto):
    import re
    match = re.search(r'["\']([^"\']+)["\']', texto)
    palabra = match.group(1) if match else texto.lower().split("busca")[-1].strip()
    if not palabra:
        return "⚠️ No detecté la palabra a buscar."
    try:
        from skills.semantic_search import buscar_en_documentos
        resultados = buscar_en_documentos(palabra)
        if resultados:
            respuesta = f"🔍 **Resultados para '{palabra}':**\n\n"
            for r in resultados[:5]:
                respuesta += f"📄 {r['archivo']} (línea {r['linea']}):\n{r['fragmento']}\n\n"
            return respuesta
        return f"❌ No se encontraron coincidencias para '{palabra}'."
    except Exception as e:
        return f"❌ Error en la búsqueda: {str(e)}"

# PODER 6: CONCIENCIA SITUACIONAL
def poder_mapear_sistema(texto):
    try:
        from skills.system_awareness import mapear_sistema
        resumen = mapear_sistema()
        return f"🗺️ **Mapa del Sistema:**\n\n- Archivos: {resumen['total_archivos']}\n- Carpetas: {resumen['total_carpetas']}\n- Handoffs: {len(resumen['handoffs'])}"
    except Exception as e:
        return f"❌ Error al mapear el sistema: {str(e)}"

# PODER 7: ANÁLISIS DE CÓDIGO
def poder_analizar_codigo(texto):
    import re
    match = re.search(r'[/\w\-\.]+\.(py|js|html|css)', texto)
    if not match:
        return "⚠️ No detecté una ruta de archivo válida."
    ruta = match.group(0)
    if not ruta.startswith('/'):
        ruta = f'/home/opc/moovex-latam/{ruta}'
    try:
        from skills.code_analyzer import analizar_codigo
        errores = analizar_codigo(ruta)
        return f"🔎 **Análisis de {ruta}:**\n\n" + "\n".join(errores)
    except Exception as e:
        return f"❌ Error al analizar el código: {str(e)}"

# PODER 8: GESTIÓN DE ARCHIVOS
def poder_crear_archivo(texto):
    import re
    match = re.search(r'["\']([^"\']+)["\']', texto)
    if not match:
        return "⚠️ No detecté la ruta del archivo."
    ruta = match.group(1)
    try:
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write("Archivo creado por O.R.B.I.S.")
        return f"✅ Archivo creado: {ruta}"
    except Exception as e:
        return f"❌ Error al crear el archivo: {str(e)}"

# PODER 9: EJECUCIÓN DE COMANDOS
def poder_ejecutar_comando(texto):
    import re
    import subprocess
    match = re.search(r'["\']([^"\']+)["\']', texto)
    if not match:
        return "⚠️ No detecté el comando."
    comando = match.group(1)
    try:
        resultado = subprocess.run(comando, shell=True, capture_output=True, text=True, timeout=30)
        if resultado.returncode == 0:
            return f"✅ **Comando ejecutado:** `{comando}`\n\n**Salida:**\n{resultado.stdout[:1000]}"
        return f"❌ **Error:** {resultado.stderr[:1000]}"
    except Exception as e:
        return f"❌ Error al ejecutar el comando: {str(e)}"

# PODER 10: CRON
def poder_crear_tarea(texto):
    import re
    match_cmd = re.search(r'comando\s+["\']([^"\']+)["\']', texto)
    match_hor = re.search(r'horario\s+["\']([^"\']+)["\']', texto)
    match_com = re.search(r'comentario\s+["\']([^"\']+)["\']', texto)
    if not match_cmd or not match_hor:
        return "⚠️ Formato: programa una tarea comando 'ls -la' horario '0 3 * * *' comentario 'backup'"
    comando = match_cmd.group(1)
    horario = match_hor.group(1)
    comentario = match_com.group(1) if match_com else "O.R.B.I.S. Auto"
    try:
        from skills.cron_manager import crear_tarea
        return crear_tarea(comando, horario, comentario)
    except Exception as e:
        return f"❌ Error al crear tarea: {str(e)}"

# PODER 11: DISEÑO WEB
def poder_generar_pagina(texto):
    import re
    match_titulo = re.search(r'titulo\s+["\']([^"\']+)["\']', texto)
    match_desc = re.search(r'descripcion\s+["\']([^"\']+)["\']', texto)
    match_paleta = re.search(r'paleta\s+["\']([^"\']+)["\']', texto)
    titulo = match_titulo.group(1) if match_titulo else "MOOVEX LATAM"
    desc = match_desc.group(1) if match_desc else "Sistema de Inteligencia"
    paleta = match_paleta.group(1) if match_paleta else "cyberpunk"
    try:
        from skills.web_designer import generar_pagina_web
        return generar_pagina_web(titulo, desc, paleta)
    except Exception as e:
        return f"❌ Error al generar página: {str(e)}"

# PODER 12: MANIPULACIÓN DE IMÁGENES
def poder_redimensionar_imagen(texto):
    import re
    match_ruta = re.search(r'["\']([^"\']+)["\']', texto)
    match_ancho = re.search(r'ancho\s+(\d+)', texto)
    match_alto = re.search(r'alto\s+(\d+)', texto)
    if not match_ruta or not match_ancho or not match_alto:
        return "⚠️ Formato: redimensiona la imagen 'workspace/foto.png' ancho 400 alto 300"
    try:
        from skills.image_processor import redimensionar_imagen
        return redimensionar_imagen(match_ruta.group(1), int(match_ancho.group(1)), int(match_alto.group(1)))
    except Exception as e:
        return f"❌ Error al redimensionar: {str(e)}"

# PODER 13: SVG
def poder_generar_logo_svg(texto):
    import re
    match_texto = re.search(r'texto\s+["\']([^"\']+)["\']', texto)
    match_color = re.search(r'color\s+["\']([^"\']+)["\']', texto)
    texto_logo = match_texto.group(1) if match_texto else "MOOVEX"
    color = match_color.group(1) if match_color else "#00e5ff"
    try:
        from skills.svg_generator import generar_logo_svg
        return generar_logo_svg(texto_logo, color)
    except Exception as e:
        return f"❌ Error al generar SVG: {str(e)}"

# PODER 14: OPTIMIZACIÓN WEBP
def poder_optimizar_imagen(texto):
    import re
    match_ruta = re.search(r'["\']([^"\']+)["\']', texto)
    match_calidad = re.search(r'calidad\s+(\d+)', texto)
    if not match_ruta:
        return "⚠️ Formato: optimiza la imagen 'workspace/foto.png' calidad 80"
    try:
        from skills.image_optimizer import optimizar_imagen_webp
        return optimizar_imagen_webp(match_ruta.group(1), int(match_calidad.group(1)) if match_calidad else 80)
    except Exception as e:
        return f"❌ Error al optimizar: {str(e)}"

# PODER 15: TRADUCCIÓN
def poder_traducir_texto(texto):
    import re
    match_texto = re.search(r'texto\s+["\']([^"\']+)["\']', texto)
    match_idioma = re.search(r'idioma\s+["\']([^"\']+)["\']', texto)
    if not match_texto:
        return "⚠️ Formato: traduce el texto 'Hello world' idioma 'es'"
    try:
        from skills.translator import traducir_texto
        return traducir_texto(match_texto.group(1), match_idioma.group(1) if match_idioma else "es")
    except Exception as e:
        return f"❌ Error al traducir: {str(e)}"

# PODER 16: ANIMACIONES CSS/JS
def poder_generar_animacion(texto):
    import re
    match_tipo = re.search(r'tipo\s+["\']([^"\']+)["\']', texto)
    match_duracion = re.search(r'duracion\s+["\']([^"\']+)["\']', texto)
    if not match_tipo:
        return "⚠️ Formato: genera una animacion tipo 'pulso' duracion '1s'"
    try:
        from skills.animator import generar_animacion_css
        return generar_animacion_css(match_tipo.group(1), match_duracion.group(1) if match_duracion else "1s")
    except Exception as e:
        return f"❌ Error al generar animación: {str(e)}"

# PODER 17: ANÁLISIS DE DISEÑO UX/UI
def poder_analizar_ux_ui(texto):
    import re
    match_ruta = re.search(r'["\']([^"\']+)["\']', texto)
    ruta_archivo = match_ruta.group(1) if match_ruta else "/home/opc/moovex-latam/index.html"
    try:
        from skills.ux_analyzer import analizar_ux_ui
        return analizar_ux_ui(ruta_archivo)
    except Exception as e:
        return f"❌ Error al analizar UX/UI: {str(e)}"

# PODER 18: GENERACIÓN DE CÓDIGO
def poder_generar_codigo(texto):
    import re
    match_desc = re.search(r'descripcion\s+["\']([^"\']+)["\']', texto)
    match_lenguaje = re.search(r'lenguaje\s+["\']([^"\']+)["\']', texto)
    match_nombre = re.search(r'nombre\s+["\']([^"\']+)["\']', texto)
    if not match_desc:
        return "⚠️ Formato: genera codigo descripcion 'Un script que diga Hola' lenguaje 'python'"
    try:
        from skills.code_generator import generar_codigo
        return generar_codigo(match_desc.group(1), match_lenguaje.group(1) if match_lenguaje else "python", match_nombre.group(1) if match_nombre else None)
    except Exception as e:
        return f"❌ Error al generar código: {str(e)}"

# PODER 19: DEPURACIÓN DE CÓDIGO
def poder_depurar_codigo(texto):
    import re
    match_ruta = re.search(r'["\']([^"\']+)["\']', texto)
    match_lenguaje = re.search(r'lenguaje\s+["\']([^"\']+)["\']', texto)
    if not match_ruta:
        return "⚠️ Formato: depura el codigo 'workspace/codigo.py' lenguaje 'python'"
    try:
        from skills.code_debugger import depurar_codigo
        return depurar_codigo(match_ruta.group(1), match_lenguaje.group(1) if match_lenguaje else "python")
    except Exception as e:
        return f"❌ Error al depurar código: {str(e)}"

# PODER 20: EJECUCIÓN DE SCRIPTS
def poder_ejecutar_script(texto):
    import re
    match_ruta = re.search(r'["\']([^"\']+)["\']', texto)
    match_lenguaje = re.search(r'lenguaje\s+["\']([^"\']+)["\']', texto)
    if not match_ruta:
        return "⚠️ Formato: ejecuta el script 'codigo_generado.py' lenguaje 'python'"
    try:
        from skills.script_runner import ejecutar_script
        return ejecutar_script(match_ruta.group(1), match_lenguaje.group(1) if match_lenguaje else "python")
    except Exception as e:
        return f"❌ Error al ejecutar script: {str(e)}"

# PODER 21: GESTIÓN DE BASES DE DATOS
def poder_crear_base_datos(texto):
    import re
    match_nombre = re.search(r'["\']([^"\']+)["\']', texto)
    if not match_nombre:
        return "⚠️ Formato: crea la base de datos 'clientes'"
    try:
        from skills.database_manager import crear_base_datos
        return crear_base_datos(match_nombre.group(1))
    except Exception as e:
        return f"❌ Error al crear base de datos: {str(e)}"
