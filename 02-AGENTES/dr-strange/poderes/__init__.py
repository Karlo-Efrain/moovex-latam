"""Registro de poderes de DR-STRANGE."""

_REGISTRO = {}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


# SIN_MOTOR: con el motor pendiente solo se permiten poderes de CONSULTA.
# Cualquier poder de ejecucion/analisis queda fuera hasta definirlo.
PODERES_PERMITIDOS_CON_MOTOR_PENDIENTE = {
    "listar_fundamentos", "estado_fundamento", "listar_skills",
}


def invocar(nombre, params=None):
    if params is None:
        params = {}
    if nombre not in PODERES_PERMITIDOS_CON_MOTOR_PENDIENTE:
        return {"status": "error", "cerebro": "dr-strange",
                "error": {"code": "E_MOTOR_PENDIENTE",
                          "detail": "motor pendiente de definicion: poder '%s' no habilitado" % nombre}}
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
