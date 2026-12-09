import json, os

DB_PATH = "/home/opc/moovex-latam-v3/09-DATA/arieh_aprendizaje.json"

def analizar(*args, **kwargs) -> dict:
    try:
        # 1. Extraer params de forma segura
        raw = args[0] if args else kwargs
        if isinstance(raw, dict) and "params" in raw:
            params = raw["params"]
        else:
            params = raw

        # 2. Leer DB asegurando que no esté corrupta
        if not os.path.exists(DB_PATH) or os.path.getsize(DB_PATH) == 0:
            db = {}
        else:
            with open(DB_PATH, "r") as f:
                db = json.load(f)

        accion = params.get("accion")
        clave = params.get("clave")
        if not clave: 
            return {"status": "error", "detail": "Falta clave"}

        if accion == "guardar":
            db[clave] = params.get("valor")
            with open(DB_PATH, "w") as f: 
                json.dump(db, f)
            return {"status": "ok", "data": {"mensaje": f"Guardado: {clave}"}}
            
        return {"status": "ok", "data": {"clave": clave, "valor": db.get(clave)}}
    except Exception as e:
        return {"status": "error", "detail": f"Error en aprender: {str(e)}"}
