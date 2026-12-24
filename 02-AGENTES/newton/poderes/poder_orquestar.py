"""Poder orquestar - Newton, cerebro orquestador de MOOVEX LATAM.

Newton NO ejecuta: descubre los cerebros disponibles, consulta su salud,
planifica y delega. El sistema es extensible: cualquier cerebro nuevo que
aparezca en 02-AGENTES/<nombre>/main.py con un puerto queda disponible.

Guardrail: autonomo (solo delega por HTTP, no modifica archivos).
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]

# Cerebros que corren un loop ReAct (/objetivo). El default max_iter debe
# alcanzar para leer, analizar y entregar; 3 agota antes de cualquier entrega.
CEREBROS_CON_LOOP = {"einstein"}
DEFAULT_MAX_ITER = 15


def _max_iter_efectivo(cerebro, payload):
    """Elige max_iter para el cerebro: respeta el pedido (>= DEFAULT_MAX_ITER) o
    usa DEFAULT_MAX_ITER para cerebros con loop."""
    valor = payload.get("max_iter") if isinstance(payload, dict) else None
    try:
        valor = int(valor) if valor is not None else None
    except Exception:
        valor = None
    if cerebro in CEREBROS_CON_LOOP:
        if valor is None or valor < DEFAULT_MAX_ITER:
            return DEFAULT_MAX_ITER
        return min(valor, 100)
    return valor


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {}, "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}


def _leer_skills_registry(cerebro_dir):
    """Skills registrados del cerebro (data/skills_registry.json).

    Soporta dos formatos: {cerebro: {skill: {...}}} y {skill: {...}}.
    Devuelve la lista de nombres de skill (vacia si no hay registro).
    """
    ruta = cerebro_dir / "data" / "skills_registry.json"
    try:
        if not ruta.is_file():
            return []
        reg = json.loads(ruta.read_text(encoding="utf-8"))
    except Exception:
        return []
    if not isinstance(reg, dict):
        return []
    # formato {cerebro: {...}}
    bloque = reg.get(cerebro_dir.name)
    if isinstance(bloque, dict):
        # {skill: {...}}
        if all(isinstance(v, dict) for v in bloque.values()) and bloque:
            return sorted(bloque.keys())
        # {skill: {...}} anidado en otra clave (ej. "skills")
        skills = bloque.get("skills")
        if isinstance(skills, dict):
            return sorted(skills.keys())
    # formato plano {skill: {...}}
    if reg and all(isinstance(v, dict) for v in reg.values()):
        return sorted(reg.keys())
    return []


def _leer_capacidades_agente(cerebro_dir):
    """Capacidades deducidas de los poderes del cerebro (poderes/*.py)."""
    caps = []
    pod_dir = cerebro_dir / "poderes"
    if pod_dir.is_dir():
        for f in sorted(pod_dir.glob("poder_*.py")):
            nombre = f.stem.replace("poder_", "")
            if nombre:
                caps.append(nombre)
    return caps


def _perfil_cerebro(d, puerto):
    """Perfil del cerebro: nombre, puerto, skills, capacidades, rol, estado."""
    skills = _leer_skills_registry(d)
    capacidades = _leer_capacidades_agente(d)
    rol = ""
    agente_md = d / "AGENTE.md"
    if agente_md.is_file():
        try:
            texto = agente_md.read_text(encoding="utf-8", errors="ignore")
            # buscar la fila Rol en la tabla de identidad
            m = re.search(r"^\|\s*Rol\s*\|\s*([^|\n]+)\|", texto, re.MULTILINE)
            if m:
                rol = m.group(1).replace("**", "").strip()
            if not rol:
                # fallback: primera linea del titulo "# Nombre — Rol"
                m2 = re.search(r"^#\s+[^\n]+?[—-]\s*([^\n]+)$", texto, re.MULTILINE)
                if m2:
                    rol = m2.group(1).replace("**", "").strip()
        except Exception:
            pass
    vivo = None
    if puerto:
        try:
            h = _http_json(f"http://127.0.0.1:{puerto}/health", timeout=3)
            vivo = h.get("status") == "ok"
        except Exception:
            vivo = False
    return {
        "nombre": d.name,
        "puerto": puerto,
        "rol": rol,
        "skills": skills,
        "capacidades": capacidades,
        "estado": "available" if vivo else ("unknown" if vivo is None else "unavailable"),
    }


def _puerto_desde_config(carpeta):
    """Lee el puerto de config.yaml del cerebro (fallback del regex en main.py).

    Soporta el formato simple `puerto: 5107` (y `port:`). Devuelve int o None.
    """
    for nombre in ("config.yaml", "config.yml"):
        cfg = carpeta / nombre
        if not cfg.is_file():
            continue
        try:
            texto = cfg.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        mm = re.search(r"^\s*(?:puerto|port)\s*:\s*(\d{4,5})\s*$",
                       texto, re.MULTILINE)
        if mm:
            return int(mm.group(1))
    return None


def descubrir_cerebros():
    """Lista los cerebros en 02-AGENTES (excluye shared y harness).

    Cada cerebro se describe por su carpeta, el puerto declarado en main.py,
    y un perfil minimo para agent_selection: skills registrados, capacidades
    (poderes disponibles), rol de AGENTE.md y estado (health por puerto).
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
        if puerto is None:
            # Algunos cerebros declaran el puerto en config.yaml
            # (ej. PUERTO = int(_CONFIG.get("puerto", 5107))).
            puerto = _puerto_desde_config(d)
        salida.append(_perfil_cerebro(d, puerto))
    return salida


def _http_json(url, payload=None, timeout=30):
    data = None
    headers = {"Content-Type": "application/json"}
    try:
        from trazabilidad import get_request_id
        _rid = get_request_id()
        if _rid:
            headers["X-Request-ID"] = _rid
    except Exception:
        pass
    _tok = (os.environ.get("MOOVEX_AGENTS_TOKEN")
            or os.environ.get("NEWTON_TOKEN") or "").strip()
    if _tok:
        headers["X-Newton-Token"] = _tok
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


def _objetivo_desde_payload(payload, cerebro):
    """Arma el objetivo textual que recibe un cerebro con loop (/objetivo).

    El routing produce tareas con input_payload, expected_output, deliverable,
    acceptance_criteria, etc. Pasar solo `objetivo` (o el campo vacio) pierde
    el contrato de la tarea. Aqui se reconstruye un objetivo completo.
    Acepta el payload tanto plano ({objective, ...}) como envuelto en una
    tarea de routing ({input_payload: {...}, expected_output, ...}).
    """
    import json as _json
    if not isinstance(payload, dict):
        payload = {}
    # Soportar tarea de routing: el objetivo puede venir en input_payload
    inner = payload.get("input_payload")
    if isinstance(inner, dict):
        merged = dict(payload)
        for k, v in inner.items():
            merged.setdefault(k, v)
        # priorizar campos del input_payload si faltan en el nivel superior
        for k in ("objetivo", "objective", "contexto", "context",
                  "deliverable", "expected_output", "acceptance_criteria"):
            if k in inner and not merged.get(k):
                merged[k] = inner[k]
        payload = merged
    objetivo = (payload.get("objetivo") or payload.get("objective")
                or payload.get("request") or "")
    if not isinstance(objetivo, str):
        objetivo = str(objetivo)
    objetivo = objetivo.strip()
    # Si el payload ya trae un objetivo completo y bien formado, respetarlo
    partes = [objetivo] if objetivo else []
    contexto = payload.get("contexto") or payload.get("context")
    deliverable = payload.get("deliverable") or payload.get("entregable")
    expected = payload.get("expected_output")
    criterios = payload.get("acceptance_criteria") or payload.get("criterios_aceptacion")
    tarea = payload.get("task") or payload.get("task_id")
    if contexto:
        partes.append("\nCONTEXTO:\n" + (
            contexto if isinstance(contexto, str)
            else _json.dumps(contexto, ensure_ascii=False, default=str)))
    if deliverable:
        partes.append("\nENTREGABLE ESPERADO:\n" + str(deliverable))
    if expected:
        partes.append("\nSALIDA ESPERADA:\n" + str(expected))
    if criterios:
        partes.append("\nCRITERIOS DE ACEPTACION:\n" + (
            "\n".join("- " + str(c) for c in criterios)
            if isinstance(criterios, (list, tuple))
            else str(criterios)))
    if tarea and not tarea in " ".join(partes):
        partes.append("\nTAREA_ID: " + str(tarea))
    # Resto de claves del input_payload (requested_scope, additional_constraints,
    # etc.) que no se hayan usado ya: incluirlas para no perder el contrato.
    inner = payload.get("input_payload")
    if isinstance(inner, dict):
        extra = {k: v for k, v in inner.items()
                 if k not in ("objective", "objetivo", "contexto", "context",
                              "deliverable", "expected_output",
                              "acceptance_criteria") and v}
        if extra:
            partes.append("\nDETALLES DE LA TAREA:\n" +
                          _json.dumps(extra, ensure_ascii=False, default=str))
    return "\n".join(partes).strip()


def poder_delegar(params):
    """Delega una tarea a un cerebro: params {cerebro, payload, timeout_s?}.

    - Si el cerebro expone /task (MOOVNET), se envia el envelope completo.
    - Si no (404), se usa /objetivo enviando un objetivo COMPLETO armado
      desde el payload (objective/objetivo + contexto + deliverable +
      expected_output + acceptance_criteria), no solo `objetivo`.
    - Para cerebros con loop ReAct (einstein), max_iter por defecto 15.
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    cerebro = params.get("cerebro")
    # Si no viene 'cerebro' pero si workflow_id+task_id, resolver el asignado
    if (not isinstance(cerebro, str) or not cerebro.strip()) \
            and params.get("workflow_id") and params.get("task_id"):
        try:
            import importlib
            ta = importlib.import_module("poderes.poder_task_assignment")
            asig = ta._cargar_asignacion(params["workflow_id"])
            if asig:
                a = next((x for x in asig.get("asignaciones") or []
                          if x.get("task_id") == params["task_id"]), None)
                if a and a.get("agent_id"):
                    cerebro = a["agent_id"]
        except Exception:
            pass
    if not isinstance(cerebro, str) or not cerebro.strip():
        return _error("E_INVALID", "falta 'cerebro' (o workflow_id+task_id asignada)")
    payload = params.get("payload")
    if not isinstance(payload, dict):
        payload = {}
    try:
        timeout = float(params.get("timeout_s", 300))
    except (TypeError, ValueError):
        return _error("E_INVALID", "'timeout_s' debe ser numero")

    destino = next((c for c in descubrir_cerebros()
                    if c["nombre"] == cerebro), None)
    if destino is None or not destino["puerto"]:
        return _error("E_NOT_FOUND", f"cerebro desconocido o sin puerto: {cerebro}")

    max_iter = _max_iter_efectivo(cerebro, payload)
    payload_envio = dict(payload)
    if max_iter is not None:
        payload_envio["max_iter"] = max_iter

    msg = {
        "id": params.get("id", cerebro),
        "from": "moovnet",
        "to": cerebro,
        "type": "task.request",
        "payload": payload_envio,
    }
    try:
        res = _http_json(f"http://127.0.0.1:{destino['puerto']}/task",
                         payload=msg, timeout=timeout)
        return _ok({"cerebro": cerebro, "puerto": destino["puerto"],
                    "via": "task", "respuesta": res})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            try:
                cuerpo_objetivo = {
                    "objetivo": _objetivo_desde_payload(payload, cerebro)
                                 or "Objetivo no especificado en el payload.",
                }
                if cerebro == "sherlock-holmes":
                    inner = payload.get("input_payload")
                    fuente = dict(payload)
                    if isinstance(inner, dict):
                        for k, v in inner.items():
                            fuente.setdefault(k, v)
                    for k in ("funcion", "evidencia", "caso_id", "titulo",
                              "fuente_evidencia", "max_tokens"):
                        if fuente.get(k) is not None:
                            cuerpo_objetivo[k] = fuente[k]
                if max_iter is not None:
                    cuerpo_objetivo["max_iter"] = max_iter
                res = _http_json(f"http://127.0.0.1:{destino['puerto']}/objetivo",
                                 payload=cuerpo_objetivo,
                                 timeout=timeout)
                return _ok({"cerebro": cerebro, "puerto": destino["puerto"],
                            "via": "objetivo", "max_iter": max_iter,
                            "respuesta": res})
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
