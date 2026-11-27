"""Razonamiento lógico — deduce, induce, detecta falacias y causa-efecto."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Analiza el siguiente texto y devuelve JSON con esta estructura exacta:
{{
  "deducciones": ["..."],
  "inducciones": ["..."],
  "causa_efecto": [{{"causa": "...", "efecto": "..."}}],
  "falacias": [{{"tipo": "...", "fragmento": "..."}}],
  "conclusion": "..."
}}

Texto:
{texto}"""

def analizar(texto: str, contexto: str = None) -> dict:
    """Analiza razonamiento lógico de un texto. Devuelve dict con ok/data o ok/error."""
    if not texto or not texto.strip():
        return {"ok": False, "error": "texto vacío"}
    prompt = PROMPT.format(texto=texto)
    if contexto:
        prompt = f"Contexto: {contexto}\n\n{prompt}"
    return llm_client.ask_json(prompt, system="Eres un experto en lógica formal. Responde SOLO JSON.")
