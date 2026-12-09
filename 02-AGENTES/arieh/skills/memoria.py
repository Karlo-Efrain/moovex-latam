import json
import os

MEMORY_FILE = "/home/opc/moovex-latam-v3/02-AGENTES/arieh/skills/memoria_arieh.json"

def _cargar():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def _guardar(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)

def analizar(params: dict) -> dict:
    accion = params.get("accion", "")
    if accion == "guardar":
        clave = params.get("clave")
        valor = params.get("valor")
        if not clave: return {"status": "error", "detail": "Falta clave"}
        data = _cargar()
        data[clave] = valor
        _guardar(data)
        return {"status": "ok", "data": {"mensaje": f"Guardado: {clave}"}}
    elif accion == "leer":
        clave = params.get("clave")
        if not clave: return {"status": "error", "detail": "Falta clave"}
        data = _cargar()
        return {"status": "ok", "data": {"clave": clave, "valor": data.get(clave)}}
    else:
        return {"status": "error", "detail": "Accion no valida (guardar, leer)"}
