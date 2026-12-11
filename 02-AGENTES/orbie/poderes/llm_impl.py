"""Implementacion de LLM para ORBIE y ARIEH.

Reemplaza la funcion _llm() de powers_legacy.py.
Fase 2a del manifiesto v2.

NO toca los wrappers _v2 reales (esos van en legacy_impl.py, Fase 2b).
"""
import sys

# Mismos paths que powers_legacy.py para resolver premium_router igual
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base')
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/orbis_legacy')
sys.path.insert(0, '/home/opc/moovex-latam-v3/30-INTEGRACIONES')
sys.path.insert(0, '/home/opc/moovex-latam-v3/02-AGENTES/orbie/poderes')

from powers import _ok, _error


def _llm(poder, params, contexto):
    """Copia exacta de powers_legacy.py:204-213."""
    try:
        from premium_router import enrutar_premium
        prompt = params.get('texto') or params.get('consulta') or str(params)
        r = enrutar_premium(prompt, contexto=contexto)
        if r:
            return _ok(poder, {'analisis': r})
        return _error(poder, 'E_LLM', 'sin respuesta')
    except Exception as e:
        return _error(poder, 'E_LLM', str(e))
