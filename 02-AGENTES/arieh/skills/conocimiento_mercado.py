import json
from datetime import datetime

# ==========================================
# 1. CALENDARIO DE CICLOS (OSOS Y TOROS)
# ==========================================
CICLOS = {
    "2025-10-07": {"fase": "Bear Market - Onda A", "detalle": "Impulso bajista inicial, caída fuerte y liquidación de longs."},
    "2025-12-25": {"fase": "Bear Market - Onda B", "detalle": "Rebote violento (PUMP correctivo). Narrativa de fin de bear. Altcoins reaccionan."},
    "2026-01-26": {"fase": "Bear Market - Onda C", "detalle": "Continuación bajista más dura. Caída lenta y profunda. Capitulación final."},
    "2026-03-27": {"fase": "Lateralización", "detalle": "Rango estrecho (marzo a octubre 2026). Aburrimiento extremo. Construcción de fortunas."},
    "2026-11-01": {"fase": "Bull Market - Onda 1", "detalle": "BTC rompe el rango de lateralización. Volumen sube. Altcoins no reaccionan aún."},
    "2027-02-01": {"fase": "Bull Market - Onda 2", "detalle": "Corrección saludable (20-30%). Mercado duda. Altcoins caen contra BTC."},
    "2027-03-16": {"fase": "Bull Market - Onda 3", "detalle": "Tendencia clara. Dominancia BTC sube, luego rotación a altcoins. Altseason real."},
    "2028-04-01": {"fase": "Bull Market - Onda 4", "detalle": "BTC lateraliza. Altcoins corrigen fuerte. Confusión."},
    "2028-07-01": {"fase": "Bull Market - Onda 5", "detalle": "Máximos históricos. Noticias extremas. Instituciones distribuyen."}
}

# ==========================================
# 2. REGLAS DE INDICADORES
# ==========================================
REGLAS_INDICADORES = {
    "RSI": "Tendencia alcista: 40-80 (compras en retrocesos a 40-50). Tendencia bajista: 20-60 (vendes en rebotes a 50-60). >70 sobrecompra, <30 sobreventa.",
    "MACD": "Cruce arriba de 0 confirma impulso alcista. Cruce abajo de 0 confirma impulso bajista. Histograma crece = impulso acelera. Cruces dentro del rango = ruido.",
    "Bollinger": "Bandas juntas (Squeeze) = movimiento fuerte inminente. Expansión: el precio vive en la banda. Error común: vender solo porque toca la banda superior en tendencia fuerte."
}

# ==========================================
# 3. BASE DE DATOS DE BALLENAS (Resumen estratégico)
# ==========================================
BALLENAS = {
    "CZ": {"nombre": "Changpeng Zhao", "rol": "Fundador Binance", "portafolio": "98.48% BNB, ~1.32% BTC, 0% ETH", "afinidad": "Alta con Trump (indultado) y Bukele."},
    "Vitalik": {"nombre": "Vitalik Buterin", "rol": "Fundador Ethereum", "portafolio": ">90% ETH, <1% BTC", "afinidad": "Privacidad y Criptografía (Zcash)."},
    "Brian Armstrong": {"nombre": "Brian Armstrong", "rol": "CEO Coinbase", "portafolio": "~50% BTC, ~20% ETH, ~10% SOL", "afinidad": "Alta con Trump. Visión de Super-App financiera (RWA)."},
    "Justin Sun": {"nombre": "Justin Sun", "rol": "Fundador TRON", "portafolio": "Dominio de TRX. ~5-10% BTC, ~10-15% ETH", "afinidad": "Extrema con Trump. Socio de El Salvador (Bonos Bitcoin)."},
    "Arthur Hayes": {"nombre": "Arthur Hayes", "rol": "Ex-CEO BitMEX", "portafolio": "BTC, ETH, SOL, ZEC, Ethena", "afinidad": "Reserva macro, predice BTC a $500K-$1M. Defensor de Zcash."},
    "Richard Teng": {"nombre": "Richard Teng", "rol": "CEO Binance", "portafolio": "~30% BTC, ~10-15% ETH, 20% BNB, ~5% SOL", "afinidad": "Enfoque en RWA y expansión LatAm."}
}

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "fase_actual")

        if tipo == "fase_actual":
            hoy = datetime.now().strftime("%Y-%m-%d")
            fase_actual = "Post-Onda 5 (Distribución/Corrección)"
            detalle = "Mercado en corrección tras máximos históricos."
            for fecha, info in sorted(CICLOS.items()):
                if hoy >= fecha:
                    fase_actual = info["fase"]
                    detalle = info["detalle"]
            return {"status": "ok", "data": {"fecha_actual": hoy, "fase": fase_actual, "detalle": detalle}}

        elif tipo == "reglas":
            indicador = params.get("indicador", "RSI")
            regla = REGLAS_INDICADORES.get(indicador, "Indicador no encontrado")
            return {"status": "ok", "data": {"indicador": indicador, "regla": regla}}

        elif tipo == "ballena":
            nombre = params.get("nombre", "CZ")
            ballena = BALLENAS.get(nombre, "Ballena no encontrada en la base de datos")
            return {"status": "ok", "data": {"ballena": nombre, "info": ballena}}

        elif tipo == "calendario_completo":
            return {"status": "ok", "data": CICLOS}

        else:
            return {"status": "error", "detail": "Tipos: fase_actual, reglas, ballena, calendario_completo"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
