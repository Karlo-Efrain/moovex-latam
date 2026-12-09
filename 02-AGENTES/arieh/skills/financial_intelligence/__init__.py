from . import module_macro, module_technical, module_risk, module_structure, module_smart_money, module_quantitative
from datetime import datetime

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        asset = params.get("asset", "BTCUSDT").upper()
        timeframe = params.get("timeframe", "4h")
        capital = float(params.get("capital", 10000))

        # 1. Activación de Módulos
        macro = module_macro.evaluar()
        tech = module_technical.evaluar(asset, timeframe)
        struct = module_structure.evaluar(asset, timeframe)
        sm = module_smart_money.evaluar(asset)
        quant = module_quantitative.evaluar(asset, timeframe)
        risk = module_risk.evaluar(capital, tech["price"])

        # 2. MOTOR DE VALIDACIÓN
        contradicciones = []
        if macro["bias"] == "ALCISTA" and tech["bias"] == "SOBRECOMPRA":
            contradicciones.append("Macro alcista pero tecnico en sobrecompra.")
        if 40 <= tech["rsi"] <= 50 and "PREMIUM" in struct.get("zona", ""):
            contradicciones.append("RSI de compra pero precio en zona Premium.")
        if sm.get("riesgo_ballenas") == "ALTO (Peligro de Squeeze)":
            contradicciones.append("Riesgo de ballenas ALTO (Funding extremo).")
        if quant.get("profit_factor", 1) < 1.0 and quant.get("total_trades", 0) > 0:
            contradicciones.append("El backtest historico muestra Profit Factor menor a 1 (Estrategia perdedora).")

        # 3. Sistema de Veredictos
        verdict = "SIN OPERACION"
        razon = "No hay confluencia suficiente."

        if len(contradicciones) > 0:
            verdict = "RECHAZADA"
            razon = "Contradiccion: " + " | ".join(contradicciones)
        elif 40 <= tech["rsi"] <= 50 and macro["bias"] == "ALCISTA" and "DISCOUNT" in struct.get("zona", ""):
            if quant.get("win_rate_pct", 0) > 40:
                verdict = "APROBADA"
                razon = "Confluencia perfecta: Macro, RSI, Fibonacci y Backtest positivo."
            else:
                verdict = "CONDICIONAL"
                razon = "Buena confluencia macro/tecnica, pero el backtest historico tiene bajo Win Rate."
        elif 40 <= tech["rsi"] <= 50 and macro["bias"] == "ALCISTA":
            verdict = "CONDICIONAL"
            razon = "RSI en compra y Macro alcista, pero falta estructura o backtest."

        # 4. Contrato de Salida
        return {"status": "ok", "data": {
            "asset": asset,
            "timestamp": datetime.now().isoformat(),
            "market_regime": macro["regime"],
            "technical_assessment": tech,
            "structure_assessment": struct,
            "smart_money_assessment": sm,
            "quantitative_assessment": quant,
            "risk_assessment": risk,
            "contradictions": contradicciones,
            "verdict": verdict,
            "reasoning_summary": razon
        }}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
