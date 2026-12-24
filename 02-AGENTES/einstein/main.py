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

import json
import os
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

# permitir importar harness/ y poderes/ cuando se corre como script
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from fastapi import FastAPI, Request  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from starlette.concurrency import run_in_threadpool  # noqa: E402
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


def _registrar_traza_http(request, response, rid, latencia_ms):
    """Persiste la solicitud con su request_id; no guarda tokens ni cuerpos."""
    if os.environ.get("PYTEST_CURRENT_TEST") and os.environ.get("MOOVEX_TRACE_FORCE") != "1":
        return
    try:
        ruta = Path(os.environ.get("MOOVEX_TRACE_FILE") or (BASE_DIR / "logs" / "solicitudes.jsonl"))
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
        "rol": "constructor",
        "puerto": PORT,
        "version": VERSION,
        "endpoints": ["/", "/health", "/health/detalle", "/poderes", "/metrics",
                      "POST /invocar", "POST /objetivo", "POST /task"],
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


def _leer_skills_registry():
    try:
        data = json.loads((BASE_DIR / "data" / "skills_registry.json").read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("einstein"), dict):
            return data["einstein"]
    except Exception:
        pass
    return {}


def _llm_cadena():
    try:
        from harness import llm as _llm
        cfg = _llm._cargar_config()
        out = []
        for p in _llm._proveedores(cfg):
            out.append({"proveedor": p.get("proveedor"), "modelo": p.get("modelo"),
                        "clave_presente": bool(os.environ.get(p.get("api_key_env", "")))})
        return out
    except Exception:
        return []


@app.get("/health/detalle")
def health_detalle():
    checks = {}
    try:
        n_poderes = len(tools.nombres())
        n_schemas = len(tools.listar_schemas())
        checks["poderes"] = {"ok": n_poderes > 0 and n_schemas > 0,
                             "n": n_poderes, "schemas": n_schemas}
    except Exception as e:
        checks["poderes"] = {"ok": False, "error": str(e)[:160]}
    try:
        from poderes import _memoria_comun as mem
        checks["memoria"] = {"ok": os.path.isdir(mem.MEMORIA_DIR) and os.access(mem.MEMORIA_DIR, os.W_OK),
                             "corto": mem.contar("corto"), "largo": mem.contar("largo")}
    except Exception as e:
        checks["memoria"] = {"ok": False, "error": str(e)[:160]}
    checks["aprendizaje"] = {"ok": (BASE_DIR / "aprendizaje.py").is_file()
                                    and (BASE_DIR / "data" / "aprendizaje").is_dir()}
    try:
        cadena = _llm_cadena()
        checks["llm"] = {"ok": any(p.get("clave_presente") for p in cadena),
                         "configurados": [p.get("proveedor") for p in cadena if p.get("clave_presente")]}
    except Exception as e:
        checks["llm"] = {"ok": False, "error": str(e)[:160]}
    try:
        reg = _leer_skills_registry()
        checks["skills"] = {"ok": len(reg) > 0, "n": len(reg)}
    except Exception as e:
        checks["skills"] = {"ok": False, "error": str(e)[:160]}
    checks["estructura"] = {"ok": all((BASE_DIR / p).exists() for p in
                                      ("harness", "poderes", "config.yaml", "memoria", "logs"))}
    checks["escritura"] = {"ok": os.access(str(BASE_DIR / "logs"), os.W_OK)}
    ok = all(c.get("ok") for c in checks.values())
    return JSONResponse(status_code=200 if ok else 503,
                        content={"status": "ok" if ok else "degradado",
                                 "cerebro": "einstein", "puerto": PORT,
                                 "version": VERSION, "comprobaciones": checks})


@app.get("/metrics")
def metrics():
    from poderes import _memoria_comun as mem
    try:
        corto, largo = mem.contar("corto"), mem.contar("largo")
    except Exception:
        corto = largo = 0
    try:
        reportes = len(list((BASE_DIR / "data" / "aprendizaje").glob("*.json")))
    except Exception:
        reportes = 0
    cadena = _llm_cadena()
    return {"cerebro": "einstein", "version": VERSION,
            "poderes": len(tools.nombres()), "schemas": len(tools.listar_schemas()),
            "skills": len(_leer_skills_registry()),
            "memoria": {"corto": corto, "largo": largo},
            "aprendizaje": {"reportes": reportes},
            "llm": {"cadena": cadena,
                    "primario": cadena[0]["proveedor"] if cadena else None},
            "logs": {p.name: p.stat().st_size for p in (BASE_DIR / "logs").glob("*.jsonl")}}


@app.post("/task")
async def task(request: Request):
    """Recibe un envelope MOOVNET task.request y lo ejecuta con el loop ReAct."""
    try:
        env = await request.json()
    except Exception:
        return JSONResponse(status_code=400,
                            content={"status": "error", "cerebro": "einstein",
                                     "error": {"code": "E_BAD_JSON",
                                               "detail": "body no es JSON"}})
    if not isinstance(env, dict):
        return JSONResponse(status_code=400,
                            content={"status": "error", "cerebro": "einstein",
                                     "error": {"code": "E_INVALID",
                                               "detail": "envelope debe ser objeto"}})
    payload = env.get("payload")
    if not isinstance(payload, dict):
        payload = {}
    objetivo = payload.get("objetivo") or payload.get("objective") or payload.get("request") or ""
    if not isinstance(objetivo, str) or not objetivo.strip():
        return JSONResponse(status_code=400,
                            content={"status": "error", "cerebro": "einstein",
                                     "error": {"code": "E_INVALID",
                                               "detail": "payload sin objetivo"}})
    objetivo = objetivo.strip()
    max_iter = payload.get("max_iter")
    if max_iter is not None:
        try:
            max_iter = max(1, min(int(max_iter), 100))
        except (TypeError, ValueError):
            max_iter = None
    try:
        res = await run_in_threadpool(loop.ejecutar, objetivo, max_iter)
    except Exception as e:
        return JSONResponse(status_code=500,
                            content={"ok": False, "status": "error", "cerebro": "einstein",
                                     "error": {"code": "E_INTERNAL",
                                               "detail": "%s: %s" % (type(e).__name__, e)}})
    if not isinstance(res, dict):
        return JSONResponse(status_code=500,
                            content={"ok": False, "status": "error", "cerebro": "einstein",
                                     "error": {"code": "E_INTERNAL",
                                               "detail": "loop.ejecutar no devolvio un dict"}})
    res = dict(res)
    res["status"] = "ok" if res.get("ok") else "error"
    res["cerebro"] = "einstein"
    res["objetivo"] = objetivo
    res["recibido"] = {"id": env.get("id"), "from": env.get("from")}
    if not res.get("ok") and not isinstance(res.get("error"), dict):
        res["error"] = {"code": "E_MAX_ITER" if res.get("motivo") == "max_iter" else "E_LLM",
                        "detail": str(res.get("error") or "error en loop.ejecutar")[:500]}
    return res


def main() -> None:
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")


if __name__ == "__main__":
    main()
