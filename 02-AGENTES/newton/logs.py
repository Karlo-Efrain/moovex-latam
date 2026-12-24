"""Registro de actividad de Newton en logs/ordenes.jsonl (JSON Lines)."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.environ.get("NEWTON_LOGS_DIR") or os.path.join(BASE, "logs")
ORDENES = os.path.join(LOGS_DIR, "ordenes.jsonl")
AUDIT = os.path.join(LOGS_DIR, "audit.jsonl")


def _ts():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


MAX_BYTES_LOG = 5_000_000  # 5 MB por archivo


def _rotar(ruta, max_bytes=MAX_BYTES_LOG):
    """Si el log supera max_bytes, lo renombra a <ruta>.<ts>.bak."""
    try:
        if os.path.isfile(ruta) and os.path.getsize(ruta) > max_bytes:
            ts = datetime.now().strftime("%Y%m%d-%H%M%S")
            os.replace(ruta, ruta + "." + ts + ".bak")
    except Exception:
        pass


def _append(ruta, entrada):
    os.makedirs(LOGS_DIR, exist_ok=True)
    _rotar(ruta)
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(json.dumps(entrada, ensure_ascii=False) + "\n")


def registrar_orden(objetivo, tareas, resultados=None):
    entrada = {
        "ts": _ts(),
        "objetivo": objetivo,
        "tareas": [t if isinstance(t, str) else t.get("cerebro")
                   for t in (tareas or [])],
        "n_tareas": len(tareas or []),
        "ok": resultados is not None,
        "resultados": resultados or [],
    }
    _append(ORDENES, entrada)
    return entrada


def auditar(accion, detalle=None):
    entrada = {"ts": _ts(), "accion": accion, "detalle": detalle or {}}
    _append(AUDIT, entrada)
    return entrada


def registrar_solicitud(request_id, metodo, ruta, status, latencia_ms):
    """Log HTTP transversal homologado; nunca guarda tokens ni cuerpos."""
    entrada = {"ts": _ts(), "request_id": request_id, "metodo": metodo,
               "ruta": ruta, "status": status, "latencia_ms": round(float(latencia_ms), 2)}
    _append(os.path.join(LOGS_DIR, "solicitudes.jsonl"), entrada)
    return entrada


def ultimas(nombre="ordenes", limite=50):
    ruta = ORDENES if nombre == "ordenes" else AUDIT
    if not os.path.isfile(ruta):
        return []
    with open(ruta, "r", encoding="utf-8") as f:
        lineas = f.readlines()[-int(limite):]
    salida = []
    for l in lineas:
        try:
            salida.append(json.loads(l))
        except Exception:
            pass
    return salida
