"""Skill analyze_text — llama a Groq para analizar textos."""

import json
import os
import urllib.request

from brain.prompts import SYSTEM_PROMPT, ANALYZE_TEXT_PROMPT
from lib.inspection_proxy import inspect_prompt


def _groq_chat(model_cfg: dict, system_prompt: str, user_prompt: str) -> str:
    api_key = os.environ.get(model_cfg.get("api_key_env", "GROQ_API_KEY"), "")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY no está definida en el entorno")

    payload = {
        "model": model_cfg.get("model", "llama-3.3-70b-versatile"),
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": model_cfg.get("max_tokens", 2000),
        "temperature": 0.3,
    }
    req = urllib.request.Request(
        model_cfg["url"],
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=model_cfg.get("timeout_s", 60)) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError):
        return f"[Groq sin texto válido] {json.dumps(data)[:300]}"


def run(payload: dict, effective_config: dict) -> dict:
    text = (payload or {}).get("text", "").strip()
    if not text:
        return {"ok": False, "error": "payload.text vacío"}

    ok, motivo = inspect_prompt(text)
    if not ok:
        return {"ok": False, "skill": "analyze_text", "error": motivo}

    model_cfg = (effective_config.get("models") or {}).get("groq", {})
    skill_cfg = (effective_config.get("skills") or {}).get("analyze_text", {})
    model_cfg = {**model_cfg, **{k: skill_cfg[k] for k in ("max_tokens", "timeout_s") if k in skill_cfg}}

    user_prompt = ANALYZE_TEXT_PROMPT.format(text=text)

    try:
        answer = _groq_chat(model_cfg, SYSTEM_PROMPT, user_prompt)
        return {"ok": True, "skill": "analyze_text", "answer": answer}
    except Exception as e:
        return {"ok": False, "skill": "analyze_text", "error": str(e)}
