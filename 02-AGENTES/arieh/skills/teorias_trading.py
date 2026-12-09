# ==========================================
# BASE DE CONOCIMIENTO: TEORIAS DE TRADING
# ==========================================
TEORIAS = {
    "Golden Cross": "La media móvil de 50 periodos cruza POR ENCIMA de la de 200. Señal alcista a mediano/largo plazo.",
    "Death Cross": "La media móvil de 50 periodos cruza POR DEBAJO de la de 200. Señal bajista a mediano/largo plazo.",
    "Dow Theory": { 
        "tendencias": "Primaria (>1 año), Secundaria (semanas-meses), Menor (días-semanas).",
        "fases_alcistas": "1. Acumulación (smart money compra), 2. Participación pública (volumen sube), 3. Exceso (euforia).",
        "fases_bajistas": "1. Distribución (instituciones venden), 2. Pánico, 3. Desesperación.",
        "confirmacion": "La tendencia debe ser confirmada por el volumen y por índices correlacionados (ej. DJIA y DJTA)."
    },
    "Price Action": "Identificación de tendencias por máximos y mínimos (HH/HL = alcista, LH/LL = bajista, rango = lateral). Soportes y resistencias como zonas históricas de freno.",
    "Medias Moviles": "SMA/EMA de 20 (corto), 50 (medio) y 200 (largo). Suavizan el ruido y marcan la tendencia principal.",
    "RSI": "Sobrecompra > 70, Sobreventa < 30. En tendencia alcista el RSI suele rebotar en 40-50. En tendencia bajista rebota en 50-60. Buscar divergencias.",
    "MACD": "Mide fuerza y dirección. Cruce de línea MACD sobre línea de señal y sobre 0 = impulso alcista. Histograma creciente = fuerza.",
    "Bollinger Bands": "Miden volatilidad. Bandas juntas (Squeeze) = movimiento inminente. Expansión = tendencia. Precio suele rebotar en la media (SMA 20).",
    "Volumen": "El volumen confirma el precio. Un rompimiento de resistencia con alto volumen es real; con bajo volumen es una trampa (falso rompimiento).",
    "Elliott Waves": "Los mercados se mueven en 5 ondas impulsivas (en dirección de la tendencia) y 3 ondas correctivas.",
    "Fibonacci": "Niveles de retroceso clave: 23.6%, 38.2%, 50%, 61.8%, 78.6%. Se usan para encontrar puntos de entrada en correcciones.",
    "Wyckoff": "Ciclo de mercado institucional: Acumulación (rango), Markup (subida), Distribución (rango), Markdown (bajada). Busca identificar la manipulación antes del movimiento.",
    "SMC / ICT": "Smart Money Concepts. Busca Order Blocks (bloques de órdenes institucionales), Fair Value Gaps (FVG - huecos de liquidez) y zonas de barrido de liquidez (liquidity sweeps)."
}

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        concepto = params.get("concepto", "").strip()

        if concepto == "listar":
            return {"status": "ok", "data": {"teorias_disponibles": list(TEORIAS.keys())}}

        if not concepto:
            return {"status": "error", "detail": "Debes especificar un concepto (ej. Wyckoff, Golden Cross) o usar concepto=listar"}

        resultado = TEORIAS.get(concepto)
        if resultado:
            return {"status": "ok", "data": {"concepto": concepto, "definicion": resultado}}
        else:
            return {"status": "error", "detail": f"Concepto {concepto} no encontrado. Usa concepto=listar para ver opciones."}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
