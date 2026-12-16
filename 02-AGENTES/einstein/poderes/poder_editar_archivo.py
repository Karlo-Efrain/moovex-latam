"""
poder_editar_archivo — reemplazo quirurgico con verificacion de coincidencia unica.

Modos:
  reemplazar        — reemplaza `viejo` por `nuevo` (coincidencia unica)
  insertar_despues  — inserta `texto` despues de la linea con `ancla`
  insertar_antes    — inserta `texto` antes de la linea con `ancla`
  borrar_linea      — borra la linea que contiene `ancla` (coincidencia unica)

Solo escribe dentro de 02-AGENTES/einstein/ (guard 2).
Hace snapshot automatico en snapshots/ antes de escribir.
No borra archivos. No usa shell=True. Imports relativos.
"""
import os
import shutil
from datetime import datetime, timezone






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

RAIZ_EINSTEIN = os.path.join(BASE, "02-AGENTES", "einstein")
SNAPSHOTS_DIR = os.path.join(RAIZ_EINSTEIN, "snapshots")

MODOS = ("reemplazar", "insertar_despues", "insertar_antes", "borrar_linea")


def _dentro_de_einstein(ruta_abs):
    """True si ruta_abs esta dentro de 02-AGENTES/einstein/."""
    n_raiz = os.path.normpath(os.path.realpath(ruta_abs))
    n_ein = os.path.normpath(os.path.realpath(RAIZ_EINSTEIN))
    return n_raiz == n_ein or n_raiz.startswith(n_ein + os.sep)


def _snapshot(ruta, etiqueta):
    """Copia el archivo a snapshots/edit-<ts>-<etiqueta>-<basename>."""
    os.makedirs(SNAPSHOTS_DIR, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    base = os.path.basename(ruta)
    destino = os.path.join(SNAPSHOTS_DIR, "edit-" + ts + "-" + etiqueta + "-" + base)
    if os.path.exists(destino):
        i = 1
        while os.path.exists(destino + "." + str(i)):
            i += 1
        destino = destino + "." + str(i)
    shutil.copy2(ruta, destino)
    return destino


def _contar_coincidencias(texto, aguja):
    """Cuenta apariciones no solapadas de aguja en texto."""
    if not aguja:
        return 0
    count = 0
    start = 0
    while True:
        idx = texto.find(aguja, start)
        if idx == -1:
            break
        count += 1
        start = idx + len(aguja)
    return count


def poder_editar_archivo(params):
    """
    Edita un archivo de Einstein con verificacion de coincidencia unica.

    params:
      ruta    (str, req) — ruta relativa a BASE (debe estar dentro de 02-AGENTES/einstein/)
      modo    (str, req) — reemplazar|insertar_despues|insertar_antes|borrar_linea
      viejo   (str, req si modo=reemplazar) — texto a reemplazar (coincidencia unica)
      nuevo   (str, req si modo=reemplazar) — texto de reemplazo
      ancla   (str, req si modo=insertar_*|borrar_linea) — linea que contiene el ancla
      texto   (str, req si modo=insertar_*) — texto a insertar
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    ruta_rel = params.get("ruta")
    modo = params.get("modo")
    if not ruta_rel or not isinstance(ruta_rel, str):
        return _error("E_INVALID", "ruta (str) es requerida")
    if modo not in MODOS:
        return _error("E_INVALID", "modo invalido: " + str(modo) +
                      " (reemplazar|insertar_despues|insertar_antes|borrar_linea)")

    ruta = os.path.join(BASE, ruta_rel)

    # Guard 1: dentro de BASE o TMP
    if not ruta_permitida(ruta):
        return _error("E_FORBIDDEN", "ruta no permitida: " + ruta)

    # Guard 2: solo dentro de 02-AGENTES/einstein/
    if not _dentro_de_einstein(ruta):
        return _error(
            "E_FORBIDDEN",
            "poder_editar_archivo solo edita dentro de 02-AGENTES/einstein/ "
            "(recibido: " + ruta_rel + ")"
        )

    if not os.path.isfile(ruta):
        return _error("E_NOT_FOUND", "archivo no existe: " + ruta)

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()
    except Exception as e:
        return _error("E_IO", "no se pudo leer: " + str(e))

    lineas_antes = contenido.count("\n") + (1 if contenido and not contenido.endswith("\n") else 0)

    if modo == "reemplazar":
        viejo = params.get("viejo")
        nuevo = params.get("nuevo")
        if not isinstance(viejo, str) or not viejo:
            return _error("E_INVALID", "viejo (str no vacio) es requerido para reemplazar")
        if not isinstance(nuevo, str):
            return _error("E_INVALID", "nuevo (str) es requerido para reemplazar")
        coinc = _contar_coincidencias(contenido, viejo)
        if coinc == 0:
            return _error("E_NOT_FOUND", "viejo no encontrado en el archivo")
        if coinc > 1:
            return _error("E_AMBIGUOUS", "viejo aparece " + str(coinc) +
                          " veces; anade contexto para que sea unico")
        nuevo_contenido = contenido.replace(viejo, nuevo, 1)
        etiqueta = "reemplazar"

    elif modo in ("insertar_despues", "insertar_antes"):
        ancla = params.get("ancla")
        texto = params.get("texto")
        if not isinstance(ancla, str) or not ancla:
            return _error("E_INVALID", "ancla (str no vacio) es requerida para insertar")
        if not isinstance(texto, str):
            return _error("E_INVALID", "texto (str) es requerido para insertar")
        lineas = contenido.splitlines(keepends=True)
        idxs = [i for i, l in enumerate(lineas) if ancla in l]
        if len(idxs) == 0:
            return _error("E_NOT_FOUND", "ancla no encontrada en el archivo")
        if len(idxs) > 1:
            return _error("E_AMBIGUOUS", "ancla aparece en " + str(len(idxs)) +
                          " lineas; anade contexto")
        i = idxs[0]
        if not texto.endswith("\n"):
            texto = texto + "\n"
        if modo == "insertar_despues":
            lineas.insert(i + 1, texto)
            etiqueta = "insertar_despues"
        else:
            lineas.insert(i, texto)
            etiqueta = "insertar_antes"
        nuevo_contenido = "".join(lineas)

    else:  # borrar_linea
        ancla = params.get("ancla")
        if not isinstance(ancla, str) or not ancla:
            return _error("E_INVALID", "ancla (str no vacio) es requerida para borrar_linea")
        lineas = contenido.splitlines(keepends=True)
        idxs = [i for i, l in enumerate(lineas) if ancla in l]
        if len(idxs) == 0:
            return _error("E_NOT_FOUND", "ancla no encontrada en el archivo")
        if len(idxs) > 1:
            return _error("E_AMBIGUOUS", "ancla aparece en " + str(len(idxs)) +
                          " lineas; anade contexto")
        del lineas[idxs[0]]
        nuevo_contenido = "".join(lineas)
        etiqueta = "borrar_linea"

    try:
        snap = _snapshot(ruta, etiqueta)
    except Exception as e:
        return _error("E_IO", "no se pudo crear snapshot: " + str(e))

    try:
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(nuevo_contenido)
    except Exception as e:
        return _error("E_IO", "no se pudo escribir: " + str(e) + " (snapshot en " + snap + ")")

    lineas_despues = nuevo_contenido.count("\n") + (1 if nuevo_contenido and not nuevo_contenido.endswith("\n") else 0)

    return _ok({
        "ruta": ruta,
        "modo": modo,
        "snapshot": snap,
        "lineas_antes": lineas_antes,
        "lineas_despues": lineas_despues,
    })
