# Arquitectura de Newton — Cerebro Orquestador

## Identidad del orquestador

Newton **es el cerebro orquestador** de MOOVEX LATAM (`:5107`,
`moovex-newton.service`). Así está definido el sistema:

- Recibe órdenes del CEO y decide a qué cerebro delegar.
- Delega, no ejecuta: el constructor (Einstein) construye; Newton coordina.
- Descubre los cerebros vivos, planifica y delega.

Nota de historia: el cerebro nació como `02-AGENTES/orquestador/` (commit
`d9cb216`). El 16 dic (`f212d70`) pasó a llamarse **Newton** con el mismo rol
y puerto. El nombre del cerebro es Newton; el **rol** es orquestador.

Piezas que NO son el orquestador:
- `01-MOOVNET/` — bus de mensajes (transporte).
- `06-ROUTER` / router de modelos — modelos LLM.
- `harness` — herramienta de sesión.


## Posición en el sistema

```
CEO
 └── Newton (:5107)  ← orquestador: recibe la orden, decide, delega
       ├── Einstein (:5106)  ← constructor: escribe código, corre herramientas
       └── <futuros cerebros> (:5108+)  ← descubiertos automáticamente
```

## Principio

- **Newton piensa y delega; no ejecuta.** La ejecución la hace el cerebro
  destinatario (p. ej. Einstein, constructor).
- **Extensible por descubrimiento.** Cualquier carpeta en
  `02-AGENTES/<nombre>/main.py` con `PUERTO`/`PORT` definido queda
  disponible automáticamente vía `GET /cerebros` y el bus MOOVNET.

## Flujo de una orden

1. Llega la orden (`POST /orden` con `objetivo` + `tareas`).
2. Newton descubre los cerebros vivos (`salud_cerebros`).
3. Por cada tarea, delega (`delegar`): `POST {puerto}/task` o `/objetivo`.
4. Registra la orden en `logs/ordenes.jsonl` y en memoria de largo plazo.
5. Devuelve los resultados por cerebro.

## Flujo de skills (descomposición → selección → routing)

1. `task_decomposition`: objetivo → fases/tareas con criterios y dependencias.
2. `agent_selection`: cada tarea → agente real con perfil (sin inventar).
3. `routing_orchestration`: tareas → estrategia, workflow y dependencias
   (valida ciclos y referencias).
4. `workflow_management`: gestiona el ciclo de vida (estados, dependencias,
   reintentos) del workflow producido por el routing.
5. `task_assignment`: asigna cada tarea lista a un agente real.
6. `delegar`: envía cada tarea al agente elegido.

Cada skill tiene cache determinista (`data/<skill>_cache/`) y log JSONL
(`logs/<skill>.jsonl`). Todos validan su plan antes de devolverlo.

## Componentes

| Componente | Ubicación | Rol |
|---|---|---|
| HTTP server | `main.py` | Endpoints :5107 |
| Poderes | `poderes/` | `salud_cerebros`, `delegar`, `planificar`, memoria, `leer_archivo` |
| Memoria | `memoria.py` + `memoria/` | corto/largo plazo (JSON por clave) |
| Logs | `logs.py` + `logs/` | órdenes y auditoría (JSON Lines) |
| Config | `config.yaml` | nombre, rol, puerto, descubrimiento, memoria, logs |
| Prompt sistema | `prompts/system/orquestador.md` | identidad y reglas |

## Observabilidad

- `GET /health` — estado ligero.
- `GET /health/detalle` — health profundo (poderes, dirs, LLM, cerebros,
  escritura); 200 ok / 503 degradado.
- `GET /metrics` — actividad por log, caches, workflows y `etapas`:
  por cada etapa del pipeline: `llamadas`, `ok`, `error`, `tasa_exito`,
  `latencia_promedio_s`, `latencia_max_s`, `errores_esperados` y
  `fallos_reales` (error de validacion de entrada vs error interno).
