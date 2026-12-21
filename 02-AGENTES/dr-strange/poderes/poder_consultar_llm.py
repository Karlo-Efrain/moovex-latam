"""Poder consultar_llm — consulta al motor LLM (Gemini) de DR-STRANGE.

Solo analisis: no ejecuta acciones financieras (real_execution=false).
"""
from __future__ import annotations
from . import _comun as C


def _prompt_sistema() -> str:
    """Carga el prompt de sistema de prompts/system_dr_strange.txt."""
    ruta = C.BASE / "prompts" / "system_dr_strange.txt"
    try:
        if ruta.is_file():
            texto = ruta.read_text(encoding="utf-8").strip()
            if texto:
                return texto
    except Exception:
        pass
    return ("Sos DR-STRANGE, cerebro de inteligencia financiera global de "
            "MOOVEX LATAM. Responde con precision, declara fuentes y "
            "limitaciones, y nunca presentes una prediccion como certeza.")


def poder_consultar_llm(params):
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    pregunta = params.get("pregunta") or params.get("prompt")
    if not isinstance(pregunta, str) or not pregunta.strip():
        return C._error("E_INVALID", "falta pregunta (texto)")
    # El prompt de sistema se carga de prompts/ (no hardcodeado).
    sistema = params.get("sistema") or _prompt_sistema()
    try:
        from motor import llm
    except Exception as e:
        return C._error("E_CONFIG", "motor LLM no disponible: %s" % e)
    mensajes = [{"role": "system", "content": sistema},
                {"role": "user", "content": pregunta.strip()}]

    # Cache en data/llm_cache (TTL). Se puede desactivar con usar_cache=false.
    clave = None
    if params.get("usar_cache", True):
        try:
            import hashlib, json as _j
            from pathlib import Path
            datos = _j.dumps({"sistema": sistema, "pregunta": pregunta.strip()},
                             sort_keys=True, ensure_ascii=False)
            clave = hashlib.sha256(datos.encode("utf-8")).hexdigest()[:32]
            ruta = C.BASE / "data" / "llm_cache" / (clave + ".json")
            if ruta.is_file():
                cached = _j.loads(ruta.read_text(encoding="utf-8"))
                ts = cached.get("ts")
                if ts:
                    from datetime import datetime, timezone
                    edad = (datetime.now(timezone.utc)
                            - datetime.fromisoformat(ts)).total_seconds()
                    if edad < 86400:
                        d = cached.get("data") or {}
                        d["cache"] = True
                        return C._ok(d)
        except Exception:
            clave = None

    res = llm.chat(mensajes)
    if not res.get("ok"):
        return C._error("E_LLM", "%s: %s" % (res.get("tipo", ""), res.get("error", "")))
    data = {
        "respuesta": res.get("content", ""),
        "proveedor": res.get("proveedor"),
        "modelo": res.get("modelo"),
        "usage": res.get("usage", {}),
        "latencia_ms": res.get("latencia_ms"),
        "real_execution": False,
        "cache": False,
    }
    if clave:
        try:
            import json as _j
            from datetime import datetime, timezone
            d = C.BASE / "data" / "llm_cache"
            d.mkdir(parents=True, exist_ok=True)
            (d / (clave + ".json")).write_text(_j.dumps({
                "ts": datetime.now(timezone.utc).isoformat(),
                "data": {k: v for k, v in data.items() if k != "cache"},
            }, ensure_ascii=False), encoding="utf-8")
        except Exception:
            pass
    return C._ok(data)
