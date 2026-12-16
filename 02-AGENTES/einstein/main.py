"""HTTP server de Einstein en :5106 (FastAPI + uvicorn).

Endpoints:
  GET  /          -> info
  GET  /health    -> {"status":"ok","cerebro":"einstein","puerto":5106}
  GET  /poderes   -> {"ok":true,"poderes":[...],"schemas":[...]}
  POST /invocar   -> body {"nombre":..., "args":{...}} -> tools.ejecutar(...)
  POST /objetivo  -> body {"objetivo":..., "max_iter":N} -> loop.ejecutar(...)
  GET  /docs      -> Swagger UI (auto)
  GET  /redoc     -> ReDoc (auto)

Bind 127.0.0.1:5106. Body max 1MB. Timeout 60s.
"""

from __future__ import annotations

import sys
from pathlib import Path

# permitir importar harness/ y poderes/ cuando se corre como script
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from fastapi import FastAPI, Request  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402
from typing import Optional  # noqa: E402
import uvicorn  # noqa: E402

from harness import loop, tools  # noqa: E402

HOST = "127.0.0.1"
PORT = 5106
VERSION = "0.1.0"
MAX_BODY = 1_048_576  # 1 MB

app = FastAPI(
    title="Einstein",
    version=VERSION,
    description="Agente autonomo del ecosistema Moovex (puerto 5106)",
)


# ---------- modelos Pydantic ----------

class InvocarBody(BaseModel):
    nombre: str = Field(..., min_length=1)
    args: dict = Field(default_factory=dict)


class ObjetivoBody(BaseModel):
    objetivo: str = Field(..., min_length=1)
    max_iter: Optional[int] = Field(default=None, ge=1, le=100)


# ---------- middleware: body max 1MB ----------

@app.middleware("http")
async def limitar_body(request: Request, call_next):
    cl = request.headers.get("content-length")
    if cl and cl.isdigit() and int(cl) > MAX_BODY:
        return JSONResponse(
            status_code=413,
            content={"ok": False, "error": f"body too large (max {MAX_BODY} bytes)"},
        )
    return await call_next(request)


# ---------- endpoints ----------

@app.get("/")
def raiz():
    return {
        "cerebro": "einstein",
        "puerto": PORT,
        "version": VERSION,
        "endpoints": ["/", "/health", "/poderes", "POST /invocar", "POST /objetivo"],
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "cerebro": "einstein",
        "puerto": PORT,
        "version": VERSION,
    }


@app.get("/poderes")
def poderes():
    return {
        "ok": True,
        "poderes": tools.nombres(),
        "schemas": tools.listar_schemas(),
    }


@app.post("/invocar")
def invocar(body: InvocarBody):
    try:
        res = tools.ejecutar(body.nombre, body.args)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"ok": False, "error": f"excepcion: {e}"},
        )
    return res


@app.post("/objetivo")
def objetivo(body: ObjetivoBody):
    try:
        res = loop.ejecutar(body.objetivo, max_iter=body.max_iter)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"ok": False, "error": f"excepcion: {e}"},
        )
    return res


def main() -> None:
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")


if __name__ == "__main__":
    main()
