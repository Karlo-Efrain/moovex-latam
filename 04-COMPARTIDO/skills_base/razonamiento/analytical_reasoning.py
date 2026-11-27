"""Análisis integral — descompone problemas, compara variables, identifica patrones."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Descompón y analiza el siguiente problema. Devuelve JSON:
{{
  "subproblemas": ["..."],
  "variables": ["..."],
  "patrones": ["..."],
  "causas": ["..."],
  "consecuencias": ["..."],
  "conclusion": "..."
}}

Problema:
{texto}"""

def analizar(texto: str, contexto: str = None) -> dict:
    if not texto or not texto.strip():
        return {"ok": False, "error": "texto vacío"}
    prompt = PROMPT.format(texto=texto)
    if contexto:
        prompt = f"Contexto: {contexto}\n\n{prompt}"
    return llm_client.ask_json(prompt, system="Eres un analista experto. Responde SOLO JSON.")
