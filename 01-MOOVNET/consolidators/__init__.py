"""Consolidadores del pipeline MOOVNET.

Toman los resultados de los chunks/subtareas de un job y los unen en un
resultado final coherente (con deduplicacion basica de parrafos).
"""
from __future__ import annotations

from typing import Iterable


def unir(partes: Iterable[str], separador: str = "\n\n") -> str:
    """Une trozos de texto descartando vacios."""
    return separador.join(p.strip() for p in partes if p and p.strip())


def deduplicar(partes: Iterable[str]) -> list[str]:
    """Quita parrafos repetidos conservando el orden."""
    vistos: set[str] = set()
    out: list[str] = []
    for p in partes:
        t = (p or "").strip()
        if t and t not in vistos:
            vistos.add(t)
            out.append(t)
    return out


def consolidar_resultados(resultados: Iterable, titulo: str = "") -> dict:
    """Une resultados de subtareas (dict con 'resultado'/'content' o str).

    Devuelve {"titulo", "texto", "partes", "descartadas"}.
    """
    textos: list[str] = []
    for r in resultados:
        if isinstance(r, dict):
            t = (r.get("resultado") or r.get("content")
                 or r.get("respuesta") or "")
        else:
            t = str(r)
        if isinstance(t, str):
            textos.append(t)
    unicos = deduplicar(textos)
    return {
        "titulo": titulo,
        "texto": unir(unicos),
        "partes": len(unicos),
        "descartadas": len(textos) - len(unicos),
    }
