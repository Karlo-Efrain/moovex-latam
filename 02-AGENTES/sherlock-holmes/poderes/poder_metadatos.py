"""Metadatos de identidad y catálogo de funciones."""
from .motor_compat import NOMBRE, ahora, ok


def ejecutar(params):
    from motor import forense
    accion = params.get("accion", "inicio")
    if accion == "agentes":
        return ok({"agentes": forense.AGENTES})
    if accion == "funciones":
        dep = params.get("departamento_id")
        fs = forense.funciones()
        if dep:
            fs = [f for f in fs if f.get("departamento_id") == dep]
        return ok({"total": len(fs), "funciones": fs})
    if accion == "inicio":
        c = forense.catalogo()
        return ok({"cerebro": NOMBRE, "funcion": "Detective Forense Digital",
                   "puerto": 5109, "fecha_creacion": c.get("fecha_creacion"),
                   "autoridad": c.get("autoridad"), "agentes": forense.AGENTES,
                   "departamentos": len(c.get("departamentos", [])),
                   "funciones": c.get("total")})
    raise ValueError("accion desconocida para metadatos: %s" % accion)
