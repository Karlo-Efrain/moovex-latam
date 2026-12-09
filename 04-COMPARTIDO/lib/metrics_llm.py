"""Metricas Prometheus para LLM calls - MOOVEX LATAM v3.

Modulo compartido. Cada agente lo importa y llama a record_llm_call()
desde llm_client.ask().

Degrada a no-op si prometheus_client no esta instalado.
"""
import os
import sys

# Intentar importar prometheus_client. Si falla, modo no-op.
try:
    from prometheus_client import Counter, Histogram, REGISTRY, generate_latest, CONTENT_TYPE_LATEST
    _HAS_PROM = True
except ImportError:
    _HAS_PROM = False


if _HAS_PROM:
    LLM_CALLS = Counter(
        "llm_calls_total",
        "Total de llamadas LLM",
        ["agente", "provider", "poder", "ok"],
    )
    LLM_ERRORS = Counter(
        "llm_errors_total",
        "Total de errores LLM",
        ["agente", "provider", "poder", "error_code"],
    )
    LLM_LATENCY = Histogram(
        "llm_latency_seconds",
        "Latencia de llamadas LLM en segundos",
        ["agente", "provider"],
        buckets=(0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 60.0),
    )
    LLM_TOKENS = Counter(
        "llm_tokens_total",
        "Tokens consumidos en llamadas LLM",
        ["agente", "provider", "tipo"],
    )


def record_llm_call(agente, provider, poder, ok, latencia_ms,
                    error_code=None, tokens_prompt=0, tokens_completion=0):
    """Registra una llamada LLM. Nunca lanza excepcion."""
    if not _HAS_PROM:
        return
    try:
        agente = agente or "desconocido"
        provider = provider or "desconocido"
        poder = poder or "desconocido"
        ok_str = "true" if ok else "false"
        LLM_CALLS.labels(agente=agente, provider=provider, poder=poder, ok=ok_str).inc()
        if ok:
            LLM_LATENCY.labels(agente=agente, provider=provider).observe(float(latencia_ms) / 1000.0)
        else:
            LLM_ERRORS.labels(agente=agente, provider=provider, poder=poder,
                              error_code=str(error_code or "unknown")).inc()
        if tokens_prompt:
            LLM_TOKENS.labels(agente=agente, provider=provider, tipo="prompt").inc(int(tokens_prompt))
        if tokens_completion:
            LLM_TOKENS.labels(agente=agente, provider=provider, tipo="completion").inc(int(tokens_completion))
    except Exception:
        pass


def get_metrics_text():
    """Devuelve el texto Prometheus (bytes) y el content-type."""
    if not _HAS_PROM:
        return b"# prometheus_client no instalado\n", "text/plain"
    try:
        return generate_latest(REGISTRY), CONTENT_TYPE_LATEST
    except Exception as e:
        return ("# error generando metricas: " + str(e) + "\n").encode(), "text/plain"
