"""Poder: registrar una notificacion en un log local (JSONL).

NO envia a ningun sitio externo. Solo escribe en:
  02-AGENTES/einstein/logs/notificaciones.log
una linea JSON por notificacion (JSONL: JSON Lines).

Para notificar a otro cerebro via HTTP, hay otro poder: poder_notificar.

Python puro. No usa LLM ni BD.
"""

import json
import os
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

NIVELES_VALIDOS = {"info", "warn", "error", "critical"}
DESTINOS_VALIDOS = {"local"}

LOG_REL = "02-AGENTES/einstein/logs/notificaciones.log"


def _log_abs():
    return os.path.join(BASE, LOG_REL)


def poder_notificar(params):
    """Registra una notificacion en el log local (JSONL).

    params:
        mensaje (str, requerido): texto de la notificacion.
        nivel (str, opcional): info|warn|error|critical. Default "info".
        destino (str, opcional): "local" (default). Otros destinos -> E_INVALID
            (para otro cerebro, usar poder_notificar).
        metadata (dict, opcional): dict libre adjunto.

    Devuelve:
        {status: "ok", data: {
            ruta_log, linea_escrita, nivel, destino, timestamp,
        }}
        {status: "error", error: {code, detail}}
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    mensaje = params.get("mensaje")
    if not isinstance(mensaje, str) or not mensaje.strip():
        return _error("E_INVALID", "'mensaje' debe ser string no vacia")

    nivel = params.get("nivel", "info")
    if nivel not in NIVELES_VALIDOS:
        return _error("E_INVALID",
                      "'nivel' invalido: %r (validos: %s)"
                      % (nivel, sorted(NIVELES_VALIDOS)))

    destino = params.get("destino", "local")
    if destino not in DESTINOS_VALIDOS:
        return _error("E_INVALID",
                      "'destino' invalido: %r (este poder solo 'local'; "
                      "para otro cerebro usar poder_notificar)" % destino)

    metadata = params.get("metadata", {})
    if metadata is None:
        metadata = {}
    if not isinstance(metadata, dict):
        return _error("E_INVALID", "'metadata' debe ser dict")

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    registro = {
        "ts": ts,
        "nivel": nivel,
        "destino": destino,
        "mensaje": mensaje,
        "metadata": metadata,
    }
    try:
        linea = json.dumps(registro, ensure_ascii=False, separators=(",", ":"))
    except Exception as e:
        return _error("E_JSON", str(e))

    ruta_log = _log_abs()
    try:
        os.makedirs(os.path.dirname(ruta_log), exist_ok=True)
    except Exception as e:
        return _error("E_MKDIR", str(e))

    try:
        with open(ruta_log, "a", encoding="utf-8") as f:
            f.write(linea + "\n")
    except Exception as e:
        return _error("E_WRITE", str(e))

    return _ok({
        "ruta_log": ruta_log,
        "linea_escrita": linea,
        "nivel": nivel,
        "destino": destino,
        "timestamp": ts,
    })
