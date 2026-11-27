"""investment_intelligence — Análisis de inversión para A.R.I.E.H.

Valuación, riesgo, mercados, portafolio, cumplimiento.
"""
import json
import urllib.request

SYSTEM = (
    "Eres un analista de inversiones. Evalúa el activo o portafolio "
    "considerando: valuación (PER, P/B, DCF si aplica), riesgo "
    "(volatilidad, drawdown, beta), diversificación, liquidez, y "
    "cumplimiento normativo. Da una recomendación clara (comprar/mantener/vender) "
    "con justificación. Sé conciso y profesional."
)


def analizar(payload, config):
    """Recibe un payload con 'prompt' y devuelve el análisis."""
    prompt = payload.get("prompt", "")
    if not prompt:
        return {"ok": False, "code": "E_BAD_REQUEST", "error": "prompt vacío"}

    max_tokens = config.get("max_tokens", 2000)
    timeout = config.get("timeout_s", 60)

    cfg = config.get("models", {}).get("ollama", {})
    if not cfg:
        return {"ok": False, "code": "E_NO_MODEL", "error": "modelo no configurado"}

    body = json.dumps({
        "model": cfg["model"],
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt},
        ],
        "stream": False,
        "options": {"num_predict": max_tokens},
    }).encode()

    req = urllib.request.Request(
        cfg["url"], data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read())
        text = data["message"]["content"]
        return {"ok": True, "data": {"text": text, "skill": "investment_intelligence"}}
    except Exception as e:
        return {"ok": False, "code": "E_LLM_FAIL", "error": str(e)}
