# NEWTON 0.3.0 — costos, trazabilidad y delegación real

**Fecha:** 2026-12-23 hora local (UTC ya 2026-12-24)  
**Servicio:** `moovex-newton.service` activo, puerto 5107  
**Versión:** 0.3.0  
**Objetivo de esta iteración:** cerrar las brechas que impedían llamar maduro a Newton Premium 0.2.0.

## Resultado

Se implementaron y verificaron en producción:

1. Ledger de costos propio con tokens y USD.
2. Presupuesto diario que bloquea el respaldo pagado cuando se agota.
3. `request_id` trazable en API, logs, costos y delegación.
4. Delegación real de Newton a Sherlock con función y evidencia pasadas correctamente.
5. Orquestación real trazada con 4/4 tareas asignadas.

**110 pruebas pasan.**

## 1. Ledger de costos

- Nuevo `costos.py` y `config/precios_llm.json` versión `2026-12-23.2`.
- Base SQLite: `/home/opc/moovex-runtime/data/newton/costos.sqlite3`.
- Override de pruebas: `NEWTON_COST_DB`.
- Registra: request_id, etapa, workflow_id, proveedor, modelo, prompt/completion/cached/total tokens,
  costo facturable, costo de referencia, tarifa, plan y tarifa aplicada.
- `GET /costos` devuelve resumen diario, límite, uso y desglose por proveedor.
- `NEWTON_COST_DAILY_USD` default 10; si se agota, se omite OpenAI pagado y
  Gemini/Groq gratuitos siguen disponibles.
- Modelo sin tarifa queda `tarifa_encontrada=0`, no se reporta como costo cero.

### Verificación real

Llamada `task_decomposition` con `X-Request-ID: req-ledger-smoke-20261223-01`:

- proveedor Gemini gratuito;
- 2.616 tokens (720 prompt + 1.896 completion);
- `costo_usd = 0.0`;
- `costo_referencia_usd = 0.004956`;
- fila SQLite con request_id, etapa, tarifa y plan correctos.

## 2. Trazabilidad

- `trazabilidad.py` con ContextVar.
- Middleware HTTP acepta `X-Request-ID` o `X-Correlation-ID`; si no llega, genera `ntn-...`.
- Todas las respuestas propagan `X-Request-ID`.
- `_llm_comun.log_append` agrega el request_id a cada registro.
- `poder_orquestar._http_json` reenvía el header a cerebros.
- `/invocar` devuelve request_id en cuerpo.
- Ledger asocia llamadas LLM a request_id y etapa.

### Prueba integrada real

`request_id=req-premium-e2e-20261223-01`, `orchestrate` sin caché:

- HTTP 200, 16,75 s, `status=ok`.
- workflow `wf-audit-brains-readonly-001`.
- 4 tareas, 4 asignadas, 0 sin asignar, `ejecucion` vacía (no delegó ni modificó nada).
- 4 llamadas LLM en el ledger, todas Gemini gratuito:
  - task_decomposition 3.883 tokens;
  - agent_selection 6.157 tokens;
  - routing_orchestration 3.387 tokens;
  - task_assignment 2.022 tokens;
  - total 15.449 tokens; costo facturable 0; referencia USD 0,0227627.
- El mismo request_id aparece en 6 logs (uno por etapa y orchestrate).
- Acumulado diario tras la prueba: 5 llamadas, 18.065 tokens, costo USD 0;
  referencia USD 0,0277187.

## 3. Delegación real a Sherlock

Se mejoró `poder_delegar`: al usar `/objetivo`, conserva de la payload
`funcion`, `evidencia`, `caso_id`, `titulo`, `fuente_evidencia` y `max_tokens`.
Antes solo pasaba el texto del objetivo.

Prueba real:

- `X-Request-ID: req-delegate-sherlock-20261223-01`.
- `cerebro=sherlock-holmes`, `funcion=brain_audit_engine`.
- `via=objetivo`, HTTP 200, 2,82 s.
- Sherlock devolvió caso `SHR-CASE-20261224T002600-aa86c3`, informe `INF-3`.
- Gemini, 1.404 tokens.
- La evidencia y el request_id se propagaron correctamente; Sherlock mantuvo `real_execution=false`.

## 4. Pruebas

- 107 → **110 pruebas**.
- Nuevas pruebas: cálculo gratuito vs pago y contexto largo, registro en ledger,
  presupuesto agotado bloqueando OpenAI, request_id en cabecera/log/ledger y
  captura de `usage` real.
- Las pruebas siguen siendo herméticas (logs/data/costos en temporal).

## 5. Dictamen

Newton alcanza **0.3.0**: ya no solo planifica y asigna, también **delega de verdad**,
**mide su gasto**, **respeta presupuesto**, y **traza toda la ejecución** con un ID.
Con la evidencia actual, es el cerebro con la capa operativa más completa del ecosistema:
orquestación, salud, diagnóstico, asignación, delegación, costos y trazabilidad.

## Límites presentes

- El ledger contabiliza las llamadas LLM directas de Newton; el costo interno
  de Sherlock u otro cerebro no se suma automáticamente.
- No se probó `ejecutar=true`; la delegación directa a Sherlock sí se probó real.
- La búsqueda por capacidad sigue siendo léxica, no semántica.
- El histórico de 14 fallos reales (E_CONFIG/E_INTERNAL) permanece para auditoría;
  no reapareció en las pruebas actuales.
- Sin dashboard externo ni alertas push; sí hay diagnóstico JSON y health.
