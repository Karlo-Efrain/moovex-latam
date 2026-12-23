"""Poder consultar_llm — consulta al motor LLM (Gemini) de DR-STRANGE.

Solo analisis: no ejecuta acciones financieras (real_execution=false).
Con usar_herramientas=True permite tool-calling de solo lectura mediante el
registro gobernado de poderes. Las preguntas directas conservan el flujo original.
"""
from __future__ import annotations

from . import _comun as C
from .herramientas_llm import (
    instruccion_herramientas,
    normalizar_seleccion,
    resolver_con_herramientas,
)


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
    usar_herramientas = params.get("usar_herramientas", False)
    if not isinstance(usar_herramientas, bool):
        return C._error("E_INVALID", "usar_herramientas debe ser booleano")
    try:
        seleccion = normalizar_seleccion(params.get("herramientas"))
    except ValueError as exc:
        return C._error("E_INVALID", str(exc))
    try:
        from motor import costos
        costos.normalizar_autorizacion(params.get("autorizacion_tokens"))
    except Exception as exc:
        return C._error("E_PRESUPUESTO", str(exc))
    usa_loop_herramientas = usar_herramientas and bool(seleccion)
    sistema = params.get("sistema") or _prompt_sistema()
    if usar_herramientas:
        sistema = sistema.rstrip() + "\n" + instruccion_herramientas(seleccion)

    try:
        from motor import llm
    except Exception as e:
        return C._error("E_CONFIG", "motor LLM no disponible: %s" % e)

    mensajes = [{"role": "system", "content": sistema},
                {"role": "user", "content": pregunta.strip()}]

    # Cache en data/llm_cache (TTL). Las consultas con herramientas no se cachean
    # porque deben leer el estado actual de las fuentes en cada objetivo.
    clave = None
    if params.get("usar_cache", True) and not usar_herramientas:
        try:
            import hashlib, json as _j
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

    presupuesto = costos.Presupuesto(
        request_id=params.get("request_id"),
        autorizacion_tokens=params.get("autorizacion_tokens"),
        usar_herramientas=usa_loop_herramientas,
    )
    if usa_loop_herramientas:
        res, traza, usage_total, rondas = resolver_con_herramientas(
            llm, mensajes, herramientas=seleccion, presupuesto=presupuesto)
    else:
        permiso = presupuesto.permite_final(mensajes)
        if not permiso.get("ok"):
            return C._error("E_PRESUPUESTO",
                            "%s (%s)" % (permiso.get("motivo"), permiso.get("codigo")))
        res = llm.chat(mensajes)
        if res.get("ok"):
            presupuesto.registrar(res, fase="directa")
        traza = []
        usage_total = res.get("usage", {}) if res.get("ok") else {}
        rondas = 1
    if not res.get("ok"):
        code = "E_PRESUPUESTO" if res.get("tipo") == "presupuesto" else "E_LLM"
        return C._error(code, "%s: %s" % (res.get("tipo", ""), res.get("error", "")))
    data = {
        "respuesta": res.get("content", ""),
        "proveedor": res.get("proveedor"),
        "modelo": res.get("modelo"),
        "usage": res.get("usage", {}),
        "latencia_ms": res.get("latencia_ms"),
        "real_execution": False,
        "cache": False,
        "usar_herramientas": usar_herramientas,
        "herramientas_habilitadas": seleccion if usar_herramientas else [],
        "herramientas_usadas": traza,
        "rondas_llm": rondas,
        "usage_total": usage_total,
        "presupuesto": presupuesto.resumen(),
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
