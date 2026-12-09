def analizar(params: dict) -> dict:
    """Wrapper: delega a powers_legacy.poder_econometrico_llm"""
    from powers_legacy import poder_econometrico_llm
    return poder_econometrico_llm(params)

