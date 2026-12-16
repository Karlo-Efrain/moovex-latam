"""Poder: crear un archivo en el repo (o /tmp) con guards.

- ruta_permitida(): solo dentro de BASE o /tmp (realpath).
- overwrite (default False): si False y existe -> E_EXISTS.
- crear_dirs (default False): si False y falta padre -> E_NO_PARENT.
- Cap de contenido: 1MB.

Python puro. No usa LLM ni BD.
"""

import os







BASE = "/home/opc/moovex-latam-v3"
TMP = "/tmp"


def _ok(data):
    return {"status": "ok", "data": data}


def _error(code, detail):
    return {"status": "error", "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    for base in (BASE, TMP):
        if ruta_abs == base or ruta_abs.startswith(base + os.sep):
            return True
    return False

MAX_CONTENIDO_BYTES = 1_000_000  # 1 MB


def _resolver_ruta(ruta):
    """Devuelve ruta_real (realpath) o None."""
    if os.path.isabs(ruta):
        abs_ = ruta
    else:
        abs_ = os.path.join(BASE, ruta)
    try:
        return os.path.realpath(abs_)
    except Exception:
        return None


def poder_crear_archivo(params):
    """Crea un archivo (o sobrescribe, con overwrite=True) dentro de BASE/TMP.

    params:
        ruta (str, requerido): ruta absoluta o relativa a BASE.
        contenido (str, requerido): contenido a escribir (utf-8).
        overwrite (bool, opcional): si True, sobrescribe si existe. Default False.
        crear_dirs (bool, opcional): si True, crea directorios padre. Default False.
        encoding (str, opcional): default "utf-8".

    Devuelve:
        {status: "ok", data: {
            ruta_abs, ruta_rel, tamano_escrito, creado, sobrescrito, encoding,
        }}
        {status: "error", error: {code, detail}}
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    ruta = params.get("ruta")
    if not isinstance(ruta, str) or not ruta.strip():
        return _error("E_INVALID", "'ruta' debe ser string no vacia")

    contenido = params.get("contenido")
    if not isinstance(contenido, str):
        return _error("E_INVALID", "'contenido' debe ser str")

    overwrite = params.get("overwrite", False)
    if not isinstance(overwrite, bool):
        return _error("E_INVALID", "'overwrite' debe ser bool")

    crear_dirs = params.get("crear_dirs", False)
    if not isinstance(crear_dirs, bool):
        return _error("E_INVALID", "'crear_dirs' debe ser bool")

    encoding = params.get("encoding", "utf-8")
    if not isinstance(encoding, str) or not encoding.strip():
        return _error("E_INVALID", "'encoding' debe ser string no vacia")

    ruta_real = _resolver_ruta(ruta)
    if ruta_real is None:
        return _error("E_INVALID", "no se pudo resolver la ruta: " + ruta)

    if not ruta_permitida(ruta_real):
        return _error("E_PATH_OUT", "ruta fuera de BASE/TMP: " + ruta_real)

    # No permitir escribir sobre BASE o TMP ellos mismos
    if ruta_real == BASE or ruta_real == TMP:
        return _error("E_PATH_OUT", "no se puede escribir sobre BASE o TMP: " + ruta_real)

    if os.path.isdir(ruta_real):
        return _error("E_IS_DIR", "es un directorio: " + ruta_real)

    tamano = len(contenido.encode(encoding, errors="replace"))
    if tamano > MAX_CONTENIDO_BYTES:
        return _error("E_TOO_BIG",
                      "contenido muy grande: %d bytes (max %d)" % (tamano, MAX_CONTENIDO_BYTES))

    existia = os.path.exists(ruta_real)
    if existia and not overwrite:
        return _error("E_EXISTS",
                      "archivo ya existe (usa overwrite=True): " + ruta_real)

    padre = os.path.dirname(ruta_real)
    if padre and not os.path.isdir(padre):
        if not crear_dirs:
            return _error("E_NO_PARENT",
                          "directorio padre no existe (usa crear_dirs=True): " + padre)
        try:
            os.makedirs(padre, exist_ok=True)
        except Exception as e:
            return _error("E_MKDIR", str(e))

    try:
        with open(ruta_real, "w", encoding=encoding) as f:
            f.write(contenido)
    except Exception as e:
        return _error("E_WRITE", str(e))

    ruta_rel = None
    if ruta_real == BASE or ruta_real.startswith(BASE + os.sep):
        try:
            ruta_rel = os.path.relpath(ruta_real, BASE)
        except Exception:
            ruta_rel = None

    return _ok({
        "ruta_abs": ruta_real,
        "ruta_rel": ruta_rel,
        "tamano_escrito": tamano,
        "creado": not existia,
        "sobrescrito": existia,
        "encoding": encoding,
    })
