"""Memoria persistente de Newton (corto y largo plazo).

Un archivo JSON por clave en memoria/<tipo>/sha256(clave)[:16].json.
- corto_plazo: TTL opcional (por defecto 24 h).
- largo_plazo: sin TTL.

Mismo formato que la memoria de Einstein, pero autocontenido en Newton.
"""

from __future__ import annotations

import hashlib
import json
import os
import time

BASE = os.path.dirname(os.path.abspath(__file__))
MEMORIA_DIR = os.path.join(BASE, "memoria")
TIPOS = {
    "corto": os.path.join(MEMORIA_DIR, "corto_plazo"),
    "largo": os.path.join(MEMORIA_DIR, "largo_plazo"),
}

TTL_DEFECTO_CORTO = 24 * 3600


def _dir(tipo):
    if tipo not in TIPOS:
        raise ValueError(f"tipo invalido: {tipo}")
    return TIPOS[tipo]


def _ruta(tipo, clave):
    h = hashlib.sha256(str(clave).encode("utf-8")).hexdigest()[:16]
    return os.path.join(_dir(tipo), h + ".json")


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


def guardar(tipo, clave, valor, ttl_segundos=None):
    if ttl_segundos is None and tipo == "corto":
        ttl_segundos = TTL_DEFECTO_CORTO
    ahora = time.time()
    entrada = {
        "clave": clave,
        "valor": valor,
        "creado_en": ahora,
        "actualizado_en": ahora,
        "expira_en": (ahora + ttl_segundos) if ttl_segundos is not None else None,
    }
    os.makedirs(_dir(tipo), exist_ok=True)
    with open(_ruta(tipo, clave), "w", encoding="utf-8") as f:
        json.dump(entrada, f, ensure_ascii=False)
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
        try:
            with open(os.path.join(d, fname), "r", encoding="utf-8") as f:
                entrada = json.load(f)
        except Exception:
            continue
        if _expirada(entrada, ahora):
            continue
        claves.append(entrada.get("clave"))
    return sorted(c for c in claves if c is not None)


def contar(tipo):
    return len(listar(tipo))


def purgar_expirados(tipo):
    d = _dir(tipo)
    if not os.path.isdir(d):
        return 0
    n = 0
    for fname in os.listdir(d):
        if not fname.endswith(".json"):
            continue
        r = os.path.join(d, fname)
        try:
            with open(r, "r", encoding="utf-8") as f:
                entrada = json.load(f)
            if _expirada(entrada):
                os.remove(r)
                n += 1
        except Exception:
            pass
    return n
