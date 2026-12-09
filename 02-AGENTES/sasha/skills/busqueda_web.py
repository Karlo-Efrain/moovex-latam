"""Skill: busqueda_web
Wrapper del poder poder_busqueda_web para exponerlo via /task.
Cualquier agente (Orbbie, Neoh, Arieh, Sasha) puede usarlo.

Payload:
  {"skill": "busqueda_web", "params": {"query": "...", "max_results": 5}}
"""
import importlib.util
from pathlib import Path


def _load_poder():
    poder_path = Path(__file__).resolve().parent.parent / "poderes" / "poder_busqueda_web.py"
    spec = importlib.util.spec_from_file_location("poder_busqueda_web", str(poder_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(payload: dict, effective_config: dict) -> dict:
    params = payload or {}
    if "params" in params and isinstance(params["params"], dict):
        params = params["params"]

    query = (params.get("query") or "").strip()
    if not query:
        return {"ok": False, "skill": "busqueda_web", "error": "payload.query vacio"}

    try:
        poder = _load_poder()
        result = poder.run({
            "query": query,
            "max_results": int(params.get("max_results", 5)),
            "fetch_top_k": int(params.get("fetch_top_k", 2)),
            "engines": params.get("engines") or ["duckduckgo"],
        }, effective_config)
        if result.get("status") != "ok":
            return {"ok": False, "skill": "busqueda_web",
                    "error": result.get("detail", "error en poder")}
        return {"ok": True, "skill": "busqueda_web", "data": result["data"]}
    except Exception as e:
        return {"ok": False, "skill": "busqueda_web", "error": str(e)}
