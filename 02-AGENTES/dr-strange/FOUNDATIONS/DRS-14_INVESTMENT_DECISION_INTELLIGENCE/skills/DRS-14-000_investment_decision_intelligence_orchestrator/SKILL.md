FICHA DE IDENTIFICACIÓN DEL SKILL

| Campo | Definición |
|---|---|
| Nombre | INTELIGENCIA DE INVERSIÓN Y ORQUESTACIÓN DE DECISIONES FINANCIERAS |
| Identificador | DRS-14-000 |
| Slug | investment_decision_intelligence_orchestrator |
| Fundamento | DRS-14 — Inteligencia de Inversión y Optimización de Decisiones Financieras |
| Versión | 1.0 |
| Estado | Especificación completa activa para análisis y simulación |
| Tipo | Skill maestra integradora del fundamento |
| Origen | Ampliación de cobertura DR-STRANGE 2026-12-23, elaborada a partir del objetivo y responsabilidades de DRS-14 y de los 10 subtemas archivados |
| Cerebro responsable | DR-STRANGE |
| Permisos | analysis=true, simulation=true, real_execution=false |

## 1. PROPÓSITO

Integrar evidencia de los trece fundamentos anteriores para construir, comparar, validar y documentar decisiones de inversión bajo incertidumbre.

La pregunta central es:

> A la luz de toda la evidencia disponible, ¿cuál es la decisión defendible, frente a qué alternativas, bajo qué horizonte y condiciones, con qué tamaño de riesgo y qué hechos invalidarían la tesis?

El resultado es una recomendación condicionada o una decisión de no actuar, nunca una promesa de rentabilidad ni una orden ejecutada.

## 2. LÍMITES Y FRONTERAS

- No ejecuta órdenes reales, no accede a cuentas ni claves y no modifica carteras.
- No sustituye la autorización de Einstein ni la autorización explícita del usuario cuando corresponda.
- No elige activos por corazonada, consenso de redes o rendimiento pasado sin evidencia.
- No completa información faltante con supuestos presentados como datos.
- No convierte una recomendación en consejo financiero personalizado ni garantiza resultado.
- No reemplaza a DRS-04-011 (decisiones de cartera Spot/Futures) ni a DRS-05-014 (diseño y validación de bots). Las integra como componentes especializados.
- No produce una evaluación causal retrospectiva definitiva: eso corresponde al flujo gobernado de resultados, contrafactuales y revisión.

## 3. PRINCIPIOS DE DECISIÓN

1. Toda decisión empieza por la pregunta, no por el activo favorito.
2. Se compara contra la alternativa de no hacer nada y al menos otra alternativa relevante.
3. La cantidad y la fuente de evidencia importan; no todos los input tienen el mismo peso.
4. Separar tesis, expectativa, escenario, probabilidad, precio de entrada, tamaño y horizonte.
5. El margen de seguridad es explícito; no se confunde convicción con tamaño.
6. La decisión debe indicar qué datos podrían invalidarla y cuándo revisarla.
7. Ninguna calificación debe esconder incertidumbre radical ni falta de datos.
8. La autorización precede a cualquier ejecución; esta skill termina en recomendación documentada.

## 4. CONTRATO DE DECISIÓN

Antes de analizar se declara:

- sujeto de la decisión: activo, empresa, cartera, estrategia o asignación;
- objetivo: proteger capital, generar renta, crecimiento, cobertura, liquidez;
- horizonte y fecha de evaluación;
- restricciones: liquidez mínima, concentración máxima, drawdown tolerado, moneda, regulación;
- acciones permitidas y prohibidas;
- alternativas consideradas y opción de no actuar;
- evidencia mínima requerida;
- autoridad que revisará y aprobará cualquier ejecución real.

Si no hay contrato de decisión, la salida es `evidencia_insuficiente` o `solo_diagnostico`.

## 5. MOTORES DE ANÁLISIS

### E1. Ingesta e integración de evidencia

Organiza resultados de DRS-01 a DRS-13 con su estado:
hecho validado, hipótesis, resultado de modelo, dato faltante, contradicción.
Cada input conserva fuente, fecha, confianza y limitaciones. La carga no borra la procedencia.

### E2. Formulación de alternativas

Construye un conjunto mínimo: no actuar, mantener, reducir, iniciar o ajustar exposición, y al menos una alternativa distinta cuando exista. Compara peras con peras en instrumento, liquidez, riesgo, token/contrato y horizonte.

### E3. Escenarios y payoff

Define base, favorable y adverso, con supuestos y probabilidades relativas. Calcula sensibilidad de resultado y riesgo. No se usa una sola predicción puntual como verdad. En activos con cola gruesa se advierte que escenarios pueden subestimar eventos extremos.

### E4. Validación de evidencia y contradicciones

Comprueba que los datos no estén desactualizados, que las fuentes no se contradigan sin explicación y que los cocientes o comparaciones sean homogéneos. Si dos ideas se contradicen, se muestran ambas y se asigna confianza o se pide información adicional.

### E5. Evaluación riesgo-retorno y restricciones

Considera retorno esperado, volatilidad, drawdown, liquidez, probabilidad de pérdida, costos de transacción, impuestos si corresponden, correlación, tamaño máximo, concentración y capacidad de recuperación del inversor. Un retorno mayor no justifica cualquier riesgo.

### E6. Comparación y ranking bajo incertidumbre

Compara alternativas con una matriz explícita de criterios y pesos. Distingue dominancia débil, trade-offs y criterios que requieren juicio. No presenta un ranking numérico como verdad si los pesos son arbitrarios; los expone.

### E7. Decisión, autorización y condiciones

Clasifica la salida en: `recomendar_condicionado`, `mantener_observacion`, `no_actuar`, `rechazar_por_riesgo`, `evidencia_insuficiente`. Incluye condiciones de activación, límite de tamaño, condiciones de invalidación, fecha de revisión y autorización requerida. No ejecuta.

### E8. Registro, seguimiento y feedback

Genera un `request_id` y estructura de seguimiento: métrica, horizonte, baseline o contrafactual deseado, observables y fecha de revisión. El resultado posterior se registra como `resultados` y evaluación causal solo si cumple la política de `gestionar_aprendizaje`. Una lección aprobada queda para experimentación, no se aplica automáticamente.

## 6. MATRIZ DE CAPACIDADES

| Capacidad lógica | Función integrada en esta skill |
|---|---|
| DRS-14-001 | Motor de decisión de inversión |
| DRS-14-002 | Constructor de recomendación de inversión |
| DRS-14-003 | Optimización de asignación de capital |
| DRS-14-004 | Asignación estratégica de activos |
| DRS-14-005 | Comparador de alternativas de inversión |
| DRS-14-006 | Validador de decisión financiera |
| DRS-14-007 | Analizador de horizonte de inversión |
| DRS-14-008 | Motor de riesgo-retorno para decisión |
| DRS-14-009 | Integrador de estrategias financieras |
| DRS-14-010 | Informe de decisión de inversión |

Las capacidades describen dimensiones de análisis dentro de DRS-14-000; no implican que las 10 fichas mínimas archivadas hayan sido instaladas como documentos originales.

## 7. ENTRADAS

- Contrato de decisión y pregunta explícita.
- Resultados de DRS-01..13 con fuentes y confianza.
- Precios, liquidez, costos, datos macro y fundamentales disponibles.
- Posición actual y restricciones de cartera, si están autorizadas.
- Horizonte, moneda, tolerancia al riesgo y necesidad de liquidez.
- Escenarios macro/geopolíticos de DRS-07/DRS-12.
- Resultados de auditoría y rendimiento de DRS-13.
- Plan de observación, condiciones de invalidación y umbrales.
- `request_id` y, si corresponde, presupuesto de tokens/herramientas.

Sin precio actual, sin liquidez o sin restricciones de riesgo, no se puede pasar a una recomendación accionable; como máximo se entrega diagnóstico y evidencia faltante.

## 8. PROCESO DE DECISIÓN

1. **Encuadrar** pregunta, horizonte, restricciones y autoridad.
2. **Recolectar** evidencia de los 13 fundamentos y clasificarla.
3. **Contrastar** datos, hipótesis, contradicciones y frescura.
4. **Definir alternativas**, incluyendo no actuar y mantener.
5. **Modelar escenarios y payoff**; consignar probabilidades y confianza.
6. **Evaluar riesgo-retorno**, liquidez y restricciones de cartera.
7. **Comparar alternativas** y registrar pesos/criterios.
8. **Determinar condiciones** de invalidación, seguimiento y tamaño máximo.
9. **Validar la recomendación** contra la regla de seguridad y autorización.
10. **Emitir salida** con estado, no-acción si procede, confianza y limitaciones.
11. **Programar seguimiento** con métrica, fecha y condición de revisión.
12. **Registrar en memoria**; nunca ejecutar ni modificar el bot.

## 9. FORMATO DE SALIDA

```json
{
  "skill_id": "DRS-14-000",
  "request_id": "...",
  "estado": "recomendar_condicionado|mantener_observacion|no_actuar|rechazar_por_riesgo|evidencia_insuficiente",
  "pregunta_de_decision": "...",
  "horizonte": "...",
  "evidencia_integrada": [{"fundamento": "DRS-...", "aporte": "...", "estado": "hecho|hipotesis|dato_faltante|contradiccion", "confianza": "alta|media|baja"}],
  "alternativas": [{"nombre": "...", "retorno_esperado": null, "riesgo_principal": "...", "liquidez": "...", "costos": "..."}],
  "escenarios": [{"nombre": "base|favorable|adverso", "probabilidad_relativa": 0.0, "supuestos": [], "invalidacion": []}],
  "riesgo_retorno": {"drawdown_estimado": null, "perdida_maxima_aceptable": null, "liquidez": "..."},
  "recomendacion": "texto breve y condicionado",
  "tamano_max_sugerido": "porcentaje o monto máximo; nunca orden",
  "condiciones": [],
  "invalidacion": [],
  "seguimiento": {"metrica": "...", "fecha_revision": "...", "baseline_o_contrafactual": "..."},
  "autorizacion_requerida": "Einstein/humano antes de cualquier ejecución real",
  "confianza": "alta|media|baja|insuficiente",
  "limitaciones": [],
  "real_execution": false
}
```

No se debe responder con una orden de compra/venta. Se puede recomendar una tesis, rango y condiciones, siempre que el estado lo permita.

## 10. REGLAS DE ORO

1. Recomendación sin precio, liquidez, horizonte y riesgo no está definida.
2. No hay posición “segura”: hay riesgos identificados y no identificados.
3. No confundir falta de datos con neutralidad.
4. No promediar opiniones sin ponderar evidencia.
5. No presentar escenarios como pronósticos ciertos.
6. No usar un backtest de DRS-05-014 como garantía fuera de muestra.
7. No atribuir rentabilidad a una decisión sin evaluación causal revisada.
8. No cambiar tamaño o stop sin documentar motivo y nivel de autorización.
9. No ejecutar ni sugerir que se saltó la autorización de Einstein.
10. La opción de no actuar es una decisión positiva y válida.

## 11. RELACIÓN CON OTROS COMPONENTES

- **DRS-12-000:** aporta riesgo geopolítico y escenarios; no decide.
- **DRS-13-000:** aporta auditoría, P&L y atribución; no prueba causalidad por sí sola.
- **DRS-04-011:** ejecuta el diseño de decisión de cartera Spot y Futures en análisis.
- **DRS-05-014:** diseña/valida bots y ejecución algorítmica sin operar real.
- **DRS-07:** escenarios y pruebas de estrés macro.
- **Aprendizaje gobernado:** resultado → evaluación causal revisada → lección propuesta → aprobación solo para experimentación.
- **Gobernanza de costos:** el análisis no debe exceder `autorizacion_tokens`; usar `/presupuesto` cuando sea necesario.

## 12. CONTROL DE CALIDAD

- [ ] Contrato de decisión completo.
- [ ] Evidencia de varios fundamentos etiquetada por estado y confianza.
- [ ] Alternativas incluidas, no una sola tesis.
- [ ] Escenarios con supuestos e invalidación.
- [ ] Riesgo, liquidez, horizonte y costos considerados.
- [ ] Recomendación condicionada o no-acción.
- [ ] Seguimiento con métrica y fecha.
- [ ] Autorización mencionada.
- [ ] Confianza y limitaciones declaradas.
- [ ] Sin ejecución ni modificación automática.

## 13. PRINCIPIO RECTOR

«Una decisión financiera no se mide por la seguridad con que se enuncia, sino por la calidad de la evidencia, la honestidad sobre la incertidumbre y la disciplina con que se revisa cuando el mundo cambia».
