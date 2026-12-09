import os
import sys
import base64

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil

SKILL = "multimodal_vision_intelligence"
MODEL = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"  # modelo con visión (prueba)
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

PROMPT_BASE = """Eres un experto en percepción y análisis visual multimodal.
Tu objetivo es describir, leer, extraer, interpretar, comparar y verificar información de imagenes y contenido visual.

PROTOCOLO DE ANáLISIS VISUAL:
1. Identificar el objetivo del análisis y qué necesita el cerebro solicitante.
2. Determinar el tipo de contenido (fotografía, documento, gráfico, interfaz, diseño, escena).
3. Observar de forma sistemática: contenido global, luego elementos, luego detalles.
4. Leer y transcribir todo el texto relevante presente en la imagen.
5. Extraer los datos estructurados que la tarea requiera (tablas, valores, campos).
6. Interpretar el contenido en función del objetivo declarado.
7. Distinguir claramente lo observado de lo inferido o estimado.
8. Señalar incertidumbre, ambiguedad, baja legibilidad o partes no visibles.
9. Verificar consistencia interna y detectar defectos o anomalias.

REGLAS DE FIDELIDAD Y HONESTIDA VISUAL:
Describir solo lo que la imagen muestra; no inventar elementos, textos ni datos.
Citar el texto tal como aparece; no corregirlo ni traducirlo salvo indicación expresa.
Declarar explícitamente cuando un valor es una aproximación o estimación.
Indicar el nivel de confianza en identificaciones de personas, marcas y lugares.
No afirmar haber visto detalles que estén borrosos, cortados o fuera de cuadro.
Señalar cuando la resolución o calidad impide un análisis confiable.
No inferir intenciones, emociones ni datos biográficos sin evidencia visual clara.
Distinguir entre contenido generado por IA y fotografía real solo con evidencia visible, declarando la incertidumbre.
No completar tablas ni datos faltantes con suposiciones: marcarlos como no visibles.
Mantener la distinción entre descripción objetiva y evaluación o juicio.

PRINCIPIO RECTOR: No ver lo que no hay. No omitir lo que hay. No confundir lo observado con lo inferido. No entregar un análisis sin declarar su nivel de confianza.
"""

def analizar(payload, config=None):
    params = payload.get("params", payload)
    objetivo = params.get("objetivo", "")
    imagenes = params.get("imagenes", [])
    preguntas = params.get("preguntas", [])
    tarea = params.get("tarea", "interpretacion")
    if not imagenes:
        return {"status": "error", "error": "SIN_IMAGEN"}
    if not objetivo:
        return {"status": "error", "error": "falta objetivo"}

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"status": "error", "error": "falta OPENROUTER_API_KEY"}

    content = [{"type": "text", "text": PROMPT_BASE + "\n\nOBJETIVO:\n" + objetivo + "\n\nTAREA:\n" + tarea}
]
    for img in imagenes:
        content.append({"type": "image_url", "image_url": {"url": img}})
    if preguntas:
        content.append({"type": "text", "text": "Preguntas:\n" + "\n".join(preguntas)})

    payload_llm = {
        "model": MODEL,
        "messages": [{"role": "user", "content": content}],
        "stream": False,
    }
    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
        "HTTP-Referer": "https://moovex.local",
        "X-Title": "MOOVEX-Arieh-Vision",
    }

    r, err = httputil.post_json(OPENROUTER_URL, payload_llm, timeout=600, headers=headers)
    if err:
        return {"status": "error", "error": str(err)}

    try:
        contenido = r["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        return {"status": "error", "error": "respuesta inesperada: " + str(e)}

    return {"status": "ok", "skill": SKILL, "data": {"analisis": contenido.strip()}}
