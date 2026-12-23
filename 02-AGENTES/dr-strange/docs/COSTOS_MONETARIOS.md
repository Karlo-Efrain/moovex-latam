# Costos monetarios — DR-STRANGE

**Estado:** desplegado el 2026-12-23.  
**Moneda:** USD.  
**Fuente de tarifas:** configuración versionada `config/precios_llm.json`
(versión `2026-12-23.2`).
**Plan real declarado por el usuario:** Gemini y Groq gratuitos; OpenAI de pago.

## Tarifas estándar cargadas

Precios de lista públicos consultados el 2026-12-23, por 1 millón de tokens:

| Proveedor / modelo | Plan actual | Costo facturable | Input lista | Cached lista | Output lista |
|---|---|---:|---:|---:|---:|
| Gemini `gemini-3.5-flash-lite` | gratuito | **$0** | $0.30 | $0.03 | $2.50 |
| OpenAI `gpt-6-luna` (contexto corto) | pago | tarifa lista | $0.10 | $0.01 | $0.50 |
| OpenAI `gpt-6-luna` (>272.000 input) | pago | tarifa lista | $0.20 | $0.02 | $0.75 |
| Groq `openai/gpt-oss-120b` | gratuito | **$0** | $0.33 | $0.17 | $0.71 |

Fuentes:

- https://aistudio.google.com/docs/models/gemini-3.5-flash-lite
- https://developers.openai.com/api/docs/pricing
- https://console.groq.com/docs/model/openai/gpt-oss-120b

Los importes input/cached/output son tarifas estándar de lista de referencia.
En la cuenta actual, Gemini y Groq están en plan gratuito: su costo facturable
esperado es USD 0 mientras se cumplan las cuotas del proveedor. Si se agotan
las cuotas o cambia el plan, hay que actualizar `plan_comercial` en la tabla y
recalcular. No incluyen impuestos, descuentos negociados, batch/flex/fast,
prioridad, recargos regionales ni otros productos.

## Cálculo

Para cada respuesta exitosa del LLM:

```text
costo_referencia_usd = (
    (prompt_tokens - cached_tokens) * input_rate
    + cached_tokens * cached_input_rate
    + completion_tokens * output_rate
) / 1,000,000
```

- `cached_tokens` se toma de `usage.prompt_tokens_details.cached_tokens` o
  `usage.cached_tokens` si el proveedor lo devuelve. Si no lo devuelve, todo el
  prompt se cobra a tarifa de input (estimación conservadora).
- Para `gpt-6-luna`, si `prompt_tokens > 272000`, se aplican tarifas largas.
- `costo_usd` es el costo facturable esperado: 0 si `plan_comercial=gratuito`,
  tarifa de lista si `plan_comercial=pago`.
- `costo_referencia_usd` conserva el equivalente a precio de lista aunque el
  plan sea gratuito.
- Si el modelo no está en la tabla, `costo_usd` y `costo_referencia_usd` quedan
  `NULL` y se incrementa
  `llamadas_sin_tarifa`; **no se reporta como cero**.
- Se guarda en cada evento: `cached_tokens`, `costo_usd`,
  `costo_referencia_usd`, `tarifa_version`, `tarifa_encontrada` y
  `tarifa_aplicada_json` con tasas, plan y costos aplicados.
- La migración agrega columnas a bases existentes y recalcula eventos antiguos
  elegibles.

## Consulta

```bash
curl -sS http://127.0.0.1:5108/costos
curl -sS http://127.0.0.1:5108/metrics
```

`/costos` incluye:

- versión y notas de tarifas;
- tarifas cargadas por proveedor/modelo;
- `hoy.costo_usd_estimado_hoy`;
- `hoy.costo_referencia_usd_estimado_hoy`;
- `hoy.llamadas_sin_tarifa_hoy`;
- `por_modelo_hoy` con llamadas, tokens, costo facturable, costo de referencia y llamadas sin tarifa.

`/metrics.costos` incluye los mismos campos monetarios.
Cada respuesta `consultar_llm`/`ejecutar_skill` incluye en `presupuesto`:
`costo_usd_estimado`, `moneda`, `cached_tokens` y `llamadas_sin_tarifa`.

## Verificación real con plan gratuito/pago

- 8 eventos históricos migrados y cotizados; 0 sin tarifa.
- **Costo facturable esperado del día: USD 0,0004188** — solo OpenAI.
- **Costo de referencia a precio de lista: USD 0,0050217**.
- Desglose: Gemini 7 llamadas, 11.911 tokens, **facturable $0**, referencia $0,0046029;
  OpenAI 1 llamada, 3.712 tokens, facturable/referencia $0,0004188.
- Versión de tarifa: `2026-12-23.2`.

Corrección: la cifra USD 0,005022 reportada antes era el equivalente a tarifa
de lista para todos los proveedores; no el gasto facturable real con los planes
gratuitos de Gemini y Groq.

## Presupuesto diario en USD

- Límite por defecto: **USD 10,00 por día UTC**, configurable con
  `DR_STRANGE_COST_DAILY_USD`.
- El presupuesto usa el costo facturable (`costo_usd_estimado_hoy`), no la
  referencia de lista. El resumen diario incluye `limite_usd_diario`, `costo_usd_estimado_hoy`,
  `restante_usd_estimado_hoy` y `porcentaje_uso_usd_hoy`.
- Antes de una nueva llamada, si el costo estimado del día ya alcanzó el 100%,
  se devuelve `E_PRESUPUESTO` con código interno `PRESUPUESTO_USD_DIARIO`; no se
  inicia la llamada.
- Alertas automáticas de costo USD al umbral suave (80% por defecto) y al 100%.

## Conciliación de facturas

Tabla `costos_facturas` en la base de costos. Poder **`gestionar_costos`**
(poder 24), que exige token de operador; los revisores no pueden registrar
facturas.

Acciones:

- `registrar_factura`: proveedor, `periodo_desde` y `periodo_hasta` (YYYY-MM-DD,
  UTC), `monto_usd`, `identificador`, nota.
- `conciliar_factura`: recalcula la conciliación de una factura.
- `conciliar_todas`: recalcula todas.
- `listar_facturas`: devuelve facturas con su conciliación actual.

La conciliación compara:

`diferencia_usd = monto_facturado_usd - costo_tokenizado_usd`

Estados:

- `conciliada_dentro_de_tolerancia` si la diferencia porcentual absoluta es
  menor o igual a `DR_STRANGE_INVOICE_TOLERANCE_PCT` (5% por defecto);
- `diferencia_material` si excede la tolerancia;
- `requiere_revision_por_sin_tarifa` si el período tiene eventos sin tarifa.

`GET /costos` incluye `facturacion.facturas` y la tolerancia aplicada.

**Estado real:** la conciliación está implementada y probada con facturas
 sintéticas en base temporal; producción tiene `facturacion.facturas=[]`
porque todavía no se ha registrado una factura real. No se inventó un monto.

## Pendiente dentro de costos

- registrar y conciliar una factura real del proveedor;
- impuestos, descuentos, créditos, procesamiento batch y recargos;
- tarifas específicas de otros modelos futuros;
- verificar que todos los proveedores entregan tokens cacheados desglosados.
