"""Poder orquestar - Newton, cerebro orquestador de MOOVEX LATAM.

Newton NO ejecuta: descubre los cerebros disponibles, consulta su salud,
planifica y delega. El sistema es extensible: cualquier cerebro nuevo que
aparezca en 02-AGENTES/<nombre>/main.py con un puerto queda disponible.

Guardrail: autonomo (solo delega por HTTP, no modifica archivos).
"""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {}, "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}


def descubrir_cerebros():
    """Lista los cerebros en 02-AGENTES (excluye shared y harness).

    Cada cerebro se describe por su carpeta y el puerto declarado en main.py
    (variables PUERTO o PORT).
    """
    agentes = BASE / "02-AGENTES"
    salida = []
    if not agentes.is_dir():
        return salida
    for d in sorted(agentes.iterdir()):
        if not d.is_dir() or d.name in ("shared", "harness"):
            continue
        main = d / "main.py"
        if not main.is_file():
            continue
        texto = main.read_text(encoding="utf-8", errors="ignore")
        puerto = None
        m = re.search(r"^(?:PUERTO|PORT)\s*=\s*(\d{4,5})", texto, re.MULTILINE)
        if m:
            puerto = int(m.group(1))
        salida.append({"nombre": d.name, "puerto": puerto})
    return salida


def _http_json(url, payload=None, timeout=30):
    data = None
    headers = {"Content-Type": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers,
                                 method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    return json.loads(raw) if raw else {}


def poder_salud_cerebros(params=None):
    """Estado de todos los cerebros (health por puerto)."""
    resultado = []
    for c in descubrir_cerebros():
        p = c["puerto"]
        if not p:
            resultado.append({**c, "vivo": False, "error": "sin puerto"})
            continue
        try:
            h = _http_json(f"http://127.0.0.1:{p}/health", timeout=5)
            resultado.append({**c, "vivo": True, "health": h})
        except Exception as e:
            resultado.append({**c, "vivo": False, "error": str(e)})
    return _ok({"cerebros": resultado})


def poder_delegar(params):
    """Delega una tarea a un cerebro: params {cerebro, payload, timeout_s?}."""
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    cerebro = params.get("cerebro")
    if not isinstance(cerebro, str) or not cerebro.strip():
        return _error("E_INVALID", "falta 'cerebro'")
    payload = params.get("payload")
    if not isinstance(payload, dict):
        payload = {}
    timeout = float(params.get("timeout_s", 30))

    destino = next((c for c in descubrir_cerebros()
                    if c["nombre"] == cerebro), None)
    if destino is None or not destino["puerto"]:
        return _error("E_NOT_FOUND", f"cerebro desconocido o sin puerto: {cerebro}")

    msg = {
        "id": params.get("id", cerebro),
        "from": "moovnet",
        "to": cerebro,
        "type": "task.request",
        "payload": payload,
    }
    try:
        res = _http_json(f"http://127.0.0.1:{destino['puerto']}/task",
                         payload=msg, timeout=timeout)
        return _ok({"cerebro": cerebro, "puerto": destino["puerto"],
                    "via": "task", "respuesta": res})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            try:
                res = _http_json(f"http://127.0.0.1:{destino['puerto']}/objetivo",
                                 payload={"objetivo": payload.get("objetivo", ""),
                                          "max_iter": payload.get("max_iter")},
                                 timeout=timeout)
                return _ok({"cerebro": cerebro, "puerto": destino["puerto"],
                            "via": "objetivo", "respuesta": res})
            except Exception as e2:
                return _error("E_DELEGATE", f"HTTP {e.code}: {e2}")
        return _error("E_DELEGATE", f"HTTP {e.code}: {e.read()[:300]!r}")
    except Exception as e:
        return _error("E_DELEGATE", str(e))


def poder_planificar(params):
    """Arma un plan: params {objetivo, tareas?}."""
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    objetivo = params.get("objetivo")
    if not isinstance(objetivo, str) or not objetivo.strip():
        return _error("E_INVALID", "falta 'objetivo'")
    tareas = params.get("tareas")
    if not isinstance(tareas, list):
        tareas = []
    return _ok({"objetivo": objetivo, "tareas": tareas,
                "cerebros": descubrir_cerebros()})
