# Memoria estructurada — DR-STRANGE

**Versión:** v1 (2026-12-23)  
**Base:** `/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3`

Extiende la memoria de decisiones con cuatro registros de alta calidad:
tesis completa, evidencia congelada con vigencia, incidentes operativos y
mandato de inversión.

## 1. Tesis de decisión

Tabla `tesis_decision`. Una tesis por `request_id`.

Campos obligatorios:

- `request_id`
- `pregunta`
- `horizonte`
- `alternativas` (lista; incluir no actuar)
- `escenarios` (lista)
- `supuestos` (lista)
- `invalidacion` (lista)
- `metrica`
- `confianza` entre 0 y 1
- `resultado_esperado` opcional

Flujo recomendado:

1. El cliente genera un `request_id`.
2. Registra la tesis antes de consultar.
3. Llama `/objetivo` o `/task` con el mismo `request_id`.
4. Programa seguimiento con métrica y fecha.
5. Registra resultado, contrafactual y evaluación causal.

Ejemplo:

```json
{"nombre":"gestionar_aprendizaje","args":{
  "accion":"registrar_tesis",
  "request_id":"req-btc-20261223-01",
  "pregunta":"¿Asignar 10% a BTC a 7 días?",
  "horizonte":"7 días",
  "alternativas":["no actuar","asignar 5%","asignar 10%"],
  "escenarios":[{"nombre":"base","probabilidad":0.5}],
  "supuestos":["liquidez normal","sin nueva restricción regulatoria"],
  "invalidacion":["cierre diario bajo soporte","sanción inesperada"],
  "metrica":"retorno_7d relativo a no actuar",
  "resultado_esperado":"retorno positivo frente a no actuar",
  "confianza":0.6,
  "actor":"humano"
}}
```

## 2. Evidencia congelada

Tabla `evidencias_congeladas`. Cada evidencia tiene `evidencia_id`, `request_id`,
`fuente`, `endpoint`, `fetched_at`, `vigencia_hasta`, `valor_json`,
`hash_contenido`, `limitaciones`, `actor`.

Reglas:

- El `hash_contenido` SHA-256 usa JSON canónico de
  `{fuente, endpoint, valor, fetched_at, vigencia_hasta}`.
- La evidencia no se modifica; si cambia el dato se crea otra evidencia.
- `vigencia_hasta` debe ser posterior a `fetched_at`.
- Al consultar se calcula `vigente`; una evidencia vencida se muestra con
  `vigente:false` y no debe usarse como dato actual.
- Al consultar se recalcula el hash y se devuelve `hash_valido`.
- Los valores previamente congelados no se reemplazan por datos nuevos.
- No guardar secretos, credenciales ni datos personales innecesarios.
- Límite de valor JSON: 100.000 caracteres.

```json
{"nombre":"gestionar_aprendizaje","args":{
  "accion":"congelar_evidencia",
  "request_id":"req-btc-20261223-01",
  "fuente":"Binance público",
  "endpoint":"https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT",
  "valor":{"lastPrice":"47043.06"},
  "fetched_at":"2026-12-23T22:30:00Z",
  "vigencia_hasta":"2026-12-24T00:30:00Z",
  "limitaciones":["precio público puede estar retrasado"]
}}
```

## 3. Incidentes operativos

Tabla `incidentes_operativos`: tipo, severidad
(`info|warning|error|critical`), descripción, `detectado_en`, `estado`
(`abierto|resuelto`), causa probable, `accion_remediacion`, resolución.

Acciones:

- `registrar_incidente`
- `cerrar_incidente`

`accion_remediacion` se usa en lugar de `accion` porque `accion` es el selector
de la acción del poder. Un incidente resuelto no se puede cerrar dos veces.

## 4. Mandato de inversión

Tabla `mandatos_inversion`: alias, horizonte, moneda base, tolerancia de
drawdown, liquidez requerida, activos permitidos/prohibidos, restricciones,
quien autoriza, vigencia y estado (`vigente|revocado`).

Acciones:

- `registrar_mandato`
- `revocar_mandato`

No se requiere ni se almacena información personal identificable: usar un alias
técnico. El mandato no autoriza ejecución real; solo da contexto de riesgo a
las decisiones analíticas.

## Leer todo

`POST /invocar` con:

```json
{"nombre":"consultar_memoria","args":{"limite":20,"request_id":"req-btc-20261223-01"}}
```

La respuesta incluye `memoria_estructurada` con:
`tesis`, `evidencias`, `incidentes`, `mandatos`, `conteos` y `politica`.

## Autenticación

Todas las acciones de escritura de `gestionar_aprendizaje` requieren
`Authorization: Bearer <token>`: operador para registrar, humano/Einstein solo
para revisar. Ver `AUTENTICACION.md`.

## Qué no hace

- No entrena modelos ni modifica skills, prompts o bot.
- No auto-ejecuta operaciones.
- No guarda secretos ni razonamiento interno.
- No convierte una tesis o evidencia en aprendizaje validado por sí sola.

## Estado de producción al 2026-12-23

El 2026-12-23 se completó el primer piloto real: 1 tesis, 1 evidencia congelada,
1 resultado, 1 evaluación causal validada, 1 lección aprobada solo para
experimentación y 1 seguimiento atendido. Las pruebas de la suite siguen usando
base temporal. El piloto es n=1 y no constituye una regla general.
