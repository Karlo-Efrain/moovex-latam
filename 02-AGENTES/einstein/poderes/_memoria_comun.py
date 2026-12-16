"""Helpers compartidos por los poderes de memoria de MOOVEX.

Dos memorias persistentes:
- corto_plazo (en 02-AGENTES/einstein/memoria/corto_plazo/): TTL-based.
- largo_plazo (en 02-AGENTES/einstein/memoria/largo_plazo/): sin TTL.

Un archivo JSON por clave. El nombre es sha256(clave)[:16].json.
El contenido guarda la clave original (para poder listar sin indice).
"""

import hashlib
import json
import os
import time

from ._comun import BASE


MEMORIA_DIR = os.path.join(BASE, "02-AGENTES", "einstein", "memoria")
DIR_CORTO = os.path.join(MEMORIA_DIR, "corto_plazo")
DIR_LARGO = os.path.join(MEMORIA_DIR, "largo_plazo")

MAX_ENTRADAS = 10000

TIPOS = {"corto": DIR_CORTO, "largo": DIR_LARGO}


def _dir(tipo):
    return TIPOS[tipo]


def _filename(clave):
    return hashlib.sha256(clave.encode("utf-8")).hexdigest()[:16] + ".json"


def _ruta(tipo, clave):
    return os.path.join(_dir(tipo), _filename(clave))


def _asegurar_dir(tipo):
    os.makedirs(_dir(tipo), exist_ok=True)


def contar(tipo):
    d = _dir(tipo)
    if not os.path.isdir(d):
        return 0
    return sum(1 for f in os.listdir(d) if f.endswith(".json"))


def _expirada(entrada, ahora=None):
    if ahora is None:
        ahora = time.time()
    exp = entrada.get("expira_en")
    return exp is not None and exp < ahora


def _leer_archivo(tipo, clave):
    r = _ruta(tipo, clave)
    if not os.path.isfile(r):
        return None
    try:
        with open(r, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _escribir_archivo(tipo, clave, entrada):
    _asegurar_dir(tipo)
    with open(_ruta(tipo, clave), "w", encoding="utf-8") as f:
        json.dump(entrada, f, ensure_ascii=False)


def guardar(tipo, clave, valor, ttl_segundos=None):
    ahora = time.time()
    entrada = {
        "clave": clave,
        "valor": valor,
        "creado_en": ahora,
        "actualizado_en": ahora,
        "expira_en": (ahora + ttl_segundos) if ttl_segundos is not None else None,
    }
    _escribir_archivo(tipo, clave, entrada)
    return entrada


def leer(tipo, clave):
    entrada = _leer_archivo(tipo, clave)
    if entrada is None:
        return None
    if _expirada(entrada):
        borrar(tipo, clave)
        return None
    return entrada


def borrar(tipo, clave):
    r = _ruta(tipo, clave)
    if os.path.isfile(r):
        try:
            os.remove(r)
            return True
        except Exception:
            return False
    return False


def listar(tipo):
    d = _dir(tipo)
    if not os.path.isdir(d):
        return []
    claves = []
    ahora = time.time()
    for fname in os.listdir(d):
        if not fname.endswith(".json"):
            continue
        r = os.path.join(d, fname)
        try:
            with open(r, "r", encoding="utf-8") as f:
                entrada = json.load(f)
        except Exception:
            continue
        if _expirada(entrada, ahora):
            try:
                os.remove(r)
            except Exception:
                pass
            continue
        claves.append(entrada.get("clave"))
    return sorted(claves)


def limpiar(tipo):
    d = _dir(tipo)
    if not os.path.isdir(d):
        return 0
    n = 0
    for fname in os.listdir(d):
        if not fname.endswith(".json"):
            continue
        try:
            os.remove(os.path.join(d, fname))
            n += 1
        except Exception:
            pass
    return n


def purgar_expirados(tipo):
    d = _dir(tipo)
    if not os.path.isdir(d):
        return 0
    ahora = time.time()
    n = 0
    for fname in os.listdir(d):
        if not fname.endswith(".json"):
            continue
        r = os.path.join(d, fname)
        try:
            with open(r, "r", encoding="utf-8") as f:
                entrada = json.load(f)
            if _expirada(entrada, ahora):
                os.remove(r)
                n += 1
        except Exception:
            pass
    return n
