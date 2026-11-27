from PIL import Image
import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis"

def _validar_ruta(ruta_relativa):
    ruta_completa = os.path.abspath(os.path.join(BASE_DIR, ruta_relativa))
    if not ruta_completa.startswith(BASE_DIR):
        return None, "❌ Acceso denegado: Solo puedes operar dentro de tu carpeta de O.R.B.I.S."
    if not os.path.exists(ruta_completa):
        return None, f"❌ El archivo no existe: {ruta_relativa}"
    return ruta_completa, None

def optimizar_imagen_webp(ruta_relativa, calidad=80, ruta_salida=None):
    """Convierte una imagen a WebP con compresión."""
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        salida = ruta_salida or ruta.rsplit(".", 1)[0] + ".webp"
        img.save(salida, format="WEBP", quality=calidad, method=6)
        
        # Calcular ahorro
        peso_original = os.path.getsize(ruta) / 1024
        peso_optimizado = os.path.getsize(salida) / 1024
        ahorro = ((peso_original - peso_optimizado) / peso_original) * 100
        
        return f"✅ Imagen optimizada a WebP (calidad {calidad}%)\n- Original: {peso_original:.1f} KB\n- Optimizado: {peso_optimizado:.1f} KB\n- Ahorro: {ahorro:.1f}%\n- Guardado en: {salida}"
    except Exception as e:
        return f"❌ Error al optimizar: {str(e)}"

def redimensionar_y_optimizar(ruta_relativa, ancho, alto, calidad=80, ruta_salida=None):
    """Redimensiona y optimiza en un solo paso."""
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        img = img.resize((int(ancho), int(alto)))
        salida = ruta_salida or ruta.rsplit(".", 1)[0] + f"_{ancho}x{alto}.webp"
        img.save(salida, format="WEBP", quality=calidad, method=6)
        
        peso_original = os.path.getsize(ruta) / 1024
        peso_optimizado = os.path.getsize(salida) / 1024
        ahorro = ((peso_original - peso_optimizado) / peso_original) * 100
        
        return f"✅ Imagen redimensionada a {ancho}x{alto} px y optimizada a WebP\n- Original: {peso_original:.1f} KB\n- Optimizado: {peso_optimizado:.1f} KB\n- Ahorro: {ahorro:.1f}%\n- Guardado en: {salida}"
    except Exception as e:
        return f"❌ Error al redimensionar y optimizar: {str(e)}"

def comparar_tamanos(ruta_relativa):
    """Compara el tamaño de una imagen original con su versión WebP."""
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    ruta_webp = ruta.rsplit(".", 1)[0] + ".webp"
    if not os.path.exists(ruta_webp):
        return f"⚠️ No existe versión WebP para {ruta_relativa}. Primero optimízala."
    
    peso_original = os.path.getsize(ruta) / 1024
    peso_webp = os.path.getsize(ruta_webp) / 1024
    ahorro = ((peso_original - peso_webp) / peso_original) * 100
    
    return f"📊 **Comparación de tamaños:**\n- Original ({ruta_relativa}): {peso_original:.1f} KB\n- WebP: {peso_webp:.1f} KB\n- Ahorro: {ahorro:.1f}%"
