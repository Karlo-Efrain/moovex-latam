import urllib.request, json

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "")

        if tipo == "cripto":
            simbolo = params.get("simbolo", "BTCUSDT").upper()
            url = f"https://api.binance.com/api/v3/ticker/price?symbol={simbolo}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            return {"status": "ok", "data": {"simbolo": simbolo, "precio_usd": data.get("price")}}

        elif tipo == "accion":
            ticker = params.get("ticker", "AAPL").upper()
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            precio = data["chart"]["result"][0]["meta"]["regularMarketPrice"]
            return {"status": "ok", "data": {"ticker": ticker, "precio_usd": precio}}

        elif tipo == "pine_script":
            estrategia = params.get("estrategia", "RSI + Cruce de Medias")
            codigo = "//@version=5\n" + f"indicator(\"{estrategia}\", overlay=true)\n\n" + "// Generado por Arieh MOOVEX\n" + "// Agrega tu logica de trading aqui\n"
            return {"status": "ok", "data": {"codigo": codigo}}

        else:
            return {"status": "error", "detail": "Tipos soportados: cripto, accion, pine_script"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
