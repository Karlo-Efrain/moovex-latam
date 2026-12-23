"""Poder de expediente: solo escribe en la SQLite propia de SHERLOCK."""
from .motor_compat import ok


def ejecutar(params):
    from motor import expediente
    accion = params.get("accion", "listar_casos")
    if accion == "nuevo_caso":
        r = expediente.nuevo_caso(params.get("titulo"), params.get("objetivo"),
                                  params.get("alcance", ""), params.get("solicitante", "externo"))
        return ok(r)
    if accion == "listar_casos":
        return ok({"casos": expediente.listar_casos(params.get("limite", 20))})
    if accion == "obtener_caso":
        r = expediente.obtener_caso(params.get("caso_id"), params.get("limite", 100))
        if r is None:
            raise ValueError("caso inexistente")
        return ok(r)
    if accion == "agregar_evidencia":
        r = expediente.agregar_evidencia(params.get("caso_id"), params.get("fuente", "externo"),
                                         params.get("contenido"), params.get("tipo", "observacion"),
                                         params.get("ts_evento"), params.get("referencia"))
        return ok(r)
    raise ValueError("accion desconocida para expediente: %s" % accion)
