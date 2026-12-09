import ast

def analizar(*args, **kwargs) -> dict:
    raw = args[0] if args else kwargs
    params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
    codigo = params.get("codigo", "")
    if not codigo:
        return {"status": "error", "detail": "falta codigo"}
    try:
        arbol = ast.parse(codigo)
        funciones = [n.name for n in ast.walk(arbol) if isinstance(n, ast.FunctionDef)]
        clases = [n.name for n in ast.walk(arbol) if isinstance(n, ast.ClassDef)]
        return {"status": "ok", "data": {
            "valido": True,
            "funciones": funciones,
            "clases": clases,
            "num_lineas": len(codigo.splitlines())
        }}
    except SyntaxError as e:
        return {"status": "ok", "data": {"valido": False, "error": str(e), "linea": e.lineno}}
