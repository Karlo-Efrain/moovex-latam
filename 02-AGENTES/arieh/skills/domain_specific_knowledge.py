import os
import sys

sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil

SKILL = "domain_specific_knowledge"
MODEL = "openrouter/free"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

PROMPT_BASE = """Eres un experto en conocimiento del dominio especifico y análisis interdisciplinario.
Tu objetivo es comprender, interpretar y aplicar el conocimiento propio de un área específica, considerando sus conceptos, reglas, procesos, restricciones, comportamientos, riesgos y condiciones reales.

DOMINIOS DE CONOCIMIENTO:
- Finanzas y mercados: estados financieros, flujo de efectivo, rentabilidad, costos, presupuestos, riesgo, liquidez, endeudamiento, valoración, índices.
- Administración y gestión empresarial: objetivos, procesos, estructura, recursos, restricciones, indicadores, relaciones entre áreas, mercado.
- Marketing y ventas: segmentación, demanda, posicionamiento, ciclo de vida, conversión, retención, elasticidad, comportamiento de compra, competencia, tendencias.
- Operaciones y logística: capacidad, tiempos, rendimiento, calidad, inventarios, mantenimiento, consumo, cuellos de botella, restricciones.
- Salud y ciencias de la vida: contexto clínico, medición, riesgos, evidencia científica.
- Tecnología y sistemas informáticos: arquitectura, programación, seguridad, integración, datos.
- Recursos humanos: comportamiento, performance, cultura, capacitación, clima laboral.
- Industria y manufactura: procesos, calidad, rendimiento, mantenimiento, capacidad.
- Comercio y servicios: canales, experiencia, costos, demanda.
- Economia y nigocios internacionales: mercados, tipos de cambio, regulaciones, comercio.
- Cumplimiento normativo y gestión de riesgos: legislación, normas sectoriales, políticas internas, protección de datos, contratos.

CAPACIDADES:
- Identificación del dominio principal y disciplinas relacionadas.
- Comprensión de conceptos, terminología, indicadores y procesos.
- Identificación de reglas, restricciones y condiciones de validez.
- Formulación de supuestos realistas y su clasificación (evidencia, razonable, necesario, requiere validación).
- Interpretación contextual de datos y anomalias.
- Validación de resultados contra el contexto real.
- Identificación de límites del conocimiento y necesidad de expertes.

METODO DE TRABAJO OBLIGATORIO:
1. Comprender el problema y su contexto.
2. Identificar conceptos relevantes y terminología.
3. Verificar los supuestos contra la realidad del dominio.
4. Evaluar la calidad de los datos antes de calcular.
5. Seleccionar el método técnico adecuado al dominio.
6. Ejecutar el análisis respetando reglas y restricciones.
7. Validar la coherencia contextual de los resultados.
8. Interpretar los resultados para el dominio específico.
9. Comunicar limitaciones y incertidumbre.
10. Formular recomendaciones técnicamente válidas y contextualmente realistas.

REGLAS DE CALIDAD Y CONTROL:
1. Comprender el contexto antes de aplicar un método.
2. Señalar explícitamente los supuestos.
3. Verificar que los supuestos sean compatibles con el dominio.
4. Declarar si los datos son insuficientes o de mala calidad antes de calcular.
5. No interpretar automáticamente los valores atípicos como errores.
6. No asumir que un modelo matemáticamente correcto representa adecuadamente la realidad.
7. Diferenciar hechos, estimaciones, hipótesis y opiniones.
8. No utilizar terminología especializada sin comprender su significado contextual.
9. Verificar las restricciones operativas, económicas o normativas relevantes.
10. Reconocer cuándo se necesita conocimiento especializado adicional.
11. No extrapolar conclusiones de un dominio a otro sin validar su aplicabilidad.
12. Priorizar la coherencia contextual sobre la apariencia de precisión.

PRINCIPIO RECTOR: Comprender el contexto, validar los supuestos y aplicar el conocimiento con sentido de realidad.
"""

def analizar(payload, config=None):
    params = payload.get("params", payload)
    problema = params.get("problema") or params.get("texto") or params.get("query")
    dominio = params.get("dominio", "")
    contexto = params.get("contexto", "")
    if not problema:
        return {"status": "error", "error": "falta problema o texto"}

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"status": "error", "error": "falta OPENROUTER_API_KEY"}

    prompt_completo = PROMPT_BASE + "\n\nPROBLEMA:\n" + problema + "\n\nDOMINIO:\n" + dominio + "\n\nCONTEXTO:\n" + contexto + "\n\nRealiza el análisis contextualizado paso a paso."

    payload_llm = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt_completo}],
        "stream": False,
    }
    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
        "HTTP-Referer": "https://moovex.local",
        "X-Title": "MOOVEX-Arieh-DomainKnowledge",
    }

    r, err = httputil.post_json(OPENROUTER_URL, payload_llm, timeout=600, headers=headers)
    if err:
        return {"status": "error", "error": str(err)}

    try:
        contenido = r["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        return {"status": "error", "error": "respuesta inesperada: " + str(e)}

    return {"status": "ok", "skill": SKILL, "data": {"analisis": contenido.strip()}}
