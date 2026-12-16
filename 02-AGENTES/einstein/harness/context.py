"""Context de Einstein - token budget + rolling summary (truncado).

API publica:
  estimar_tokens(texto) -> int
  total_tokens(messages) -> int
  recortar(messages, budget) -> list[dict]
  resumen_truncado(n_omitidos) -> dict
  presupuesto_restante(messages, budget) -> int

Estimacion: chars/4 (tiktoken si esta instalado). Rolling summary = truncado
con marcador, sin llamar al LLM (no gasta tokens, no inventa).
"""

from __future__ import annotations

from typing import Any

# tiktoken opcional (si esta, se usa para estimacion mas precisa)
try:
    import tiktoken  # type: ignore
    _ENC = tiktoken.get_encoding("cl100k_base")
except Exception:
    _ENC = None


def estimar_tokens(texto: str) -> int:
    """Estima tokens de un texto. tiktoken si esta; si no, len/4."""
    if not texto:
        return 0
    if _ENC is not None:
        try:
            return len(_ENC.encode(texto))
        except Exception:
            pass
    return max(1, len(texto) // 4)


def _tokens_mensaje(msg: dict) -> int:
    """Tokens de un message: content + tool_calls + nombre."""
    total = 0
    content = msg.get("content")
    if isinstance(content, str):
        total += estimar_tokens(content)
    elif isinstance(content, list):
        # content multimodal: sumar partes de texto
        for parte in content:
            if isinstance(parte, dict) and isinstance(parte.get("text"), str):
                total += estimar_tokens(parte["text"])
    # tool_calls: nombre + argumentos
    for tc in msg.get("tool_calls") or []:
        fn = tc.get("function") or {}
        total += estimar_tokens(str(fn.get("name", "")))
        total += estimar_tokens(str(fn.get("arguments", "")))
    if msg.get("name"):
        total += estimar_tokens(str(msg["name"]))
    return total


def total_tokens(messages: list[dict]) -> int:
    """Suma estimar_tokens de cada message."""
    return sum(_tokens_mensaje(m) for m in messages)


def resumen_truncado(n_omitidos: int) -> dict:
    """Marcador de mensajes omitidos. role=system, no gasta tokens."""
    return {
        "role": "system",
        "content": f"[resumen truncado: {n_omitidos} mensajes omitidos]",
    }


def recortar(messages: list[dict], budget: int) -> list[dict]:
    """Recorta mensajes viejos si total_tokens > budget.

    Preserva:
      - system[0] (siempre, si existe)
      - los ultimos N mensajes que entren en el budget restante
      - agrega resumen_truncado(n_omitidos) entre system[0] y los ultimos
    Si total <= budget: devuelve messages tal cual (no copia, devuelve original).
    Si no hay nada que recortar: devuelve messages tal cual.
    """
    if budget <= 0:
        # sin budget: solo system + ultimo mensaje
        if not messages:
            return []
        sys = [messages[0]] if messages[0].get("role") == "system" else []
        return sys + [messages[-1]]

    if total_tokens(messages) <= budget:
        return messages

    # Separar system inicial (si lo hay)
    sys_msg: list[dict] = []
    resto = messages
    if messages and messages[0].get("role") == "system":
        sys_msg = [messages[0]]
        resto = messages[1:]

    # Preservar los ultimos que entren en el budget restante
    budget_restante = budget - total_tokens(sys_msg)
    # reservar tokens para el marcador
    marcador_placeholder = resumen_truncado(9999)
    budget_restante -= _tokens_mensaje(marcador_placeholder)

    ultimos: list[dict] = []
    for m in reversed(resto):
        t = _tokens_mensaje(m)
        if t > budget_restante:
            break
        ultimos.insert(0, m)
        budget_restante -= t

    # Si no entra ni un mensaje, preservar el ultimo (siempre) aunque exceda
    if not ultimos and resto:
        ultimos = [resto[-1]]

    n_omitidos = len(resto) - len(ultimos)
    if n_omitidos <= 0:
        # no habia nada que recortar realmente
        return messages

    return sys_msg + [resumen_truncado(n_omitidos)] + ultimos


def presupuesto_restante(messages: list[dict], budget: int) -> int:
    """Tokens libres en el budget (puede ser negativo si excede)."""
    return budget - total_tokens(messages)


if __name__ == "__main__":
    msgs = [
        {"role": "system", "content": "sos Einstein"},
        {"role": "user", "content": "hola"},
    ]
    print("estimar 'hola mundo':", estimar_tokens("hola mundo"))
    print("total:", total_tokens(msgs))
    print("recortar budget 1000:", recortar(msgs, 1000))
    print("resumen_truncado(5):", resumen_truncado(5))
