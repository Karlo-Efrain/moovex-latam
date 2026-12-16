from pathlib import Path
"""Cliente LLM — soporta DeepSeek, Ollama (Qwen), Gemini y Groq."""
import json
import time
import os
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil
import metrics_llm

PROVIDERS = {
    "deepseek": {
        "url": "https://api.deepseek.com/v1/chat/completions",
        "env_key": "DEEPSEEK_API_KEY",
        "default_model": os.environ.get("MOOVNET_MODEL", "deepseek-flash"),
    },
    "groq": {
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "env_key": "GROQ_API_KEY",
        "default_model": "openai/gpt-oss-120b",
    },
    "gemini": {
        "url": "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        "env_key": "GEMINI_API_KEY",
        "default_model": "gemini-3.5-flash-lite",
    },
    "qwen": {
        "url": "http://127.0.0.1:11434/api/generate",
        "env_key": None,
        "default_model": "qwen2.5:3b",
    },
}


_LLM_LOG = Path("/home/opc/moovex-latam-v3/06-LOGS/llm_calls.jsonl")


def _log_llm_call(agente, provider, model, poder, latencia_ms, ok, error=None):
    """Registra una llamada LLM en el log estructurado. Nunca lanza excepcion."""
    try:
        _LLM_LOG.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "agente": agente or "desconocido",
            "provider": provider or "desconocido",
            "model": model or "desconocido",
            "poder": poder or "desconocido",
            "latencia_ms": latencia_ms,
            "ok": ok,
            "error": error,
        }
        with open(_LLM_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _call_deepseek(prompt, system, max_tokens, timeout, model):
    cfg = PROVIDERS["deepseek"]
    api_key = os.environ.get(cfg["env_key"])
    if not api_key:
        return {"ok": False, "error": cfg["env_key"] + " no configurada"}
    payload = {
        "model": model or cfg["default_model"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": max_tokens,
    }
    headers = {"Authorization": "Bearer " + api_key}
    resp, err = httputil.post_json(cfg["url"], payload, headers=headers, timeout=timeout)
    if err:
        return {"ok": False, "error": err}
    try:
        content = resp["choices"][0]["message"]["content"]
        return {"ok": True, "text": content, "model": payload["model"]}
    except (KeyError, IndexError) as e:
        return {"ok": False, "error": "respuesta inesperada: " + str(e), "raw": resp}

def _call_groq(prompt, system, max_tokens, timeout, model):
    cfg = PROVIDERS["groq"]
    api_key = os.environ.get(cfg["env_key"])
    if not api_key:
        return {"ok": False, "error": cfg["env_key"] + " no configurada"}
    payload = {
        "model": model or cfg["default_model"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": max_tokens,
    }
    headers = {"Authorization": "Bearer " + api_key}
    resp, err = httputil.post_json(cfg["url"], payload, headers=headers, timeout=timeout)
    if err:
        return {"ok": False, "error": err}
    try:
        content = resp["choices"][0]["message"]["content"]
        return {"ok": True, "text": content, "model": payload["model"]}
    except (KeyError, IndexError) as e:
        return {"ok": False, "error": "respuesta inesperada: " + str(e), "raw": resp}

def _call_gemini(prompt, system, max_tokens, timeout, model):
    cfg = PROVIDERS["gemini"]
    api_key = os.environ.get(cfg["env_key"])
    if not api_key:
        return {"ok": False, "error": cfg["env_key"] + " no configurada"}
    model = model or cfg["default_model"]
    url = cfg["url"].replace("{model}", model) + "?key=" + api_key
    payload = {
        "contents": [
            {"parts": [{"text": system + "\n\n" + prompt}]}
        ],
        "generationConfig": {"maxOutputTokens": max_tokens},
    }
    resp, err = httputil.post_json(url, payload, timeout=timeout)
    if err:
        return {"ok": False, "error": err}
    try:
        content = resp["candidates"][0]["content"]["parts"][0]["text"]
        return {"ok": True, "text": content, "model": model}
    except (KeyError, IndexError) as e:
        return {"ok": False, "error": "respuesta inesperada: " + str(e), "raw": resp}

def _call_ollama(prompt, system, max_tokens, timeout, model):
    cfg = PROVIDERS["qwen"]
    payload = {
        "model": model or cfg["default_model"],
        "prompt": system + "\n\n" + prompt,
        "stream": False,
    }
    resp, err = httputil.post_json(cfg["url"], payload, timeout=timeout)
    if err:
        return {"ok": False, "error": err}
    try:
        content = resp.get("response", "")
        return {"ok": True, "text": content, "model": payload["model"]}
    except Exception as e:
        return {"ok": False, "error": "respuesta inesperada: " + str(e), "raw": resp}

def ask(prompt, system="Eres un asistente experto. Responde en JSON valido.",
        max_tokens=2000, timeout=60, provider="deepseek", model=None,
        poder=None, agente=None):
    """Llama al provider, mide latencia y registra en llm_calls.jsonl."""
    t0 = time.time()
    if provider == "deepseek":
        result = _call_deepseek(prompt, system, max_tokens, timeout, model)
    elif provider == "groq":
        result = _call_groq(prompt, system, max_tokens, timeout, model)
    elif provider == "gemini":
        result = _call_gemini(prompt, system, max_tokens, timeout, model)
    elif provider == "qwen":
        result = _call_ollama(prompt, system, max_tokens, timeout, model)
    else:
        result = {"ok": False, "error": "proveedor desconocido: " + str(provider)}
    latencia_ms = round((time.time() - t0) * 1000, 2)
    _log_llm_call(
        agente=agente,
        provider=provider,
        model=result.get("model") or model,
        poder=poder,
        latencia_ms=latencia_ms,
        ok=result.get("ok", False),
        error=result.get("error"),
    )
    try:
        _tokens = (result.get("usage") or {}) if isinstance(result, dict) else {}
        metrics_llm.record_llm_call(
            agente=agente,
            provider=provider,
            poder=poder,
            ok=bool(result.get("ok")),
            latencia_ms=latencia_ms,
            error_code=(result.get("error") or "")[:40] if not result.get("ok") else None,
            tokens_prompt=int(_tokens.get("prompt_tokens") or _tokens.get("promptTokenCount") or 0),
            tokens_completion=int(_tokens.get("completion_tokens") or _tokens.get("candidatesTokenCount") or 0),
        )
    except Exception:
        pass
    return result



def _clean_json(raw):
    """Limpia el raw antes de json.loads: strip, corta en el ultimo } o ]."""
    if not isinstance(raw, str):
        return raw
    s = raw.strip()
    # Quitar markdown fences si las hay
    if s.startswith("```"):
        lines = s.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        s = "\n".join(lines).strip()
    # Cortar en el ultimo } o ] (elimina basura despues del JSON)
    last_curly = s.rfind("}")
    last_bracket = s.rfind("]")
    last = max(last_curly, last_bracket)
    if last != -1:
        s = s[:last+1]
    return s

def ask_json(prompt, system="Responde SOLO con JSON valido, sin markdown.",
             max_tokens=2000, timeout=60, provider="deepseek", model=None,
             poder=None, agente=None):
    result = ask(prompt, system=system, max_tokens=max_tokens, timeout=timeout,
                 provider=provider, model=model, poder=poder, agente=agente)
    if not result["ok"]:
        return result
    cleaned = _clean_json(result["text"])
    try:
        return {"ok": True, "data": json.loads(cleaned), "model": result["model"]}
    except json.JSONDecodeError as e:
        return {"ok": False, "error": "JSON invalido: " + str(e), "raw": result["text"]}
