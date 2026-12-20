"""Poder find_skills - expone la skill FIND SKILLS de Newton como poder.

Envuelve las funciones de skills/find_skills/find_skills.py para que se
puedan invocar via POST /invocar {"nombre": "find_skills", "args": ...}.

accion: buscar | investigar | evaluar | comparar | recomendar | listar |
        consultar | historico | oportunidades | advisories | llm_analizar |
        snyk | socket
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_BASE = Path(__file__).resolve().parents[1]
_FS = _BASE / "skills" / "find_skills" / "find_skills.py"

_mod = None


def _cargar():
    global _mod
    if _mod is not None:
        return _mod
    spec = importlib.util.spec_from_file_location("find_skills", _FS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _mod = mod
    return mod


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {},
            "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}


def poder_find_skills(params):
    """Ejecuta una accion de FIND SKILLS.

    params:
      - accion (str): buscar|investigar|evaluar|comparar|recomendar|listar|
        consultar|historico|oportunidades|advisories|llm_analizar|snyk|socket
      - query, repo, repos, necesidad, search_id, purl (segun accion)
      - lenguaje, min_stars, max_results, timeout_s (opcionales)
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    accion = params.get("accion")
    if not isinstance(accion, str) or not accion.strip():
        return _error("E_INVALID", "falta 'accion'")

    try:
        m = _cargar()
    except Exception as e:
        return _error("E_CONFIG", "no se pudo cargar find_skills: %s"
                      % type(e).__name__)

    accion = accion.strip()
    try:
        if accion == "buscar":
            r = m.buscar(params.get("query"), lenguaje=params.get("lenguaje"),
                         min_stars=params.get("min_stars", 0),
                         max_results=params.get("max_results", 10))
        elif accion == "investigar":
            r = m.investigar(params.get("repo"))
        elif accion == "evaluar":
            r = m.evaluar(params.get("repo"))
        elif accion == "comparar":
            r = m.comparar(params.get("repos"))
        elif accion == "recomendar":
            r = m.recomendar(params.get("repo"), params.get("necesidad", ""))
        elif accion == "listar":
            r = m.listar()
        elif accion == "consultar":
            r = m.consultar(params.get("search_id"))
        elif accion == "historico":
            r = m.historico()
        elif accion == "oportunidades":
            r = m.oportunidades(params.get("tema"), params.get("max", 5))
        elif accion == "advisories":
            r = m.advisories(params.get("repo"))
        elif accion == "llm_analizar":
            r = m.llm_analizar(params.get("pregunta"))
        elif accion == "snyk":
            r = m.snyk_consultar(params.get("purl"))
        elif accion == "socket":
            r = m.socket_consultar(params.get("purl"))
        else:
            return _error("E_INVALID", "accion desconocida: " + accion)
    except TypeError as e:
        return _error("E_INVALID", "parametros invalidos para %s: %s" % (accion, e))
    except Exception as e:
        return _error("E_INTERNAL", "error en find_skills: %s" % type(e).__name__)

    if isinstance(r, dict) and r.get("status") == "ok":
        return _ok(r.get("data") or {}, r.get("mensaje", ""))
    return r
