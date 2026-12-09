import os, shutil, urllib.request, json

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "sistema")

        if tipo == "sistema":
            total, used, free = shutil.disk_usage("/")
            load = os.getloadavg() if hasattr(os, "getloadavg") else (0, 0, 0)
            return {"status": "ok", "data": {"disco_libre_gb": round(free / (2**30), 2), "carga_cpu": load[0]}}

        elif tipo == "liquidez":
            simbolo = params.get("simbolo", "BTCUSDT").upper()
            is_cripto = simbolo.endswith("USDT") or simbolo in ["BTC", "ETH", "SOL"]
            if is_cripto:
                url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={simbolo}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
                return {"status": "ok", "data": {"simbolo": simbolo, "mercado": "Cripto", "precio": data.get("lastPrice"), "volumen_24h": data.get("volume"), "cambio_pct": data.get("priceChangePercent")}}
            else:
                url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?interval=1d&range=5d"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
                meta = data["chart"]["result"][0]["meta"]
                return {"status": "ok", "data": {"simbolo": simbolo, "mercado": "Acciones", "precio": meta.get("regularMarketPrice"), "volumen_24h": meta.get("regularMarketVolume"), "moneda": meta.get("currency")}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
