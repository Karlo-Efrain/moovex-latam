"""Cliente de embeddings via OpenRouter (reutiliza OPENROUTER_API_KEY)."""
import os, json, urllib.request, urllib.error

DEFAULT_MODEL = "openai/text-embedding-3-small"
EMBEDDING_DIM = 1536

def embed_text(text: str, model: str = DEFAULT_MODEL) -> list:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY no configurada")
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/embeddings",
        data=json.dumps({"model": model, "input": text}).encode(),
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError("OpenRouter embeddings HTTP " + str(e.code) + ": " + body)
    vec = data["data"][0]["embedding"]
    if len(vec) != EMBEDDING_DIM:
        raise RuntimeError("Dimension inesperada: " + str(len(vec)))
    return vec
