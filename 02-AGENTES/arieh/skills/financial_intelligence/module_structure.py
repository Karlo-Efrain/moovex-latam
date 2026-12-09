import urllib.request, json

def evaluar(asset, timeframe):
    try:
        is_cripto = asset.endswith("USDT")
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

        # 1. FIBONACCI (Calculando sobre el maximo y minimo del periodo)
        max_h = max(highs)
        min_l = min(lows)
        diff = max_h - min_l
        precio = closes[-1]
        fib_618 = max_h - (diff * 0.618)
        fib_50 = max_h - (diff * 0.50)
        fib_382 = max_h - (diff * 0.382)

        # Zona Premium (Caro) vs Discount (Barato)
        zona = "PREMIUM (Caro)" if precio > fib_50 else "DISCOUNT (Barato)"

        # 2. SMART MONEY (Deteccion de Fair Value Gaps - FVG)
        fvg_detectado = False
        for i in range(2, len(closes)):
            if lows[i] > highs[i-2]:
                fvg_detectado = True
                break

        return {
            "fibonacci": {"fib_618": round(fib_618, 2), "fib_50": round(fib_50, 2), "fib_382": round(fib_382, 2)},
            "zona": zona,
            "fvg_detectado": fvg_detectado
        }
    except Exception as e:
        return {"error": str(e)}
