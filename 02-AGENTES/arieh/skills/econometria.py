"""Poder: analisis econometrico via LLM.

Fase 2b. Usa llm_impl compartido (04-COMPARTIDO/lib) en vez de
powers_legacy (que no existe en el path de ARIEH).
"""
import sys

sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/lib')
from llm_impl import _llm


def analizar(params: dict) -> dict:
    """Wrapper: delega a llm_impl._llm('poder_econometrico', ...)."""
    return _llm('poder_econometrico', params, 'Eres un econometrista.')
