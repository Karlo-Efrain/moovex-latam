"""Poderes forenses de solo lectura sobre componentes autorizados."""
from .motor_compat import ok


def ejecutar(params):
    from motor import forense
    accion = params.get("accion", "inventario")
    if accion == "inventario":
        return ok(forense.inventario_ecosistema())
    if accion == "logs":
        return ok(forense.leer_logs(params.get("cerebro"), params.get("archivo", "poderes.jsonl"),
                                    params.get("limite", 20), params.get("contiene")))
    if accion == "servicio":
        return ok(forense.estado_servicio(params.get("servicio")))
    raise ValueError("accion desconocida para forense: %s" % accion)
