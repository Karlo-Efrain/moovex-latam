import urllib.request, urllib.parse, json, re

def analizar(*args, **kwargs) -> dict:
    try:
        raw = args[0] if args else kwargs
        params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
        
        query = params.get("query", "")
        if not query: return {"status": "error", "detail": "Falta query"}
        
        url = "https://es.wikipedia.org/w/api.php?action=query&list=search&srsearch=" + urllib.parse.quote(query) + "&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
        
        resultados = []
        for r in data.get("query", {}).get("search", [])[:5]:
            snippet = re.sub(r"<.*?>", "", r.get("snippet", ""))
            resultados.append({"titulo": r.get("title"), "resumen": snippet})
            
        return {"status": "ok", "data": {"query": query, "resultados": resultados}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
