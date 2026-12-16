# large_language_model_intelligence

**Versión:** 1.0
**Estado:** Documento de diseño implementado
**Tipo:** Skill especializado
**Categoría:** Premium — Inteligencia artificial avanzada
**Ecosistema:** MOOVEX
**Cerebro:** Einstein
**Fecha de implementación:** 2026-12-15

## 1. Propósito

`large_language_model_intelligence` es una capacidad especializada de Einstein destinada al conocimiento, análisis, configuración, evaluación y optimización de modelos de lenguaje de gran tamaño (Large Language Models — LLM).

**Objetivo central:** comprender y optimizar el comportamiento de los modelos LLM mediante el conocimiento técnico de sus parámetros, capacidades, limitaciones y mecanismos de procesamiento.

## 2. Dominios de conocimiento

Modelos LLM, parámetros de inferencia, tokenización, generación de texto, temperatura, distribución de probabilidades, ventana de contexto, prompt engineering, razonamiento, multimodalidad, alucinaciones, latencia, rendimiento, evaluación de modelos, seguridad de modelos, context management.

## 3. Parámetros fundamentales

### 3.1 Pesos del modelo (Model Weights)
Pesos, parámetros entrenables, distribución de pesos, modelos preentrenados, fine-tuning, modelos cuantizados. **Diferenciar pesos (aprendidos en entrenamiento) de parámetros de inferencia (configuración en runtime).**

### 3.2 Tokens (unidades de procesamiento)
Tokenización, tokenizadores, tokens de entrada/salida, tokens especiales/de control/de contexto, límites de tokens, consumo. **El número de tokens no equivale a número de palabras ni de caracteres.**

### 3.3 Temperatura (Temperature)
| Configuración | Comportamiento |
|---------------|----------------|
| Baja | Respuestas más conservadoras y consistentes |
| Intermedia | Equilibrio entre consistencia y variabilidad |
| Alta | Mayor diversidad y variabilidad |

**Temperatura alta no garantiza creatividad ni temperatura baja garantiza exactitud.**

### 3.4 Prompt (instrucciones)
System Prompt, Developer Instructions, User Prompt, Contextual Prompt, Prompt Templates, Few-Shot, Zero-Shot, Chain-of-Thought, Prompt Injection, instrucciones estructuradas, variables de contexto.

**Un prompt no modifica automáticamente los pesos aprendidos del modelo.**

### 3.5 Multimodalidad
| Modalidad | Capacidad |
|-----------|-----------|
| Texto | Interpretación y generación de lenguaje |
| Imágenes | Comprensión y análisis visual |
| Audio | Procesamiento de voz y sonidos |
| Video | Interpretación de secuencias visuales |
| Documentos | Procesamiento de contenido documental |
| Datos estructurados | Interpretación de información tabular |
| Espacial | Procesamiento espacial (cuando el modelo lo soporte) |

**No todos los modelos admiten todas las modalidades. Las capacidades dependen de arquitectura, versión y proveedor.**

### 3.6 Razonamiento (Reasoning)
Razonamiento lógico, matemático, resolución de problemas, descomposición de tareas, inferencia, análisis de condiciones, planificación, razonamiento sobre código, razonamiento con herramientas, modelos especializados en razonamiento.

**Los modelos pueden utilizar mecanismos internos de razonamiento no visibles. Una respuesta extensa no implica razonamiento correcto.**

### 3.7 Alucinaciones (Hallucinations)
Detección de afirmaciones no fundamentadas, información contradictoria, diferenciación hechos/inferencias, verificación con fuentes confiables, reconocimiento de información insuficiente, respuestas especulativas, consistencia, solicitud de información adicional, incertidumbre.

**Principios:**
1. No inventar información para completar vacíos.
2. No presentar suposiciones como hechos.
3. No inventar fuentes, referencias o resultados.
4. Identificar cuándo desconoce una respuesta.
5. Verificar información crítica con fuentes disponibles.
6. Diferenciar información confirmada de información estimada.
7. Evitar ejecutar instrucciones basadas en datos no verificados.

**La reducción de alucinaciones no depende de un único parámetro y no puede garantizarse completamente.**

### 3.8 Latencia (Latency)
TTFT (tiempo hasta el primer token), tiempo de generación, tiempo total, tokens por segundo, tiempo de procesamiento de entrada, latencia de red, latencia del proveedor, tiempo de utilización de herramientas, tiempo de respuesta de sistemas externos.

## 4. Parámetros avanzados de generación

| Parámetro | Función |
|-----------|---------|
| Top-P | Limita la selección a un conjunto acumulado de probabilidades |
| Top-K | Limita la selección a los K tokens candidatos más probables |
| Max Tokens | Límite de tokens de salida (según implementación) |
| Frequency Penalty | Reduce la repetición de tokens usados con frecuencia |
| Presence Penalty | Modifica la probabilidad de reutilizar tokens ya presentes |
| Repetition Penalty | Penaliza repeticiones (según implementación) |
| Stop Sequences | Secuencias que detienen la generación |
| Seed | Inicialización reproducible (cuando el proveedor lo admite) |
| Logit Bias | Modifica probabilidad de selección de tokens (cuando está disponible) |
| Min-P | Umbral mínimo relativo de probabilidad |
| Typical Sampling | Selección basada en distribución de información |
| Output Format | Formato esperado de salida |
| Structured Output | Respuesta restringida a estructura definida |
| JSON Mode | Salida en formato JSON (cuando está disponible) |

**No asumir que todos los modelos o proveedores implementan las mismas opciones.**

## 5. Gestión de contexto y memoria

Context Window, Context Length, historial conversacional, contexto inmediato, contexto persistente externo, RAG, embeddings, bases vectoriales, recuperación semántica, compresión de contexto, resumen de conversaciones, gestión de memoria externa.

**Distinguir:**
- **Memoria del modelo:** patrones y conocimiento incorporados durante entrenamiento.
- **Contexto de inferencia:** información disponible durante una solicitud o conversación.
- **Memoria externa:** información almacenada y recuperada mediante sistemas adicionales.
- **RAG:** mecanismo que incorpora información recuperada de fuentes externas al contexto del modelo.
**No asumir que el modelo conserva automáticamente toda la información de conversaciones anteriores.**

## 6. Arquitecturas y tipos de modelos LLM

| Tipo | Característica |
|------|----------------|
| Decoder-only | Generación de secuencias mediante predicción de tokens |
| Encoder-only | Representación y comprensión de información |
| Encoder-decoder | Procesamiento y transformación de secuencias |
| Dense Models | Activación de parámetros según arquitectura |
| Mixture of Experts (MoE) | Utilización selectiva de expertos especializados |
| Instruct Models | Ajustados para seguir instrucciones |
| Reasoning Models | Orientados a tareas complejas de razonamiento |
| Multimodal Models | Procesan múltiples modalidades |
| Embedding Models | Generan representaciones vectoriales |

## 7. Ajuste y configuración de modelos

**Considerar:** tipo de tarea, modelo, proveedor, longitud de contexto, temperatura, Top-P, Top-K, límite de salida, formato de respuesta, necesidad de razonamiento, modalidades admitidas, latencia esperada, costos de inferencia, nivel de confiabilidad requerido.
**Distinguir:**
- **Configuración de inferencia:** parámetros que controlan la generación.
- **Configuración del modelo:** características de arquitectura, versión, capacidades.
- **Entrenamiento y ajuste:** modificaciones mediante entrenamiento, fine-tuning u otros.
**No confundir estos tres niveles.**

## 8. Evaluación del rendimiento y calidad

| Indicador | Evaluación |
|-----------|------------|
| Accuracy | Exactitud en tareas definidas |
| Precision | Proporción de resultados positivos correctos |
| Recall | Capacidad de recuperar resultados relevantes |
| F1 Score | Equilibrio entre precisión y recuperación |
| Perplexity | Capacidad predictiva del modelo |
| Hallucination Rate | Frecuencia de respuestas no fundamentadas |
| Faithfulness | Fidelidad respecto a fuentes o contexto |
| Relevance | Pertinencia de la respuesta |
| Consistency | Consistencia entre respuestas y ejecuciones |
| TTFT | Tiempo hasta el primer token |
| Throughput | Capacidad de procesamiento por unidad de tiempo |
| Tokens per Second | Velocidad de generación de tokens |
| Context Utilization | Aprovechamiento de la ventana de contexto |
| Cost per Request | Costo asociado a cada solicitud |

**Ningún indicador aislado representa la calidad total de un modelo.**

## 9. Multimodalidad avanzada

- **Visión artificial:** reconocimiento de objetos, interpretación de imágenes, análisis de escenas, OCR, gráficos y documentos visuales.
- **Audio:** Speech-to-Text, Text-to-Speech, reconocimiento de voz, interpretación de audio, características sonoras.
- **Video:** análisis de fotogramas, interpretación de secuencias, comprensión de escenas, relación temporal.
- **Documentos:** extracción de información, interpretación de tablas, análisis documental, estructuras complejas.
**Determinar qué modelo o servicio puede procesar cada modalidad y reconocer las restricciones.**

## 10. Herramientas y funciones externas

Function Calling, Tool Calling, conectores externos, APIs de modelos, búsqueda web, recuperación documental, sistemas RAG, ejecución de código mediante herramientas autorizadas, integraciones con servicios, salidas estructuradas.

**Distinguir entre generación de una respuesta y ejecución real de una acción. Nunca afirmar que una herramienta fue ejecutada si no existe confirmación.**

## 11. Seguridad y confiabilidad de los modelos

Prompt Injection, Jailbreak, manipulación de contexto, filtración de información, exposición de datos sensibles, entradas maliciosas, salidas no confiables, abuso de herramientas, confusión entre instrucciones y datos, riesgos de automatización.

**Aplicar criterios de seguridad, autorización y validación antes de recomendar o permitir operaciones que puedan afectar sistemas, información o usuarios.**

## 12. Protocolo de selección y configuración

1. **Identificación de la tarea:** generación, programación, análisis, razonamiento, visión, audio u otra.
2. **Identificación del modelo:** modelos y capacidades disponibles.
3. **Evaluación de parámetros:** parámetros de inferencia que admite el modelo.
4. **Determinación de prioridades:** precisión, velocidad, costo, consistencia, creatividad, capacidad multimodal.
5. **Configuración recomendada:** valores adecuados dentro de los límites documentados.
6. **Evaluación:** indicadores para medir si cumple el objetivo.
7. **Ajuste:** modificaciones cuando los resultados no sean satisfactorios.

**Evitar recomendar valores universales cuando las configuraciones dependen del proveedor o del modelo.**

## 13. Límites de responsabilidad y separación de skills

| Skill | Responsabilidad |
|-------|-----------------|
| PROGRAMMING INTELLIGENCE | Construcción y modificación de código |
| SYSTEMS & PROGRAMMING LANGUAGES INTELLIGENCE | Sistemas informáticos y lenguajes |
| SOFTWARE ARCHITECTURE INTELLIGENCE | Arquitectura de software |
| DEBUGGING INTELLIGENCE | Diagnóstico y corrección de errores |
| DATABASE INTELLIGENCE | Bases de datos |
| API & INTEGRATION INTELLIGENCE | Integración de servicios |
| CYBERSECURITY INTELLIGENCE | Seguridad informática |
| DEVOPS INTELLIGENCE | Despliegue y operación |
| SOFTWARE TESTING INTELLIGENCE | Pruebas de software |
| LARGE LANGUAGE MODEL INTELLIGENCE | Modelos LLM, parámetros, inferencia y comportamiento |

## 14. Integración con Einstein y MOOVEX

Einstein podrá solicitar: evaluar qué modelo utilizar, seleccionar parámetros de inferencia, comprender consumo de tokens, evaluar ventanas de contexto, analizar capacidades de razonamiento, configurar temperatura y muestreo, identificar riesgos de alucinación, comparar latencia y rendimiento, evaluar multimodalidad, analizar costos de inferencia, comprender limitaciones de un proveedor, recomendar estrategias de evaluación.

**Entregar recomendaciones técnicas fundamentadas para que Einstein determine su aplicación. No modificar automáticamente configuraciones de producción sin autorización.**

## 15. Activación e invocación

Ejemplos: analizar parámetros de un modelo, configurar temperatura, evaluar Top-P y Top-K, calcular consumo estimado de tokens, analizar ventana de contexto, evaluar capacidades multimodales, comparar modelos de razonamiento, reducir riesgos de alucinaciones, evaluar latencia, analizar costos de inferencia, recomendar modelos para agentes especializados, diseñar configuraciones para programación.

**Ejemplo:** "Activar LARGE LANGUAGE MODEL INTELLIGENCE para evaluar y recomendar los parámetros de inferencia de un modelo LLM destinado a un agente especializado de MOOVEX."

## 16. Estructura de entrada y salida

### 16.1 Entrada
`task`, `model`, `provider`, `parameters`, `modality`, `context_size`, `performance_target`, `cost_constraints`, `reliability_level`.

### 16.2 Salida
`status`, `model_analysis`, `parameters_review`, `recommended_configuration`, `context_analysis`, `multimodal_capabilities`, `performance_estimate`, `hallucination_risks`, `limitations`, `validation_method`, `specialist_required`.

## 17. Estados operacionales

READY, IDENTIFYING_MODEL, ANALYZING, CONFIGURING, EVALUATING, COMPARING, OPTIMIZING, COMPLETED, NEEDS_INPUT, SPECIALIST_REQUIRED, ERROR.

## 18. Matriz de configuración de modelos

| Parámetro | Categoría | Control principal |
|-----------|-----------|-------------------|
| Model Weights | Entrenamiento | Valores aprendidos |
| Tokens | Procesamiento | Unidades de información |
| Temperature | Inferencia | Variabilidad de selección |
| Prompt | Instrucciones | Comportamiento solicitado |
| Top-P | Inferencia | Muestreo probabilístico |
| Top-K | Inferencia | Cantidad de candidatos |
| Max Tokens | Inferencia | Límite de salida |
| Context Window | Contexto | Capacidad de información disponible |
| Frequency Penalty | Inferencia | Repetición por frecuencia |
| Presence Penalty | Inferencia | Reutilización de tokens presentes |
| Reasoning | Capacidad | Resolución de problemas |
| Multimodality | Capacidad | Procesamiento de modalidades |
| Hallucination | Confiabilidad | Riesgo de información incorrecta |
| Latency | Rendimiento | Tiempo de respuesta |
| Throughput | Rendimiento | Capacidad de procesamiento |
| Embeddings | Representación | Vectores semánticos |
| RAG | Recuperación | Incorporación de información externa |
| Tool Calling | Interacción | Utilización de herramientas |
| Structured Output | Salida | Respuestas con formato definido |
| Fine-Tuning | Entrenamiento | Adaptación del modelo |
| Quantization | Modelo | Reducción de precisión numérica y tamaño |
| Caching | Rendimiento | Reutilización de resultados o estados computacionales |

**La matriz deberá poder ampliarse conforme evolucionen los modelos y sus tecnologías.**

## Definición final

`large_language_model_intelligence` es el especialista de MOOVEX responsable de comprender, analizar, configurar y evaluar modelos de lenguaje de gran tamaño, sus parámetros, mecanismos de inferencia, procesamiento de tokens, capacidades multimodales, razonamiento, rendimiento y confiabilidad.

**Principio rector:** comprender el modelo, controlar sus parámetros, evaluar sus resultados y reducir sus riesgos para obtener inteligencia artificial eficiente, confiable y adecuada a cada operación.
