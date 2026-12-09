import urllib.request, json
def evaluar(asset, timeframe):
    is_cripto = asset.endswith("USDT")
    if is_cripto:
        url = f"https://api.binance.com/api/v3/klines?symbol={asset}&interval={timeframe}&limit=50"
    else:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{asset}?interval=1d&range=3mo"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
    if is_cripto:
        closes = [float(c[4]) for c in data]
    else:
        closes = [c for c in data["chart"]["result"][0]["indicators"]["quote"][0]["close"] if c is not None]
    rsi = 50
    if len(closes) > 14:
        gains = sum([closes[i]-closes[i-1] for i in range(1,15) if closes[i]>closes[i-1]])
        losses = sum([closes[i-1]-closes[i] for i in range(1,15) if closes[i-1]>closes[i]])
        rs = (gains/14) / (losses/14) if losses > 0 else 100
        rsi = 100 - (100 / (1 + rs))
    return {"rsi": round(rsi, 2), "price": closes[-1], "bias": "ALCISTA" if rsi < 70 else "SOBRECOMPRA"}
