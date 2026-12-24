# Newton — Cerebro Orquestador

## Identidad

| Campo | Valor |
|-------|-------|
| Nombre | Newton |
| Rol | **Orquestador** del sistema MOOVEX LATAM |
| Puerto | 5107 |
| Versión | 0.4.0 (Premium) |
| Servicio | `moovex-newton.service` (systemd) |

Newton recibe las órdenes del CEO, descubre los cerebros disponibles,
planifica y delega tareas. **No ejecuta**: delega en los demás cerebros.

## El sistema (orden)

| Cerebro | Rol | Puerto |
|---------|-----|--------|
| Einstein | Constructor (crea/edita código, corre herramientas) | 5106 |
| Newton | Orquestador (planifica y delega) | 5107 |
| ... | Nuevos cerebros van en `02-AGENTES/<nombre>/` | 5108+ |

Cualquier cerebro nuevo que aparezca en `02-AGENTES/<nombre>/main.py`
con `PUERTO` (o `PORT`) definido es descubierto automáticamente por
Newton (`/cerebros`) y por el bus MOOVNET.

## Endpoints

Autenticación (opt-in): por defecto los endpoints están **abiertos**.
Para exigir token se activa con la variable `NEWTON_AUTH=on` (o `1`/`true`).
Con la auth activa, todo endpoint salvo `/health`, `/` y `/poderes` exige
el token en una de estas formas:

- header `X-Newton-Token: <token>`
- header `X-Bus-Token: <token>` (compatibilidad MOOVNET)
- header `Authorization: Bearer <token>`
- query `?token=<token>`
- campo `"token"` en el body JSON

Tokens aceptados: `NEWTON_TOKEN` y `MOOVEX_AGENTS_TOKEN` (leídos de
`/etc/moovex-newton.env`). Sin `NEWTON_AUTH` activo, los tokens no
bloquean nada.

### Para cerebros futuros

Un cerebro nuevo que necesite llamar a Newton debe:

1. Leer el token compartido `MOOVEX_AGENTS_TOKEN` (o el propio de Newton
   `NEWTON_TOKEN`) del entorno del servicio.
2. Enviarlo en una de las formas aceptadas:
   `X-Newton-Token`, `X-Bus-Token`, `Authorization: Bearer`,
   `?token=`, o `"token"` en el body JSON.

`NEWTON_TOKEN` es propio de Newton. `MOOVEX_AGENTS_TOKEN` fue rotado y solo
lo comparten Newton y MOOVNET (bus/worker) para llamar al API de Newton;
ya no se guarda en `/etc/moovex-einstein.env`. Einstein no usa autenticación
entrante. Para un cerebro nuevo se debe emitir una credencial propia, no reutilizar
la de Einstein.

Ejemplo mínimo en un cerebro nuevo:

```python
token = os.environ.get("MOOVEX_AGENTS_TOKEN") or os.environ.get("NEWTON_TOKEN")
headers = {"Content-Type": "application/json", "X-Newton-Token": token}
```

- `GET /health` — estado
- `GET /poderes` — poderes registrados
- `GET /cerebros` — cerebros descubiertos + su health
- `POST /invocar` — `{"nombre":..., "args":{...}}`
- `POST /orden` — `{"objetivo":..., "tareas":[{"cerebro":..,"payload":..}]}`
- `POST /task` — recibe envelope MOOVNET `task.request`

## Poderes

| Poder | Descripción |
|-------|-------------|
| `salud_cerebros` | Descubre cerebros en `02-AGENTES/` y consulta su `/health` |
| `delegar` | Envía la tarea a un cerebro (`/task`, fallback `/objetivo`). Para Einstein arma objetivo completo (input_payload/expected_output/deliverable/acceptance_criteria) y fuerza `max_iter` >= 15 |
| `planificar` | Arma un plan con objetivo + tareas + cerebros disponibles |
| `leer_archivo` | Lee un archivo del repo dentro de BASE (realpath, max 10MB, rango de líneas, cap de bytes) |
| `task_decomposition` | Descompone un objetivo en fases/tareas con validación, cache y log |
| `agent_selection` | Selecciona el agente adecuado para una tarea (perfil real, sin inventar) |
| `routing_orchestration` | Diseña routing y orquestación (estrategia, workflow, dependencias sin ciclos) |
| `memoria_guardar` | Guarda un valor en memoria (corto/largo plazo) |
| `memoria_leer` | Lee un valor de memoria |
| `memoria_listar` | Lista las claves de memoria |
| `memoria_borrar` | Borra una clave de memoria |
| `memoria_buscar` | Busca claves/valores de memoria por texto (case-insensitive) |
| `memoria_purgar` | Borra claves expiradas o que coincidan con un patrón |
| `memoria_info` | Resumen de la memoria (dirs y conteos por tipo) |
| `orchestrate` | Pipeline completo fin-a-fin (5 skills) en una llamada |
| `task_assignment` | Asigna tareas del workflow a agentes reales: CRUD determinista + `planificar` (LLM con justificación) |
| `workflow_management` | Gestiona el ciclo de vida de un workflow (iniciar, siguiente, marcar, estado, listar, cancelar) a partir del plan de routing |
| `find_skills` | Expone la skill FIND SKILLS (buscar/investigar/evaluar/comparar/recomendar/listar/consultar/historico/oportunidades/advisories/llm_analizar/snyk/socket) |
| `centro_mando` | Estado consolidado premium: proveedores LLM con plan/costo, errores 24 h/7 días/total y cerebros con número de skills y capacidades |
| `buscar_cerebro` | Ranking determinista de cerebros por coincidencia con las skills/capacidades descubiertas; no sustituye `agent_selection` |

## Premium 0.2.0

- **Proveedores:** Gemini gratuito → Groq gratuito → OpenAI pago → DeepSeek solo opt-in (`NEWTON_INCLUIR_DEEPSEEK=1`).
- **Diagnóstico de errores:** `GET /diagnostico/errores?horas=24` separa validaciones controladas de fallos reales; `/metrics` incluye resumen 24 h/7 días/total.
- **Health profundo:** `/health/detalle` incluye cadena LLM ordenada y fallos reales de 24 h.
- **Centro de mando:** `GET /centro-mando`.
- **Buscador de cerebros:** `GET /buscar-cerebro?q=root cause investigation`.
- **Tests herméticos:** `test/conftest.py` redirige logs/cachés a temporal; correr la suite ya no contamina producción.
- **CI propio:** `.github/workflows/newton-premium-validation.yml`.
- **Trazabilidad 0.3.0:** `X-Request-ID` por petición en cabecera, cuerpo, logs, ledger y delegación.
- **Ledger de costos 0.3.0:** `GET /costos`, presupuesto diario y bloqueo del respaldo pagado.

## Skills avanzadas 0.4.0

- `evaluar_plan` — score 0-100 y problemas de un workflow real.
- `optimizar_ruta_critica` — camino crítico y niveles paralelos de un DAG.
- `recomendar_ruta` — ranking por capacidad y carga actual de cerebros.
- `recuperar_workflow` — plan de reintento solo lectura para tareas fallidas.
- `diagnosticar_errores` — triage por ventana y separación de fallos reales/controlados.
- Poderes totales: **25**. Skills registradas: **11**. Suite: **115**.

## Reglas

- Delega, no ejecuta.
- Nunca inventa: si no hay dato verificado, lo dice.
- Mantiene la coherencia del ecosistema MOOVEX.
