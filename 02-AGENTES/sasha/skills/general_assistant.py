"""Skill general_assistant — llama a Gemini con proxy de inspección."""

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


def run(payload: dict, effective_config: dict) -> dict:
    prompt = (payload or {}).get("prompt", "").strip()
    if not prompt:
        return {"ok": False, "error": "payload.prompt vacío"}

    # Proxy de inspección: bloquea datos sensibles antes de Gemini
    ok, motivo = inspect_prompt(prompt)
    if not ok:
        return {"ok": False, "skill": "general_assistant", "error": motivo}

    model_cfg = (effective_config.get("models") or {}).get("gemini", {})
    skill_cfg = (effective_config.get("skills") or {}).get("general_assistant", {})
    model_cfg = {**model_cfg, **{k: skill_cfg[k] for k in ("max_tokens", "timeout_s") if k in skill_cfg}}

    user_prompt = GENERAL_ASSISTANT_PROMPT.format(prompt=prompt)

    try:
        answer = _gemini_chat(model_cfg, SYSTEM_PROMPT, user_prompt)
        return {"ok": True, "skill": "general_assistant", "answer": answer}
    except Exception as e:
        return {"ok": False, "skill": "general_assistant", "error": str(e)}
