# Costos monetarios — DR-STRANGE

**Estado:** desplegado el 2026-12-23.  
**Moneda:** USD.  
**Fuente de tarifas:** configuración versionada `config/precios_llm.json`
(versión `2026-12-23.1`).

## Tarifas estándar cargadas

Precios de lista públicos consultados el 2026-12-23, por 1 millón de tokens:

| Proveedor / modelo | Input | Cached input | Output |
|---|---:|---:|---:|
| Gemini `gemini-3.5-flash-lite` | $0.30 | $0.03 | $2.50 |
| OpenAI `gpt-6-luna` (contexto corto) | $0.10 | $0.01 | $0.50 |
| OpenAI `gpt-6-luna` (>272.000 input) | $0.20 | $0.02 | $0.75 |
| Groq `openai/gpt-oss-120b` | $0.33 | $0.17 | $0.71 |

Fuentes:

- https://aistudio.google.com/docs/models/gemini-3.5-flash-lite
- https://developers.openai.com/api/docs/pricing
- https://console.groq.com/docs/model/openai/gpt-oss-120b

Son tarifas estándar de lista, no incluyen impuestos, descuentos negociados,
batch/flex/fast, prioridad, recargos regionales ni otros productos. Deben
revisarse si cambian los modelos, el contrato o las condiciones del proveedor.

## Cálculo

Para cada respuesta exitosa del LLM:

```text
costo_usd = (
    (prompt_tokens - cached_tokens) * input_rate
    + cached_tokens * cached_input_rate
    + completion_tokens * output_rate
) / 1,000,000
```

- `cached_tokens` se toma de `usage.prompt_tokens_details.cached_tokens` o
  `usage.cached_tokens` si el proveedor lo devuelve. Si no lo devuelve, todo el
  prompt se cobra a tarifa de input (estimación conservadora).
- Para `gpt-6-luna`, si `prompt_tokens > 272000`, se aplican tarifas largas.
- Si el modelo no está en la tabla, `costo_usd` queda `NULL` y se incrementa
  `llamadas_sin_tarifa`; **no se reporta como cero**.
- Se guarda en cada evento: `cached_tokens`, `costo_usd`, `tarifa_version`,
  `tarifa_encontrada` y `tarifa_aplicada_json` con las tasas aplicadas.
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
- `hoy.llamadas_sin_tarifa_hoy`;
- `por_modelo_hoy` con llamadas, tokens, costo estimado y llamadas sin tarifa.

`/metrics.costos` incluye los mismos campos monetarios.
Cada respuesta `consultar_llm`/`ejecutar_skill` incluye en `presupuesto`:
`costo_usd_estimado`, `moneda`, `cached_tokens` y `llamadas_sin_tarifa`.

## Primera verificación real

- 8 eventos históricos migrados y cotizados; 0 sin tarifa.
- Costo estimado del día: **USD 0,005022**.
- Desglose: Gemini 7 llamadas, 11.911 tokens, USD 0,004603;
  OpenAI 1 llamada, 3.712 tokens, USD 0,000419.
- Versión de tarifa: `2026-12-23.1`.

## Pendiente dentro de costos

- presupuesto diario en USD con umbral y bloqueo;
- conciliación contra facturas reales por proveedor/período;
- impuestos, descuentos, créditos, procesamiento batch y recargos;
- tarifas específicas de otros modelos futuros;
- verificar que todos los proveedores entregan tokens cacheados desglosados.
