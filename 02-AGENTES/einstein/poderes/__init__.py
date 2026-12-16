"""Registro de poderes de EINSTEIN.

Los poderes se registran al importar este paquete. listar() devuelve los
nombres; invocar(nombre, params) ejecuta el poder.
"""

_REGISTRO = {}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


try:
    from .poder_leer_archivo import poder_leer_archivo
    _registrar("poder_leer_archivo", poder_leer_archivo)
except Exception:
    pass

try:
    from .poder_crear_archivo import poder_crear_archivo
    _registrar("poder_crear_archivo", poder_crear_archivo)
except Exception:
    pass

try:
    from .poder_guardrail_check import poder_guardrail_check
    _registrar("poder_guardrail_check", poder_guardrail_check)
except Exception:
    pass

try:
    from .poder_notificar import poder_notificar
    _registrar("poder_notificar", poder_notificar)
except Exception:
    pass

try:
    from .poder_notificar_orbi import poder_notificar_orbi
    _registrar("poder_notificar_orbi", poder_notificar_orbi)
except Exception:
    pass




try:
    from .poder_trazabilidad import poder_trazabilidad
    _registrar("poder_trazabilidad", poder_trazabilidad)
except Exception:
    pass


try:
    from .poder_buscar_codigo import poder_buscar_codigo
    _registrar("poder_buscar_codigo", poder_buscar_codigo)
except Exception:
    pass


try:
    from .poder_verificar_puerto_y_colision import poder_verificar_puerto_y_colision
    _registrar("poder_verificar_puerto_y_colision", poder_verificar_puerto_y_colision)
except Exception:
    pass


try:
    from .poder_editar_archivo import poder_editar_archivo
    _registrar("poder_editar_archivo", poder_editar_archivo)
except Exception:
    pass


try:
    from .poder_snapshot_o_rollback import poder_snapshot_o_rollback
    _registrar("poder_snapshot_o_rollback", poder_snapshot_o_rollback)
except Exception:
    pass


try:
    from .poder_validar_cerebro import poder_validar_cerebro
    _registrar("poder_validar_cerebro", poder_validar_cerebro)
except Exception:
    pass


try:
    from .poder_skill_registry import poder_skill_registry
    _registrar("poder_skill_registry", poder_skill_registry)
except Exception:
    pass


try:
    from .poder_ejecutar_comando import poder_ejecutar_comando
    _registrar("poder_ejecutar_comando", poder_ejecutar_comando)
except Exception:
    pass

try:
    from .poder_contexto_sesion import poder_contexto_sesion
    _registrar("poder_contexto_sesion", poder_contexto_sesion)
except Exception:
    pass


try:
    from .poder_lsp import poder_lsp
    _registrar("poder_lsp", poder_lsp)
except Exception:
    pass

try:
    from .poder_crear_cerebro import poder_crear_cerebro
    _registrar("poder_crear_cerebro", poder_crear_cerebro)
except Exception:
    pass

try:
    from .poder_crear_comando import poder_crear_comando
    _registrar("poder_crear_comando", poder_crear_comando)
except Exception:
    pass

try:
    from .poder_corregir import poder_corregir
    _registrar("poder_corregir", poder_corregir)
except Exception:
    pass



def listar():
    """Devuelve la lista ordenada de poderes registrados."""
    return sorted(_REGISTRO.keys())


def invocar(nombre, params=None):
    """Invoca un poder por nombre. params: dict (default {})."""
    if params is None:
        params = {}
    fn = _REGISTRO.get(nombre)
    if fn is None:
        return {
            "status": "error",
            "error": {"code": "E_NOT_IMPLEMENTED",
                      "detail": "poder no registrado: " + str(nombre)},
        }
    try:
        return fn(params)
    except Exception as e:
        return {
            "status": "error",
            "error": {"code": "E_INTERNAL", "detail": str(e)},
        }
