"""Capacidades forenses de solo lectura y catálogo de funciones."""
from __future__ import annotations

import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

BASE = Path(__file__).resolve().parents[1]
AGENTES_RAIZ = BASE.parent
REGISTRY = BASE / "SHERLOCK_FUNCTIONS_REGISTRY.json"

AGENTES = [
    {"id": "sherlock", "nombre": "SHERLOCK HOLMES", "rol": "Cerebro principal",
     "especialidad": "Dirección forense, razonamiento crítico y diagnóstico integral"},
    {"id": "watson", "nombre": "DR. WATSON", "rol": "Agente ayudante",
     "especialidad": "Evidencias, documentación, cronologías y expedientes"},
    {"id": "moriarty", "nombre": "PROFESOR JAMES MORIARTY", "rol": "Agente especializado",
     "especialidad": "Análisis adversarial controlado; refutación y escenarios de fallo"},
]

_PERMISOS_LECTURA = {
    "dr-strange": AGENTES_RAIZ / "dr-strange" / "logs",
    "newton": AGENTES_RAIZ / "newton" / "logs",
    "einstein": AGENTES_RAIZ / "einstein" / "logs",
    "sherlock-holmes": BASE / "logs",
}

_SERVICIOS = {
    "moovnet": (5100, "/health"),
    "einstein": (5106, "/health"),
    "newton": (5107, "/health"),
    "dr-strange": (5108, "/health/detalle"),
}


def catalogo() -> Dict[str, Any]:
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def funciones() -> List[Dict[str, Any]]:
    out = []
    for dep in catalogo().get("departamentos", []):
        for f in dep.get("funciones", []):
            out.append({**f, "departamento_id": dep["id"],
                        "departamento": dep["nombre"], "agente_responsable": dep.get("agente")})
    return out


def buscar_funcion(ident: str) -> Dict[str, Any] | None:
    for f in funciones():
        if f.get("nombre") == ident or f.get("id") == ident:
            return f
    return None


def _http_json(url: str, timeout: float = 3.0):
    t0 = time.time()
    req = urllib.request.Request(url, headers={"Accept": "application/json"},
                                 method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8", "replace")
    return time.time() - t0, json.loads(raw)


def inventario_ecosistema() -> Dict[str, Any]:
    """Sonda GET /health de cerebros conocidos. No cambia su estado."""
    salida = []
    for nombre, (puerto, ruta) in _SERVICIOS.items():
        try:
            latencia, data = _http_json("http://127.0.0.1:%d%s" % (puerto, ruta), 3.0)
            salida.append({"nombre": nombre, "puerto": puerto, "vivo": True,
                           "status": data.get("status"), "latencia_s": round(latencia, 3),
                           "health": data})
        except Exception as exc:
            salida.append({"nombre": nombre, "puerto": puerto, "vivo": False,
                           "error": "%s: %s" % (type(exc).__name__, exc)})
    return {"leidos": salida, "operacion": "GET health (solo lectura)",
            "cerebro_actual": "sherlock-holmes", "puerto_actual": 5109}


def _permitido_logs(cerebro: str, archivo: str) -> Path:
    if cerebro not in _PERMISOS_LECTURA:
        raise ValueError("cerebro no autorizado para lectura de logs: %s" % cerebro)
    if not archivo or Path(archivo).name != archivo or archivo in (".", ".."):
        raise ValueError("archivo debe ser un nombre simple, sin rutas")
    base = _PERMISOS_LECTURA[cerebro].resolve()
    ruta = (base / archivo).resolve()
    if base not in ruta.parents or not ruta.is_file():
        raise ValueError("archivo no existente o fuera del directorio autorizado")
    return ruta


def leer_logs(cerebro: str, archivo: str, limite: int = 20,
              contiene: str | None = None) -> Dict[str, Any]:
    """Lee las últimas lineas de un log autorizado sin modificarlo."""
    limite = max(1, min(int(limite), 200))
    ruta = _permitido_logs(cerebro, archivo)
    with ruta.open("r", encoding="utf-8", errors="replace") as fh:
        lineas = fh.readlines()
    q = (contiene or "").lower()
    sel = [l for l in lineas if not q or q in l.lower()][-limite:]
    out = []
    for raw in sel:
        try:
            item = json.loads(raw)
        except Exception:
            item = raw.strip()[:1200]
        out.append(item)
    return {"cerebro": cerebro, "archivo": archivo, "bytes": ruta.stat().st_size,
            "lineas_totales": len(lineas), "devueltas": len(out),
            "filtro": contiene, "items": out, "solo_lectura": True}


def estado_servicio(nombre: str) -> Dict[str, Any]:
    """Lee systemd sin iniciar/detener/reiniciar nada."""
    permitidos = {"moovex-moovnet.service", "moovex-einstein.service",
                  "moovex-newton.service", "moovex-dr-strange.service",
                  "moovex-sherlock.service"}
    if nombre not in permitidos:
        raise ValueError("servicio no autorizado: %s" % nombre)
    p = subprocess.run(["systemctl", "show", nombre, "--property=ActiveState,SubState,MainPID"],
                       capture_output=True, text=True, timeout=5)
    props = dict(l.split("=", 1) for l in p.stdout.splitlines() if "=" in l)
    return {"servicio": nombre, "active_state": props.get("ActiveState"),
            "sub_state": props.get("SubState"), "main_pid": props.get("MainPID"),
            "solo_lectura": True}
