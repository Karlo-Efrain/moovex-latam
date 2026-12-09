import urllib.request, json

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        tipo = params.get("tipo", "13F")
        ticker = params.get("ticker", "").upper()

        # La SEC requiere un User-Agent con un email para no bloquear la IP
        headers = {"User-Agent": "MOOVEX Latam v3 admin@moovex.com"}

        if tipo == "13F":
            url = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={ticker}&type=13F-HR&dateb=&owner=include&count=10&output=atom"
            req = urllib.request.Request(url, headers=headers)
            data = urllib.request.urlopen(req, timeout=10).read().decode("utf-8")
            return {"status": "ok", "data": {"ticker": ticker, "fuente": "SEC EDGAR", "nota": "Reportes 13F obtenidos (XML Atom)", "raw_preview": data[:500]}}

        elif tipo == "insider":
            url = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={ticker}&type=4&dateb=&owner=include&count=10&output=atom"
            req = urllib.request.Request(url, headers=headers)
            data = urllib.request.urlopen(req, timeout=10).read().decode("utf-8")
            return {"status": "ok", "data": {"ticker": ticker, "fuente": "SEC EDGAR", "nota": "Compras de insiders (Formulario 4)", "raw_preview": data[:500]}}

        else:
            return {"status": "error", "detail": "Tipos: 13F, insider"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
