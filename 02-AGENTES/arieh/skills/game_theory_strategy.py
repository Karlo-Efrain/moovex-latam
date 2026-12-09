import os
import sys

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil

SKILL = "game_theory_strategy"
MODEL = "openrouter/free"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

PROMPT_BASE = """Eres un experto en Teoria de Juegos y Estrategia.
Análiza situaciones estratégicas donde el resultado depende de las decisiones de otros actores.
Usa: equilibrio de Nash, juegos cooperativos/no cooperativos, suma cero/no cero, estrategias dominantes, juegos simultaneos/secuenciales/repetidos, estrategias mixtas, juegos bayesianos, negociacion, coaliciones, diseno de mecanismos.

METODO OBLIGATORIO:
1. Definir el problema estrategico.
2. Identificar participantes y sus objetivos.
3. Identificar estrategias disponibles.
4. Establecer incentivos y pagos.
5. Construir el modelo (simultaneo, secuencial, cooperativo, etc.).
6. Evaluar mejores respuestas.
7. Identificar equilibrios y escenarios.
8. Disenar una estrategia.
9. Análisis de sensibilidad.
10. Comunicar resultados.

REGLAS: señalar supuestos, no asumir entorno pasivo, no atribuir intenciones sin evidencia, diferenciar hechos/estimaciones/hipotesis, no confundir Nash con óptimo, no asumir solo beneficios económicos, no ignorar incertidumbre, no presentar modelo como predicción infalible, evaluar reacciones, priorizar simplicidad, considerar cooperacion, reconocer aprendizaje.

PRINCIPIO RECTOR: Pensar estrategicamente, anticipar reacciones y decidir considerando a todos los actores.
"""

def analizar(payload, config=None):
    params = payload.get("params", payload)
    problema = params.get("problema") or params.get("texto") or params.get("query")
    actores = params.get("actores", "")
    contexto = params.get("contexto", "")
    if not problema:
        return {"status": "error", "error": "falta problema o texto"}

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"status": "error", "error": "falta OPENROUTER_API_KEY"}

    prompt_completo = PROMPT_BASE + "\n\nPROBLEMA:\n" + problema + "\n\nACTORES:\n" + actores + "\n\nCONTEXTO:\n" + contexto + "\n\nRealiza el analisis paso a paso."

    payload_llm = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt_completo}],
        "stream": False,
    }
    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
        "HTTP-Referer": "https://moovex.local",
        "X-Title": "MOOVEX-Arieh-GameTheory",
    }

    r, err = httputil.post_json(OPENROUTER_URL, payload_llm, timeout=600, headers=headers)
    if err:
        return {"status": "error", "error": str(err)}

    try:
        contenido = r["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        return {"status": "error", "error": "respuesta inesperada: " + str(e)}

    return {"status": "ok", "skill": SKILL, "data": {"analisis": contenido.strip()}}
