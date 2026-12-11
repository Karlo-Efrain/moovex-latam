"""Implementacion de LLM compartida para ORBIE y ARIEH.

Fase 2b. Autocontenida:
- No importa de powers.py (que es de ORBIE)
- Copia _ok/_error localmente
- Resuelve premium_router igual que powers_legacy.py

Uso:
    from llm_impl import _llm
    return _llm('poder_X', params, 'Eres un experto en X.')
"""
import sys

# Mismos paths que powers_legacy.py para resolver premium_router igual.
# No se incluye 02-AGENTES/orbie/poderes porque este modulo es compartido.
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base')
sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/orbis_legacy')
sys.path.insert(0, '/home/opc/moovex-latam-v3/30-INTEGRACIONES')


def _ok(poder, data):
    return {"status": "ok", "poder": poder, "data": data}


def _error(poder, code, detail):
    return {"status": "error", "poder": poder, "error": {"code": code, "detail": detail}}


def _llm(poder, params, contexto):
    try:
        from premium_router import enrutar_premium
        prompt = params.get('texto') or params.get('consulta') or str(params)
        r = enrutar_premium(prompt, contexto=contexto)
        if r:
            return _ok(poder, {'analisis': r})
        return _error(poder, 'E_LLM', 'sin respuesta')
    except Exception as e:
        return _error(poder, 'E_LLM', str(e))
