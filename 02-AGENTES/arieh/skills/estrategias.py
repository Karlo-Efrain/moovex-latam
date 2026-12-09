import urllib.request, json

# 1. Funciones auxiliares para indicadores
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
        simbolo = params.get("simbolo", "BTCUSDT").upper()
        timeframe = params.get("timeframe", "4h")
        capital = float(params.get("capital", 10000))

        # --- A. Filtro Técnico (Datos en vivo) ---
        is_cripto = simbolo.endswith("USDT") or simbolo in ["BTC", "ETH", "SOL"]
        if is_cripto:
            url = f"https://api.binance.com/api/v3/klines?symbol={simbolo}&interval={timeframe}&limit=50"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            highs = [float(c[2]) for c in data]
            lows = [float(c[3]) for c in data]
            closes = [float(c[4]) for c in data]
        else:
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?interval=1d&range=3mo"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            quote = data["chart"]["result"][0]["indicators"]["quote"][0]
            highs = [h for h in quote["high"] if h is not None]
            lows = [l for l in quote["low"] if l is not None]
            closes = [c for c in quote["close"] if c is not None]

        if not closes: return {"status": "error", "detail": "Sin datos para analizar"}
        
        precio_actual = closes[-1]
        rsi = calcular_rsi(closes)
        atr = calcular_atr(highs, lows, closes)
        vwap = sum(c * v for c, v in zip(closes, [1]*len(closes))) / len(closes) # Simplified VWAP

        # --- B. Filtro Macro (Ciclo) ---
        # Simulamos la lógica del módulo conocimiento_mercado
        # En produccion, esto llamaria a la funcion de conocimiento_mercado
        fase_macro = "Bull Market - Onda 1" 

        # --- C. Lógica de Confluencia (El Motor) ---
        puntos_compra = 0
        razones = []

        # Regla 1: RSI
        if rsi < 30:
            puntos_compra += 2
            razones.append(f"RSI en sobreventa ({round(rsi,1)})")
        elif 40 <= rsi <= 50 and "Bull" in fase_macro:
            puntos_compra += 2
            razones.append(f"RSI en zona de compra en Bull Market ({round(rsi,1)})")

        # Regla 2: Tendencia (Precio vs VWAP)
        if precio_actual > vwap:
            puntos_compra += 1
            razones.append("Precio por encima del VWAP")

        # Regla 3: Contexto Macro
        if "Bull" in fase_macro:
            puntos_compra += 2
            razones.append(f"Contexto Macro: {fase_macro}")
        elif "Bear" in fase_macro:
            puntos_compra -= 2
            razones.append(f"Contexto Macro: {fase_macro} (Penalización)")

        # --- D. Generación de la Señal ---
        if puntos_compra >= 4:
            señal = "COMPRA FUERTE"
        elif puntos_compra == 3:
            señal = "COMPRA MODERADA"
        elif puntos_compra <= 0:
            señal = "VENTA / NO COMPRAR"
        else:
            señal = "ESPERAR (Lateral)"

        # --- E. Gestión de Riesgo (Kelly + ATR) ---
        riesgo_usd = capital * 0.02 # 2% de riesgo por trade
        stop_loss = precio_actual - (atr * 1.5)
        take_profit = precio_actual + (atr * 3.0)

        return {"status": "ok", "data": {
            "simbolo": simbolo,
            "señal": señal,
            "confianza_puntos": f"{puntos_compra}/5",
            "precio_actual": precio_actual,
            "fase_macro": fase_macro,
            "indicadores": {"rsi": round(rsi, 2), "vwap": round(vwap, 2), "atr": round(atr, 2)},
            "gestion_riesgo": {"riesgo_sugerido_usd": riesgo_usd, "stop_loss": round(stop_loss, 2), "take_profit": round(take_profit, 2)},
            "razones": razones
        }}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
