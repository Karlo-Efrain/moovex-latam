import os
import json

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/body_atlas"
os.makedirs(BASE_DIR, exist_ok=True)
ARCHIVO = os.path.join(BASE_DIR, "cuerpo_humano.json")

def cargar_atlas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_organo(nombre, ubicacion, funcion):
    """Guarda información de un órgano."""
    atlas = cargar_atlas()
    atlas[nombre] = {"ubicacion": ubicacion, "funcion": funcion}
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(atlas, f, ensure_ascii=False, indent=2)
    return f"✅ Órgano guardado: {nombre} → Ubicación: {ubicacion}, Función: {funcion}"

def consultar_organo(nombre):
    """Consulta información de un órgano."""
    atlas = cargar_atlas()
    if nombre in atlas:
        info = atlas[nombre]
        return f"🫀 {nombre}:\n- Ubicación: {info['ubicacion']}\n- Función: {info['funcion']}"
    return f"❌ No se encontró información sobre {nombre}."
