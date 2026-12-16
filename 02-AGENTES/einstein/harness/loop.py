"""Loop ReAct de Einstein.

Objetivo -> LLM piensa -> llama herramientas -> observa -> repite.
max_iter desde config.yaml (15). Usa llm.py, tools.py, context.py, guardrails.py.

API publica:
  ejecutar(objetivo, max_iter=None) -> dict
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from harness import context, llm, tools
from harness.guardrails import sanitizar

BASE = Path(__file__).resolve().parent.parent
AUDIT_PATH = BASE / "logs" / "audit.jsonl"


def _cargar_config() -> dict:
    try:
        import yaml  # type: ignore
        return yaml.safe_load((BASE / "config.yaml").read_text(encoding="utf-8")) or {}
    except Exception:
        return {}


def _system_prompt() -> str:
    return (
        "Sos Einstein, un agente autonomo del ecosistema Moovex.\n"
        "\n"
        "Reglas:\n"
        "- Trabajas en /home/opc/moovex-latam-v3/ (BASE del repo). Las rutas de los\n"
        "  poderes son relativas a esa raiz (ej: \"02-AGENTES/einstein/config.yaml\").\n"
        "- Tenes 18 herramientas (function calling). Usalas para cumplir el objetivo.\n"
        "- Los guardrails pueden bloquear o pedir confirmacion. Si un poder devuelve\n"
        "  requiere_confirmacion=True, informa al usuario y NO reintentes.\n"
        "- No inventes resultados de herramientas. Si una falla, lee el error y decidi.\n"
        "- Responde en espanol, conciso. Cuando termines, deci \"OBJETIVO COMPLETADO\"."
    )


def _audit(iteracion: int, tool_calls: list, usage: dict, latencia_ms: int) -> None:
    registro = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "iteracion": iteracion,
        "n_tool_calls": len(tool_calls or []),
        "tools": [tc.get("function", {}).get("name", "") for tc in (tool_calls or [])],
        "usage": usage,
        "latencia_ms": latencia_ms,
        "actor": "harness",
    }
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with AUDIT_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")


def _construir_mensajes(objetivo: str) -> list[dict]:
    return [
        {"role": "system", "content": _system_prompt()},
        {"role": "user", "content": objetivo},
    ]


def _procesar_tool_calls(tool_calls: list, historial: list[dict]) -> list[dict]:
    """Ejecuta cada tool_call via tools.ejecutar y agrega tool messages al historial."""
    for tc in tool_calls:
        tc_id = tc.get("id", "")
        fn = tc.get("function", {})
        nombre = fn.get("name", "")
        raw_args = fn.get("arguments", "") or "{}"
        try:
            args = json.loads(raw_args) if isinstance(raw_args, str) else raw_args
        except json.JSONDecodeError:
            args = {}
        if not isinstance(args, dict):
            args = {}
        try:
            r = tools.ejecutar(nombre, args)
        except Exception as e:
            r = {"ok": False, "error": f"excepcion en tools.ejecutar: {e}",
                 "decision": "bloquear"}
        # el resultado se serializa y sanitiza para el LLM
        contenido = json.dumps(r, ensure_ascii=False)
        contenido = sanitizar(contenido)
        historial.append({
            "role": "tool",
            "tool_call_id": tc_id,
            "content": contenido,
        })
    return historial


def ejecutar(objetivo: str, max_iter: int | None = None) -> dict:
    """Ejecuta el loop ReAct para cumplir un objetivo.

    Returns OK:
      {"ok": True, "resultado": "...", "iteraciones": N, "motivo": "texto_final",
       "historial": [...], "usage_total": {...}}
    Returns error:
      {"ok": False, "error": "...", "iteraciones": N, "motivo": "max_iter"|"llm_error",
       "historial": [...]}
    """
    cfg = _cargar_config()
    if max_iter is None:
        max_iter = int(cfg.get("harness", {}).get("max_iter", 15))
    budget = int(cfg.get("harness", {}).get("token_budget", 100000))
    schemas = tools.listar_schemas()

    historial = _construir_mensajes(objetivo)
    usage_total = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

    for i in range(max_iter):
        # recortar historial segun budget
        mensajes = context.recortar(historial, budget)
        res = llm.chat(mensajes, tools=schemas)
        if not res.get("ok"):
            return {
                "ok": False,
                "error": res.get("error", "llm error"),
                "iteraciones": i + 1,
                "motivo": "llm_error",
                "historial": historial,
            }
        for k in ("prompt_tokens", "completion_tokens", "total_tokens"):
            usage_total[k] += int(res.get("usage", {}).get(k, 0))

        content = res.get("content", "")
        tool_calls = res.get("tool_calls") or []
        latencia = int(res.get("latencia_ms", 0))

        if tool_calls:
            historial.append({
                "role": "assistant",
                "content": content,
                "tool_calls": tool_calls,
            })
            historial = _procesar_tool_calls(tool_calls, historial)
            _audit(i + 1, tool_calls, res.get("usage", {}), latencia)
            continue

        # sin tool_calls -> respuesta final
        historial.append({"role": "assistant", "content": content})
        _audit(i + 1, [], res.get("usage", {}), latencia)
        return {
            "ok": True,
            "resultado": content,
            "iteraciones": i + 1,
            "motivo": "texto_final",
            "historial": historial,
            "usage_total": usage_total,
        }

    return {
        "ok": False,
        "error": f"max_iter alcanzado ({max_iter})",
        "iteraciones": max_iter,
        "motivo": "max_iter",
        "historial": historial,
        "usage_total": usage_total,
    }


if __name__ == "__main__":
    r = ejecutar("Decile 'hola' al usuario y nada mas", max_iter=2)
    print("ok:", r["ok"], "motivo:", r["motivo"], "iteraciones:", r["iteraciones"])
    print("resultado:", r.get("resultado", r.get("error")))
