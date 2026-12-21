"""Poder consultar_llm — consulta al motor LLM (Gemini) de DR-STRANGE.

Solo analisis: no ejecuta acciones financieras (real_execution=false).
"""
from __future__ import annotations
from . import _comun as C


def poder_consultar_llm(params):
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    pregunta = params.get("pregunta") or params.get("prompt")
    if not isinstance(pregunta, str) or not pregunta.strip():
        return C._error("E_INVALID", "falta pregunta (texto)")
    sistema = params.get("sistema") or (
        "Sos DR-STRANGE, cerebro de inteligencia financiera global de "
        "MOOVEX LATAM. Responde con precision, declara fuentes y "
        "limitaciones, y nunca presentes una prediccion como certeza.")
    try:
        from motor import llm
    except Exception as e:
        return C._error("E_CONFIG", "motor LLM no disponible: %s" % e)
    mensajes = [{"role": "system", "content": sistema},
                {"role": "user", "content": pregunta.strip()}]
    res = llm.chat(mensajes)
    if not res.get("ok"):
        return C._error("E_LLM", "%s: %s" % (res.get("tipo", ""), res.get("error", "")))
    return C._ok({
        "respuesta": res.get("content", ""),
        "proveedor": res.get("proveedor"),
        "modelo": res.get("modelo"),
        "usage": res.get("usage", {}),
        "latencia_ms": res.get("latencia_ms"),
        "real_execution": False,
    })
