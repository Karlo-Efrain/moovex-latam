"""Registro de poderes de Newton (cerebro orquestador)."""

from .poder_orquestar import (
    poder_salud_cerebros,
    poder_delegar,
    poder_planificar,
)
from .poder_leer_archivo import poder_leer_archivo
from .poder_memoria import (
    poder_memoria_guardar,
    poder_memoria_leer,
    poder_memoria_listar,
    poder_memoria_borrar,
)

_REGISTRO = {
    "salud_cerebros": poder_salud_cerebros,
    "delegar": poder_delegar,
    "planificar": poder_planificar,
    "leer_archivo": poder_leer_archivo,
    "memoria_guardar": poder_memoria_guardar,
    "memoria_leer": poder_memoria_leer,
    "memoria_listar": poder_memoria_listar,
    "memoria_borrar": poder_memoria_borrar,
}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


def invocar(nombre, params=None):
    if params is None:
        params = {}
    fn = _REGISTRO.get(nombre)
    if fn is None:
        return {"status": "error", "cerebro": "newton",
                "error": {"code": "E_NOT_IMPLEMENTED", "detail": str(nombre)}}
    try:
        return fn(params)
    except Exception as e:
        return {"status": "error", "cerebro": "newton",
                "error": {"code": "E_INTERNAL", "detail": str(e)}}
