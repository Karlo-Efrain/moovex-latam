import os
import subprocess

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace"

def ejecutar_script(nombre_archivo, lenguaje="python"):
    """Ejecuta un script de Python o Bash y devuelve la salida."""
    ruta_completa = os.path.join(BASE_DIR, nombre_archivo)
    if not os.path.exists(ruta_completa):
        return f"❌ El archivo no existe: {nombre_archivo}"
    
    try:
        if lenguaje == "python":
            resultado = subprocess.run(["python3", ruta_completa], capture_output=True, text=True, timeout=30)
        elif lenguaje == "bash":
            resultado = subprocess.run(["bash", ruta_completa], capture_output=True, text=True, timeout=30)
        else:
            return f"⚠️ Lenguaje no soportado: {lenguaje}. Usa 'python' o 'bash'."
        
        salida = f"✅ **Ejecución de {nombre_archivo}:**\n\n"
        if resultado.stdout:
            salida += f"**Salida (stdout):**\n```\n{resultado.stdout[:1500]}\n```\n"
        if resultado.stderr:
            salida += f"**Errores (stderr):**\n```\n{resultado.stderr[:1500]}\n```\n"
        if resultado.returncode != 0:
            salida += f"⚠️ El script terminó con código de error: {resultado.returncode}"
        else:
            salida += "✅ El script se ejecutó correctamente."
        
        return salida
    except subprocess.TimeoutExpired:
        return f"⏳ El script {nombre_archivo} tardó más de 30 segundos y fue detenido."
    except Exception as e:
        return f"❌ Error al ejecutar el script: {str(e)}"
