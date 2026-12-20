"""Seleccion + fallback con transformacion de modelo."""

import yaml
from pathlib import Path

from providers import PROVIDERS, chat, provider_configured

REG_PATH = Path(__file__).parent / "model_registry.yaml"
_REG = None


def registry():
    global _REG
    if _REG is None:
        with open(REG_PATH) as f:
            _REG = yaml.safe_load(f)
    return _REG


def fallback_order():
    return registry().get("fallback_order", ["deepseek", "groq", "openai"])


def model_ids_for(logical_model: str) -> dict:
    """{provider: real_model_id} para un modelo logico."""
    models = registry().get("models", {})
    return models.get(logical_model, {})


def pick_provider_for(logical_model: str) -> str:
    """Elige provider primario respetando la intencion del nombre del modelo."""
    mapping = model_ids_for(logical_model)
    if not mapping:
        return fallback_order()[0]

    m = logical_model.lower()
    preferred = None
    if m.startswith("deepseek"):
        preferred = "deepseek"
    elif m.startswith("gpt") or m.startswith("o1") or m.startswith("o3"):
        preferred = "openai"
    elif m.startswith("groq") or "/" in m:
        preferred = "groq"

    if preferred and preferred in mapping and provider_configured(preferred):
        return preferred

    for prov in fallback_order():
        if prov in mapping and provider_configured(prov):
            return prov
    return fallback_order()[0]


def execute(logical_model: str, body: dict, timeout: int = 60):
    """Ejecuta chat completions con fallback transformando model IDs.

    Devuelve (ok, status, data, trace) donde trace = lista de intentos.
    """
    mapping = model_ids_for(logical_model)
    order = [pick_provider_for(logical_model)]
    for prov in fallback_order():
        if prov not in order:
            order.append(prov)

    trace = []
    for prov in order:
        real_model = mapping.get(prov)
        if not real_model:
            trace.append({"provider": prov, "skipped": "no_mapping"})
            continue
        if not provider_configured(prov):
            trace.append({"provider": prov, "skipped": "no_key"})
            continue

        call_body = dict(body)
        call_body["model"] = real_model

        ok, status, data, err = chat(prov, call_body, timeout=timeout)
        trace.append({
            "provider": prov,
            "model": real_model,
            "ok": ok,
            "status": status,
            "err": err,
        })

        # exito
        if ok:
            return True, status, data, trace

        # 429 (rate limit) o 5xx -> probar siguiente
        if status == 429 or status >= 500:
            continue

        # 4xx que no sea 429 -> cortar (problema del request)
        return False, status, data, trace

    return False, 502, {"error": "all providers failed", "trace": trace}, trace
