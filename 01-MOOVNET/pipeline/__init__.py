"""Pipeline de ingesta/documents de MOOVNET.

Flujo: archivo -> extract -> chunk -> (cola/consolidacion).
Los modulos `extractors` y `chunking` ya existian pero no habia un
orquestador que los encadenara; esta es esa pieza.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path("/home/opc/moovex-latam-v3")
if str(ROOT / "01-MOOVNET") not in sys.path:
    sys.path.insert(0, str(ROOT / "01-MOOVNET"))

import extractors
import chunking


def extraer(path: str) -> dict:
    """Extrae texto/paginas/metadata de un archivo."""
    return extractors.extract(path)


def trocear(texto: str, strategy: str = "tokens", **kw) -> list[dict]:
    """Trocea el texto usando una estrategia de chunking."""
    if strategy == "tokens":
        return chunking.by_tokens.chunk(texto, **kw)
    if strategy == "pages":
        return chunking.by_pages.chunk(texto, **kw)
    if strategy == "chapter":
        return chunking.by_chapter.chunk(texto, **kw)
    raise ValueError(f"estrategia de chunking desconocida: {strategy}")


def ingestar(path: str, strategy: str = "tokens", **kw) -> dict:
    """Pipeline completo de un archivo: extraer + trocear.

    Devuelve {path, texto_len, chunks, paginas, metadata}.
    """
    ext = extraer(path)
    texto = ext.get("text") or ""
    chunks = trocear(texto, strategy, **kw) if texto else []
    return {
        "path": path,
        "texto_len": len(texto),
        "chunks": chunks,
        "paginas": ext.get("pages"),
        "metadata": ext.get("metadata") or {},
    }
