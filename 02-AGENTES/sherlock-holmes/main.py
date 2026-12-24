"""SHERLOCK HOLMES — Detective Forense Digital (:5109).

API FastAPI de investigacion read-only sobre otros cerebros y expediente propio.
No contiene acciones para iniciar, detener, reiniciar ni modificar servicios ajenos.
"""
from __future__ import annotations

import json
import os
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from motor import expediente, forense, llm
from poderes import PODERES, invocar

VERSION = "0.1.0"
CEREBRO = "sherlock-holmes"
PUERTO = 5109
_INICIO = time.time()

app = FastAPI(title="SHERLOCK HOLMES", version=VERSION,
              description="Cerebro forense digital de MOOVEX LATAM — investigacion no interventora")


def _registrar_traza_http(request, response, rid, latencia_ms):
    """Persiste la solicitud con su request_id; no guarda tokens ni cuerpos."""
    if os.environ.get("PYTEST_CURRENT_TEST") and os.environ.get("MOOVEX_TRACE_FORCE") != "1":
        return
    try:
        ruta = Path(os.environ.get("MOOVEX_TRACE_FILE") or (Path(__file__).resolve().parent / "logs" / "solicitudes.jsonl"))
        ruta.parent.mkdir(parents=True, exist_ok=True)
        entrada = {"ts": datetime.now(timezone.utc).isoformat(), "request_id": rid,
                   "metodo": request.method, "ruta": request.url.path,
                   "status": response.status_code, "latencia_ms": round(latencia_ms, 2)}
        with ruta.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entrada, ensure_ascii=False) + "\n")
    except Exception:
        pass


@app.middleware("http")
async def trazar_http(request: Request, call_next):
    rid = (request.headers.get("X-Request-ID") or request.headers.get("X-Correlation-ID") or "").strip()
    if not rid or len(rid) > 128:
        rid = "ntn-" + uuid.uuid4().hex[:20]
    t0 = time.monotonic()
    response = await call_next(request)
    response.headers["X-Request-ID"] = rid
    _registrar_traza_http(request, response, rid, (time.monotonic() - t0) * 1000.0)
    return response


class InvocarBody(BaseModel):
    nombre: str
    args: Dict[str, Any] = {}


class InvestigarBody(BaseModel):
    objetivo: str
    funcion: str = "digital_forensics_engine"
    evidencia: Any = None
    caso_id: Optional[str] = None
    titulo: Optional[str] = None
    fuente_evidencia: str = "evidencia_aportada"
    max_tokens: int = 2500


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": CEREBRO, "data": data or {}, "mensaje": mensaje}


@app.get("/")
def raiz():
    c = forense.catalogo()
    return {"cerebro": CEREBRO, "nombre": "SHERLOCK HOLMES",
            "rol": "Detective Forense Digital", "puerto": PUERTO, "version": VERSION,
            "fecha_creacion": c.get("fecha_creacion"),
            "autoridad": c.get("autoridad"),
            "endpoints": ["/health", "/health/detalle", "/agentes", "/funciones",
                          "/poderes", "/metrics", "/casos", "/casos/{caso_id}",
                          "POST /invocar", "POST /investigar"]}


@app.get("/health")
def health():
    return {"status": "ok", "cerebro": CEREBRO, "puerto": PUERTO, "version": VERSION}


@app.get("/health/detalle")
def health_detalle():
    checks: Dict[str, Any] = {}
    try:
        fs = forense.funciones()
        ids = {f["id"] for f in fs}
        checks["funciones"] = {"ok": len(fs) == 30 and len(ids) == 30 and len(forense.catalogo().get("departamentos", [])) == 6,
                               "n": len(fs), "departamentos": len(forense.catalogo().get("departamentos", []))}
    except Exception as exc:
        checks["funciones"] = {"ok": False, "error": "%s: %s" % (type(exc).__name__, exc)}
    checks["agentes"] = {"ok": len(forense.AGENTES) == 3, "n": len(forense.AGENTES)}
    try:
        m = expediente.metricas()
        checks["expediente"] = {"ok": True, "casos": m.get("casos"), "evidencias": m.get("evidencias")}
    except Exception as exc:
        checks["expediente"] = {"ok": False, "error": "%s: %s" % (type(exc).__name__, exc)}
    cfg = llm.config().get("cadena", [])
    checks["llm"] = {"ok": any(x.get("clave_presente") for x in cfg),
                     "proveedores": len(cfg),
                     "con_clave": sum(1 for x in cfg if x.get("clave_presente"))}
    checks["permisos"] = {"ok": True, "escritura_externa": False,
                          "operacion_sobre_otros": "health/logs de solo lectura",
                          "real_execution": False}
    status = "ok" if all(c.get("ok") for c in checks.values()) else "degradado"
    return {"status": status, "cerebro": CEREBRO, "version": VERSION,
            "puerto": PUERTO, "comprobaciones": checks}


@app.get("/agentes")
def agentes():
    return _ok({"agentes": forense.AGENTES})


@app.get("/funciones")
def funciones(departamento: Optional[str] = Query(default=None),
              agente: Optional[str] = Query(default=None)):
    fs = forense.funciones()
    if departamento:
        fs = [f for f in fs if f.get("departamento_id") == departamento]
    if agente:
        fs = [f for f in fs if f.get("agente_responsable") == agente]
    return _ok({"total": len(fs), "funciones": fs})


@app.get("/poderes")
def poderes():
    return _ok({"poderes": [{"nombre": k, "descripcion": (v.__doc__ or "").strip()}
                            for k, v in PODERES.items()]})


@app.get("/metrics")
def metrics():
    m = expediente.metricas()
    return _ok({"uptime_s": round(time.time() - _INICIO, 2),
                "casos": m.get("casos", 0), "evidencias": m.get("evidencias", 0),
                "hallazgos": m.get("hallazgos", 0), "informes": m.get("informes", 0),
                "funciones": len(forense.funciones()), "agentes": len(forense.AGENTES),
                "autoridad": "consultiva_investigativa_no_interventora",
                "real_execution": False})


@app.get("/casos")
def casos(limite: int = 20):
    return _ok({"casos": expediente.listar_casos(limite)})


@app.get("/casos/{caso_id}")
def caso(caso_id: str):
    c = expediente.obtener_caso(caso_id)
    if c is None:
        return JSONResponse(status_code=404, content={"status": "error", "cerebro": CEREBRO,
                                                       "error": {"code": "E_NOT_FOUND", "detail": "caso inexistente"}})
    return _ok(c)


@app.post("/invocar")
def invocar_endpoint(body: InvocarBody):
    return invocar(body.nombre, body.args)


@app.post("/investigar")
def investigar_endpoint(body: InvestigarBody):
    return invocar("investigar", body.dict())


@app.post("/objetivo")
def objetivo_endpoint(body: InvestigarBody):
    return invocar("investigar", body.dict())


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=PUERTO, log_level="info")
