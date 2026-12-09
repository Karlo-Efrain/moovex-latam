import math

def analizar(params: dict) -> dict:
    tipo = params.get("tipo", "")
    try:
        if tipo == "factorial":
            n = int(params.get("n", 0))
            return {"status": "ok", "data": {"resultado": math.factorial(n)}}
        elif tipo == "combinacion":
            n = int(params.get("n", 0))
            k = int(params.get("k", 0))
            return {"status": "ok", "data": {"resultado": math.comb(n, k)}}
        elif tipo == "permutacion":
            n = int(params.get("n", 0))
            k = int(params.get("k", 0))
            return {"status": "ok", "data": {"resultado": math.perm(n, k)}}
        else:
            return {"status": "error", "detail": "Tipo no soportado (factorial, combinacion, permutacion)"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
