import os
import shutil

# Carpeta raíz permitida para O.R.B.I.S. (seguridad)
BASE_DIR = "/home/opc/moovex-latam-v3/09-DATA/workspace"

def _validar_ruta(ruta_relativa):
    """Asegura que la ruta esté dentro de BASE_DIR."""
    ruta_completa = os.path.abspath(os.path.join(BASE_DIR, ruta_relativa))
    if not ruta_completa.startswith(BASE_DIR):
        return None, "❌ Acceso denegado: Solo puedes operar dentro de tu carpeta de O.R.B.I.S."
    return ruta_completa, None

def crear_archivo(ruta_relativa, contenido=""):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    if os.path.exists(ruta): return f"⚠️ El archivo ya existe: {ruta_relativa}"
    try:
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        return f"✅ Archivo creado: {ruta_relativa}"
    except Exception as e:
        return f"❌ Error al crear archivo: {str(e)}"

def eliminar_archivo(ruta_relativa):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    if not os.path.exists(ruta): return f"⚠️ El archivo no existe: {ruta_relativa}"
    try:
        os.remove(ruta)
        return f"✅ Archivo eliminado: {ruta_relativa}"
    except Exception as e:
        return f"❌ Error al eliminar archivo: {str(e)}"

def renombrar_archivo(ruta_relativa, nuevo_nombre):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    if not os.path.exists(ruta): return f"⚠️ El archivo no existe: {ruta_relativa}"
    try:
        nueva_ruta = os.path.join(os.path.dirname(ruta), nuevo_nombre)
        os.rename(ruta, nueva_ruta)
        return f"✅ Archivo renombrado a: {nuevo_nombre}"
    except Exception as e:
        return f"❌ Error al renombrar archivo: {str(e)}"

def mover_archivo(ruta_relativa, destino_relativo):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    if not os.path.exists(ruta): return f"⚠️ El archivo no existe: {ruta_relativa}"
    destino, error = _validar_ruta(destino_relativo)
    if error: return error
    try:
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        shutil.move(ruta, destino)
        return f"✅ Archivo movido a: {destino_relativo}"
    except Exception as e:
        return f"❌ Error al mover archivo: {str(e)}"

def listar_archivos(ruta_relativa=""):
    ruta, error = _validar_ruta(ruta_relativa)
    if error: return error
    if not os.path.exists(ruta): return f"⚠️ La carpeta no existe: {ruta_relativa or 'raíz'}"
    try:
        contenido = os.listdir(ruta)
        if not contenido:
            return f"📂 La carpeta {ruta_relativa or 'raíz'} está vacía."
        return {
            "carpeta": ruta_relativa or "raíz",
            "contenido": contenido,
            "total": len(contenido)
        }
    except Exception as e:
        return f"❌ Error al listar: {str(e)}"
