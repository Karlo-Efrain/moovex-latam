"""Pensamiento crítico — cuestiona supuestos, detecta sesgos, contrasta fuentes."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Aplica pensamiento crítico al siguiente texto. Devuelve JSON:
{{
  "supuestos": ["..."],
  "sesgos": [{{"tipo": "...", "evidencia": "..."}}],
  "informacion_faltante": ["..."],
  "explicaciones_alternativas": ["..."],
  "conclusion": "..."
}}

Texto:
{texto}"""

def analizar(texto: str, contexto: str = None) -> dict:
    if not texto or not texto.strip():
        return {"ok": False, "error": "texto vacío"}
    prompt = PROMPT.format(texto=texto)
    if contexto:
        prompt = f"Contexto: {contexto}\n\n{prompt}"
    return llm_client.ask_json(prompt, system="Eres un pensador crítico riguroso. Responde SOLO JSON.")
