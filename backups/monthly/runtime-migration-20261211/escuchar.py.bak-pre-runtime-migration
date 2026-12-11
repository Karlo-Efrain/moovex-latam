import json, os

BUZON_PATH = "/home/opc/moovex-latam-v3/09-DATA/arieh_buzon.json"

def analizar(*args, **kwargs) -> dict:
    try:
        if not os.path.exists(BUZON_PATH) or os.path.getsize(BUZON_PATH) == 0:
            return {"status": "ok", "data": {"mensajes": []}}
            
        with open(BUZON_PATH, "r") as f: 
            mensajes = json.load(f)
            
        # Limpiar el buzón
        with open(BUZON_PATH, "w") as f: 
            json.dump([], f)
            
        return {"status": "ok", "data": {"mensajes": mensajes}}
    except Exception as e:
        return {"status": "error", "detail": f"Error en escuchar: {str(e)}"}
