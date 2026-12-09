import urllib.request, json
from datetime import datetime

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "ciclo_actual")
        simbolo = params.get("simbolo", "BTCUSDT").upper()

        if tipo == "ciclo_actual":
            is_cripto = simbolo.endswith("USDT") or simbolo in ["BTC", "ETH"]
            if is_cripto:
                url = f"https://api.binance.com/api/v3/klines?symbol={simbolo}&interval=1w&limit=1000"
            else:
                url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?interval=1wk&range=5y"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
            
            if is_cripto:
                highs = [float(c[2]) for c in data]
                current_price = float(data[-1][4])
                timestamps = [int(c[0])/1000 for c in data]
            else:
                quote = data["chart"]["result"][0]["indicators"]["quote"][0]
                highs = [h for h in quote["high"] if h is not None]
                current_price = data["chart"]["result"][0]["meta"]["regularMarketPrice"]
                timestamps = data["chart"]["result"][0]["timestamp"]

            ath = max(highs)
            ath_idx = highs.index(ath)
            ath_fecha = datetime.fromtimestamp(timestamps[ath_idx]).strftime("%Y-%m-%d")
            dias_desde_ath = (datetime.now() - datetime.fromtimestamp(timestamps[ath_idx])).days
            drawdown = ((current_price - ath) / ath) * 100

            return {"status": "ok", "data": {"simbolo": simbolo, "precio_actual": current_price, "ath": ath, "fecha_ath": ath_fecha, "dias_desde_ath": dias_desde_ath, "drawdown_pct": round(drawdown, 2)}}
        elif tipo == "comparativa_historica":
            return {"status": "ok", "data": {"nota": "Ciclos historicos 2014, 2018, 2022", "ciclos": {"2014": 410, "2018": 364, "2022": 376}}}
        elif tipo == "mapa_liquidaciones":
            if not simbolo.endswith("USDT"): return {"status": "error", "detail": "Mapa de liquidaciones solo disponible para cripto"}
            url_oi = f"https://fapi.binance.com/fapi/v1/openInterest?symbol={simbolo}"
            url_fr = f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={simbolo}"
            req_oi = urllib.request.Request(url_oi, headers={"User-Agent": "Mozilla/5.0"})
            req_fr = urllib.request.Request(url_fr, headers={"User-Agent": "Mozilla/5.0"})
            data_oi = json.loads(urllib.request.urlopen(req_oi, timeout=10).read().decode("utf-8"))
            data_fr = json.loads(urllib.request.urlopen(req_fr, timeout=10).read().decode("utf-8"))
            oi = float(data_oi.get("openInterest", 0))
            funding = float(data_fr.get("lastFundingRate", 0)) * 100
            riesgo = "ALTO" if abs(funding) > 0.05 else "MODERADO" if abs(funding) > 0.01 else "BAJO"
            return {"status": "ok", "data": {"simbolo": simbolo, "open_interest": oi, "funding_rate_pct": round(funding, 4), "riesgo": riesgo}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
