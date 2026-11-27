"""Skill verify_book — analiza un chunk con DeepSeek."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
sys.path.insert(0, "/home/opc/moovex-latam-v3/02-AGENTES/orbie")
import llm_client
from brain import prompts

SYSTEM = "Eres un editor experto. Responde SOLO JSON valido."

def analizar(payload):
    chunk = payload.get("chunk") or payload.get("content") or ""
    if not chunk.strip():
        return {"ok": False, "code": "E_BAD_REQUEST", "error": "chunk vacio"}
    prompt = prompts.VERIFY_BOOK_DEEP.format(chunk=chunk[:20000])
    r = llm_client.ask_json(prompt, system=SYSTEM)
    if not r["ok"]:
        return {"ok": False, "code": "E_LLM_ERROR", "error": r.get("error")}
    data = r["data"]
    return {"ok": True, "data": {
        "issues": data.get("issues", []),
        "summary": data.get("summary", ""),
        "quality_score": data.get("quality_score", 0.5),
        "provider": "deepseek",
    }}


def run(payload, config=None):
    """Wrapper para load_skill / orbie: run(payload, config) -> analizar(payload)."""
    return analizar(payload)
