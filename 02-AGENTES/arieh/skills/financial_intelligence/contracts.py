def crear_contrato(asset, timeframe, capital):
    return {
        "asset": asset,
        "timeframe": timeframe,
        "capital": capital,
        "modules_activated": [],
        "data_quality": {"source": "unknown", "is_fresh": False},
        "verdict": "SIN OPERACION",
        "reasoning": "",
        "technical": {},
        "macro": {},
        "risk": {}
    }
