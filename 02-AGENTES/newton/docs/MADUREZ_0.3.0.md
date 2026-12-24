# NEWTON 0.3.0 — costos, trazabilidad y delegación real

## Capas nuevas

### Ledger propio de costos

- `costos.py` y tabla SQLite `costos_consumo`.
- Ruta por defecto `/home/opc/moovex-runtime/data/newton/costos.sqlite3`, override `NEWTON_COST_DB`.
- Registra `request_id`, `etapa`, `workflow_id`, proveedor/modelo, tokens prompt/completion/cached/total,
  `costo_usd` facturable y `costo_referencia_usd` de lista, tarifa versionada y plan.
- Usa la tarifa versionada `config/precios_llm.json` `2026-12-23.2`.
- Gemini/Groq: costo facturable esperado 0; OpenAI: pago.
- `GET /costos` devuelve resumen diario, límite, uso y desglose por proveedor.
- `NEWTON_COST_DAILY_USD` (default 10) define el presupuesto diario. Cuando se
  agota, **se omite el respaldo pagado OpenAI**; los proveedores gratuitos siguen.
- Modelo sin tarifa no se cotiza como cero: queda tarifa_encontrada=0.

### Trazabilidad

- `trazabilidad.py` usa un `ContextVar`.
- Middleware HTTP acepta `X-Request-ID` o `X-Correlation-ID`; si no viene, genera `ntn-...`.
- Toda respuesta incluye `X-Request-ID`.
- `log_append` agrega `request_id` a cada registro JSONL.
- La delegación HTTP reenvía `X-Request-ID`.
- `/invocar` devuelve `request_id` en el cuerpo.
- El ledger asocia cada llamada LLM directa a `request_id` y etapa.

### Delegación real verificada a Sherlock

`poder_delegar` conserva `funcion`, `evidencia`, `caso_id`, `titulo`, `fuente_evidencia`
y `max_tokens` al usar el fallback `/objetivo` para Sherlock. Antes solo enviaba texto.

Prueba real con `X-Request-ID: req-delegate-sherlock-20261223-01`:

- `via=objetivo`, timeout 300 s, respuesta 200 en 2,82 s.
- Sherlock recibió `funcion=brain_audit_engine`.
- Caso `SHR-CASE-20261224T002600-aa86c3`, informe `INF-3`.
- Gemini, 1.404 tokens.
- `request_id` devuelto en cabecera y cuerpo.
- evidencia pasada: servicio active, NRestarts0, health ok, 20 poderes, errores_24h0.

## Verificación del ledger

Prueba real con `task_decomposition`, header `X-Request-ID: req-ledger-smoke-20261223-01`:

- 1 llamada, Gemini gratuito, 2.616 tokens (720 prompt + 1.896 completion).
- `costo_usd=0.0`.
- `costo_referencia_usd=0.004956`.
- Fila SQLite con request_id, etapa `task_decomposition`, tarifa `2026-12-23.2` y plan gratuito.

## Suite

- **110 pruebas**.
- Se agregaron pruebas de costos gratis/pago, contexto largo, presupuesto agotado
  que bloquea OpenAI, request_id en cabecera/log/ledger y captura de usage real.

## Límites

- El ledger contabiliza las llamadas LLM directas de Newton; no agrega automáticamente
  el costo interno que Sherlock u otro cerebro reporte por su propia ejecución.
- El presupuesto bloquea el respaldo pagado; no bloquea proveedores gratuitos.
- El histórico de errores reales antiguos sigue disponible para auditoría.

## Prueba final integrada — 2026-12-24 00:27 UTC

- `request_id`: `req-premium-e2e-20261223-01`.
- `orchestrate` real, `usar_cache=false`, sin `ejecutar`.
- 16,75 s; workflow `wf-audit-brains-readonly-001`.
- 4 tareas, 4 asignadas, 0 sin asignar; `ejecucion` nula.
- Ledger: 4 llamadas a Gemini, 15.449 tokens, costo facturable 0,
  referencia de lista USD 0,0227627.
- `request_id` presente en 6 logs: task_decomposition, agent_selection,
  routing_orchestration, workflow_management, task_assignment y orchestrate.
- Acumulado diario: 5 llamadas, 18.065 tokens, gasto facturable USD 0,
  referencia USD 0,0277187.
