"""Taxonomia determinista de activos financieros.
Fuente de verdad para categorias y mapeo a poderes de analisis.
NO editar sin actualizar el handoff."""

CATEGORIAS = {
    "criptoactivo": {
        "ejemplos": ["BTC", "ETH", "SOL", "USDT", "USDC", "BNB", "XRP"],
        "mercado": "spot_cripto",
        "horario": "24/7",
        "poderes_analisis": ["poder_analisis_tecnico_cripto",
                              "poder_analisis_fundamental_cripto",
                              "poder_gestion_riesgo"],
    },
    "accion": {
        "ejemplos": ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"],
        "mercado": "renta_variable",
        "horario": "L-V 09:30-16:00 ET",
        "poderes_analisis": ["poder_analisis_fundamental_acciones",
                              "poder_analisis_tecnico",
                              "poder_valoracion"],
    },
    "indice": {
        "ejemplos": ["SPX", "NDX", "DJI", "RUT"],
        "mercado": "renta_variable",
        "horario": "L-V 09:30-16:00 ET",
        "poderes_analisis": ["poder_analisis_macro",
                              "poder_analisis_tecnico"],
    },
    "forex": {
        "ejemplos": ["EURUSD", "GBPUSD", "USDJPY", "USDCHF"],
        "mercado": "fx",
        "horario": "L-V 24h",
        "poderes_analisis": ["poder_analisis_tecnico",
                              "poder_analisis_macro"],
    },
    "materia_prima": {
        "ejemplos": ["WTI", "BRENT", "NG", "HG", "ZW"],
        "mercado": "commodities",
        "horario": "L-V segun contrato",
        "poderes_analisis": ["poder_analisis_tecnico",
                              "poder_analisis_macro"],
    },
    "metal_precioso": {
        "ejemplos": ["XAU", "XAG", "XPT", "XPD"],
        "mercado": "commodities",
        "horario": "L-V 24h",
        "poderes_analisis": ["poder_analisis_tecnico",
                              "poder_analisis_macro"],
    },
    "bono": {
        "ejemplos": ["US10Y", "US2Y", "BUND", "JGB"],
        "mercado": "renta_fija",
        "horario": "L-V 08:00-17:00 ET",
        "poderes_analisis": ["poder_analisis_macro",
                              "poder_analisis_tasas"],
    },
    "fondo": {
        "ejemplos": ["SPY", "QQQ", "VOO", "IVV"],
        "mercado": "renta_variable",
        "horario": "L-V 09:30-16:00 ET",
        "poderes_analisis": ["poder_analisis_fundamental_acciones",
                              "poder_analisis_tecnico"],
    },
    "derivado": {
        "ejemplos": ["ES", "NQ", "CL", "GC", "OPCION_SPX"],
        "mercado": "derivados",
        "horario": "L-V segun contrato",
        "poderes_analisis": ["poder_analisis_tecnico",
                              "poder_gestion_riesgo"],
        "requiere_subyacente": True,
    },
    "otro": {
        "ejemplos": ["REIT", "TOKEN_ACTIVO", "PRODUCTO_ESTRUCTURADO"],
        "mercado": "mixto",
        "horario": "segun instrumento",
        "poderes_analisis": ["poder_analisis_fundamental_acciones"],
    },
}

COLISIONES_CONOCIDAS = {
    "BTC": {"Binance": "BTC/USDT spot", "CME": "BTC futuro trimestral"},
    "ETH": {"Binance": "ETH/USDT spot", "CME": "ETH futuro"},
    "ES":  {"CME": "E-mini S&P 500 futuro", "NYSE": "Eversource Energy accion"},
    "CL":  {"NYMEX": "Crudo WTI futuro", "NYSE": "Colgate-Palmolive accion"},
}


def clasificar_determinista(simbolo, plataforma=None):
    """Clasificacion sin LLM. Devuelve None si no hay match seguro."""
    sym = (simbolo or "").upper().strip()
    for cat, meta in CATEGORIAS.items():
        if sym in meta["ejemplos"]:
            colision = COLISIONES_CONOCIDAS.get(sym)
            # Si el usuario especifico plataforma y coincide con una opcion
            # conocida de la colision, la ambiguedad queda resuelta.
            if colision and plataforma and plataforma in colision:
                requiere = False
                confianza = 0.9
            else:
                requiere = bool(colision)
                confianza = 0.9 if not colision else 0.6
            return {
                "categoria": cat,
                "mercado": meta["mercado"],
                "horario": meta["horario"],
                "poderes_analisis_recomendados": meta["poderes_analisis"],
                "colision_plataforma": colision,
                "requiere_aclaracion": requiere,
                "confianza": confianza,
            }
    return None
