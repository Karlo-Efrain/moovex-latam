import urllib.request, urllib.parse, json

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        ticker = params.get("ticker", "").upper()
        if not ticker: return {"status": "error", "detail": "Falta ticker (ej. AAPL, BTC-USD)"}
        url = f"https://query1.finance.yahoo.com/v1/finance/search?q={ticker}&newsCount=5"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
        noticias = []
        for n in data.get("news", []):
            noticias.append({"titulo": n.get("title"), "link": n.get("link"), "fecha": n.get("providerPublishTime")})
        return {"status": "ok", "data": {"ticker": ticker, "catalizadores": noticias}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
