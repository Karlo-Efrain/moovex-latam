# Gobernanza de costos — DR-STRANGE

**Actualización 2026-12-23:** además de tokens, el libro ya registra costo USD estimado por proveedor/modelo con tarifas versionadas. Ver `COSTOS_MONETARIOS.md` y `GET /costos`.

**Estado:** desplegado el 2026-12-23.  
**Objetivo:** limitar el gasto de tokens sin recortar respuestas ni romper el funcionamiento normal.

## Límites por defecto

| Parámetro | Valor | Variable de entorno |
|---|---:|---|
| Presupuesto por solicitud si no se indica otro | **120.000 tokens** | `DR_STRANGE_COST_DEFAULT_TOKENS` |
| Máximo autorizable en una solicitud | **500.000 tokens** | `DR_STRANGE_COST_MAX_TOKENS` |
| Límite diario global (fecha UTC) | **2.000.000 tokens** | `DR_STRANGE_COST_DAILY_TOKENS` |
| Alerta suave | **80%** | `DR_STRANGE_COST_SOFT_ALERT_PCT` |
| Reserva para respuesta final con tools | **25%** del límite | `DR_STRANGE_COST_FINAL_RESERVE_PCT` |

Base del libro de consumo: `/home/opc/moovex-runtime/data/dr-strange/costos.sqlite3`  
Variable opcional de ruta: `DR_STRANGE_COST_DB`.

Los valores son holgados respecto al uso real: el pico diario histórico observado fue ~422.000 tokens y las pruebas reales con herramientas consumieron ~20.000–40.000. El valor por defecto de 120.000 deja unos 3× de margen para una solicitud normal.

## Qué hace

1. **Previsión previa por API.** `POST /presupuesto` calcula una estimación y recomienda un límite. No llama al LLM ni consume tokens.
2. **Selección de herramientas.** `/objetivo`, `/task`, `consultar_llm` y `ejecutar_skill` aceptan `herramientas: ["listar_skills", "datos_binance", ...]`. Si se omite, se conservan las 9 herramientas actuales.
3. **Autorización explícita opcional.** `autorizacion_tokens` fija el techo de esa solicitud. Si se omite se aplica el presupuesto por defecto. Un valor mayor al máximo se rechaza.
4. **Estimación conservadora antes de cada llamada.** Aproximadamente `caracteres / 3` más el esquema de tools y un margen por mensaje. No es una cotización exacta.
5. **Reserva de finalización.** En tool-calling se reserva el 25% del límite. Solo se inicia otra ronda con herramientas si la estimación cabe dejando intacta esa reserva. Si ya no cabe una ronda con tools pero sí la respuesta final, se hace una llamada sin tools con lo ya reunido: no se recorta el texto ni se reduce `max_tokens`.
6. **Corte explícito antes de llamar.** Si no se puede pagar ni la respuesta final, se devuelve `E_PRESUPUESTO` antes de iniciar otra llamada. Nunca se entrega una respuesta cortada silenciosamente.
7. **Consumo real.** Cada respuesta exitosa del proveedor registra `prompt_tokens`, `completion_tokens` y `total_tokens` reales en SQLite. El gasto se descuenta del presupuesto de la solicitud y del límite diario.
8. **Alerta suave.** Al llegar al 80% de la solicitud, la respuesta incluye `alerta_suave:true`. No corta por sí sola.
9. **Telemetría.** `GET /metrics` incluye `costos.limites` y `costos.hoy`.

## Qué NO hace

- No altera `max_tokens` ni trunca texto.
- No baja de modelo ni cambia la cadena de forma silenciosa.
- No convierte un límite en un fallo de salud: `/health/detalle` no falla por presupuesto diario agotado.
- No permite que el LLM escriba ni cambie su propio presupuesto.
- No cuenta como gasto actual un acierto de caché.
- No puede conocer con exactitud el costo antes de llamar: la estimación es heurística. El número final es el `usage` reportado por el proveedor.
- El `usage` facturable es el que devuelve el proveedor en respuestas exitosas; si un intento fallido no reporta tokens, no hay forma local de medirlos.

## Uso

### Previsión antes de autorizar

```bash
curl -sS -X POST http://127.0.0.1:5108/presupuesto \
  -H 'Content-Type: application/json' -d '{
    "objetivo":"Analizar BTC con datos de mercado",
    "usar_herramientas":true,
    "herramientas":["datos_binance","datos_coingecko"]
  }'
```

Devuelve `estimado_entrada_tokens`, `total_estimado_tokens`, `recomendado_autorizacion_tokens`, `estado_diario`, `herramientas_disponibles` y `herramientas_seleccionadas`.

### Objetivo con herramientas y límite explícito

```bash
curl -sS -X POST http://127.0.0.1:5108/objetivo \
  -H 'Content-Type: application/json' -d '{
    "objetivo":"Consulta el catálogo y resume",
    "herramientas":["listar_skills"],
    "autorizacion_tokens":60000
  }'
```

La respuesta incluye `presupuesto`:
`limite`, `origen`, `gastado`, `restante`, `reserva_final`, `techo_herramientas`,
`llamadas_llm`, `rondas_herramientas`, `prompt_tokens`, `completion_tokens`,
`porcentaje_usado`, `alerta_suave` y `diario`.

### Poderes por `/invocar`

```json
{"nombre":"consultar_llm","args":{
  "pregunta":"Consulta el catálogo",
  "usar_herramientas":true,
  "herramientas":["listar_skills"],
  "autorizacion_tokens":60000}}
```

`ejecutar_skill` acepta los mismos campos.

### Estado de consumo

```bash
curl -sS http://127.0.0.1:5108/metrics
```

## Cambiar límites

Añadir al EnvironmentFile del servicio (`/etc/moovex-dr-strange.env`) las variables
de la tabla y reiniciar `moovex-dr-strange.service`. No contienen secretos.

Recomendación: no bajar el límite por defecto por debajo de 60.000 ni la reserva
por debajo del 20% sin medir antes el gasto real.

## Verificación realizada

- Prueba real: una consulta con solo `listar_skills` y autorización de 60.000
  consumió **3.332 tokens**, respondió correctamente que hay 31 skills activas y
  dejó `reserva_final:15000`.
- Prueba con autorización de 1 token: `E_PRESUPUESTO` antes de llamar al LLM;
  el contador diario quedó idéntico (3.332 → 3.332).
- Suite de regresión: 51 pruebas pasan.
