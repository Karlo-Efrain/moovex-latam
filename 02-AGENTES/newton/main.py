"""HTTP server de Newton en :5107 (FastAPI + uvicorn).

Newton — cerebro orquestador de MOOVEX LATAM.
Recibe ordenes, descubre los cerebros vivos, planifica y delega.
El sistema es extensible: todo cerebro en 02-AGENTES/<nombre>/ con su
puerto queda disponible automaticamente.

Endpoints:
  GET  /          -> info
  GET  /health    -> {"status":"ok","cerebro":"newton","puerto":5107}
  GET  /poderes   -> poderes registrados
  GET  /cerebros  -> cerebros descubiertos + health
  POST /invocar   -> body {"nombre":..., "args":{...}}
  POST /orden     -> body {"objetivo":..., "tareas":[{"cerebro":..,"payload":..}]}
  POST /task      -> recibe envelope MOOVNET (task.request)
"""

from __future__ import annotations

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from fastapi import FastAPI, Request  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402
from typing import Optional  # noqa: E402
import uvicorn  # noqa: E402

import poderes as _poderes  # noqa: E402
from poderes.poder_orquestar import descubrir_cerebros  # noqa: E402
import logs  # noqa: E402
import memoria  # noqa: E402

HOST = "127.0.0.1"
PUERTO = 5107
VERSION = "0.1.0"
MAX_BODY = 1_048_576

app = FastAPI(title="newton", version=VERSION,
              description="Cerebro orquestador de MOOVEX LATAM (puerto 5107)")


class InvocarBody(BaseModel):
    nombre: str = Field(..., min_length=1)
    args: dict = Field(default_factory=dict)


class Tarea(BaseModel):
    cerebro: str
    payload: dict = Field(default_factory=dict)
    timeout_s: Optional[float] = None


class OrdenBody(BaseModel):
    objetivo: str = Field(..., min_length=1)
    tareas: list[Tarea] = Field(default_factory=list)


@app.middleware("http")
async def limitar_body(request: Request, call_next):
    cl = request.headers.get("content-length")
    if cl and cl.isdigit() and int(cl) > MAX_BODY:
        return JSONResponse(status_code=413,
                            content={"ok": False, "error": "body too large"})
    return await call_next(request)


@app.get("/")
def raiz():
    return {
        "cerebro": "newton",
        "rol": "orquestador",
        "puerto": PUERTO,
        "version": VERSION,
        "endpoints": ["/", "/health", "/poderes", "/cerebros", "/ordenes",
                      "POST /invocar", "POST /orden", "POST /task"],
    }


@app.get("/health")
def health():
    return {"status": "ok", "cerebro": "newton", "rol": "orquestador",
            "puerto": PUERTO, "version": VERSION}


@app.get("/poderes")
def poderes():
    return {"ok": True, "poderes": _poderes.listar()}


@app.get("/cerebros")
def cerebros():
    return _poderes.invocar("salud_cerebros", {})


@app.post("/invocar")
def invocar(body: InvocarBody):
    try:
        return _poderes.invocar(body.nombre, body.args)
    except Exception as e:
        return JSONResponse(status_code=500,
                            content={"ok": False, "error": f"excepcion: {e}"})


@app.post("/orden")
def orden(body: OrdenBody):
    """Recibe una orden del CEO y delega cada tarea a su cerebro."""
    resultados = []
    for t in body.tareas:
        r = _poderes.invocar("delegar", {"cerebro": t.cerebro,
                                         "payload": t.payload,
                                         "timeout_s": t.timeout_s or 30})
        resultados.append({"cerebro": t.cerebro, "resultado": r})
    # Registro de la orden en logs/ordenes.jsonl y memoria de largo plazo
    logs.registrar_orden(body.objetivo, [t.model_dump() for t in body.tareas],
                         resultados)
    try:
        memoria.guardar("largo", f"orden:{body.objetivo[:80]}",
                        {"resultados": resultados}, ttl_segundos=None)
    except Exception:
        pass
    return {"status": "ok", "cerebro": "newton", "rol": "orquestador",
            "objetivo": body.objetivo, "cerebros": descubrir_cerebros(),
            "resultados": resultados}


@app.get("/ordenes")
def ordenes(limite: int = 20):
    """Ultimas ordenes recibidas por Newton."""
    return {"ok": True, "cerebro": "newton", "ordenes": logs.ultimas("ordenes", limite)}


@app.post("/task")
async def task(request: Request):
    """Recibe un envelope MOOVNET task.request (formato bus)."""
    try:
        env = await request.json()
    except Exception:
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_BAD_JSON",
                                               "detail": "body no es JSON"}})
    payload = env.get("payload") if isinstance(env, dict) else {}
    return {"status": "ok", "cerebro": "newton", "rol": "orquestador",
            "recibido": {"id": (env or {}).get("id"),
                         "from": (env or {}).get("from"),
                         "payload": payload},
            "nota": "Usa POST /orden con tareas para delegar."}


def main() -> None:
    uvicorn.run(app, host=HOST, port=PUERTO, log_level="info")


if __name__ == "__main__":
    main()
