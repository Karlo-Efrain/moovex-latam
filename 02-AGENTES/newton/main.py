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

import json
import os
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from fastapi import FastAPI, Request  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from starlette.concurrency import run_in_threadpool  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402
from typing import Optional  # noqa: E402
import uvicorn  # noqa: E402

import poderes as _poderes  # noqa: E402
from poderes.poder_orquestar import descubrir_cerebros  # noqa: E402
import logs  # noqa: E402
import memoria  # noqa: E402
import trazabilidad  # noqa: E402

def _config():
    """Lee config.yaml si existe (PyYAML opcional). Devuelve dict o {}."""
    try:
        import yaml
        cfg = yaml.safe_load(
            (Path(__file__).resolve().parent / "config.yaml").read_text(
                encoding="utf-8"))
        return cfg if isinstance(cfg, dict) else {}
    except Exception:
        return {}


_CONFIG = _config()
HOST = _CONFIG.get("host", "127.0.0.1")
# PUERTO literal en su propia linea: el bus MOOVNET descubre el puerto con
# la regex ^(?:PUERTO|PORT)\s*=\s*(\d{4,5}) sobre main.py. Con
# `PUERTO = int(_CONFIG.get(...))` el bus NO encontraba a newton y moria al
# validar routes.yaml ("agent desconocido").
PUERTO = 5107  # debe coincidir con config.yaml (misma fuente que _CONFIG)
if _CONFIG.get("puerto") is not None and int(_CONFIG["puerto"]) != PUERTO:
    PUERTO = int(_CONFIG["puerto"])

# Token de acceso (opcional). Si NEWTON_TOKEN esta definido en el entorno,
# todos los endpoints salvo /health exigen "X-Newton-Token" o "X-Bus-Token".
TOKEN_ENV = "NEWTON_TOKEN"
VERSION = "0.4.0"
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


AUTH_ENV = "NEWTON_AUTH"  # "on"/"1"/"true" activa la exigencia de token


def _auth_activa():
    """La auth solo se exige si se activo explicitamente (NEWTON_AUTH=on).

    Tener un token en el entorno NO bloquea los endpoints: evita romper el
    flujo y el arranque normal. Para exigir token: NEWTON_AUTH=on."""
    flag = os.environ.get(AUTH_ENV, "").strip().lower()
    return flag in ("on", "1", "true", "yes", "si")


def _tokens_validos():
    """Tokens aceptados cuando la auth esta activa:
    - NEWTON_TOKEN: token propio de Newton
    - MOOVEX_AGENTS_TOKEN: token compartido entre cerebros (futuros)
    Lista vacia = no hay token -> auth imposible de activar."""
    out = []
    for var in (TOKEN_ENV, "MOOVEX_AGENTS_TOKEN"):
        t = os.environ.get(var, "").strip()
        if t and t not in out:
            out.append(t)
    return out


def _token_recibido(request):
    """Acepta el token por cualquiera de estas vias:
    1) header X-Newton-Token
    2) header X-Bus-Token (compatibilidad con MOOVNET)
    3) header Authorization: Bearer <token>
    4) query string ?token=<token>
    5) campo "token" en el body JSON (solo si el cuerpo es JSON chico)
    """
    t = (request.headers.get("X-Newton-Token")
         or request.headers.get("X-Bus-Token") or "").strip()
    if t:
        return t
    auth = (request.headers.get("Authorization") or "").strip()
    if auth.lower().startswith("bearer "):
        return auth[7:].strip()
    t = (request.query_params.get("token") or "").strip()
    if t:
        return t
    return ""


@app.middleware("http")
async def exigir_token(request: Request, call_next):
    """Exige token solo si NEWTON_AUTH=on/1/true (opt-in).

    Con la auth activa, todo endpoint salvo /health, / y /poderes requiere
    el token en X-Newton-Token, X-Bus-Token, Authorization: Bearer, ?token=
    o body {"token": "..."}. Sin NEWTON_AUTH activo el server queda abierto."""
    if not _auth_activa():
        return await call_next(request)
    tokens = _tokens_validos()
    if not tokens:
        return await call_next(request)
    if request.url.path in ("/health", "/", "/poderes", "/metrics"):
        return await call_next(request)
    recibido = _token_recibido(request)
    if recibido in tokens:
        return await call_next(request)
    # ultimo intento: token en body JSON
    try:
        cuerpo = await request.body()
        if cuerpo and len(cuerpo) < MAX_BODY:
            data = json.loads(cuerpo)
            if isinstance(data, dict) and str(data.get("token", "")) in tokens:
                return await call_next(request)
    except Exception:
        pass
    return JSONResponse(status_code=403,
                        content={"ok": False,
                                 "error": "token invalido o ausente",
                                 "como_enviar": "X-Newton-Token, X-Bus-Token, "
                                 "Authorization: Bearer, ?token= o body.token"})


@app.middleware("http")
async def correlacionar_request(request: Request, call_next):
    """Acepta/genera request_id y lo propaga por API, logs, costo y delegacion."""
    rid, token = trazabilidad.set_request_id(
        request.headers.get("X-Request-ID") or request.headers.get("X-Correlation-ID"))
    t0 = time.monotonic()
    try:
        response = await call_next(request)
        response.headers["X-Request-ID"] = rid
        try:
            logs.registrar_solicitud(rid, request.method, request.url.path,
                                     response.status_code, (time.monotonic() - t0) * 1000.0)
        except Exception:
            pass
        return response
    finally:
        trazabilidad.reset(token)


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
    """Health ligero (compatible). Usar /health/detalle para profundo."""
    return {"status": "ok", "cerebro": "newton", "rol": "orquestador",
            "puerto": PUERTO, "version": VERSION}


@app.get("/health/detalle")
def health_detalle():
    """Health profundo: valida subsistemas y dependencias. Devuelve 200 si
    todo ok, 503 si algun subsistema critico esta degradado."""
    from poderes import _llm_comun as _C
    comprobaciones = {}

    # poderes
    try:
        n = len(_poderes.listar())
        comprobaciones["poderes"] = {"ok": n > 0, "n": n}
    except Exception as e:
        comprobaciones["poderes"] = {"ok": False, "error": type(e).__name__}

    # directorios de estado (respetan overrides de test: NEWTON_LOGS_DIR / NEWTON_DATA_DIR)
    for nombre, ruta in (("logs", Path(logs.LOGS_DIR)),
                         ("data", _C.DATA_DIR),
                         ("memoria", BASE_DIR / "memoria")):
        comprobaciones[nombre] = {"ok": ruta.is_dir()}

    # proveedores LLM configurados
    cadena = _C.proveedores_activos()
    prov = _C.proveedores_configurados()
    comprobaciones["llm_proveedores"] = {
        "ok": bool(prov), "configurados": prov,
        "orden": [p["proveedor"] for p in cadena],
        "planes": {p["proveedor"]: p["plan"] for p in cadena},
        "profundidad_disponible": len(prov),
    }

    try:
        from costos import estado_costos
        cs = estado_costos()
        h = cs["hoy"]
        comprobaciones["costos"] = {
            "ok": bool(cs.get("tarifa_version")),
            "tarifa_version": cs.get("tarifa_version"),
            "costo_usd_estimado_hoy": h.get("costo_usd_estimado_hoy"),
            "limite_usd_diario": h.get("limite_usd_diario"),
            "porcentaje_uso_usd_hoy": h.get("porcentaje_uso_usd_hoy"),
        }
    except Exception as exc:
        comprobaciones["costos"] = {"ok": False, "error": type(exc).__name__}

    # errores recientes: solo los fallos reales de las ultimas 24 h degradan
    try:
        import diagnostico
        d = diagnostico.resumen_ventanas()["resumen"]
        comprobaciones["errores_recientes"] = {
            "ok": d["fallos_reales_24h"] == 0,
            "fallos_reales_24h": d["fallos_reales_24h"],
            "errores_controlados_24h": d["errores_controlados_24h"],
            "errores_7d": d["errores_7d"],
            "errores_historicos_totales": d["errores_historicos_totales"],
            "ultimo_error": d["ultimo_error"],
        }
    except Exception as exc:
        comprobaciones["errores_recientes"] = {"ok": False, "error": type(exc).__name__}

    # cerebros vivos
    try:
        cerebros = descubrir_cerebros()
        vivos = [c.get("nombre") for c in cerebros
                 if str(c.get("estado") or "").lower() in ("available",)]
        comprobaciones["cerebros"] = {"ok": bool(cerebros), "total": len(cerebros),
                                      "vivos": vivos}
    except Exception as e:
        comprobaciones["cerebros"] = {"ok": False, "error": type(e).__name__}

    # escritura (un socket de escritura en data)
    try:
        probe = _C.DATA_DIR / ".health_write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        comprobaciones["escritura"] = {"ok": True}
    except Exception:
        comprobaciones["escritura"] = {"ok": False}

    ok_total = all(c.get("ok") for c in comprobaciones.values())
    return JSONResponse(status_code=200 if ok_total else 503,
                        content={"status": "ok" if ok_total else "degraded",
                                 "cerebro": "newton", "puerto": PUERTO,
                                 "version": VERSION,
                                 "comprobaciones": comprobaciones})


@app.get("/metrics")
def metrics():
    """Metricas basicas de actividad (conteo por log JSONL)."""
    from poderes import _llm_comun as _C
    res = {"cerebro": "newton", "version": VERSION, "logs": {}}
    for nombre in ("task_decomposition", "agent_selection",
                   "routing_orchestration", "workflow_management",
                   "task_assignment", "orchestrate", "ordenes"):
        ruta = _C.LOGS_DIR / (nombre + ".jsonl")
        n = 0
        if ruta.is_file():
            try:
                n = sum(1 for l in ruta.read_text(encoding="utf-8").splitlines()
                        if l.strip())
            except Exception:
                n = 0
        res["logs"][nombre] = {"entradas": n,
                               "bytes": ruta.stat().st_size if ruta.is_file() else 0}
    # caches y workflows
    for nombre in ("task_decomposition_cache", "agent_selection_cache",
                   "routing_orchestration_cache"):
        d = _C.DATA_DIR / nombre
        res["logs"][nombre] = {"archivos": (len(list(d.glob("*.json")))
                                            if d.is_dir() else 0)}
    wf = _C.DATA_DIR / "workflow_management"
    res["workflows"] = {"total": len(list(wf.glob("*.json"))) if wf.is_dir() else 0}
    res["etapas"] = _metricas_etapas()
    try:
        from diagnostico import resumen_ventanas
        res["errores"] = resumen_ventanas()
    except Exception as exc:
        res["errores"] = {"error": type(exc).__name__}
    return res


@app.get("/costos")
def costos_endpoint():
    """Ledger de costos real de Newton: tokens, facturable y referencia lista."""
    import costos
    return {"cerebro": "newton", "version": VERSION, **costos.estado_costos()}


@app.get("/diagnostico/errores")
def diagnostico_errores(horas: int = 24):
    """Errores reales vs validaciones controladas en la ventana solicitada."""
    import diagnostico
    res = diagnostico.resumen_ventanas()
    return {"cerebro": "newton", "version": VERSION, **res,
            "ventana_solicitada": diagnostico.analizar_errores(horas)}


def _metricas_etapas():
    """Metricas por etapa del pipeline (desde logs/*.jsonl).

    Calcula, por etapa: llamadas ok/error, tasa de exito, latencia promedio
    y maxima, y reintentos (suma de 'intentos' - 1 en orchestrate, o conteo
    de entradas success tras error). Solo lee archivos de log; nunca falla.
    """
    import json as _json
    from poderes import _llm_comun as _C
    etapas = {}
    # 1) orchestrate.jsonl: intentos y resultados por etapa
    ruta = _C.LOGS_DIR / "orchestrate.jsonl"
    if ruta.is_file():
        try:
            for linea in ruta.read_text(encoding="utf-8").splitlines():
                if not linea.strip():
                    continue
                try:
                    d = _json.loads(linea)
                except Exception:
                    continue
                for nombre, ok in (d.get("etapas") or {}).items():
                    e = etapas.setdefault(nombre, {
                        "llamadas": 0, "ok": 0, "error": 0,
                        "intentos_extra": 0, "latencia_s": []})
                    e["llamadas"] += 1
                    if ok:
                        e["ok"] += 1
                    else:
                        e["error"] += 1
                if d.get("estado") == "error" and d.get("etapa"):
                    e = etapas.setdefault(d["etapa"], {
                        "llamadas": 0, "ok": 0, "error": 0,
                        "intentos_extra": 0, "latencia_s": []})
                    e["error"] += 1
        except Exception:
            pass
    # 2) latencias y exito por log de cada skill = llamadas DIRECTAS
    for nombre in ("task_decomposition", "agent_selection",
                   "routing_orchestration", "workflow_management",
                   "task_assignment"):
        ruta = _C.LOGS_DIR / (nombre + ".jsonl")
        if not ruta.is_file():
            continue
        directas = etapas.setdefault(nombre, {
            "llamadas": 0, "ok": 0, "error": 0,
            "intentos_extra": 0, "latencia_s": []})
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if not linea.strip():
                continue
            try:
                d = _json.loads(linea)
            except Exception:
                continue
            directas["directas"] = directas.get("directas", 0) + 1
            if d.get("estado") == "ok":
                directas["ok_directas"] = directas.get("ok_directas", 0) + 1
            elif d.get("estado") == "error":
                directas["error_directas"] = directas.get("error_directas", 0) + 1
                cod = d.get("error") or "?"
                cods = directas.setdefault("codigos", {})
                cods[cod] = cods.get(cod, 0) + 1
            dur = d.get("duracion_s")
            if isinstance(dur, (int, float)):
                directas["latencia_s"].append(float(dur))
    # 3) resumen
    # Errores esperados (validacion de entrada) vs fallos reales.
    ESPERADOS = {"E_INVALID", "E_VALIDATION", "E_NOT_FOUND", "E_CONFLICT",
                 "E_PRECONDITION"}
    salida = {}
    for nombre, e in etapas.items():
        lat = e.pop("latencia_s", [])
        llamadas = e.get("llamadas") or 0
        resumen = dict(e)
        resumen["tasa_exito"] = (round(e.get("ok", 0) / llamadas, 3)
                                 if llamadas else None)
        resumen["latencia_promedio_s"] = (round(sum(lat) / len(lat), 2)
                                          if lat else None)
        resumen["latencia_max_s"] = round(max(lat), 2) if lat else None
        resumen["latencia_muestras"] = len(lat)
        # errores por codigo (solo los directos)
        codigos = e.get("codigos", {})
        resumen["errores_esperados"] = sum(v for k, v in codigos.items()
                                           if k in ESPERADOS)
        resumen["fallos_reales"] = sum(v for k, v in codigos.items()
                                       if k not in ESPERADOS)
        resumen.pop("codigos", None)
        salida[nombre] = resumen
    return salida


@app.get("/poderes")
def poderes():
    return {"ok": True, "poderes": _poderes.listar()}


@app.get("/cerebros")
def cerebros():
    return _poderes.invocar("salud_cerebros", {})


@app.post("/invocar")
def invocar(body: InvocarBody):
    try:
        res = _poderes.invocar(body.nombre, body.args)
        if isinstance(res, dict) and trazabilidad.get_request_id():
            res.setdefault("request_id", trazabilidad.get_request_id())
        return res
    except Exception as e:
        return JSONResponse(status_code=500,
                            content={"ok": False,
                                     "error": "error interno: %s" % type(e).__name__})


@app.get("/centro-mando")
def centro_mando():
    """Centro de mando premium: proveedores, errores y cerebros."""
    return _poderes.invocar("centro_mando", {})


@app.get("/buscar-cerebro")
def buscar_cerebro(q: str):
    """Ranking determinista de cerebros por requisito/capacidad."""
    return _poderes.invocar("buscar_cerebro", {"requisito": q})


def _ejecutar_tareas_orden(objetivo, tareas, timeout_default=300):
    """Delega una lista de tareas y registra la orden (usado por /orden y /task)."""
    resultados = []
    tareas_norm = []
    for t in tareas:
        if not isinstance(t, dict):
            resultados.append({"cerebro": None,
                               "resultado": {"status": "error", "cerebro": "newton",
                                             "error": {"code": "E_INVALID",
                                                       "detail": "cada tarea debe ser un objeto"}}})
            continue
        cerebro = t.get("cerebro")
        payload_t = t.get("payload") if isinstance(t.get("payload"), dict) else {}
        timeout_s = t.get("timeout_s") or timeout_default
        r = _poderes.invocar("delegar", {"cerebro": cerebro,
                                          "payload": payload_t,
                                          "timeout_s": timeout_s})
        resultados.append({"cerebro": cerebro, "resultado": r})
        tareas_norm.append(t)
    # Registro de la orden en logs/ordenes.jsonl y memoria de largo plazo
    logs.registrar_orden(objetivo, tareas_norm, resultados)
    try:
        memoria.guardar("largo", f"orden:{objetivo[:80]}",
                        {"resultados": resultados}, ttl_segundos=None)
    except Exception:
        pass
    return resultados


@app.post("/orden")
def orden(body: OrdenBody):
    """Recibe una orden del CEO y delega cada tarea a su cerebro."""
    resultados = _ejecutar_tareas_orden(
        body.objetivo, [t.model_dump() for t in body.tareas], 300)
    return {"status": "ok", "cerebro": "newton", "rol": "orquestador",
            "objetivo": body.objetivo, "cerebros": descubrir_cerebros(),
            "resultados": resultados}


@app.get("/ordenes")
def ordenes(limite: int = 20):
    """Ultimas ordenes recibidas por Newton."""
    return {"ok": True, "cerebro": "newton", "ordenes": logs.ultimas("ordenes", limite)}


@app.post("/task")
async def task(request: Request):
    """Recibe un envelope MOOVNET task.request y EJECUTA la skill pedida.

    Skills soportadas en payload["skill"]:
      - orquestar: ejecuta el pipeline `orchestrate` (o una orden si trae tareas)
      - delegar: ejecuta el poder `delegar` (cerebro/payload/timeout_s o
        workflow_id+task_id), o una orden si trae `tareas`.

    Antes esta ruta solo devolvia un acuse de recibo; ahora devuelve el
    resultado real de la orquestacion/delegacion.
    """
    try:
        env = await request.json()
    except Exception:
        return JSONResponse(status_code=400,
                            content={"status": "error",
                                     "error": {"code": "E_BAD_JSON",
                                               "detail": "body no es JSON"}})
    if not isinstance(env, dict) or not isinstance(env.get("payload"), dict):
        return JSONResponse(status_code=400,
                            content={"status": "error", "cerebro": "newton",
                                     "error": {"code": "E_INVALID",
                                               "detail": "envelope sin payload objeto"}})
    payload = env["payload"]
    skill = str(payload.get("skill") or "").strip().lower()
    recibido = {"id": env.get("id"), "from": env.get("from"), "skill": skill or None}

    if skill not in ("orquestar", "delegar"):
        return JSONResponse(status_code=400,
                            content={"status": "error", "cerebro": "newton",
                                     "error": {"code": "E_INVALID",
                                               "detail": "skill no soportada: %r (usa 'orquestar' o 'delegar')" % (skill or None)},
                                     "recibido": recibido})

    tareas = payload.get("tareas")
    if isinstance(tareas, list) and tareas:
        objetivo = payload.get("objetivo") or payload.get("objective") or ""
        if not isinstance(objetivo, str):
            objetivo = str(objetivo)
        resultados = await run_in_threadpool(_ejecutar_tareas_orden, objetivo, tareas, 300)
        exitos = [x for x in resultados
                  if (x.get("resultado") or {}).get("status") == "ok"]
        ok = len(exitos) == len(resultados)
        resp = {"ok": ok, "status": "ok" if ok else "error",
                "cerebro": "newton", "rol": "orquestador",
                "skill": skill, "objetivo": objetivo,
                "resultados": resultados, "resultado": resultados,
                "recibido": recibido}
        if not ok:
            resp["error"] = {"code": "E_TASK_PARTIAL",
                             "detail": "%d de %d tareas fallaron" % (len(resultados) - len(exitos), len(resultados))}
        return resp

    if skill == "orquestar":
        r = await run_in_threadpool(_poderes.invocar, "orchestrate", dict(payload))
    else:
        r = await run_in_threadpool(_poderes.invocar, "delegar", dict(payload))

    ok = isinstance(r, dict) and r.get("status") == "ok"
    resp = {"ok": ok, "status": "ok" if ok else "error",
            "cerebro": "newton", "rol": "orquestador", "skill": skill,
            "recibido": recibido,
            "data": r.get("data") if isinstance(r, dict) else None}
    if ok:
        resp["resultado"] = ((r.get("data") if isinstance(r, dict) else None)
                             or (r.get("mensaje") if isinstance(r, dict) else None) or {})
    else:
        resp["error"] = ((r.get("error") if isinstance(r, dict) else None)
                         or {"code": "E_INTERNAL",
                             "detail": "respuesta invalida del poder"})
    return resp


def main() -> None:
    uvicorn.run(app, host=HOST, port=PUERTO, log_level="info")


if __name__ == "__main__":
    main()
