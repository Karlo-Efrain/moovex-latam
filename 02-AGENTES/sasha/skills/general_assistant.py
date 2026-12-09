"""Skill general_assistant — llama a Gemini con proxy de inspección."""

import sys as _sys
_sys.path.insert(0, '/home/opc/moovex-latam-v3/02-AGENTES/sasha')

def _get_memoria():
    try:
        from memoria.poder_embeddings import PoderEmbeddings
        return PoderEmbeddings('sasha')
    except Exception as e:
        print(f"[memoria] no disponible: {e}", flush=True)
        return None


import json
import os
import urllib.request

from brain.prompts import SYSTEM_PROMPT, GENERAL_ASSISTANT_PROMPT
from lib.inspection_proxy import inspect_prompt


def _gemini_chat(model_cfg: dict, system_prompt: str, user_prompt: str) -> str:
    api_key = os.environ.get(model_cfg.get("api_key_env", "GEMINI_API_KEY"), "")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY no está definida en el entorno")

    url = model_cfg["url"] + f"?key={api_key}"
    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": {"maxOutputTokens": model_cfg.get("max_tokens", 2000)},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=model_cfg.get("timeout_s", 60)) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (KeyError, IndexError):
        return f"[Gemini sin texto válido] {json.dumps(data)[:300]}"


def _needs_web(prompt: str) -> bool:
    """Heuristica: detecta si el prompt pide info externa/actual."""
    import re as _re
    low = prompt.lower()
    # Preguntas de fecha: usar inyeccion, no búsqueda
    if any(k in low for k in [
        "que dia es", "qué dia es", "que día es", "qué día es",
        "que fecha es", "qué fecha es", "fecha de hoy", "dia de hoy", "día de hoy",
    ]):
        return False
    # Patrones regex: precio, clima, deportes, cripto
    patterns = [
        r"\bprecio\s+(de|del|actual)", r"\bcotizaci[oó]n\b", r"\bcu[aá]nto\s+(cuesta|vale|est[aá])\b",
        r"\bclima\s+(en|de)\b", r"\btiempo\s+(en|de)\s+\w+", r"\bpron[oó]stico\b",
        r"\bqui[eé]n\s+gan[oó]\b", r"\bresultado\s+(de|del)\b", r"\bmarcador\b",
        r"\b(btc|eth|sol|bnb)\b.*\b(precio|cotiza|vale)\b",
        r"\bbitcoin\b.*\b(precio|cotiza|vale)\b",
    ]
    if any(_re.search(p, low) for p in patterns):
        return True
    keywords = [
        "hoy", "ahora", "ultima hora", "noticias", "novedad", "reciente",
        "busca", "investiga", "que paso", "cuando", "precio actual",
        "clima", "tiempo", "cotizacion", "en vivo", "en tiempo real",
        "actual", "ultimas", "tendencia", "que novedad",
    ]
    low = prompt.lower()
    if any(k in low for k in keywords):
        return True
    if _re.search(r"\b(202[5-9]|2030)\b", prompt):
        return True
    return False


def _load_poder_web():
    import importlib.util, os
    here = os.path.dirname(os.path.abspath(__file__))
    poder_path = os.path.join(os.path.dirname(here), "poderes", "poder_busqueda_web.py")
    spec = importlib.util.spec_from_file_location("poder_busqueda_web", poder_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



FALLBACK_MODELS = ["gemini-3.5-flash-lite", "gemini-3.6-flash", "gemini-3.5-flash"]


def _gemini_chat_with_fallback(model_cfg: dict, system_prompt: str, user_prompt: str) -> str:
    """Prueba los modelos en orden. Solo cae al siguiente si es 503/429/unavailable."""
    import json as _json, urllib.request as _ur, urllib.error as _ue
    last_err = None
    for i, model_id in enumerate(FALLBACK_MODELS):
        cfg = dict(model_cfg)
        cfg["model"] = model_id
        cfg["url"] = ("https://generativelanguage.googleapis.com/v1beta/models/"
                      + model_id + ":generateContent")
        try:
            return _gemini_chat(cfg, system_prompt, user_prompt)
        except Exception as e:
            last_err = e
            err_str = str(e).lower()
            transient = ("503" in err_str or "429" in err_str
                         or "high demand" in err_str or "unavailable" in err_str
                         or "overloaded" in err_str)
            if transient and i < len(FALLBACK_MODELS) - 1:
                continue
            raise
    raise RuntimeError("Todos los modelos fallaron. Ultimo error: " + str(last_err))


def run(payload: dict, effective_config: dict) -> dict:
    from datetime import datetime

    prompt = (payload or {}).get("prompt", "").strip()
    if not prompt:
        return {"ok": False, "error": "payload.prompt vacio"}

    ok, motivo = inspect_prompt(prompt)
    if not ok:
        return {"ok": False, "skill": "general_assistant", "error": motivo}

    model_cfg = (effective_config.get("models") or {}).get("gemini", {})
    skill_cfg = (effective_config.get("skills") or {}).get("general_assistant", {})
    model_cfg = {**model_cfg, **{k: skill_cfg[k] for k in ("max_tokens", "timeout_s") if k in skill_cfg}}

    _now = datetime.now()
    _dias = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
    _meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio",
              "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    today = (f"{_dias[_now.weekday()]}, {_now.day} de {_meses[_now.month-1]} "
             f"de {_now.year} ({_now.strftime('%Y-%m-%d')})")
    sys_prompt = (f"{SYSTEM_PROMPT}\n\nFecha actual (calculada por el sistema, "
                  f"NO la recalcules): {today}. "
                  f"Si te preguntan que dia es hoy, responde EXACTAMENTE: {today}.")

    web_context = ""
    web_used = False
    if _needs_web(prompt):
        try:
            poder = _load_poder_web()
            web = poder.run({
                "query": prompt,
                "max_results": 5,
                "fetch_top_k": 2,
                "engines": ["duckduckgo"],
            }, effective_config)
            if web.get("status") == "ok":
                ctx = []
                for r in web["data"]["results"][:3]:
                    snip = r.get("snippet") or (r.get("text", "")[:500])
                    ctx.append(f"- {r.get('title', '')} ({r.get('url', '')}): {snip}")
                web_context = "\n\nContexto web reciente (con fuentes):\n" + "\n".join(ctx)
                if web["data"].get("warnings"):
                    web_context += "\nAdvertencias: " + "; ".join(web["data"]["warnings"])
                web_used = True
        except Exception:
            web_context = ""

    if web_context:
        sys_prompt += (
            "\n\nINSTRUCCION OBLIGATORIA: El usuario pregunta sobre informacion "
            "externa/actual. DEBES usar el 'Contexto web reciente' de arriba para "
            "responder con datos concretos y citar las fuentes (URLs). "
            "NO rechaces la pregunta por no ser de tu dominio operativo. "
            "Si el contexto no cubre la pregunta, dilo, pero primero intenta responder."
        )

    user_prompt = GENERAL_ASSISTANT_PROMPT.format(prompt=prompt)

    # --- Fase 6B: remember() automático ---
    memoria = _get_memoria()
    if memoria:
        try:
            prompt_lower = prompt.strip().lower()

            # 1. Prefijo explícito: "recuerda que X"
            if prompt_lower.startswith("recuerda que "):
                texto = prompt.strip()[len("recuerda que "):].strip()
                if texto:
                    mid = memoria.remember(texto, {"tipo": "explicito", "fecha": "2026-12-04"})
                    print(f"[REMEMBER] guardado id={mid} texto={texto!r}", flush=True)
                    return {"ok": True, "skill": "general_assistant",
                            "answer": f"Guardado: {texto}", "web_used": False}

            # 2. Keyword sin pregunta: contiene "recuerda" y NO termina en "?"
            elif ("recuerda" in prompt_lower
                  and not prompt.strip().endswith("?")
                  and not prompt_lower.startswith("¿")):
                mid = memoria.remember(prompt.strip(), {"tipo": "auto", "fecha": "2026-12-04"})
                print(f"[REMEMBER] guardado id={mid} (auto)", flush=True)
                return {"ok": True, "skill": "general_assistant",
                        "answer": f"Guardado: {prompt.strip()}", "web_used": False}
        except Exception as e:
            print(f"[REMEMBER] fallo: {e}", flush=True)

    # --- Fase 5b: recall() antes de Gemini ---
    if memoria:
        try:
            recuerdos = memoria.recall(prompt, limit=5, threshold=0.3)
            if recuerdos:
                contexto_mem = "\n\nRecuerdos relevantes:\n" + "\n".join(
                    "- " + r["content"] for r in recuerdos
                )
                sys_prompt += contexto_mem
        except Exception as e:
            print(f"[memoria] recall fallo: {e}", flush=True)


    try:
        answer = _gemini_chat_with_fallback(model_cfg, sys_prompt + web_context, user_prompt)
        return {"ok": True, "skill": "general_assistant", "answer": answer, "web_used": web_used}
    except Exception as e:
        return {"ok": False, "skill": "general_assistant", "error": str(e)}