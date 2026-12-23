# Manual de uso — DR-STRANGE

> El catálogo vigente es el `README.md` de la raíz: 24 poderes (9 base + `historico_activos` + 14 conectores en `poderes/datos/`).

## Arranque

```
systemctl start moovex-dr-strange     # :5108
curl http://127.0.0.1:5108/health
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Identidad |
| GET | `/health` | Estado |
| GET | `/health/detalle` | Chequeo profundo |
| GET | `/poderes` | Poderes registrados |
| GET | `/metrics` | Fundamentos, skills, logs |
| POST | `/invocar` | `{"nombre": "...", "args": {...}}` |
| POST | `/task` | Envelope MOOVNET (`task.request`) — delegación |
| POST | `/objetivo` | `{"objetivo": "..."}` — objetivo textual |

## Poderes

### `listar_fundamentos`
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_fundamentos","args":{}}'
```

### `estado_fundamento`
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"estado_fundamento","args":{"fundamento_id":"DRS-07"}}'
```

### `listar_skills`
```bash
# todos
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_skills","args":{}}'
# por fundamento (DRS-99 -> E_NOT_FOUND)
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_skills","args":{"fundamento_id":"DRS-08"}}'
```

### `consultar_investigacion` (solo lectura)
```bash
# índice compacto de hipótesis
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_investigacion","args":{}}'

# búsqueda o filtros opcionales
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_investigacion","args":{"q":"ventanas"}}'
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_investigacion","args":{"estado":"partially_refuted"}}'

# ficha completa con evidencia
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_investigacion","args":{"id":"H-BTC-VENTANAS-HORARIAS-001"}}'
```
Devuelve `id`, título, resumen, estado epistémico, evidencia y restricciones de uso.
Siempre incluye `es_hecho_validado: false`; no modifica `RESEARCH`, no ejecuta skills y nunca
convierte una hipótesis en regla o señal. Filtros: `id`, `q`, `estado`, `propietario`, `tipo`.

### `consultar_memoria` (memoria de decisiones v1, solo lectura)
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_memoria","args":{"limite":20}}'
# filtrar por tipo o por request_id
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_memoria","args":{"tipo":"ejecutar_skill","limite":10}}'
```
Devuelve totales de decisiones, errores, tokens registrados, últimas decisiones y snapshots del bot paper.
Se alimenta automáticamente al llamar `consultar_llm` o `ejecutar_skill`. Cada respuesta incluye `request_id` para trazabilidad.
La memoria vive en `/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3` y no se versiona en el repositorio.
No es aprendizaje automático ni evaluación causal: es un registro de memoria de decisiones v1.

### `gestionar_aprendizaje` (aprendizaje gobernado, escritura controlada)
No está entre las herramientas automáticas del LLM. Se llama por `/invocar` con `accion`:
`registrar_resultado`, `registrar_evaluacion`, `revisar_evaluacion`, `proponer_leccion`, `revisar_leccion`, `programar_seguimiento`, `cerrar_seguimiento`, `registrar_tesis`, `congelar_evidencia`, `registrar_incidente`, `cerrar_incidente`, `registrar_mandato`, `revocar_mandato`.
Una asociación no se valida como causal; una evaluación debe tener contrafactual, supuestos y notas de revisión.
Una lección aprobada queda `aprobada_para_experimentacion` y **no se aplica** a skills, prompts ni bot. Un seguimiento vencido se informa como vencido y no se cierra solo.
Ejemplo completo y esquema: `docs/APRENDIZAJE_GOBERNADO.md`.

### `consultar_llm` (motor Gemini)
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_llm","args":{"pregunta":"Que es el VaR?"}}'
```
Opciones: `usar_cache` (default `true`, cache 24h en `data/llm_cache/`),
`sistema` (sobrescribe el prompt de `prompts/system_dr_strange.txt`).

Además acepta `usar_herramientas=true` para activar tool-calling de solo lectura (máximo 4 rondas). Las herramientas permitidas son: `consultar_investigacion`, `listar_skills`, `listar_fundamentos`, `estado_fundamento`, `historico_activos`, `datos_binance`, `datos_coingecko`, `datos_treasury` y `datos_sec`. `/objetivo`, `/task` y `ejecutar_skill` (por defecto `usar_herramientas=true`) las activan automáticamente. Las llamadas con herramientas no usan caché y devuelven `herramientas_usadas`, `rondas_llm` y `usage_total`. Sin la bandera, el flujo directo no cambia.

Respuesta:
```json
{"status":"ok","data":{"respuesta":"...","proveedor":"gemini",
 "modelo":"gemini-3.5-flash-lite","usage":{...},"latencia_ms":1200,
 "real_execution":false,"cache":false}}
```

## Reglas

- Gobernanza: **Einstein** es la autoridad superior.
- `real_execution: false` — solo análisis y simulación.
- Las credenciales viven en `/etc/moovex-dr-strange.env` (no en el cerebro).
- Cada invocación se registra en `logs/` (audit trail).

## Delegación (MOOVNET)

Newton delega con `POST /task` (envelope `task.request`):

```bash
curl -X POST localhost:5108/task -H 'Content-Type: application/json' -d '{
  "id": "t1", "from": "newton", "to": "dr-strange",
  "type": "task.request",
  "payload": {"objetivo": "analiza el oro"}
}'
```

Respuesta: `{"ok":true,"status":"ok","resultado":"...","proveedor":"gemini",...}`.

`POST /objetivo` acepta `{"objetivo": "..."}` (+ `max_iter` opcional) y usa el
mismo motor. Ambos ejecutan solo análisis (`real_execution: false`).

## Gobernanza de costos

Antes de una consulta costosa: `POST /presupuesto` con `objetivo` y `herramientas`. Luego llame `/objetivo` o `/invocar` con `autorizacion_tokens` y la lista `herramientas`. `/metrics` muestra `costos.hoy`. No hay truncamiento de texto: si no cabe otra ronda con tools pero sí la final, se sintetiza sin tools. Detalle en `docs/COSTOS.md`.

## Memoria estructurada

`registrar_tesis` + `congelar_evidencia` + `programar_seguimiento` forman el expediente de una decisión. `/objetivo`/`/task` aceptan `request_id` para usar el mismo identificador. `consultar_memoria` incluye `memoria_estructurada`. Detalle: `docs/MEMORIA_ESTRUCTURADA.md`.

## Alertas operativas

`curl -sS http://127.0.0.1:5108/alertas?estado=abierta` devuelve alertas automaticas. El scheduler revisa cada 5 min y resuelve las obsoletas. Detalle: `docs/ALERTAS.md`.

### Autenticación para escritura

Toda llamada a `gestionar_aprendizaje` por `/invocar` requiere header `Authorization: Bearer <token>`. Registro/propuesta/seguimiento con token de operador; revisión con token humano o Einstein. Ver `docs/AUTENTICACION.md`.

## Costos monetarios

`curl -sS http://127.0.0.1:5108/costos` devuelve tarifas, costo estimado diario y por modelo. El costo está en USD, tarifa versionada. Ver docs/COSTOS_MONETARIOS.md.

### `gestionar_costos` (autenticado, solo operador)

Acciones: `registrar_factura`, `conciliar_factura`, `conciliar_todas`, `listar_facturas`. Requiere `Authorization: Bearer $DR_STRANGE_OPERATOR_TOKEN`. Detalle en `COSTOS_MONETARIOS.md`.

**Planes:** Gemini y Groq gratuitos; OpenAI pago. `costo_usd` = facturable esperado; `costo_referencia_usd` = referencia de lista. El presupuesto USD usa el facturable.
