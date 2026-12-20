"""Poder leer_archivo - Newton lee un archivo del repo dentro de BASE.

Guardas: solo rutas dentro de BASE (realpath, resuelve symlinks), tamano
maximo 10 MB, cap de bytes de salida configurable y rango de lineas.
Solo lectura: no modifica nada. No usa LLM ni BD.
"""

from __future__ import annotations

import os

BASE = "/home/opc/moovex-latam-v3"

MAX_BYTES_DEFAULT = 100000
MAX_BYTES_TOPE = 1000000
TAMANO_MAX_ARCHIVO = 10_000_000


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {},
            "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    """Solo se permite leer dentro de BASE."""
    return (ruta_abs == BASE) or ruta_abs.startswith(BASE + os.sep)


def _resolver_ruta(ruta):
    """Devuelve ruta_real (realpath) o None si no se puede resolver."""
    abs_ = ruta if os.path.isabs(ruta) else os.path.join(BASE, ruta)
    try:
        return os.path.realpath(abs_)
    except Exception:
        return None


def poder_leer_archivo(params):
    """Lee un archivo del repo con guards de ruta y tamano.

    params:
      - ruta (str, requerido): absoluta o relativa a BASE.
      - max_bytes (int, opcional): cap de bytes de salida (default 100000,
        max 1000000).
      - desde_linea (int, opcional): 1-indexed. Default 1.
      - hasta_linea (int, opcional): inclusive. Default None (hasta EOF).
      - encoding (str, opcional): default "utf-8".
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    ruta = params.get("ruta")
    if not isinstance(ruta, str) or not ruta.strip():
        return _error("E_INVALID", "falta 'ruta' (str no vacia)")

    max_bytes = params.get("max_bytes", MAX_BYTES_DEFAULT)
    if not isinstance(max_bytes, int) or max_bytes < 1 or max_bytes > MAX_BYTES_TOPE:
        return _error("E_INVALID", "max_bytes fuera de rango (1-%d)" % MAX_BYTES_TOPE)

    desde = params.get("desde_linea", 1)
    if not isinstance(desde, int) or desde < 1:
        return _error("E_INVALID", "desde_linea debe ser int >= 1")

    hasta = params.get("hasta_linea")
    if hasta is not None and (not isinstance(hasta, int) or hasta < desde):
        return _error("E_INVALID", "hasta_linea debe ser int >= desde_linea o None")

    encoding = params.get("encoding", "utf-8")
    if not isinstance(encoding, str) or not encoding.strip():
        return _error("E_INVALID", "'encoding' debe ser string no vacia")

    ruta_real = _resolver_ruta(ruta)
    if ruta_real is None:
        return _error("E_INVALID", "no se pudo resolver la ruta: " + ruta)

    if not ruta_permitida(ruta_real):
        return _error("E_PATH_OUT", "ruta fuera de BASE: " + ruta_real)

    if not os.path.exists(ruta_real):
        return _error("E_NOT_FOUND", "no existe: " + ruta_real)
    if os.path.isdir(ruta_real):
        return _error("E_IS_DIR", "es un directorio: " + ruta_real)
    if not os.path.isfile(ruta_real):
        return _error("E_NOT_FILE", "no es un archivo regular: " + ruta_real)

    tamano = os.path.getsize(ruta_real)
    if tamano > TAMANO_MAX_ARCHIVO:
        return _error("E_TOO_BIG", "archivo muy grande: %d bytes (max %d)"
                      % (tamano, TAMANO_MAX_ARCHIVO))

    try:
        with open(ruta_real, "r", encoding=encoding, errors="replace") as f:
            lineas_total = sum(1 for _ in f)
    except Exception:
        return _error("E_READ", "no se pudo leer el archivo")

    hasta_ef = hasta if hasta is not None else lineas_total

    try:
        if desde == 1 and hasta_ef == lineas_total:
            with open(ruta_real, "r", encoding=encoding, errors="replace") as f:
                contenido = f.read(max_bytes + 1)
            truncado = len(contenido) > max_bytes
            if truncado:
                contenido = contenido[:max_bytes]
            lineas_leidas = contenido.splitlines()
        else:
            with open(ruta_real, "r", encoding=encoding, errors="replace") as f:
                lineas_leidas = []
                bytes_leidos = 0
                truncado = False
                for i, linea in enumerate(f, 1):
                    if i < desde:
                        continue
                    if i > hasta_ef:
                        break
                    b = len(linea.encode(encoding, errors="replace"))
                    if bytes_leidos + b > max_bytes:
                        truncado = True
                        break
                    lineas_leidas.append(linea.rstrip("\n"))
                    bytes_leidos += b
            contenido = "\n".join(lineas_leidas)
    except Exception:
        return _error("E_READ", "no se pudo leer el archivo")

    ruta_rel = None
    if ruta_real == BASE or ruta_real.startswith(BASE + os.sep):
        try:
            ruta_rel = os.path.relpath(ruta_real, BASE)
        except Exception:
            ruta_rel = None

    return _ok({
        "ruta_abs": ruta_real,
        "ruta_rel": ruta_rel,
        "tamano": tamano,
        "lineas_total": lineas_total,
        "lineas_leidas": len(lineas_leidas),
        "desde_linea": desde,
        "hasta_linea": hasta,
        "contenido": contenido,
        "truncado": truncado,
        "encoding": encoding,
    })
