import os
import json
from datetime import datetime

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/almanac"
os.makedirs(BASE_DIR, exist_ok=True)
ARCHIVO = os.path.join(BASE_DIR, "almanaque.json")

def cargar_almanaque():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_evento(fecha, evento):
    """Guarda un evento histórico en el almanaque."""
    almanaque = cargar_almanaque()
    if fecha not in almanaque:
        almanaque[fecha] = []
    almanaque[fecha].append(evento)
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(almanaque, f, ensure_ascii=False, indent=2)
    return f"✅ Evento guardado en el almanaque: {fecha} → {evento}"

def consultar_evento(fecha):
    """Consulta los eventos de una fecha específica."""
    almanaque = cargar_almanaque()
    if fecha in almanaque:
        return f"📅 Eventos del {fecha}:\n" + "\n".join(f"- {e}" for e in almanaque[fecha])
    return f"❌ No hay eventos guardados para el {fecha}."
