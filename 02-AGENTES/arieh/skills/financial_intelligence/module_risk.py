def evaluar(capital, precio, atr=1.5):
    riesgo = capital * 0.02
    stop = precio - (precio * 0.05)
    profit = precio + (precio * 0.10)
    return {"risk_usd": riesgo, "stop_loss": round(stop, 2), "take_profit": round(profit, 2)}
