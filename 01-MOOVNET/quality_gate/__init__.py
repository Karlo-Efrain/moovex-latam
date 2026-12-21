"""Quality gate del pipeline MOOVNET.

Valida que la salida de un agente/skill cumpla el contrato minimo antes de
aceptarla: respuesta no vacia, tipo correcto, sin error.
"""
from __future__ import annotations

MIN_CHARS = 1


def validar_salida(resultado, minimos: dict | None = None) -> dict:
    """Valida la salida de un poder/skill.

    `resultado` puede ser:
      - dict con {ok/status, resultado/content/respuesta}
      - string (contenido directo)
    Devuelve {"ok": bool, "motivos": [...], "longitud": n}.
    """
    minimos = minimos or {}
    min_chars = int(minimos.get("min_chars", MIN_CHARS))
    motivos: list[str] = []

    if resultado is None:
        motivos.append("salida vacia (None)")
        return {"ok": False, "motivos": motivos, "longitud": 0}

    if isinstance(resultado, dict):
        estado = resultado.get("status")
        if estado == "error" or resultado.get("ok") is False:
            detalle = resultado.get("error") or resultado.get("detail") or ""
            motivos.append(f"salida con error: {str(detalle)[:200]}")
        texto = (resultado.get("resultado") or resultado.get("content")
                 or resultado.get("respuesta") or "")
        longitud = len(str(texto))
    elif isinstance(resultado, str):
        longitud = len(resultado)
        texto = resultado
    else:
        texto = str(resultado)
        longitud = len(texto)

    if not texto or not str(texto).strip():
        motivos.append("contenido vacio")
    if longitud < min_chars:
        motivos.append(f"contenido demasiado corto ({longitud} < {min_chars})")

    return {"ok": not motivos, "motivos": motivos, "longitud": longitud}


def pasa(resultado, minimos: dict | None = None) -> bool:
    """True si la salida pasa el gate."""
    return validar_salida(resultado, minimos)["ok"]
