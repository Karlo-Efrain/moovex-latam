import requests

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        
        tipo = params.get("tipo", "")
        if tipo == "cripto":
            moneda = params.get("moneda", "bitcoin")
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={moneda.lower()}&vs_currencies=usd"
            r = requests.get(url, timeout=10)
            return {"status": "ok", "data": r.json()}
        elif tipo == "accion":
            # Fallback temporal usando una API pública sin yfinance
            ticker = params.get("ticker", "AAPL")
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
            r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
            data = r.json()
            precio = data["chart"]["result"][0]["meta"]["regularMarketPrice"]
            return {"status": "ok", "data": {"ticker": ticker, "precio": precio}}
        return {"status": "error", "detail": "Tipo no soportado"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
