# orquestador — Cerebro Orquestador

## Identidad

| Campo | Valor |
|-------|-------|
| Nombre | orquestador |
| Puerto | 5107 |
| Versión | 0.1.0 |
| Rol | Cerebro orquestador de MOOVEX LATAM: recibe órdenes del CEO, descubre los cerebros vivos, planifica y delega tareas. |
| Servicio | `moovex-orquestador.service` (systemd) |

## Endpoints

- `GET /health` — estado
- `GET /poderes` — poderes registrados
- `GET /cerebros` — cerebros descubiertos en `02-AGENTES/<nombre>/` + su health
- `POST /invocar` — `{"nombre":..., "args":{...}}`
- `POST /orden` — `{"objetivo":..., "tareas":[{"cerebro":..,"payload":..}]}` → delega cada tarea
- `POST /task` — recibe envelope MOOVNET `task.request`

## Poderes

| Poder | Descripción |
|-------|-------------|
| `salud_cerebros` | Descubre cerebros en `02-AGENTES/` y consulta su `/health` |
| `delegar` | Envía un `task.request` a un cerebro (`/task`, fallback `/objetivo`) |
| `planificar` | Arma un plan con objetivo + tareas + cerebros disponibles |
| `leer_archivo` | Stub |

## Reglas

- Delega, no ejecuta.
- Nunca inventa: si no hay dato verificado, lo dice.
- Mantiene la coherencia del ecosistema MOOVEX.
