"""DR-STRANGE — HTTP (FastAPI).

Motor: Gemini (gemini-3.5-flash-lite). Endpoints de delegacion:
  POST /task     -> envelope MOOVNET (task.request)
  POST /objetivo -> objetivo textual (loop / consulta LLM)
Gobernanza: Einstein (autoridad superior). real_execution=false.
Puerto 5108.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse

VERSION = "0.1.0"
PUERTO = 5108
BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="dr-strange", version=VERSION)

try:
    from poderes import invocar as _invocar, listar as _listar_poderes
except Exception:  # pragma: no cover
    _invocar = None
    _listar_poderes = None


def _leer_json(rel):
    p = BASE_DIR / rel
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


@app.get("/")
def root():
    return {"cerebro": "dr-strange", "rol": "inteligencia_financiera",
            "version": VERSION, "puerto": PUERTO,
            "fundamentos": 14, "skills": 152}


@app.get("/health")
def health():
    return {"status": "ok", "cerebro": "dr-strange", "puerto": PUERTO,
            "version": VERSION}


@app.get("/health/detalle")
def health_detalle():
    checks = {}
    checks["poderes"] = {"ok": bool(_listar_poderes) if _listar_poderes else False,
                         "n": len(_listar_poderes()) if _listar_poderes else 0}
    checks["fundamentos"] = {"ok": (BASE_DIR / "DR_STRANGE_FOUNDATIONS_REGISTRY.json").is_file()}
    checks["skills"] = {"ok": (BASE_DIR / "DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json").is_file()}
    checks["estructura"] = {"ok": (BASE_DIR / "FOUNDATIONS").is_dir()}
    ok = all(c.get("ok") for c in checks.values())
    return JSONResponse(status_code=200 if ok else 503,
                        content={"status": "ok" if ok else "degradado",
                                 "cerebro": "dr-strange",
                                 "puerto": PUERTO, "version": VERSION,
                                 "comprobaciones": checks})


@app.get("/poderes")
def poderes():
    if _listar_poderes is None:
        return {"cerebro": "dr-strange", "poderes": [],
                "error": "poderes no cargados"}
    return {"cerebro": "dr-strange", "poderes": _listar_poderes()}


@app.get("/metrics")
def metrics():
    reg = _leer_json("DR_STRANGE_FOUNDATIONS_REGISTRY.json") or {}
    sk = _leer_json("DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json") or {}
    try:
        from motor import llm as _llm
        cadena = [{"proveedor": p["proveedor"], "modelo": p["modelo"],
                   "clave_presente": p["clave_presente"]}
                  for p in _llm.config()["cadena"]]
    except Exception:
        cadena = []
    return {"cerebro": "dr-strange", "version": VERSION,
            "fundamentos": reg.get("total", 0),
            "skills": sk.get("total", 0),
            "llm": {"cadena": cadena,
                    "primario": cadena[0]["proveedor"] if cadena else None},
            "logs": {p.name: p.stat().st_size
                     for p in (BASE_DIR / "logs").glob("*.jsonl")}}


class InvocarBody(BaseModel):
    nombre: str = Field(..., min_length=1)
    args: dict = Field(default_factory=dict)


@app.post("/invocar")
async def invocar(request: Request):
    try:
        body = await request.json()
    except Exception:
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_BAD_JSON",
                                               "detail": "body no es JSON"}})
    if _invocar is None:
        return JSONResponse(status_code=501,
                            content={"status": "error",
                                     "error": {"code": "E_NOT_IMPLEMENTED",
                                               "detail": "motor no disponible"}})
    if not isinstance(body, dict) or not isinstance(body.get("nombre"), str):
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_INVALID",
                                               "detail": "falta nombre"}})
    nombre = body.get("nombre", "")
    args = body.get("args", {})
    if not isinstance(args, dict):
        args = {}
    return _invocar(nombre, args)


class ObjetivoBody(BaseModel):
    objetivo: str = Field(..., min_length=1)
    max_iter: Optional[int] = Field(default=None, ge=1, le=100)


@app.post("/task")
async def task(request: Request):
    """Recibe un envelope MOOVNET task.request y lo ejecuta como objetivo."""
    try:
        env = await request.json()
    except Exception:
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_BAD_JSON",
                                               "detail": "body no es JSON"}})
    payload = env.get("payload") if isinstance(env, dict) else {}
    if not isinstance(payload, dict):
        payload = {}
    objetivo = (payload.get("objetivo") or payload.get("objective")
                or payload.get("request") or "")
    if not isinstance(objetivo, str) or not objetivo.strip():
        objetivo = "Objetivo no especificado en el payload."
    res = _ejecutar_objetivo(objetivo, payload)
    res["recibido"] = {"id": (env or {}).get("id") if isinstance(env, dict) else None,
                       "from": (env or {}).get("from") if isinstance(env, dict) else None}
    return res


@app.post("/objetivo")
def objetivo(body: ObjetivoBody):
    """Ejecuta un objetivo textual (via consultar_llm/Gemini)."""
    return _ejecutar_objetivo(body.objetivo, {})


def _ejecutar_objetivo(objetivo: str, payload: dict):
    """Ejecuta un objetivo con el motor LLM (solo analisis, real_execution=false)."""
    if _invocar is None:
        return JSONResponse(status_code=501,
                            content={"status": "error",
                                     "error": {"code": "E_NOT_IMPLEMENTED",
                                               "detail": "motor no disponible"}})
    try:
        res = _invocar("consultar_llm", {"pregunta": objetivo})
        if res.get("status") != "ok":
            return {"ok": False, "status": "error", "cerebro": "dr-strange",
                    "objetivo": objetivo, "error": res.get("error"),
                    "resultado": ""}
        data = res.get("data") or {}
        return {"ok": True, "status": "ok", "cerebro": "dr-strange",
                "objetivo": objetivo,
                "resultado": data.get("respuesta", ""),
                "proveedor": data.get("proveedor"),
                "modelo": data.get("modelo"),
                "usage": data.get("usage", {}),
                "real_execution": False}
    except Exception as e:
        return JSONResponse(status_code=500,
                            content={"ok": False, "status": "error",
                                     "cerebro": "dr-strange",
                                     "error": {"code": "E_INTERNAL",
                                               "detail": "%s: %s" % (type(e).__name__, e)}})


def main() -> None:
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=PUERTO, log_level="info")


if __name__ == "__main__":
    main()
