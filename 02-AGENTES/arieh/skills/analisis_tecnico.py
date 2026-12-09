import urllib.request, json

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        simbolo = params.get("simbolo", "BTCUSDT").upper()
        
        # Detección automática de mercado: si termina en USDT o es conocida, es cripto.
        is_cripto = simbolo.endswith("USDT") or simbolo in ["BTC", "ETH", "SOL", "BNB"]
        
        if is_cripto:
            intervalo = params.get("intervalo", "1d")
            limite = int(params.get("limite", 50))
            url = f"https://api.binance.com/api/v3/klines?symbol={simbolo}&interval={intervalo}&limit={limite}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            highs = [float(c[2]) for c in data]
            lows = [float(c[3]) for c in data]
            closes = [float(c[4]) for c in data]
            vols = [float(c[5]) for c in data]
        else:
            # Acciones (Yahoo Finance)
            rango = params.get("rango", "3mo") # 3mo, 6mo, 1y
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?interval=1d&range={rango}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            result = data["chart"]["result"][0]["indicators"]["quote"][0]
            highs = [h for h in result["high"] if h is not None]
            lows = [l for l in result["low"] if l is not None]
            closes = [c for c in result["close"] if c is not None]
            vols = [v for v in result["volume"] if v is not None]

        if not closes: return {"status": "error", "detail": "Sin datos para el simbolo"}
        
        total_vol = sum(vols)
        sum_pv = sum(c * v for c, v in zip(closes, vols))
        vwap = sum_pv / total_vol if total_vol > 0 else closes[-1]

        return {"status": "ok", "data": {
            "simbolo": simbolo,
            "mercado": "Cripto" if is_cripto else "Acciones",
            "vwap": round(vwap, 2),
            "maximo_periodo": max(highs),
            "minimo_periodo": min(lows),
            "velas_analizadas": len(closes)
        }}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
