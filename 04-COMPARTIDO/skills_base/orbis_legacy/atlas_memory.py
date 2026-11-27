import os
import json

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/atlas"
os.makedirs(BASE_DIR, exist_ok=True)
ARCHIVO = os.path.join(BASE_DIR, "atlas.json")

def cargar_atlas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_ubicacion(pais, capital, coordenadas):
    """Guarda una ubicación en el atlas."""
    atlas = cargar_atlas()
    atlas[pais] = {"capital": capital, "coordenadas": coordenadas}
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(atlas, f, ensure_ascii=False, indent=2)
    return f"✅ Ubicación guardada: {pais} → {capital} ({coordenadas})"

def consultar_pais(pais):
    """Consulta un país en el atlas."""
    atlas = cargar_atlas()
    if pais in atlas:
        info = atlas[pais]
        return f"🌍 {pais}: Capital → {info['capital']}, Coordenadas → {info['coordenadas']}"
    return f"❌ No se encontró {pais} en el atlas."
