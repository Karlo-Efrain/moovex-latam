"""DR-STRANGE — HTTP (FastAPI).

Motor: Gemini (gemini-3.5-flash-lite). Endpoints de delegacion:
  POST /task     -> envelope MOOVNET (task.request)
  POST /objetivo -> objetivo textual (loop / consulta LLM)
Gobernanza: Einstein (autoridad superior). real_execution=false.
Puerto 5108.
"""

from __future__ import annotations

import json
import os
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse, PlainTextResponse

VERSION = "0.1.0"
PUERTO = 5108
BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="dr-strange", version=VERSION)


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


def _contar_catalogo():
    """Conteos efectivos desde los registries, sin valores hardcodeados."""
    fr = _leer_json("DR_STRANGE_FOUNDATIONS_REGISTRY.json") or {}
    sk = _leer_json("DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json") or {}
    return fr.get("total", 0), sk.get("total", 0)


@app.get("/")
def root():
    fundamentos, skills = _contar_catalogo()
    return {"cerebro": "dr-strange", "rol": "inteligencia_financiera",
            "version": VERSION, "puerto": PUERTO,
            "fundamentos": fundamentos, "skills": skills}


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
    try:
        from motor import llm as _llm
        cadena = _llm.config().get("cadena", [])
        con_clave = sum(1 for p in cadena if p.get("clave_presente"))
        checks["llm"] = {
            "ok": con_clave > 0,
            "n_proveedores": len(cadena),
            "proveedores_con_clave": con_clave,
            "primario": cadena[0].get("proveedor") if cadena else None,
            "primario_con_clave": bool(cadena[0].get("clave_presente")) if cadena else False,
            "cadena_completa": bool(cadena) and con_clave == len(cadena),
        }
    except Exception as e:
        checks["llm"] = {"ok": False, "error": "%s: %s" % (type(e).__name__, e)}
    try:
        research_index = BASE_DIR / "RESEARCH" / "INDEX.json"
        research = json.loads(research_index.read_text(encoding="utf-8"))
        checks["research"] = {"ok": isinstance(research.get("items"), list),
                              "items": len(research.get("items", []))}
    except Exception as e:
        checks["research"] = {"ok": False, "error": "%s: %s" % (type(e).__name__, e)}
    try:
        from CORE.TRANSVERSAL_SERVICES import estado_general as _core_estado
        core = _core_estado()
        checks["core"] = {"ok": bool(core.get("ok")),
                          "operativos": core.get("operativos"),
                          "total": core.get("total")}
    except Exception as e:
        checks["core"] = {"ok": False, "error": "%s: %s" % (type(e).__name__, e)}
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
    try:
        from motor import costos
        costo = costos.estado_costos()
        costo["limites"] = costos.configuracion()
    except Exception as exc:
        costo = {"error": "%s: %s" % (type(exc).__name__, exc)}
    try:
        from motor import alertas as _alertas
        _al = _alertas.listar(limite=1)
        alertas_resumen = {"abiertas": sum(_al["abiertas_por_severidad"].values()),
                           "por_severidad": _al["abiertas_por_severidad"]}
    except Exception as exc:
        alertas_resumen = {"error": "%s: %s" % (type(exc).__name__, exc)}
    return {"cerebro": "dr-strange", "version": VERSION,
            "fundamentos": reg.get("total", 0),
            "skills": sk.get("total", 0),
            "llm": {"cadena": cadena,
                    "primario": cadena[0]["proveedor"] if cadena else None},
            "costos": costo,
            "alertas": alertas_resumen,
            "logs": {p.name: p.stat().st_size
                     for p in (BASE_DIR / "logs").glob("*.jsonl")}}


@app.get("/alertas")
def listar_alertas(estado: Optional[str] = None, limite: int = 100):
    if estado is not None and estado not in ("abierta", "resuelta"):
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_INVALID",
                                               "detail": "estado debe ser abierta o resuelta"}})
    try:
        from motor import alertas as _alertas
        data = _alertas.listar(estado=estado, limite=limite)
        return {"status": "ok", **data}
    except Exception as exc:
        return JSONResponse(status_code=500,
                            content={"status": "error",
                                     "error": {"code": "E_ALERTAS",
                                               "detail": "%s: %s" % (type(exc).__name__, exc)}})


@app.get("/costos")
def estado_costos():
    """Costo estimado en USD, tarifas versionadas y desglose por modelo."""
    try:
        from motor import costos
        from motor import facturacion
        data = costos.estado_costos()
        data["limites"] = costos.configuracion()
        try:
            data["facturacion"] = {
                "tolerancia_pct": facturacion._tolerancia(),
                "facturas": facturacion.listar_facturas(conciliar=True)}
        except Exception as exc:
            data["facturacion"] = {"error": "%s: %s" % (type(exc).__name__, exc)}
        return {"status": "ok", "cerebro": "dr-strange", **data}
    except Exception as exc:
        return JSONResponse(status_code=500,
                            content={"status": "error",
                                     "error": {"code": "E_COSTOS",
                                               "detail": "%s: %s" % (type(exc).__name__, exc)}})


@app.get("/core")
def core_estado():
    """Salud verificable de los 12 servicios transversales CORE v1."""
    try:
        from CORE.TRANSVERSAL_SERVICES import estado_general
        data = estado_general()
        return {"status": "ok" if data.get("ok") else "degradado", **data}
    except Exception as exc:
        return JSONResponse(status_code=500,
                            content={"status": "error",
                                     "error": {"code": "E_CORE",
                                               "detail": "%s: %s" % (type(exc).__name__, exc)}})


@app.get("/core/reporte", response_class=PlainTextResponse)
def core_reporte():
    """Report Engine v1: resumen Markdown del estado de servicios CORE."""
    try:
        from CORE.TRANSVERSAL_SERVICES import generar_reporte_markdown
        return PlainTextResponse(generar_reporte_markdown())
    except Exception as exc:
        return PlainTextResponse("ERROR: %s: %s" % (type(exc).__name__, exc), status_code=500)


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
    if nombre in ("gestionar_aprendizaje", "gestionar_costos"):
        try:
            from motor import auth
        except Exception as exc:
            return JSONResponse(status_code=500,
                                content={"status": "error",
                                         "error": {"code": "E_AUTH_CONFIG",
                                                   "detail": "%s: %s" % (type(exc).__name__, exc)}})
        header = request.headers.get("authorization", "")
        token = header[7:].strip() if header.lower().startswith("bearer ") else ""
        rol = auth.autenticar(token)
        if not rol:
            return JSONResponse(status_code=401,
                                content={"status": "error",
                                         "error": {"code": "E_AUTH",
                                                   "detail": "se requiere Bearer valido para escritura de gobernanza"}},
                                headers={"WWW-Authenticate": "Bearer"})
        accion = str(args.get("accion") or "").strip().lower()
        if not auth.autorizar(rol, accion):
            return JSONResponse(status_code=403,
                                content={"status": "error",
                                         "error": {"code": "E_FORBIDDEN",
                                                   "detail": "el rol autenticado no permite esa accion"}})
        args = {k: v for k, v in args.items() if k != "_rol_autenticado"}
        args["_rol_autenticado"] = rol
    return _invocar(nombre, args)


class ObjetivoBody(BaseModel):
    objetivo: str = Field(..., min_length=1)
    max_iter: Optional[int] = Field(default=None, ge=1, le=100)
    usar_herramientas: bool = True
    herramientas: Optional[list] = None
    autorizacion_tokens: Optional[int] = Field(default=None, ge=1)
    request_id: Optional[str] = None


class PresupuestoBody(BaseModel):
    objetivo: str = Field(..., min_length=1)
    usar_herramientas: bool = True
    herramientas: Optional[list] = None
    autorizacion_tokens: Optional[int] = Field(default=None, ge=1)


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
    payload = {"usar_herramientas": body.usar_herramientas,
               "herramientas": body.herramientas,
               "autorizacion_tokens": body.autorizacion_tokens,
               "request_id": body.request_id}
    return _ejecutar_objetivo(body.objetivo, payload)


@app.post("/presupuesto")
def presupuesto(body: PresupuestoBody):
    """Previsión de costo y herramientas; no llama al LLM ni consume tokens."""
    try:
        from poderes import poder_consultar_llm as _pcl
        from poderes.herramientas_llm import (
            catalogo_herramientas, definiciones_de, instruccion_herramientas,
            normalizar_seleccion,
        )
        from motor import costos
        seleccion = normalizar_seleccion(body.herramientas)
        usa_loop = body.usar_herramientas and bool(seleccion)
        sistema = _pcl._prompt_sistema()
        if body.usar_herramientas:
            sistema = sistema.rstrip() + "\n" + instruccion_herramientas(seleccion)
        mensajes = [{"role": "system", "content": sistema},
                    {"role": "user", "content": body.objetivo}]
        tools = definiciones_de(seleccion) if usa_loop else None
        data = costos.previsualizar(mensajes, usa_loop, tools, body.autorizacion_tokens)
        data.update({
            "status": "ok",
            "herramientas_disponibles": catalogo_herramientas(),
            "herramientas_seleccionadas": seleccion if body.usar_herramientas else [],
            "usar_herramientas": body.usar_herramientas,
        })
        return data
    except ValueError as exc:
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_INVALID", "detail": str(exc)}})
    except Exception as exc:
        return JSONResponse(status_code=500,
                            content={"status": "error",
                                     "error": {"code": "E_INTERNAL",
                                               "detail": "%s: %s" % (type(exc).__name__, exc)}})


def _ejecutar_objetivo(objetivo: str, payload: dict):
    """Ejecuta un objetivo con el motor LLM (solo analisis, real_execution=false)."""
    if _invocar is None:
        return JSONResponse(status_code=501,
                            content={"status": "error",
                                     "error": {"code": "E_NOT_IMPLEMENTED",
                                               "detail": "motor no disponible"}})
    try:
        args = {"pregunta": objetivo,
                "usar_herramientas": payload.get("usar_herramientas", True)}
        for key in ("herramientas", "autorizacion_tokens", "request_id"):
            if payload.get(key) is not None:
                args[key] = payload[key]
        res = _invocar("consultar_llm", args)
        if res.get("status") != "ok":
            return {"ok": False, "status": "error", "cerebro": "dr-strange",
                    "objetivo": objetivo, "error": res.get("error"),
                    "request_id": res.get("request_id"),
                    "resultado": ""}
        data = res.get("data") or {}
        return {"ok": True, "status": "ok", "cerebro": "dr-strange",
                "objetivo": objetivo,
                "resultado": data.get("respuesta", ""),
                "proveedor": data.get("proveedor"),
                "modelo": data.get("modelo"),
                "usage": data.get("usage", {}),
                "herramientas_usadas": data.get("herramientas_usadas", []),
                "herramientas_habilitadas": data.get("herramientas_habilitadas", []),
                "usage_total": data.get("usage_total", {}),
                "presupuesto": data.get("presupuesto"),
                "request_id": data.get("request_id"),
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
