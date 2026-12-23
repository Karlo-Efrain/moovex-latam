# Piloto real de aprendizaje — DR-STRANGE

**Fecha:** 2026-12-23, ~22:35–22:36 UTC  
**request_id:** `pilot-drs14-slug-a2c3d0e8c1`  
**Tipo:** experimento pareado prospectivo, orden aleatorio, una réplica por condición  
**Estado:** los 8 pasos completados

## Pregunta e intervención

Pregunta factual, con verdad objetiva en el registro local:

> ¿Cuál es el slug exacto de la skill maestra del fundamento DRS-14? Responde únicamente con el slug, sin comillas, sin explicación y sin punto final.

Respuesta correcta según `DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json`:

`investment_decision_intelligence_orchestrator`

Intervención:

- **Tratamiento:** `consultar_llm` con `usar_herramientas=true`, herramienta `listar_skills`, sin caché.
- **Control:** misma pregunta, mismo modelo y parámetros, `usar_herramientas=false`, sin caché.
- **Orden:** aleatorizado con `secrets.choice`; esta ejecución hizo primero control y después tratamiento.

## Resultados reales

| Condición | Respuesta real | Acierto exacto | Tokens |
|---|---|---:|---:|
| Control sin herramientas | `drs-master-foundation-14` | 0 | 94 |
| Tratamiento con `listar_skills` | `investment_decision_intelligence_orchestrator` | 1 | 933 |

Tasa de acierto exacto: control 0; tratamiento 1. Diferencia observada = 1,0 en este par.

## Los 8 pasos y sus identificadores

1. **Tesis pre-registrada:** `TES-a50da59a97a4`  
   Antes de las respuestas. Incluyó alternativas, escenarios, supuestos, invalidación, métrica y confianza.
2. **Evidencia congelada:** `EVI-add5d95b2934`  
   Registro de la verdad objetiva con `fetched_at`, vigencia, limitaciones y hash SHA-256 verificable. Se congeló antes de ejecutar las dos condiciones.
3. **Ejecución real:** control `pilot-drs14-slug-a2c3d0e8c1-control`; tratamiento `pilot-drs14-slug-a2c3d0e8c1`.
4. **Seguimiento:** `SEG-9f0db08db081`; programado tras la intervención y cerrado como `atendido` al vencer.
5. **Resultado observado:** `RES-3c648e5985a9`; tratamiento=1, control=0.
6. **Evaluación causal:** `EV-f06e661eb753`; grado `cuasi_experimental`, contrafactual=0, efecto estimado=1.
7. **Revisión:** `validada`; `causal_claim_allowed=1`. Registrada como revisión humana bajo instrucción explícita del usuario para completar los 8 puntos. No es una revisión independiente.
8. **Lección gobernada:** `LEC-c012ffad0958`, título “Consultar listar_skills antes de responder el slug de DRS-14”; revisada como `aprobada_para_experimentacion`, no activa ni aplicada automáticamente.

## Lectura honesta

El piloto demuestra que el ciclo de memoria, evidencia, atribución causal y gobernanza funciona con una interacción real y una verdad objetiva. En esta única pregunta factual, habilitar `listar_skills` se asoció con acierto exacto y el control inventó un slug.

**No demuestra habilidad predictiva financiera, causalidad general ni superioridad estadística.** Es un piloto n=1, con una sola orden de aleatorización, varianza del modelo/proveedor y posible fallback como confounders. La lección fue aprobada únicamente para replicación experimental; no cambia skills, prompts, defaults del bot ni ejecución real.

La siguiente prueba necesaria es replicar con una muestra mayor de preguntas y condiciones pre-registradas antes de cambiar el comportamiento por defecto.
