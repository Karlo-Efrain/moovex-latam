"""Capacidades avanzadas deterministas de Newton (sin LLM, sin red)."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict, deque

from . import _llm_comun as C
from .poder_orquestar import descubrir_cerebros


def _wf_dir():
    return C.DATA_DIR / "workflow_management"


def _leer_workflow(wid):
    wid = str(wid or "").strip()
    if not wid or not re.fullmatch(r"[A-Za-z0-9_.-]{1,128}", wid) or ".." in wid:
        raise ValueError("workflow_id invalido")
    p = _wf_dir() / (wid + ".json")
    if not p.is_file():
        raise ValueError("workflow no encontrado: %s" % wid)
    return json.loads(p.read_text(encoding="utf-8"))


def _tareas_desde(params):
    params = params or {}
    if isinstance(params.get("workflow"), dict):
        return params["workflow"].get("tareas") or params["workflow"].get("tasks") or []
    if isinstance(params.get("plan"), dict):
        return params["plan"].get("tareas") or params["plan"].get("tasks") or []
    if isinstance(params.get("tareas"), list):
        return params["tareas"]
    if params.get("workflow_id"):
        return _leer_workflow(params["workflow_id"]).get("tareas") or []
    raise ValueError("se requiere workflow_id, workflow/plan con tareas")


def _deps(t):
    return list(t.get("dependencias") or t.get("dependencies") or [])


def _descubrir_grafo(tareas):
    by_id = {}
    for t in tareas:
        if not isinstance(t, dict):
            continue
        tid = t.get("task_id")
        if tid:
            by_id[tid] = t
    deps = {tid: [d for d in _deps(t) if d in by_id] for tid, t in by_id.items()}
    indeg = {tid: len(deps[tid]) for tid in by_id}
    children = defaultdict(list)
    for tid, ds in deps.items():
        for d in ds:
            children[d].append(tid)
    q = deque([tid for tid in by_id if indeg[tid] == 0])
    topo = []
    while q:
        tid = q.popleft(); topo.append(tid)
        for ch in children[tid]:
            indeg[ch] -= 1
            if indeg[ch] == 0:
                q.append(ch)
    ciclo = len(topo) != len(by_id)
    return by_id, deps, children, topo, ciclo


def evaluar_calidad_plan(params=None):
    """Score deterministico 0-100 y problemas de un plan/workflow."""
    params = params or {}
    wf = params.get("workflow") if isinstance(params.get("workflow"), dict) else None
    wid = params.get("workflow_id") or (wf or {}).get("workflow_id")
    tareas = _tareas_desde(params)
    objetivo = params.get("objetivo") or (wf or {}).get("objetivo") or ""
    if not objetivo and wid:
        try: objetivo = _leer_workflow(wid).get("objetivo", "")
        except ValueError: pass
    problemas, recomendaciones = [], []
    score = 100
    if not str(objetivo).strip():
        score -= 25; problemas.append("objetivo vacio"); recomendaciones.append("Definir un objetivo verificable.")
    if not tareas:
        problemas.append("sin tareas"); recomendaciones.append("Agregar al menos una tarea con entregable.")
        return C.ok({"workflow_id": wid, "score": 35, "grado": "D",
                     "problemas": problemas, "recomendaciones": recomendaciones,
                     "metricas": {"tareas": 0, "listas": 0}})
    ids = [t.get("task_id") for t in tareas if isinstance(t, dict)]
    by_id = {t.get("task_id"): t for t in tareas if isinstance(t, dict) and t.get("task_id")}
    if len(ids) != len(set(ids)):
        score -= 15; problemas.append("task_id duplicado"); recomendaciones.append("Hacer unicos los task_id.")
    invalidos = [x for x in ids if not x or not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", str(x))]
    if invalidos:
        score -= 10; problemas.append("task_id invalido: %s" % invalidos[:3])
    faltan_obj = [tid for tid, t in by_id.items() if not str(t.get("objetivo") or t.get("objective") or "").strip()]
    if faltan_obj:
        score -= min(15, 5 * len(faltan_obj)); problemas.append("tareas sin objetivo: %s" % faltan_obj[:5])
        recomendaciones.append("Cada tarea debe tener un objetivo y criterios de aceptacion.")
    deps_invalidas = []
    for tid, t in by_id.items():
        for d in _deps(t):
            if d not in by_id: deps_invalidas.append((tid, d))
    if deps_invalidas:
        score -= min(20, 8 * len(deps_invalidas)); problemas.append("dependencias inexistentes: %s" % deps_invalidas[:5])
    _, _, _, _, ciclo = _descubrir_grafo(tareas)
    if ciclo:
        score -= 30; problemas.append("dependencias circulares")
        recomendaciones.append("Romper ciclos antes de ejecutar.")
    sin_agente = [tid for tid, t in by_id.items()
                  if not (t.get("agente") or t.get("agent_id"))
                  and str(t.get("estado", "")).lower() not in ("done", "completado", "completed", "cancelado", "cancelled")]
    if sin_agente:
        score -= min(20, 5 * len(sin_agente)); problemas.append("tareas sin agente: %s" % sin_agente[:5])
        recomendaciones.append("Asignar un agente real a cada tarea activa.")
    score = max(0, score)
    grado = "A" if score >= 90 else ("B" if score >= 75 else ("C" if score >= 60 else "D"))
    estados = Counter(str(t.get("estado", "")).lower() for t in by_id.values())
    return C.ok({"workflow_id": wid, "score": score, "grado": grado,
                 "problemas": problemas, "recomendaciones": recomendaciones,
                 "metricas": {"tareas": len(tareas), "ids_unicos": len(by_id),
                              "sin_agente": len(sin_agente), "dependencias_invalidas": len(deps_invalidas),
                              "estados": dict(estados), "determinista": True}})


def optimizar_ruta_critica(params=None):
    """Calcula camino critico con duraciones estimadas y niveles paralelos."""
    params = params or {}
    tareas = _tareas_desde(params)
    by_id, deps, children, topo, ciclo = _descubrir_grafo(tareas)
    if not by_id:
        return C.error("E_INVALID", "no hay tareas con task_id")
    if ciclo:
        return C.error("E_INVALID", "no se puede calcular ruta critica con dependencias circulares")
    dur_override = params.get("duracion_por_tarea") or {}
    def dur(tid):
        raw = dur_override.get(tid) if isinstance(dur_override, dict) else None
        if raw is None:
            raw = by_id[tid].get("duracion_estimada_s", by_id[tid].get("estimated_duration_s",
                              params.get("duracion_default_s", 60.0)))
        try: v = float(raw)
        except Exception: v = 0.0
        if v < 0: v = 0.0
        return v
    dist = {}; pred = {}
    for tid in topo:
        mejor, pm = 0.0, None
        for d in deps[tid]:
            if dist[d] > mejor: mejor, pm = dist[d], d
        dist[tid] = mejor + dur(tid); pred[tid] = pm
    final = max(topo, key=lambda x: dist[x])
    ruta = []
    while final:
        ruta.append(final); final = pred.get(final)
    ruta = list(reversed(ruta))
    niveles = {}
    nivel_por = {}
    for tid in topo:
        nivel = 0 if not deps[tid] else 1 + max(nivel_por[d] for d in deps[tid])
        nivel_por[tid] = nivel
        niveles.setdefault(nivel, []).append(tid)
    return C.ok({"workflow_id": params.get("workflow_id"), "ruta_critica": ruta,
                 "duracion_estimada_s": round(dist[max(topo, key=lambda x: dist[x])], 2),
                 "niveles_paralelos": [niveles[i] for i in sorted(niveles)],
                 "max_paralelismo": max(len(v) for v in niveles.values()),
                 "cuellos_de_botella": [tid for tid in topo if len(children[tid]) > 1],
                 "determinista": True,
                 "nota": "Duraciones son estimadas; no es una programacion ni ejecucion real."})


def recomendar_ruta_por_carga(params=None):
    """Ranking de cerebros por coincidencia de capacidad y carga activa actual."""
    params = params or {}
    req = params.get("requisito") or params.get("capacidad") or ""
    if not str(req).strip():
        return C.error("E_INVALID", "requisito es requerido")
    toks = [t for t in re.sub(r"[^a-z0-9]+", " ", str(req).lower()).split() if len(t) >= 3]
    if not toks:
        return C.error("E_INVALID", "requisito sin terminos utiles")
    try: cerebros = descubrir_cerebros()
    except Exception as exc: return C.error("E_INTERNAL", "descubrimiento fallo: %s" % type(exc).__name__)
    carga = Counter()
    wfd = _wf_dir()
    if wfd.is_dir():
        for p in wfd.glob("*.json"):
            try: wf = json.loads(p.read_text(encoding="utf-8"))
            except Exception: continue
            for t in wf.get("tareas") or []:
                ag = t.get("agente") or t.get("agent_id")
                if ag and str(t.get("estado", "")).lower() not in ("done", "completado", "completed", "cancelado", "cancelled"):
                    carga[ag] += 1
    out = []
    for c in cerebros:
        skills = [str(s).lower() for s in c.get("skills") or []]
        caps = [str(s).lower() for s in c.get("capacidades") or []]
        hits = [t for t in toks if any(t in s for s in skills + caps)]
        if not hits: continue
        match = sum((2 if any(t in s for s in skills) else 0) + (1 if any(t in s for s in caps) else 0) for t in hits)
        load = carga.get(c.get("nombre"), 0)
        total = match * 10 - load * 2 + (2 if c.get("estado") == "available" else 0)
        out.append({"nombre": c.get("nombre"), "estado": c.get("estado"),
                    "match_score": match, "carga_activa": load, "score_total": total,
                    "motivo": "coincidencias=%s; carga_activa=%d; estado=%s" % (hits, load, c.get("estado"))})
    out.sort(key=lambda x: (-x["score_total"], x["nombre"]))
    return C.ok({"requisito": req, "tokens": toks, "candidatos": out,
                 "recomendado": out[0]["nombre"] if out else None,
                 "determinista": True,
                 "nota": "Ranking lexico con carga actual de workflows; complementa agent_selection, no ejecuta."})


def planificar_recuperacion(params=None):
    """Diagnostica tareas failed/error y propone que reintentar; no modifica estado."""
    params = params or {}
    wid = params.get("workflow_id")
    wf = params.get("workflow") if isinstance(params.get("workflow"), dict) else None
    if wf is None:
        if not wid: return C.error("E_INVALID", "workflow_id requerido")
        try: wf = _leer_workflow(wid)
        except ValueError as exc: return C.error("E_INVALID", str(exc))
    tareas = wf.get("tareas") or wf.get("tasks") or []
    by_id = {t.get("task_id"): t for t in tareas if isinstance(t, dict) and t.get("task_id")}
    states = {tid: str(t.get("estado") or t.get("status") or "").lower() for tid, t in by_id.items()}
    failed = {tid for tid, s in states.items() if s in ("failed", "error", "fallido")}
    done = {tid for tid, s in states.items() if s in ("done", "completed", "completado")}
    if not failed:
        ready = [tid for tid, s in states.items() if s in ("pending", "ready") and set(_deps(by_id[tid])) <= done]
        return C.ok({"workflow_id": wf.get("workflow_id"), "necesita_recuperacion": False,
                     "tareas_fallidas": [], "acciones_propuestas": [], "tareas_listas": ready,
                     "nota": "No hay tareas en estado failed/error; no se modifico nada."})
    acciones, en_espera = [], []
    for tid in sorted(failed):
        deps = _deps(by_id[tid])
        pendientes = [d for d in deps if d not in done]
        if pendientes:
            en_espera.append({"task_id": tid, "espera_dependencias": pendientes})
        else:
            acciones.append({"task_id": tid, "accion": "reintentar",
                              "motivo": "dependencias completas y tarea en estado de fallo",
                              "requiere_autorizacion": True})
    return C.ok({"workflow_id": wf.get("workflow_id"), "necesita_recuperacion": True,
                 "tareas_fallidas": sorted(failed), "acciones_propuestas": acciones,
                 "en_espera": en_espera,
                 "nota": "Plan deterministico de recuperacion; no modifica tareas ni ejecuta. Requiere autorizacion para reintentar."})


def diagnosticar_errores(params=None):
    """Triage deterministico de errores por ventana temporal."""
    import diagnostico
    params = params or {}
    try: horas = int(params.get("horas", 24))
    except Exception: return C.error("E_INVALID", "horas debe ser entero")
    if horas < 1 or horas > 720: return C.error("E_INVALID", "horas debe estar entre 1 y 720")
    r = diagnostico.analizar_errores(horas)
    return C.ok({"version": "0.4.0", "diagnostico": r,
                 "recomendacion": "Investigar fallos_reales_ventana > 0; los errores controlados son validaciones esperadas."})
