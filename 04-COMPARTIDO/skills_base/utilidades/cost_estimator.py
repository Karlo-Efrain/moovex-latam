"""Estimación de costos — tokens, llamadas a LLM, recursos."""

# Precios por 1M tokens (USD, aproximados 2026)
PRICES = {
    "deepseek-flash": {"input": 0.15, "output": 0.60},
    "deepseek-chat":  {"input": 0.27, "output": 1.10},
    "groq/gpt-oss-20b": {"input": 0.075, "output": 0.30},
    "gemini-3.5-flash-lite": {"input": 0.075, "output": 0.30},
    "gemini-3.8-flash": {"input": 0.30, "output": 2.50},
    "claude-haiku-5.5": {"input": 1.00, "output": 5.00},
}

def estimar_costo(modelo: str, tokens_input: int, tokens_output: int) -> dict:
    """Estima el costo de una llamada en USD."""
    p = PRICES.get(modelo)
    if not p:
        return {"ok": False, "error": f"modelo desconocido: {modelo}. Disponibles: {list(PRICES.keys())}"}
    costo_input = (tokens_input / 1_000_000) * p["input"]
    costo_output = (tokens_output / 1_000_000) * p["output"]
    total = costo_input + costo_output
    return {"ok": True, "modelo": modelo,
            "tokens_input": tokens_input, "tokens_output": tokens_output,
            "costo_input_usd": round(costo_input, 6),
            "costo_output_usd": round(costo_output, 6),
            "costo_total_usd": round(total, 6)}

def estimar_libro(modelo: str, paginas: int, chars_por_pagina: int = 3000,
                  chars_por_token: int = 4, factor_output: float = 0.2) -> dict:
    """Estima el costo de procesar un libro de N páginas."""
    chars_total = paginas * chars_por_pagina
    tokens_input = chars_total // chars_por_token
    tokens_output = int(tokens_input * factor_output)
    return estimar_costo(modelo, tokens_input, tokens_output)

def comparar_modelos(tokens_input: int, tokens_output: int) -> dict:
    """Compara el costo entre todos los modelos disponibles."""
    resultados = []
    for modelo in PRICES:
        r = estimar_costo(modelo, tokens_input, tokens_output)
        if r["ok"]:
            resultados.append({"modelo": modelo, "costo_usd": r["costo_total_usd"]})
    resultados.sort(key=lambda x: x["costo_usd"])
    return {"ok": True, "ranking": resultados, "mas_barato": resultados[0]["modelo"] if resultados else None}

def listar_modelos() -> dict:
    return {"ok": True, "modelos": list(PRICES.keys()), "precios_por_1m": PRICES}
