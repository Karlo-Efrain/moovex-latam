# NEWTON PREMIUM 0.2.0 — mejoras verificadas

## Estado anterior

- Versión 0.1.0.
- 18 poderes.
- Cadena LLM: OpenAI pago primero, DeepSeek después, Groq al final.
- Health no mostraba la cadena en orden ni el plan de costo.
- 167 errores históricos en logs, sin separación de errores controlados/fallos reales.
- Tests escribían en logs de producción (se observó una entrada nueva tras correr la suite).
- Newton veía 34 skills de DR-STRANGE como `skills: []`.
- Sin workflow CI propio.
- 101 pruebas pasaban, pero no cubrían estos puntos.

## Mejoras 0.2.0

### 1. Proveedores con costo controlado

Cadena por defecto:

| Orden | Proveedor | Modelo | Plan |
|---:|---|---|---|
| 1 | Gemini | gemini-3.5-flash-lite | gratuito |
| 2 | Groq | openai/gpt-oss-120b | gratuito |
| 3 | OpenAI | gpt-6-luna | pago |

DeepSeek queda fuera por defecto y solo entra con `NEWTON_INCLUIR_DEEPSEEK=1`,
porque su plan no fue aclarado. Health profundiza: muestra `configurados`, `orden`,
`planes` y `profundidad_disponible`.

**Prueba real:** `llm_analizar` respondió `{"ok": true}` en 0.6 s usando
`gemini-3.5-flash-lite`, sin fallback y sin tocar OpenAI.

### 2. Diagnóstico de errores por ventana

- `GET /diagnostico/errores?horas=24`.
- `/metrics` incluye `errores.resumen` y `errores.ventana_24h`.
- `/health/detalle` incluye `errores_recientes`: solo degrada si hay fallos
  reales en las últimas 24 h, no por validaciones históricas.
- Errores controlados: E_INVALID, E_VALIDATION, E_NOT_FOUND, E_CONFLICT, E_PRECONDITION.
- E_CONFIG y E_INTERNAL cuentan como fallos reales.

Estado al instalar: errores 24 h = 0; fallos reales 24 h = 0; históricos = 167,
de los cuales 153 controlados y 14 reales históricos (12 E_CONFIG + 2 E_INTERNAL).
El histórico establece riesgo técnico a investigar si reaparece; no es fallo actual.

### 3. Hermetismo de tests

`test/conftest.py` redirige `NEWTON_LOGS_DIR` y `NEWTON_DATA_DIR` a temporal antes
de importar los poderes. Comprobado antes/después: los conteos de los 8 logs de
producción no cambiaron al correr la suite. Se eliminó la contaminación por tests.

### 4. Descubrimiento completo

Se creó `dr-strange/data/skills_registry.json` (34 skills) para el lector de
perfiles de Newton. Resultado: DR-STRANGE pasó de `skills:0` a `skills:34`.
Einstein 27, Newton 6, Sherlock 30. Capacidades: DR-STRANGE 9, Einstein 21,
Newton 11, Sherlock 4. Todos `available`.

### 5. Centro de mando y búsqueda por capacidad

- `GET /centro-mando`: proveedores con plan/costo y disponibilidad, errores por
  ventana, cerebros con número de skills/capacidades.
- `GET /buscar-cerebro?q=...` y poder `buscar_cerebro`: ranking determinista
  de cerebros por coincidencia en skills y capacidades.
- Pruebas reales:
  - `root cause investigation` → `sherlock-holmes` (score 6).
  - `evidencia forense` → `sherlock-holmes`.
  - `inteligencia financiera global` → `dr-strange` (empate con Einstein).
  - `orquestar tareas` → `newton`.

### 6. Poderes y CI

- Poderes: 18 → **20** (`centro_mando`, `buscar_cerebro`).
- Pruebas: 101 → **107**.
- Nuevo workflow `.github/workflows/newton-premium-validation.yml`.

### 7. Capacidad de asignación concurrente

`TA_MAX_POR_AGENTE` pasa de 1 a 2 por defecto. En producción el drop-in
`20-llm-free.conf` fija 4 para permitir repartir las cuatro auditorías de la
prueba real entre los cerebros disponibles. El límite sigue siendo configurable
y se valida de forma determinista; no se delega nada salvo `ejecutar=true`.

## Límites y siguientes pasos

- Newton sigue siendo orquestador: no ejecuta código por sí mismo.
- El centro de mando no sustituye una plataforma de observabilidad; usa health,
  logs JSONL y estado configurado.
- La cadena de proveedores no lleva todavía un libro de costos por token en Newton;
  la prioridad gratuita reduce el gasto pero no sustituye contabilidad monetaria.
- `buscar_cerebro` es un ranking léxico determinista, no una garantía semántica.
- Los 14 fallos históricos reales (12 config + 2 NameError) no reaparecieron tras
  el arranque del 21-dic, pero deben investigarse si vuelven.
