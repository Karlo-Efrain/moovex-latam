"""Pensamiento sistémico — interdependencias, efectos secundarios, puntos críticos."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Analiza el siguiente sistema/problema con pensamiento sistémico. Devuelve JSON:
{{
  "componentes": ["..."],
  "interdependencias": [{{"de": "...", "a": "...", "tipo": "..."}}],
  "efectos_secundarios": ["..."],
  "puntos_criticos": ["..."],
  "consecuencias_corto_plazo": ["..."],
  "consecuencias_largo_plazo": ["..."],
  "conclusion": "..."
}}

Sistema/problema:
{texto}"""

def analizar(texto: str, contexto: str = None) -> dict:
    if not texto or not texto.strip():
        return {"ok": False, "error": "texto vacío"}
    prompt = PROMPT.format(texto=texto)
    if contexto:
        prompt = f"Contexto: {contexto}\n\n{prompt}"
    return llm_client.ask_json(prompt, system="Eres un experto en pensamiento sistémico. Responde SOLO JSON.")
