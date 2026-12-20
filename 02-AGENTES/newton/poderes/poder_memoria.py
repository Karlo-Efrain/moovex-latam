"""Poder memoria - Newton guarda y recupera su memoria (corto y largo plazo)."""

from __future__ import annotations

import sys
from pathlib import Path

_BASE = Path(__file__).resolve().parents[1]
if str(_BASE) not in sys.path:
    sys.path.insert(0, str(_BASE))

import memoria  # noqa: E402

_TIPOS = {"corto", "largo"}


def poder_memoria_guardar(params):
    if not isinstance(params, dict):
        return _e("E_INVALID", "params debe ser dict")
    tipo = params.get("tipo", "largo")
    if tipo not in _TIPOS:
        return _e("E_INVALID", f"tipo invalido: {tipo} (corto|largo)")
    clave = params.get("clave")
    if not isinstance(clave, str) or not clave.strip():
        return _e("E_INVALID", "falta 'clave'")
    valor = params.get("valor")
    ttl = params.get("ttl_segundos")
    e = memoria.guardar(tipo, clave.strip(), valor, ttl)
    return _ok({"guardado": True, "tipo": tipo, "clave": e["clave"],
                "expira_en": e["expira_en"]})


def poder_memoria_leer(params):
    if not isinstance(params, dict):
        return _e("E_INVALID", "params debe ser dict")
    tipo = params.get("tipo", "largo")
    if tipo not in _TIPOS:
        return _e("E_INVALID", f"tipo invalido: {tipo}")
    clave = params.get("clave")
    if not isinstance(clave, str) or not clave.strip():
        return _e("E_INVALID", "falta 'clave'")
    e = memoria.leer(tipo, clave.strip())
    if e is None:
        return _e("E_NOT_FOUND", f"clave '{clave}' no esta en memoria {tipo}")
    return _ok({"tipo": tipo, "clave": e["clave"], "valor": e["valor"],
                "actualizado_en": e["actualizado_en"]})


def poder_memoria_listar(params=None):
    tipo = (params or {}).get("tipo", "largo")
    if tipo not in _TIPOS:
        return _e("E_INVALID", f"tipo invalido: {tipo}")
    claves = memoria.listar(tipo)
    return _ok({"tipo": tipo, "claves": claves, "n": len(claves)})


def poder_memoria_borrar(params):
    tipo = (params or {}).get("tipo", "largo")
    clave = (params or {}).get("clave")
    if not isinstance(clave, str) or not clave.strip():
        return _e("E_INVALID", "falta 'clave'")
    borrado = memoria.borrar(tipo, clave.strip())
    return _ok({"borrado": borrado, "tipo": tipo, "clave": clave.strip()})


def _ok(data):
    return {"status": "ok", "cerebro": "newton", "data": data, "mensaje": ""}


def _e(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}

def poder_memoria_buscar(params):
    """Busca claves/valores de memoria que contengan un texto."""
    if not isinstance(params, dict):
        return _e("E_INVALID", "params debe ser dict")
    tipo = params.get("tipo", "largo")
    if tipo not in _TIPOS:
        return _e("E_INVALID", f"tipo invalido: {tipo}")
    texto = params.get("texto")
    if not isinstance(texto, str) or not texto.strip():
        return _e("E_INVALID", "falta 'texto'")
    limite = params.get("limite", 20)
    try:
        limite = int(limite)
    except (TypeError, ValueError):
        return _e("E_INVALID", "'limite' debe ser entero")
    res = memoria.buscar(tipo, texto.strip(), limite)
    return _ok({"tipo": tipo, "texto": texto, "resultados": res, "n": len(res)})


def poder_memoria_purgar(params):
    """Purga claves expiradas o que contengan un patron."""
    if not isinstance(params, dict):
        return _e("E_INVALID", "params debe ser dict")
    tipo = params.get("tipo", "largo")
    if tipo not in _TIPOS:
        return _e("E_INVALID", f"tipo invalido: {tipo}")
    patron = params.get("patron")
    if patron:
        n = memoria.purgar_bloque(tipo, str(patron))
        return _ok({"tipo": tipo, "borradas": n, "motivo": "patron:" + str(patron)})
    n = memoria.purgar_expirados(tipo)
    return _ok({"tipo": tipo, "borradas": n, "motivo": "expirados"})


def poder_memoria_info(params=None):
    """Resumen del estado de la memoria (sin exponer valores)."""
    return _ok(memoria.info())
