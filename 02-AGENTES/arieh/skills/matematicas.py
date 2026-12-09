def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        op = params.get("operacion", "")
        a = float(params.get("a", 0))
        b = float(params.get("b", 0))
        if op == "suma": res = a + b
        elif op == "resta": res = a - b
        elif op == "multiplicacion": res = a * b
        elif op == "division": res = a / b if b != 0 else "Error: Div por cero"
        elif op == "potencia": res = a ** b
        else: return {"status": "error", "detail": "Operacion no valida"}
        return {"status": "ok", "data": {"resultado": res}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
