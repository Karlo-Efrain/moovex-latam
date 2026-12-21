"""Registro de poderes de DR-STRANGE."""

_REGISTRO = {}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


def invocar(nombre, params=None):
    if params is None:
        params = {}
    fn = _REGISTRO.get(nombre)
    if fn is None:
        return {"status": "error", "cerebro": "dr-strange",
                "error": {"code": "E_NOT_IMPLEMENTED", "detail": str(nombre)}}
    try:
        return fn(params)
    except Exception as e:
        return {"status": "error", "cerebro": "dr-strange",
                "error": {"code": "E_INTERNAL", "detail": "%s: %s" % (type(e).__name__, e)}}


# ---- registro de poderes ----
from . import poder_listar_fundamentos as _lf
_registrar("listar_fundamentos", _lf.poder_listar_fundamentos)

from . import poder_estado_fundamento as _ef
_registrar("estado_fundamento", _ef.poder_estado_fundamento)

from . import poder_listar_skills as _ls
_registrar("listar_skills", _ls.poder_listar_skills)
