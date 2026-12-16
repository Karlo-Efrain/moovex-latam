# Newton — Cerebro Orquestador

## Identidad

| Campo | Valor |
|-------|-------|
| Nombre | Newton |
| Rol | **Orquestador** del sistema MOOVEX LATAM |
| Puerto | 5107 |
| Versión | 0.1.0 |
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
| `delegar` | Envía la tarea a un cerebro (`/task`, fallback `/objetivo`) |
| `planificar` | Arma un plan con objetivo + tareas + cerebros disponibles |
| `leer_archivo` | Stub |

## Reglas

- Delega, no ejecuta.
- Nunca inventa: si no hay dato verificado, lo dice.
- Mantiene la coherencia del ecosistema MOOVEX.
