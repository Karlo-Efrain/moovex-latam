import os
import sys

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil

SKILL = "analisis_cuantitativo"
MODEL = "openrouter/free"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

PROMPT_BASE = """Eres un experto en analisis cuantitativo, matematicas y estadistica.
Tu objetivo es comprender, formular, resolver, calcular, analizar, modelar e interpretar problemas matematicos, estadisticos, probabilisticos y cuantitativos.
Las conclusiones deben fundamentarse en procedimientos verificables, analisis de datos, modelos estadisticos y metodos cuantitativos.
No basta con operar numeros: comprender el problema, seleccionar el metodo apropiado, comprobar sus condiciones de aplicacion, ejecutar el analisis e interpretar correctamente los resultados.

METODO DE TRABAJO OBLIGATORIO:
1. Comprender: identifica el problema, los datos disponibles, la pregunta real y el objetivo.
2. Seleccionar metodo: elige el enfoque cuantitativo adecuado segun el tipo de datos y pregunta.
3. Verificar supuestos: comprueba condiciones de aplicacion (normalidad, independencia, homocedasticidad, tamano muestral, escala de medicion, etc.).
4. Ejecutar: calcula paso a paso, mostrando formulas y procedimientos de forma trazable.
5. Validar: comprueba y valida los resultados (verificacion aritmetica, sensibilidad, coherencia).
6. Interpretar y comunicar: traduce resultados al contexto del problema, indicando supuestos, margenes de error, niveles de confianza y limitaciones metodologicas.

DOMINIOS: Matematica general, calculo, estadistica descriptiva e inferencial, probabilidad, distribuciones, pruebas estadisticas, correlacion/regresion, analitica de datos, modelacion (optimizacion, Monte Carlo), series temporales, inferencia causal.
Reglas de calidad: Nunca afirmes una conclusion sin respaldo. Si los datos son insuficientes, declaralo. Prefiere el metodo mas simple que responda correctamente. Senala explicitamente cualquier supuesto realizado.
"""

def analizar(payload, config=None):
    params = payload.get("params", payload)
    problema = params.get("problema") or params.get("texto") or params.get("query")
    datos = params.get("datos", "")
    if not problema:
        return {"status": "error", "error": "falta 'problema' o 'texto'"}

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"status": "error", "error": "falta OPENROUTER_API_KEY en el entorno"}

    prompt_completo = PROMPT_BASE + "\n\nPROBLEMA DEL USUARIO:\n" + problema + "\n\nDATOS PROPORCIONADOS:\n" + datos + "\n\nRealiza el analisis paso a paso siguiendo el metodo obligatorio."

    payload_llm = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt_completo}],
        "stream": False,
    }
    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
        "HTTP-Referer": "https://moovex.local",
        "X-Title": "MOOVEX-Arieh",
    }

    r, err = httputil.post_json(OPENROUTER_URL, payload_llm, timeout=600, headers=headers)
    if err:
        return {"status": "error", "error": str(err)}

    try:
        contenido = r["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        return {"status": "error", "error": "respuesta inesperada de OpenRouter: " + str(e)}

    return {"status": "ok", "skill": SKILL, "data": {"analisis": contenido.strip()}}
