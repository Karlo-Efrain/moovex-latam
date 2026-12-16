"""Razonamiento prospectivo — anticipa escenarios, tendencias, riesgos futuros."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import llm_client

PROMPT = """Proyecta escenarios futuros a partir del siguiente texto. Devuelve JSON:
{{
  "escenarios": [{{"nombre": "...", "probabilidad": "alta|media|baja", "descripcion": "..."}}],
  "tendencias": ["..."],
  "riesgos": ["..."],
  "oportunidades": ["..."],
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
    return llm_client.ask_json(prompt, system="Eres un analista prospectivo. Responde SOLO JSON.")
