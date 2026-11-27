from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis"

def _validar_ruta(ruta_relativa):
    ruta_completa = os.path.abspath(os.path.join(BASE_DIR, ruta_relativa))
    if not ruta_completa.startswith(BASE_DIR):
        return None, "❌ Acceso denegado: Solo puedes operar dentro de tu carpeta de O.R.B.I.S."
    if not os.path.exists(ruta_completa):
        return None, f"❌ El archivo no existe: {ruta_relativa}"
    return ruta_completa, None

def redimensionar_imagen(ruta_relativa, ancho, alto, ruta_salida=None):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        img = img.resize((int(ancho), int(alto)))
        salida = ruta_salida or ruta.replace(".", f"_resized.")
        img.save(salida)
        return f"✅ Imagen redimensionada a {ancho}x{alto} px. Guardada en: {salida}"
    except Exception as e:
        return f"❌ Error al redimensionar: {str(e)}"

def recortar_imagen(ruta_relativa, x, y, ancho, alto, ruta_salida=None):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        img = img.crop((int(x), int(y), int(x) + int(ancho), int(y) + int(alto)))
        salida = ruta_salida or ruta.replace(".", f"_cropped.")
        img.save(salida)
        return f"✅ Imagen recortada ({ancho}x{alto} desde {x},{y}). Guardada en: {salida}"
    except Exception as e:
        return f"❌ Error al recortar: {str(e)}"

def rotar_imagen(ruta_relativa, grados, ruta_salida=None):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        img = img.rotate(float(grados), expand=True)
        salida = ruta_salida or ruta.replace(".", f"_rotated.")
        img.save(salida)
        return f"✅ Imagen rotada {grados}°. Guardada en: {salida}"
    except Exception as e:
        return f"❌ Error al rotar: {str(e)}"

def aplicar_filtro(ruta_relativa, filtro, ruta_salida=None):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        filtros = {
            "blanco_negro": lambda i: i.convert("L"),
            "desenfoque": lambda i: i.filter(ImageFilter.BLUR),
            "contorno": lambda i: i.filter(ImageFilter.CONTOUR),
            "detalle": lambda i: i.filter(ImageFilter.DETAIL),
            "sepia": lambda i: ImageEnhance.Color(i).enhance(0.5),
            "contraste": lambda i: ImageEnhance.Contrast(i).enhance(1.5),
            "brillo": lambda i: ImageEnhance.Brightness(i).enhance(1.3),
        }
        if filtro not in filtros:
            return f"⚠️ Filtro no válido: {filtro}. Disponibles: {', '.join(filtros.keys())}"
        img = filtros[filtro](img)
        salida = ruta_salida or ruta.replace(".", f"_{filtro}.")
        img.save(salida)
        return f"✅ Filtro '{filtro}' aplicado. Guardado en: {salida}"
    except Exception as e:
        return f"❌ Error al aplicar filtro: {str(e)}"

def convertir_formato(ruta_relativa, nuevo_formato, ruta_salida=None):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    try:
        img = Image.open(ruta)
        salida = ruta_salida or ruta.rsplit(".", 1)[0] + f".{nuevo_formato.lower()}"
        img.save(salida, format=nuevo_formato.upper())
        return f"✅ Imagen convertida a {nuevo_formato.upper()}. Guardada en: {salida}"
    except Exception as e:
        return f"❌ Error al convertir formato: {str(e)}"
