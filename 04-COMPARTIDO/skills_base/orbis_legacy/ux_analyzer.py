import os
import re

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis"

def analizar_ux_ui(ruta_relativa):
    """Analiza un archivo HTML y devuelve un informe de UX/UI."""
    ruta_completa = os.path.join(BASE_DIR, ruta_relativa)
    if not os.path.exists(ruta_completa):
        return f"❌ El archivo no existe: {ruta_relativa}"
    
    try:
        with open(ruta_completa, 'r', encoding='utf-8') as f:
            html = f.read()
    except Exception as e:
        return f"❌ Error al leer el archivo: {str(e)}"
    
    hallazgos = []
    recomendaciones = []
    
    # 1. Accesibilidad: Imágenes sin alt
    imagenes_sin_alt = re.findall(r'<img(?![^>]*\balt=)[^>]*>', html)
    if imagenes_sin_alt:
        hallazgos.append(f"⚠️ {len(imagenes_sin_alt)} imagen(es) sin atributo 'alt'.")
        recomendaciones.append("Añadir el atributo 'alt' a todas las imágenes para accesibilidad.")
    
    # 2. Accesibilidad: Formularios sin label
    inputs_sin_label = re.findall(r'<input(?![^>]*\btype="hidden")[^>]*>', html)
    labels = re.findall(r'<label[^>]*>', html)
    if len(inputs_sin_label) > len(labels):
        hallazgos.append(f"⚠️ Hay {len(inputs_sin_label)} inputs y solo {len(labels)} labels.")
        recomendaciones.append("Cada input debe tener un <label> asociado para accesibilidad.")
    
    # 3. Estructura: Etiquetas semánticas
    semanticas = ['<header', '<main', '<footer', '<nav', '<section', '<article']
    faltantes = [tag for tag in semanticas if tag not in html]
    if faltantes:
        hallazgos.append(f"⚠️ Faltan etiquetas semánticas: {', '.join(faltantes)}.")
        recomendaciones.append("Usar etiquetas semánticas (header, main, footer, nav, section, article) para mejorar la estructura.")
    
    # 4. Estructura: Múltiples H1
    h1_count = len(re.findall(r'<h1[^>]*>', html))
    if h1_count == 0:
        hallazgos.append("⚠️ No hay ningún <h1> en la página.")
        recomendaciones.append("Añadir un <h1> con el título principal de la página.")
    elif h1_count > 1:
        hallazgos.append(f"⚠️ Hay {h1_count} etiquetas <h1>. Solo debe haber una.")
        recomendaciones.append("Usar solo un <h1> por página para mantener la jerarquía.")
    
    # 5. Rendimiento: Imágenes pesadas (sin optimizar)
    if '<img' in html and 'loading="lazy"' not in html:
        hallazgos.append("⚠️ Las imágenes no tienen 'loading=\"lazy\"'.")
        recomendaciones.append("Añadir 'loading=\"lazy\"' a las imágenes para mejorar el rendimiento.")
    
    # 6. Responsive: Meta viewport
    if 'viewport' not in html:
        hallazgos.append("⚠️ Falta la etiqueta <meta name=\"viewport\">.")
        recomendaciones.append("Añadir <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\"> para diseño responsive.")
    
    # 7. Botones pequeños o sin texto
    botones = re.findall(r'<button[^>]*>(.*?)</button>', html, re.DOTALL)
    for i, boton in enumerate(botones):
        if len(boton.strip()) < 2:
            hallazgos.append(f"⚠️ El botón #{i+1} no tiene texto claro.")
            recomendaciones.append("Los botones deben tener texto descriptivo (ej. 'Enviar', 'Guardar').")
            break
    
    # 8. Contraste (aproximado: buscar colores muy claros sobre fondo claro)
    if 'color: #fff' in html and 'background: #fff' in html:
        hallazgos.append("⚠️ Posible problema de contraste: texto blanco sobre fondo blanco.")
        recomendaciones.append("Verificar el contraste entre texto y fondo (mínimo ratio 4.5:1).")
    
    # Construir el informe
    if not hallazgos:
        return f"✅ **Análisis UX/UI de {ruta_relativa}:** No se encontraron problemas graves. ¡Buen trabajo!"
    
    informe = f"🔍 **Análisis UX/UI de {ruta_relativa}:**\n\n**Hallazgos:**\n"
    for h in hallazgos:
        informe += f"- {h}\n"
    informe += "\n**Recomendaciones:**\n"
    for r in recomendaciones:
        informe += f"- {r}\n"
    
    return informe
