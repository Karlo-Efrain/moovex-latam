import os
import json
from datetime import datetime

CONVERSATIONS_DIR = "/home/opc/moovex-latam-v3/09-DATA/workspace/conversations"

def guardar_mensaje(rol, texto):
    """Guarda un mensaje en el historial del día."""
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    archivo = os.path.join(CONVERSATIONS_DIR, f"historial_{fecha_hoy}.json")
    os.makedirs(CONVERSATIONS_DIR, exist_ok=True)
    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            historial = json.load(f)
    else:
        historial = []
    historial.append({
        "rol": rol,
        "texto": texto,
        "hora": datetime.now().strftime("%H:%M:%S")
    })
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(historial, f, ensure_ascii=False, indent=2)

def obtener_historial(dias_atras=0):
    """Obtiene el historial de un día específico (0 = hoy, 1 = ayer, etc.)."""
    from datetime import timedelta
    fecha = (datetime.now() - timedelta(days=dias_atras)).strftime("%Y-%m-%d")
    archivo = os.path.join(CONVERSATIONS_DIR, f"historial_{fecha}.json")
    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def obtener_contexto_reciente(limite=10):
    """Obtiene los últimos N mensajes de hoy para dar contexto al router."""
    historial = obtener_historial(0)
    if not historial:
        return ""
    recientes = historial[-limite:]
    contexto = "\n".join([f"{m['rol']}: {m['texto']}" for m in recientes])
    return f"Contexto de la conversación reciente:\n{contexto}\n"
