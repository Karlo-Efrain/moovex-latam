# NEWTON PREMIUM 0.2.0 — auditoría de actualización

**Fecha:** 2026-12-23  
**Cerebro:** Newton, orquestador de MOOVEX LATAM, `127.0.0.1:5107`  
**Versión anterior:** 0.1.0  
**Versión nueva:** 0.2.0  
**Objetivo:** corregir errores, mejorar y actualizar a Newton a nivel premium para que sea el cerebro orquestador más capaz del ecosistema, sin romper compatibilidad.

## 1. Diagnóstico previo

- 18 poderes; 101 tests pasaban.
- Proveedores: OpenAI pago → DeepSeek → Groq. Gemini no estaba disponible en Newton.
- Logs de error: 476 entradas históricas, 167 con error (35,1%), todos del 19–21 de diciembre. El servicio actual arrancó el 21-dic 13:28 y no registró errores posteriores.
- La suite de tests escribía en logs de producción: se observó que `orchestrate.jsonl` pasó de 27 a 28 entradas al ejecutar pytest.
- Newton veía 34 skills de DR-STRANGE como `skills: []`.
- No había workflow CI propio de Newton.
- `/metrics` no tenía errores por ventana; `/health/detalle` no distinguía fallos reales de validaciones esperadas.

## 2. Cambios realizados

### Proveedores gratuitos primero

`poderes/_llm_comun.py` ahora tiene una cadena configurable por proveedor:

| Orden | Proveedor | Modelo | Plan |
|---:|---|---|---|
| 1 | Gemini | `gemini-3.5-flash-lite` | gratuito |
| 2 | Groq | `openai/gpt-oss-120b` | gratuito |
| 3 | OpenAI | `gpt-6-luna` | pago |

DeepSeek queda **fuera por defecto** porque su plan no fue aclarado; solo se habilita con `NEWTON_INCLUIR_DEEPSEEK=1`. Newton recibió la clave de Gemini mediante drop-in systemd seguro (`/etc/moovex-newton.service.d/20-llm-free.conf` → `/etc/moovex-sherlock.env`, ambos con permisos restringidos).

**Verificación real:** `llm_analizar("Responde exactamente con JSON: {\"ok\": true}")` respondió en **0.6 s**, usando **Gemini `gemini-3.5-flash-lite`**, con `intentos_previos=[]` (fallback no usado).

### Diagnóstico de errores temporal

Nuevo `diagnostico.py` y endpoint `GET /diagnostico/errores?horas=24`.

- Errores controlados: `E_INVALID`, `E_VALIDATION`, `E_NOT_FOUND`, `E_CONFLICT`, `E_PRECONDITION`.
- **E_CONFIG y E_INTERNAL cuentan como fallos reales**, no como validaciones esperadas.
- `/metrics` incluye `errores.resumen` y `errores.ventana_24h`.
- `/health/detalle` incluye `errores_recientes`; solo degrada por fallos reales en 24 h.

**Estado verificado:**

- errores 24 h: **0**
- fallos reales 24 h: **0**
- errores históricos totales: **167**
- fallos reales históricos: **14** (12 `E_CONFIG` + 2 `E_INTERNAL`)
- errores controlados históricos: **153**
- último error: `2026-12-21T19:00:34Z`, `E_VALIDATION`.

### Tests herméticos

- `test/conftest.py` redirige `NEWTON_LOGS_DIR` y `NEWTON_DATA_DIR` a un temporal antes de importar poderes.
- `_llm_comun` y `logs.py` respetan las variables de entorno; `main.py` ya no usa rutas fijas para logs/datos en métricas/health.
- Comprobado con la suite: antes/después los 8 logs de producción tienen exactamente los mismos conteos (por ejemplo `orchestrate.jsonl` 28, `workflow_management.jsonl` 213).

### Descubrimiento de skills de DR-STRANGE

Se creó `02-AGENTES/dr-strange/data/skills_registry.json` con las 34 skills reales.
Newton ahora ve:

| Cerebro | Skills | Capacidades | Estado |
|---|---:|---:|---|
| dr-strange | **34** (antes 0) | 9 | available |
| einstein | 27 | 21 | available |
| newton | 6 | 11 | available |
| sherlock-holmes | 30 | 4 | available |

### Centro de mando y búsqueda por capacidad

Nuevos poderes y endpoints:

- `GET /centro-mando` / poder `centro_mando`: proveedores con plan y disponibilidad, errores por ventana y cerebros con número de skills/capacidades.
- `GET /buscar-cerebro?q=...` / poder `buscar_cerebro`: ranking determinista por coincidencia de tokens en skills y capacidades.

Pruebas reales:

- `root cause investigation` → `sherlock-holmes` (score 6).
- `evidencia forense` → `sherlock-holmes`.
- `inteligencia financiera global` → `dr-strange` (empate con Einstein, desempate alfabético).
- `orquestar tareas` → `newton`.

### Pruebas y CI

- Poderes: **18 → 20**.
- Tests: **101 → 107**.
- Se agregaron pruebas de: cadena de proveedores, fallback Gemini→Groq, diagnóstico por ventana, E_CONFIG como fallo real, aislamiento de logs, centro de mando y búsqueda.
- Workflow nuevo `.github/workflows/newton-premium-validation.yml`.
- Backups previos al cambio: `/home/opc/moovex-runtime/data/backups-deploy/newton-pre-premium-20261223-180824.tgz`.

## 3. Estado en vivo tras el despliegue

- `moovex-newton.service`: activo.
- `/health`: ok, versión `0.2.0`.
- `/health/detalle`: ok; LLM `configurados:["gemini","groq","openai"]`, orden y planes correctos.
- `/centro-mando`: 200; 4 cerebros disponibles; DR-STRANGE con 34 skills.
- `/diagnostico/errores?horas=24`: 0 errores en 24 h.
- `GET /poderes`: 20 poderes.

## 3.1 Pruebas reales de orquestación

1. **Primer smoke:** `orchestrate` con objetivo de auditoría de salud, sin `ejecutar`.
   Devolvió `ok` en 16,76 s, creó 5 tareas y usó Gemini en `task_assignment`.
   Solo asignó 2 y dejó 3 sin asignar porque el límite por defecto de carga era 1:
   Sherlock era el elegido para 3 tareas y fue rechazado al superar el máximo.
   `ejecucion` quedó vacío: no se delegó nada.
2. **Corrección:** `TA_MAX_POR_AGENTE` pasó de 1 a 2 por defecto; en producción se
   fijó 4 en el mismo drop-in. Suite: 107 pruebas.
3. **Segundo smoke:** 2 tareas, 1 lista asignada y 1 pendiente por dependencia
   (no asignable correctamente). `ok` en 21,85 s.
4. **Tercer smoke:** objetivo explícito de una auditoría por cada cerebro.
   `ok` en 13,32 s, workflow `wf-audit-four-brains-001` con 4 tareas.
   **4/4 asignadas** a dr-strange, einstein, newton y sherlock-holmes;
   `n_propuestas=4`, `n_aplicadas=4`, `sin_asignar=[]`.
   El workflow muestra `agente` por tarea; `ejecucion` quedó vacío, no se delegó.
   `task_assignment` registró proveedor Gemini.

Los smoke tests son evidencia de que la cadena proveedor, planificación y asignación
funciona de extremo a extremo con datos en vivo y sin ejecutar tareas.

## 4. Dictamen

Newton ahora tiene una base operativa premium: prioriza proveedores gratuitos, mide errores por ventana, tiene centro de mando y búsqueda de capacidades, y su suite ya no contamina producción. Es el único cerebro que orquesta a los otros tres y el único con diagnóstico temporal de fallos y selección por capacidad descubierta.

**No es una afirmación absoluta de superioridad en todos los dominios:** DR-STRANGE conserva más herramientas financieras, aprendizaje causal y costos; SHERLOCK conserva investigación forense especializada. “Más poderoso” aquí significa **mejor capa de orquestación, observabilidad y selección de cerebro**.

## 5. Pendientes honestos

- Llevar un ledger de costos por tokens dentro de Newton (la cadena ya prioriza gratis, pero no contabiliza USD).
- Investigar si los 12 `E_CONFIG` y 2 `E_INTERNAL` históricos reaparecen.
- Hacer una prueba de humo con `ejecutar=true` (delegación real) — las pruebas actuales dejaron `ejecucion` vacío por diseño de solo lectura.
- Buscar por capacidad es léxico-determinista, no semántico; complementa, no sustituye, `agent_selection`.
