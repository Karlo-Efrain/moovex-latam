"""Autenticación y roles para acciones de gobernanza de DR-STRANGE.

Los tokens viven solo en `/etc/moovex-dr-strange.env` y nunca en el repo.
Las lecturas normales no requieren token. Las escrituras de aprendizaje por
HTTP exigen Bearer y el rol se deriva del token, no de un campo del cliente.
"""
from __future__ import annotations

import hmac
import os


TOKENS = {
    "operador": "DR_STRANGE_OPERATOR_TOKEN",
    "revisor_humano": "DR_STRANGE_HUMAN_REVIEWER_TOKEN",
    "revisor_einstein": "DR_STRANGE_EINSTEIN_REVIEWER_TOKEN",
}

ACCIONES_REVISION = {"revisar_evaluacion", "revisar_leccion"}
ACCIONES_OPERADOR = {
    "registrar_resultado", "registrar_evaluacion", "proponer_leccion",
    "programar_seguimiento", "cerrar_seguimiento", "registrar_tesis",
    "congelar_evidencia", "registrar_incidente", "cerrar_incidente",
    "registrar_mandato", "revocar_mandato",
}
ACCIONES_COSTOS = {
    "registrar_factura", "conciliar_factura", "conciliar_todas", "listar_facturas",
}


def token_de(rol: str):
    nombre = TOKENS.get(rol)
    if not nombre:
        return None
    return os.environ.get(nombre)


def autenticar(token):
    if not isinstance(token, str) or not token:
        return None
    for rol in TOKENS:
        esperado = token_de(rol)
        if esperado and hmac.compare_digest(token, esperado):
            return rol
    return None


def autorizar(rol, accion):
    if rol == "operador":
        return accion in ACCIONES_OPERADOR or accion in ACCIONES_COSTOS
    if rol in ("revisor_humano", "revisor_einstein"):
        return accion in ACCIONES_REVISION
    return False


def revisor_de_rol(rol):
    if rol == "revisor_humano":
        return "humano"
    if rol == "revisor_einstein":
        return "einstein"
    return None
