import statistics
def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        datos = params.get("datos", [])
        if not isinstance(datos, list) or len(datos) == 0:
            return {"status": "error", "detail": "Se requiere lista no vacia en datos"}
        return {"status": "ok", "data": {
            "media": statistics.mean(datos),
            "mediana": statistics.median(datos),
            "desviacion": statistics.stdev(datos) if len(datos) > 1 else 0,
            "minimo": min(datos),
            "maximo": max(datos)
        }}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
