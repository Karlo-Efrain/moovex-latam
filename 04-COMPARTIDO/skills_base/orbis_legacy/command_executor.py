import subprocess
import os

def ejecutar_comando(comando, confirmado=False):
    """
    Ejecuta un comando de shell de forma segura.
    Si confirmado es False, devuelve una advertencia pidiendo confirmación.
    """
    if not confirmado:
        return f"⚠️ **Confirmación requerida.** Voy a ejecutar: `{comando}`. ¿Confirmas? (responde 'sí, ejecuta' o 'confirmado')"
    
    # Lista negra de comandos peligrosos (para evitar desastres)
    comandos_peligrosos = ["rm -rf /", "mkfs", "dd if=", "shutdown", "reboot", "halt"]
    for peligro in comandos_peligrosos:
        if peligro in comando:
            return f"❌ **Comando bloqueado por seguridad:** `{comando}`. No puedo ejecutar comandos que puedan dañar el sistema."
    
    try:
        # Ejecutar el comando y capturar la salida
        resultado = subprocess.run(comando, shell=True, capture_output=True, text=True, timeout=30)
        if resultado.returncode == 0:
            return f"✅ **Comando ejecutado con éxito:** `{comando}`\n\n**Salida:**\n{resultado.stdout[:500]}"
        else:
            return f"❌ **Error al ejecutar:** `{comando}`\n\n**Error:**\n{resultado.stderr[:500]}"
    except subprocess.TimeoutExpired:
        return f"⏳ **Tiempo de espera agotado:** El comando `{comando}` tardó más de 30 segundos."
    except Exception as e:
        return f"❌ **Error inesperado:** {str(e)}"
