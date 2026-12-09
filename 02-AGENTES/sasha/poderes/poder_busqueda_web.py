"""Poder de búsqueda web para MOOVEX LATAM.
Motores: DuckDuckGo (gratis, sin API key). Extracción: trafilatura.
"""
import os
from datetime import datetime, timezone
from typing import List, Dict, Optional

import requests
from ddgs import DDGS
import trafilatura

USER_AGENT = "MOOVEX-LATAM-Bot/1.0 (+https://moovex.latam/bot)"


import re as _re
from datetime import datetime as _dt

_STOPWORDS = {"hoy", "ahora", "actual", "actualmente", "novedad", "novedades",
              "reciente", "recientes", "ultima", "última", "ultimas", "últimas",
              "el", "la", "los", "las", "un", "una", "de", "del", "en", "y", "o",
              "que", "qué", "sobre", "para", "por", "con"}


def _query_variants(query: str) -> List[str]:
    """Genera variantes de busqueda si la original es muy vaga."""
    variants = [query]
    year = _dt.now().year
    low = query.lower()
    # Variante 1: agregar "noticias" + año
    variants.append(f"noticias {query} {year}")
    # Variante 2: reemplazar palabras clave
    q2 = low.replace("novedad", "noticias").replace("novedades", "noticias")
    if q2 != low:
        variants.append(q2)
    # Variante 3: quitar stopwords
    tokens = [t for t in _re.findall(r"[\wáéíóúñ]+", low) if t not in _STOPWORDS]
    if tokens:
        variants.append(" ".join(tokens))
    # Variante 4: solo las 3 palabras mas significativas
    if len(tokens) > 3:
        variants.append(" ".join(tokens[:3]))
    # Deduplicar manteniendo orden
    seen, out = set(), []
    for v in variants:
        v = v.strip()
        if v and v not in seen:
            seen.add(v)
            out.append(v)
    return out


def _search_duckduckgo(query: str, max_results: int = 5) -> List[Dict]:
    results = []
    try:
        with DDGS() as ddgs:
            for variant in _query_variants(query):
                hits = list(ddgs.text(variant, max_results=max_results, region="wt-wt"))
                if not hits:
                    continue
                for r in hits:
                    results.append({
                        "title": r.get("title", ""),
                        "url": r.get("href", ""),
                        "snippet": r.get("body", ""),
                        "source_engine": "duckduckgo",
                        "query_used": variant,
                    })
                if len(results) >= max_results:
                    break
    except Exception as e:
        results.append({"error": f"DuckDuckGo fallo: {e}", "source_engine": "duckduckgo"})
    return results[:max_results]



def _search_google_cse(query: str, max_results: int = 5) -> List[Dict]:
    api_key = os.environ.get("CSE_API_KEY")
    cse_id = os.environ.get("CSE_ID")
    if not api_key or not cse_id:
        return []
    url = "https://www.googleapis.com/customsearch/v1"
    params = {"key": api_key, "cx": cse_id, "q": query, "num": min(max_results, 10)}
    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
        return [
            {
                "title": item.get("title", ""),
                "url": item.get("link", ""),
                "snippet": item.get("snippet", ""),
                "source_engine": "google_cse",
            }
            for item in data.get("items", [])
        ]
    except Exception:
        return []


def _fetch_content(url: str) -> Optional[Dict]:
    try:
        headers = {"User-Agent": USER_AGENT}
        resp = requests.get(url, headers=headers, timeout=20, allow_redirects=True)
        resp.raise_for_status()
        text = trafilatura.extract(resp.text, include_comments=False, include_tables=False)
        if not text:
            return None
        return {
            "url": url,
            "text": text.strip(),
            "fetch_date": datetime.now(timezone.utc).isoformat(),
            "status_code": resp.status_code,
        }
    except Exception:
        return None


def _cross_check(results: List[Dict]) -> List[str]:
    warnings = []
    dates = set()
    for r in results:
        if "fetch_date" in r:
            dates.add(r["fetch_date"][:10])
    if len(dates) > 1:
        warnings.append(f"Fechas de extraccion dispares: {sorted(dates)}")
    return warnings


def _fetch_rss(max_items: int = 5) -> List[Dict]:
    """Consulta feeds RSS de medios para titulares reales del dia."""
    feeds = [
        # Generales (contexto)
        ("El Pais - Internacional", "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada"),
        ("BBC Mundo", "https://feeds.bbci.co.uk/mundo/rss.xml"),
        # Economía / logística (sectoriales)
        ("El Economista - Economia", "https://www.eleconomista.com.mx/rss/economia.xml"),
        ("Reuters - Business", "https://feeds.reuters.com/reuters/businessNews"),
        # Tecnología
        ("Xataka", "https://www.xataka.com/feedburner.xml"),
        ("Hipertextual", "https://hipertextual.com/feed"),
        # Logística (si falla, no rompe)
        ("The Logistics World", "https://thelogisticsworld.com/feed/"),
    ]
    results = []
    for name, url in feeds:
        try:
            import xml.etree.ElementTree as _ET
            resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=15)
            resp.raise_for_status()
            root = _ET.fromstring(resp.content)
            count = 0
            for item in root.iter("item"):
                if count >= max_items // len(feeds) + 1:
                    break
                title = item.findtext("title") or ""
                link = item.findtext("link") or ""
                desc = item.findtext("description") or ""
                if title and link:
                    results.append({
                        "title": title.strip(),
                        "url": link.strip(),
                        "snippet": desc.strip()[:400],
                        "source_engine": f"rss:{name}",
                    })
                    count += 1
        except Exception:
            continue
    return results


def run(params: dict, effective_config: dict = None) -> dict:
    query = (params.get("query") or "").strip()
    if not query:
        return {"status": "error", "detail": "query vacio"}

    max_results = int(params.get("max_results", 5))
    fetch_top_k = int(params.get("fetch_top_k", 2))
    engines = params.get("engines") or ["duckduckgo"]

    raw_results = []
    # v8: si la query es de noticias, RSS primero (titulares reales)
    _news_kw = ["noticia", "novedad", "actualidad", "hoy", "ultima hora", "última hora"]
    if any(k in query.lower() for k in _news_kw):
        raw_results.extend(_fetch_rss(max_items=max_results))
    if "duckduckgo" in engines:
        raw_results.extend(_search_duckduckgo(query, max_results))
    if "google_cse" in engines:
        raw_results.extend(_search_google_cse(query, max_results))

    seen = set()
    results = []
    for r in raw_results:
        if "url" not in r or not r["url"]:
            continue
        if r["url"] in seen:
            continue
        seen.add(r["url"])
        results.append(r)

    fetched = []
    for r in results[:fetch_top_k]:
        detail = _fetch_content(r["url"])
        if detail:
            fetched.append({**r, **detail})
        else:
            fetched.append(r)

    warnings = _cross_check(fetched)

    return {
        "status": "ok",
        "data": {
            "query": query,
            "total_results": len(results),
            "results": fetched,
            "sources": [
                {"url": r["url"], "title": r.get("title", ""), "engine": r.get("source_engine", "")}
                for r in results
            ],
            "warnings": warnings,
            "generated_at": datetime.now(timezone.utc).isoformat(),
        },
    }


if __name__ == "__main__":
    import json, sys
    q = sys.argv[1] if len(sys.argv) > 1 else "noticias tecnologia hoy"
    print(json.dumps(run({"query": q, "max_results": 3, "fetch_top_k": 1}), ensure_ascii=False, indent=2))
