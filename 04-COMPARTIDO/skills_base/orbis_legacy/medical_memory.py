import os
import json

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/medical"
os.makedirs(BASE_DIR, exist_ok=True)
ARCHIVO = os.path.join(BASE_DIR, "medicina.json")

def cargar_medicina():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_enfermedad(nombre, sintomas, tratamiento):
    """Guarda información de una enfermedad."""
    medicina = cargar_medicina()
    medicina[nombre] = {"sintomas": sintomas, "tratamiento": tratamiento}
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(medicina, f, ensure_ascii=False, indent=2)
    return f"✅ Enfermedad guardada: {nombre} → Síntomas: {sintomas}, Tratamiento: {tratamiento}"

def consultar_enfermedad(nombre):
    """Consulta información de una enfermedad."""
    medicina = cargar_medicina()
    if nombre in medicina:
        info = medicina[nombre]
        return f"🩺 {nombre}:\n- Síntomas: {info['sintomas']}\n- Tratamiento: {info['tratamiento']}"
    return f"❌ No se encontró información sobre {nombre}."
