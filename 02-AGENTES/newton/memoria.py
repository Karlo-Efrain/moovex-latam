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
import uuid
import time

BASE = os.path.dirname(os.path.abspath(__file__))
# Permite apuntar la memoria a otro directorio (tests hermeticos, entornos
# aislados) sin tocar el codigo.
MEMORIA_DIR = os.environ.get("MOOVEX_MEMORIA_DIR") or os.path.join(BASE, "memoria")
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
    # Escritura atomica (tmp + os.replace): evita archivos JSON corruptos si
    # hay concurrencia o un corte a mitad de escritura.
    ruta = _ruta(tipo, clave)
    # tmp UNICO por escritura (pid + thread + uuid): si dos hilos escriben la
    # misma clave a la vez, no se pisan el tmp y no hay FileNotFoundError.
    tmp = "%s.%s.%s.tmp" % (ruta, os.getpid(), uuid.uuid4().hex[:12])
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(entrada, f, ensure_ascii=False)
        os.replace(tmp, ruta)
    except Exception:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except Exception:
            pass
        raise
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

def buscar(tipo, texto, limite=20):
    """Busca claves/valores que contengan `texto` (case-insensitive).

    Devuelve lista de dicts {clave, valor, actualizado_en}.
    """
    texto = (texto or "").strip().lower()
    if not texto:
        return []
    d = _dir(tipo)
    if not os.path.isdir(d):
        return []
    ahora = time.time()
    out = []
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
        clave = str(entrada.get("clave", ""))
        valor = json.dumps(entrada.get("valor"), ensure_ascii=False, default=str)
        if texto in clave.lower() or texto in valor.lower():
            out.append({"clave": entrada.get("clave"),
                        "valor": entrada.get("valor"),
                        "actualizado_en": entrada.get("actualizado_en")})
        if len(out) >= limite:
            break
    return out


def purgar_bloque(tipo, patron):
    """Borra las claves cuyo nombre contenga `patron`. Devuelve n borradas."""
    patron = (patron or "").strip().lower()
    if not patron:
        return 0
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
            if patron in str(entrada.get("clave", "")).lower():
                os.remove(r)
                n += 1
        except Exception:
            pass
    return n


def info():
    """Resumen de la memoria: dir, version y conteos por tipo."""
    res = {"memoria_dir": MEMORIA_DIR, "ttl_corto_s": TTL_DEFECTO_CORTO,
           "tipos": {}}
    for tipo in TIPOS:
        d = _dir(tipo)
        res["tipos"][tipo] = {
            "dir": d,
            "claves_vigentes": len(listar(tipo)),
            "archivos": (sum(1 for x in os.listdir(d) if x.endswith(".json"))
                         if os.path.isdir(d) else 0),
        }
    return res
