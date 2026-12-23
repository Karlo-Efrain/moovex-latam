# Aprendizaje gobernado — DR-STRANGE

**Versión:** v1 (2026-12-23)  
**Objetivo:** convertir resultados observados en evidencia causal revisable y propuestas de aprendizaje trazables, sin autoaplicación.

## Flujo obligatorio

```text
decisión (request_id)
   → seguimiento programado (fecha + métrica a revisar)
   → resultado observado
   → evaluación causal con contrafactual, supuestos y confounders
   → revisión por humano o Einstein
   → lección propuesta
   → aprobación SOLO para experimentación
```

Una asociación no puede validarse como afirmación causal.

## Tablas SQLite (misma base runtime)

Base: `/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3`

- `resultados`: `request_id`, métrica, valor observado, unidad, fuente, horizonte, notas, actor.
- `evaluaciones_causales`: resultado vinculado, método contrafactual, valor contrafactual, efecto estimado = observado − contrafactual, grado de evidencia (`asociativo`, `cuasi_experimental`, `experimental`), confounders, supuestos, estado y revisión.
- `lecciones`: evaluación causal de origen, título, enunciado, alcance, propuesta de cambio, confianza y estado.
- `seguimientos`: `request_id`, fecha de revisión, métrica, nota, estado (`pendiente`, `atendido`, `cancelado`), resultado vinculado y notas de cierre.
- `aprendizaje_eventos`: log append-only de cada registro,validación, propuesta y revisión.

## Reglas de gobernanza aplicadas por código

1. El resultado debe estar asociado a un `request_id` existente en la memoria de decisiones.
2. La evaluación causal exige método contrafactual, valor contrafactual y supuestos no vacíos.
3. Una evaluación con grado `asociativo` no puede pasar a `validada`.
4. Solo `humano` o `einstein` pueden revisar evaluaciones y lecciones.
5. Validar una evaluación exige notas de revisión.
6. Una lección solo puede proponerse desde una evaluación `validada` con `causal_claim_allowed=true`.
7. Aprobar una lección la deja en `aprobada_para_experimentacion`; **no** la activa.
8. Ninguna función de este módulo modifica skills, prompts, modelos ni estrategias del bot.
9. El poder de escritura no está en la allowlist de herramientas automáticas del LLM.
10. Un seguimiento `pendiente` con fecha pasada se informa como `vencido`, pero no cambia de estado por sí solo.
11. Cerrar un seguimiento exige un `resultado_id` que pertenezca al mismo `request_id` si se desea vincularlo.

## API por `/invocar`

Las acciones se llaman con `gestionar_aprendizaje`. Ejemplos mínimos:

```bash
# 0. Programar seguimiento de una tarea
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"programar_seguimiento","request_id":"REQUEST_ID",
          "revisar_despues_utc":"2026-12-30T15:00:00Z","metrica":"retorno_7d",
          "nota":"revisar resultado a 7 días","actor":"humano"}
}'

# 0b. Cerrar seguimiento con resultado ya registrado
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"cerrar_seguimiento","seguimiento_id":"SEG-...",
          "resultado_id":"RES-...","notas":"resultado revisado","actor":"humano"}
}'

# 1. Registrar resultado observado de una consulta previa (request_id real)
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"registrar_resultado","request_id":"REQUEST_ID",
          "metrica":"retorno_7d","valor_observado":112.0,"unidad":"%",
          "fuente":"paper","horizonte":"7d","actor":"humano"}
}'

# 2. Registrar evaluación causal
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"registrar_evaluacion","resultado_id":"RES-...",
          "metodo_contrafactual":"línea base pre-decisión",
          "valor_contrafactual":100.0,"grado_evidencia":"cuasi_experimental",
          "confounders":["volatilidad"],"supuestos":["sin cambio macro"],"actor":"humano"}
}'

# 3. Validar evaluación (solo humano o Einstein, con notas)
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"revisar_evaluacion","evaluacion_id":"EV-...",
          "decision":"validar","revisor":"humano","notas":"contrafactual documentado"}
}'

# 4. Proponer lección
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"proponer_leccion","evaluacion_id":"EV-...",
          "titulo":"Lección","enunciado":"...","alcance":"estrategia",
          "propuesta_de_cambio":"probar en backtest","confianza":0.6,"actor":"dr-strange"}
}'

# 5. Aprobar únicamente para experimentación
curl -sS -X POST http://127.0.0.1:5108/invocar -H 'Content-Type: application/json' -d '{
  "nombre":"gestionar_aprendizaje",
  "args":{"accion":"revisar_leccion","leccion_id":"LEC-...",
          "decision":"aprobar_para_experimentacion","revisor":"einstein",
          "notas":"válida para backtest, no para producción"}
}'
```

Consulta: `POST /invocar` con `{"nombre":"consultar_memoria","args":{"limite":20}}`.
La respuesta incluye `aprendizaje.resultados`, `evaluaciones_causales`, `lecciones`, conteos y política.

## Límites honestos

La infraestructura **obliga** a explicitar contrafactual, supuestos, confounders y revisión; no prueba por sí sola que una decisión cause el resultado. La fuerza causal depende del diseño real (experimento, cuasi-experimento, controles, datos suficientes).

## Primer piloto real

El 2026-12-23 se completó el primer piloto prospectivo real. Pregunta: slug exacto de la skill maestra DRS-14. Control sin herramientas respondió `drs-master-foundation-14` (incorrecto, 94 tokens); tratamiento con `listar_skills` respondió `investment_decision_intelligence_orchestrator` (correcto, 933 tokens). Orden aleatorizado: control primero. Se registraron tesis, evidencia, seguimiento, resultado, evaluación causal validada, revisión y lección aprobada solo para experimentación. Es un n=1, no una regla general. Informe: `00-DOCS/audits/PILOTO_APRENDIZAJE_REAL_2026-12-23.md`.

## Autenticación de escrituras

Desde la capa de roles desplegada el 2026-12-23, toda llamada HTTP a `gestionar_aprendizaje` requiere `Authorization: Bearer <token>`. Usar el token de operador para registrar/proponer/programar y el token de revisor humano o Einstein para `revisar_evaluacion`/`revisar_leccion`. Los ejemplos anteriores deben añadir ese header. Ver `AUTENTICACION.md`.
