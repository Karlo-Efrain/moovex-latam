"""
poder_trazabilidad — append JSONL a 02-AGENTES/einstein/logs/audit.jsonl

Registra una línea de auditoría por cada acción relevante de Einstein.
Campos: id, ts, accion, poder, params_resumen, resultado_status,
        ruta_tocada, comando, duracion_ms, iteracion_harness

No crea archivos fuera de 02-AGENTES/einstein/logs/.
No usa shell.
"""
import json
import os
import uuid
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

LOG_DIR = os.path.join(BASE, "02-AGENTES", "einstein", "logs")
LOG_AUDIT = os.path.join(LOG_DIR, "audit.jsonl")


def _resumen_params(params):
    """Resumen seguro de params: oculta secretos, trunca strings largos."""
    if not isinstance(params, dict):
        return {}
    resumen = {}
    for k, v in params.items():
        if k.lower() in ("token", "password", "secret", "key", "api_key"):
            resumen[k] = "***"
            continue
        if isinstance(v, str) and len(v) > 200:
            resumen[k] = v[:200] + "...(truncado)"
        elif isinstance(v, (dict, list)):
            try:
                s = json.dumps(v, ensure_ascii=False, default=str)
                resumen[k] = s if len(s) <= 200 else s[:200] + "...(truncado)"
            except Exception:
                resumen[k] = "<no serializable>"
        else:
            resumen[k] = v
    return resumen


def poder_trazabilidad(params):
    """
    Registra una línea de auditoría en 02-AGENTES/einstein/logs/audit.jsonl.

    params:
      accion            (str, req)
      poder             (str, opt)
      params_resumen    (dict, opt)
      resultado_status  (str, opt)
      ruta_tocada       (str, opt)
      comando           (str, opt)
      duracion_ms       (int, opt)
      iteracion_harness (int, opt)
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    accion = params.get("accion")
    if not accion or not isinstance(accion, str):
        return _error("E_INVALID", "accion (str) es requerido")

    ahora = datetime.now(timezone.utc)
    registro = {
        "id": str(uuid.uuid4()),
        "ts": ahora.isoformat(),
        "accion": accion,
        "poder": params.get("poder"),
        "params_resumen": _resumen_params(params.get("params_resumen", {})),
        "resultado_status": params.get("resultado_status"),
        "ruta_tocada": params.get("ruta_tocada"),
        "comando": params.get("comando"),
        "duracion_ms": params.get("duracion_ms"),
        "iteracion_harness": params.get("iteracion_harness"),
    }

    try:
        os.makedirs(LOG_DIR, exist_ok=True)
    except Exception as e:
        return _error("E_IO", "no se pudo crear LOG_DIR: " + str(e))

    linea = json.dumps(registro, ensure_ascii=False, default=str)
    try:
        with open(LOG_AUDIT, "a", encoding="utf-8") as f:
            f.write(linea + "\n")
    except Exception as e:
        return _error("E_IO", "no se pudo escribir audit.jsonl: " + str(e))

    return _ok({
        "id": registro["id"],
        "ts": registro["ts"],
        "ruta_log": LOG_AUDIT,
        "linea_escrita": linea,
    })
