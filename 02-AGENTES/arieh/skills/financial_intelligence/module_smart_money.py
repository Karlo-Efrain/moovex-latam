import urllib.request, json

def evaluar(asset):
    try:
        # Solo aplicable a cripto por ahora (Binance Futures)
        is_cripto = asset.endswith("USDT")
        if not is_cripto:
            return {"open_interest": "N/A", "funding_rate": "N/A", "riesgo_ballenas": "DESCONOCIDO", "nota": "Solo disponible para cripto"}

        url_oi = f"https://fapi.binance.com/fapi/v1/openInterest?symbol={asset}"
        url_fr = f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={asset}"
        
        req_oi = urllib.request.Request(url_oi, headers={"User-Agent": "Mozilla/5.0"})
        req_fr = urllib.request.Request(url_fr, headers={"User-Agent": "Mozilla/5.0"})

        data_oi = json.loads(urllib.request.urlopen(req_oi, timeout=10).read().decode("utf-8"))
        data_fr = json.loads(urllib.request.urlopen(req_fr, timeout=10).read().decode("utf-8"))

        oi = float(data_oi.get("openInterest", 0))
        funding = float(data_fr.get("lastFundingRate", 0)) * 100

        # Logica de riesgo de ballenas
        if abs(funding) > 0.05:
            riesgo = "ALTO (Peligro de Squeeze)"
        elif abs(funding) > 0.01:
            riesgo = "MODERADO"
        else:
            riesgo = "BAJO"

        return {"open_interest": oi, "funding_rate_pct": round(funding, 4), "riesgo_ballenas": riesgo}
    except Exception as e:
        return {"error": str(e)}
