import os
import json
from datetime import datetime

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/health"
os.makedirs(BASE_DIR, exist_ok=True)
ARCHIVO = os.path.join(BASE_DIR, "almanaque_salud.json")

def cargar_almanaque():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_registro(fecha, tipo, detalle):
    """Guarda un registro de salud (vacuna, chequeo, alergia)."""
    almanaque = cargar_almanaque()
    if fecha not in almanaque:
        almanaque[fecha] = []
    almanaque[fecha].append({"tipo": tipo, "detalle": detalle})
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(almanaque, f, ensure_ascii=False, indent=2)
    return f"✅ Registro de salud guardado: {fecha} → {tipo}: {detalle}"

def consultar_registros(fecha):
    """Consulta los registros de salud de una fecha."""
    almanaque = cargar_almanaque()
    if fecha in almanaque:
        return f"🏥 Registros del {fecha}:\n" + "\n".join(f"- {r['tipo']}: {r['detalle']}" for r in almanaque[fecha])
    return f"❌ No hay registros de salud para el {fecha}."
