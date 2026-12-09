import urllib.request, json

def evaluar(asset, timeframe):
    try:
        is_cripto = asset.endswith("USDT")
        if is_cripto:
            url = f"https://api.binance.com/api/v3/klines?symbol={asset}&interval={timeframe}&limit=100"
        else:
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{asset}?interval=1d&range=1y"

        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))

        if is_cripto:
            closes = [float(c[4]) for c in data]
        else:
            closes = [c for c in data["chart"]["result"][0]["indicators"]["quote"][0]["close"] if c is not None]

        # Backtest Simple (RSI < 30 Compra, > 70 Vende)
        trades = []
        in_position = False
        entry_price = 0

        def calc_rsi(arr, idx):
            if idx < 14: return 50
            gains = sum([arr[i]-arr[i-1] for i in range(idx-13, idx+1) if arr[i]>arr[i-1]])
            losses = sum([arr[i-1]-arr[i] for i in range(idx-13, idx+1) if arr[i-1]>arr[i]])
            if losses == 0: return 100
            rs = (gains/14) / (losses/14)
            return 100 - (100 / (1 + rs))

        for i in range(15, len(closes)):
            rsi = calc_rsi(closes, i)
            if not in_position and rsi < 30:
                in_position = True
                entry_price = closes[i]
            elif in_position and rsi > 70:
                in_position = False
                pnl = ((closes[i] - entry_price) / entry_price) * 100
                trades.append(pnl)

        if not trades:
            return {"total_trades": 0, "win_rate_pct": 0, "profit_factor": 0, "nota": "Datos insuficientes para backtest"}

        wins = len([t for t in trades if t > 0])
        win_rate = (wins / len(trades)) * 100
        gross_profit = sum([t for t in trades if t > 0])
        gross_loss = abs(sum([t for t in trades if t < 0]))
        profit_factor = round(gross_profit / gross_loss, 2) if gross_loss > 0 else gross_profit

        return {"total_trades": len(trades), "win_rate_pct": round(win_rate, 2), "profit_factor": profit_factor}
    except Exception as e:
        return {"error": str(e)}
