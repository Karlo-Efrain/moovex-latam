"""Formulación y contraste de hipótesis — formula, diseña pruebas, contrasta."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """A partir del siguiente texto, formula y contrasta hipótesis. Devuelve JSON:
{{
  "hipotesis": [{{"texto": "...", "supuestos": ["..."], "prueba": "..."}}],
  "evidencia_a_favor": ["..."],
  "evidencia_en_contra": ["..."],
  "veredicto": "aceptar|modificar|descartar",
  "razon": "..."
}}

Texto:
{texto}"""

def analizar(texto: str, contexto: str = None) -> dict:
    if not texto or not texto.strip():
        return {"ok": False, "error": "texto vacío"}
    prompt = PROMPT.format(texto=texto)
    if contexto:
        prompt = f"Contexto: {contexto}\n\n{prompt}"
    return llm_client.ask_json(prompt, system="Eres un científico riguroso. Responde SOLO JSON.")
