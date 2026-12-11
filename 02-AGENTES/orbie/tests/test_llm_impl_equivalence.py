"""Tests de equivalencia: llm_impl._llm vs powers_legacy._llm.

Fase 2a del manifiesto v2.

Verifica que _llm() se comporta igual en ambos modulos. Si pasa,
podemos repuntar los 26 wrappers de powers.py sin riesgo.
"""
import sys
from pathlib import Path
from unittest.mock import patch

# Setup paths (mismo que orbie.py)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "poderes"))


def test_llm_impl_importa():
    """llm_impl._llm existe y es callable."""
    from llm_impl import _llm
    assert callable(_llm)


def test_equivalencia_legal():
    """_llm('poder_legal', ...) devuelve lo mismo en ambos."""
    from llm_impl import _llm as new
    from powers_legacy import _llm as old

    params = {'texto': 'consulta de prueba'}
    contexto = 'Eres un experto legal.'

    with patch('premium_router.enrutar_premium', return_value='respuesta mock'):
        r_old = old('poder_legal', params, contexto)
        r_new = new('poder_legal', params, contexto)

    assert r_old == r_new, f"difieren: old={r_old} new={r_new}"
    assert isinstance(r_old, dict)


def test_equivalencia_sin_respuesta():
    """Si enrutar_premium devuelve None, ambos devuelven E_LLM."""
    from llm_impl import _llm as new
    from powers_legacy import _llm as old

    params = {'texto': 'x'}
    contexto = 'y'

    with patch('premium_router.enrutar_premium', return_value=None):
        r_old = old('poder_x', params, contexto)
        r_new = new('poder_x', params, contexto)

    assert r_old == r_new, f"difieren: old={r_old} new={r_new}"


def test_equivalencia_excepcion():
    """Si enrutar_premium lanza excepcion, ambos devuelven E_LLM."""
    from llm_impl import _llm as new
    from powers_legacy import _llm as old

    params = {'texto': 'x'}
    contexto = 'y'

    with patch('premium_router.enrutar_premium', side_effect=RuntimeError('boom')):
        r_old = old('poder_x', params, contexto)
        r_new = new('poder_x', params, contexto)

    assert r_old == r_new, f"difieren: old={r_old} new={r_new}"
