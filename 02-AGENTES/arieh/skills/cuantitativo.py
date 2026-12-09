import random, math

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "")

        if tipo == "kelly":
            # Criterio de Kelly: f = (p * b - q) / b
            p = float(params.get("prob_ganar", 0.55))
            b = float(params.get("ratio_beneficio", 2.0))
            q = 1.0 - p
            f = (p * b - q) / b
            return {"status": "ok", "data": {"fraccion_optima": round(f * 100, 2), "porcentaje": f"{round(f*100, 2)}%"}}

        elif tipo == "fibonacci":
            precio_alto = float(params.get("alto", 100))
            precio_bajo = float(params.get("bajo", 0))
            diff = precio_alto - precio_bajo
            niveles = [0, 0.236, 0.382, 0.5, 0.618, 0.786, 1]
            resultado = {f"{nivel*100}%": round(precio_alto - (diff * nivel), 2) for nivel in niveles}
            return {"status": "ok", "data": {"retrocesos": resultado}}

        elif tipo == "montecarlo":
            dias = int(params.get("dias", 30))
            precio_inicial = float(params.get("precio_inicial", 100))
            media_retorno = float(params.get("media_retorno", 0.005))
            volatilidad = float(params.get("volatilidad", 0.02))
            simulaciones = int(params.get("simulaciones", 1))
            resultado = []
            for _ in range(simulaciones):
                p = precio_inicial
                for _ in range(dias):
                    p *= (1 + random.gauss(media_retorno, volatilidad))
                resultado.append(round(p, 2))
            return {"status": "ok", "data": {"precios_finales": resultado}}

        elif tipo == "tortugas":
            atr = float(params.get("atr", 1.5))
            capital = float(params.get("capital", 10000))
            riesgo_porcentaje = float(params.get("riesgo", 0.01))
            riesgo_dinero = capital * riesgo_porcentaje
            tamano_posicion = int(riesgo_dinero / atr)
            return {"status": "ok", "data": {"unidades_a_comprar": tamano_posicion, "riesgo_usd": riesgo_dinero}}

        else:
            return {"status": "error", "detail": "Tipos soportados: kelly, fibonacci, montecarlo, tortugas"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
