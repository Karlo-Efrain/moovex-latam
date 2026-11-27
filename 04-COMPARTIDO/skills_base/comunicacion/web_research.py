"""Investigación web — extraer información de fuentes externas."""
import json
import re
import sys
import urllib.request
import urllib.error
from html.parser import HTMLParser

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")

class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.skip = False
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "header"):
            self.skip = True
    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "header"):
            self.skip = False
    def handle_data(self, data):
        if not self.skip:
            self.text_parts.append(data.strip())

def fetch_url(url: str, timeout: int = 10) -> dict:
    """Descarga una URL y devuelve el HTML."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MOOVEX-Research/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            html = r.read().decode("utf-8", errors="replace")
            return {"ok": True, "html": html, "status": r.status, "url": url}
    except urllib.error.HTTPError as e:
        return {"ok": False, "error": f"HTTP {e.code}: {e.reason}", "url": url}
    except urllib.error.URLError as e:
        return {"ok": False, "error": f"URLError: {e.reason}", "url": url}
    except Exception as e:
        return {"ok": False, "error": str(e), "url": url}

def extraer_texto(html: str) -> str:
    """Extrae texto legible del HTML."""
    parser = _TextExtractor()
    parser.feed(html)
    text = "\n".join(p for p in parser.text_parts if p)
    return re.sub(r"\n{3,}", "\n\n", text)

def investigar(url: str, timeout: int = 10) -> dict:
    """Descarga una URL y devuelve texto limpio + metadata."""
    r = fetch_url(url, timeout=timeout)
    if not r["ok"]:
        return r
    texto = extraer_texto(r["html"])
    # Extraer título
    title_match = re.search(r"<title[^>]*>(.*?)</title>", r["html"], re.DOTALL | re.IGNORECASE)
    title = title_match.group(1).strip() if title_match else None
    return {"ok": True, "url": url, "title": title,
            "text": texto[:5000], "chars_total": len(texto)}

def buscar_en_texto(texto: str, query: str, context_chars: int = 100) -> dict:
    """Busca una frase en un texto y devuelve fragmentos con contexto."""
    matches = []
    lower_text = texto.lower()
    lower_query = query.lower()
    start = 0
    while True:
        idx = lower_text.find(lower_query, start)
        if idx == -1:
            break
        ctx_start = max(0, idx - context_chars)
        ctx_end = min(len(texto), idx + len(query) + context_chars)
        matches.append({
            "posicion": idx,
            "fragmento": texto[ctx_start:ctx_end].replace("\n", " "),
        })
        start = idx + 1
    return {"ok": True, "query": query, "matches": matches, "total": len(matches)}
