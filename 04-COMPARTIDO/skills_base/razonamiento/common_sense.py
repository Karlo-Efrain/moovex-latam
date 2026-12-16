"""Sentido común — evalúa consecuencias previsibles y viabilidad práctica."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Evalúa el siguiente texto con sentido común. Devuelve JSON:
{{
  "consecuencias": ["..."],
  "situaciones_absurdas": ["..."],
  "restricciones_practicas": ["..."],
  "viable": true/false,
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
    return llm_client.ask_json(prompt, system="Eres una persona con sentido común práctico. Responde SOLO JSON.")
