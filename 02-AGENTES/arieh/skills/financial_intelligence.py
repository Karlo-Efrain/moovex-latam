import urllib.request, json
from datetime import datetime

def calcular_rsi(closes, period=14):
    if len(closes) < period + 1: return 50
    gains, losses = 0, 0
    for i in range(1, period + 1):
        diff = closes[i] - closes[i-1]
        if diff >= 0: gains += diff
        else: losses -= diff
    avg_gain = gains / period
    avg_loss = losses / period
    if avg_loss == 0: return 100
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def calcular_atr(highs, lows, closes, period=14):
    if len(closes) < period + 1: return 0
    trs = []
    for i in range(1, len(closes)):
        tr = max(highs[i] - lows[i], abs(highs[i] - closes[i-1]), abs(lows[i] - closes[i-1]))
        trs.append(tr)
    return sum(trs[-period:]) / period

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        asset = params.get("asset", "BTCUSDT").upper()
        timeframe = params.get("timeframe", "4h")
        capital = float(params.get("capital", 10000))

        # 1. MODULO MACRO (Simulacion de conocimiento_mercado)
        hoy = datetime.now().strftime("%Y-%m-%d")
        market_regime = "Bull Market - Onda 1"

        # 2. MODULO TECNICO
        is_cripto = asset.endswith("USDT") or asset in ["BTC", "ETH"]
        if is_cripto:
            url = f"https://api.binance.com/api/v3/klines?symbol={asset}&interval={timeframe}&limit=50"
        else:
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{asset}?interval=1d&range=3mo"
            
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))

        if is_cripto:
            highs = [float(c[2]) for c in data]
            lows = [float(c[3]) for c in data]
            closes = [float(c[4]) for c in data]
        else:
            quote = data["chart"]["result"][0]["indicators"]["quote"][0]
            highs = [h for h in quote["high"] if h is not None]
            lows = [l for l in quote["low"] if l is not None]
            closes = [c for c in quote["close"] if c is not None]

        precio = closes[-1]
        rsi = calcular_rsi(closes)
        atr = calcular_atr(highs, lows, closes)

        # 3. MODULO RIESGO
        riesgo_usd = capital * 0.02
        stop_loss = precio - (atr * 1.5)
        take_profit = precio + (atr * 3.0)

        # 4. SISTEMA DE VEREDICTOS
        verdict = "SIN OPERACION"
        razon = "No hay confluencia suficiente para operar."

        if rsi < 30:
            verdict = "APROBADA"
            razon = f"RSI en sobreventa critica ({round(rsi,1)}). Oportunidad de rebote."
        elif 40 <= rsi <= 50 and "Bull" in market_regime:
            verdict = "CONDICIONAL"
            razon = f"RSI en zona de compra ({round(rsi,1)}) en tendencia alcista. Esperar confirmacion de volumen."
        elif rsi > 70:
            verdict = "RECHAZADA"
            razon = f"RSI en sobrecompra ({round(rsi,1)}). Riesgo de correccion."

        # 5. CONTRATO DE SALIDA (Formato Oficial)
        return {"status": "ok", "data": {
            "asset": asset,
            "timestamp": datetime.now().isoformat(),
            "market_regime": market_regime,
            "technical_assessment": {
                "rsi": round(rsi, 2),
                "atr": round(atr, 2),
                "current_price": precio
            },
            "risk_assessment": {
                "suggested_risk_usd": riesgo_usd,
                "stop_loss": round(stop_loss, 2),
                "take_profit": round(take_profit, 2)
            },
            "verdict": verdict,
            "reasoning_summary": razon
        }}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
