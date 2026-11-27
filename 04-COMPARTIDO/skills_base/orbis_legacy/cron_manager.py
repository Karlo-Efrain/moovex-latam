import os
import subprocess
from crontab import CronTab

def listar_tareas():
    """Lista las tareas programadas de O.R.B.I.S."""
    try:
        cron = CronTab(user=True)
        tareas = []
        for job in cron:
            if "orbis" in str(job.comment).lower():
                tareas.append({
                    "comando": job.command,
                    "horario": str(job.slices),
                    "comentario": job.comment
                })
        if not tareas:
            return "📅 No hay tareas programadas en este momento."
        return tareas
    except Exception as e:
        return f"❌ Error al listar tareas: {str(e)}"

def crear_tarea(comando, horario, comentario="O.R.B.I.S. Auto"):
    """
    Crea una tarea programada.
    horario: formato cron (ej. '0 3 * * *' para las 3 AM todos los días).
    """
    try:
        # Validar que el comando no sea peligroso
        comandos_peligrosos = ["rm -rf /", "mkfs", "dd if=", "shutdown", "reboot", "halt"]
        for peligro in comandos_peligrosos:
            if peligro in comando:
                return f"❌ **Comando bloqueado por seguridad:** `{comando}`"
        
        cron = CronTab(user=True)
        
        # Eliminar tarea si ya existe con el mismo comentario
        cron.remove_all(comment=comentario)
        
        # Crear la nueva tarea
        job = cron.new(command=comando, comment=comentario)
        job.setall(horario)
        
        if job.is_valid():
            cron.write()
            return f"✅ Tarea programada: `{comando}` con horario `{horario}` (comentario: {comentario})"
        else:
            return "❌ El horario no es válido. Usa formato cron: '0 3 * * *' (minuto hora día mes día_semana)"
    except Exception as e:
        return f"❌ Error al crear tarea: {str(e)}"

def eliminar_tarea(comentario):
    """Elimina una tarea programada por su comentario."""
    try:
        cron = CronTab(user=True)
        tareas_eliminadas = cron.remove_all(comment=comentario)
        if tareas_eliminadas > 0:
            cron.write()
            return f"✅ Tarea con comentario '{comentario}' eliminada."
        else:
            return f"⚠️ No se encontró ninguna tarea con el comentario '{comentario}'."
    except Exception as e:
        return f"❌ Error al eliminar tarea: {str(e)}"
