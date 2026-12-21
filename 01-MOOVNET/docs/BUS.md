# MOOVNET Bus — v0.3.0

Bus de mensajes y enrutador de tareas de MOOVEX LATAM (puerto **5100**, solo `127.0.0.1`).

## Endpoints

| Método | Ruta | Auth | Descripción |
|--------|------|------|-------------|
| GET | `/health` | no | Estado básico |
| GET | `/health/detalle` | no | Cerebros vivos, rutas y estado del bus |
| GET | `/metrics` | no | Métricas Prometheus |
| GET | `/ui` | no | Panel HTML del bus |
| GET | `/task/{job_id}` | no | Estado de un job (SQLite) |
| GET | `/audit` | sí | Eventos (`?job_id=&status=&limit=`) |
| GET | `/api/clientes` | sí | Lista clientes (PostgreSQL) |
| POST | `/task` | sí | Enruta un `task.request` por skill |
| POST | `/upload` | sí | Sube un archivo (multipart, max 10 MB) |
| POST | `/api/clientes` | sí | Crea un cliente |

Auth: header `X-Bus-Token: <BUS_TOKEN>`.

## Enrutado de tareas

`POST /task` recibe un envelope MOOVNET:

```json
{"id":"...","ts":"...","from":"moovnet","to":"moovnet",
 "type":"task.request","payload":{"skill":"dr_strange","objetivo":"..."}}
```

- `skill` se busca en `05-CONFIG/routes.yaml`.
- La ruta indica `agent` y `port`; el bus hace `POST http://127.0.0.1:<port>/task`
  con `from` reescrito a `moovnet` y `correlation_id`.
- Sin ruta → `task.error` `E_NO_ROUTE`.
- Agente caído → `task.error` `E_AGENT_DOWN`.
- Ruta `type: async` → encola en `jobs.db` (requiere worker; hoy no hay).

## Observabilidad

`/metrics` (Prometheus):

```
moovnet_uptime_seconds 5
moovnet_version{version="0.3.0"} 1
moovnet_jobs_total 24
moovnet_jobs_queued 0
moovnet_jobs_running 0
moovnet_jobs_done 17
moovnet_jobs_failed 7
moovnet_jobs_eventos 49
moovnet_cerebro_vivo{nombre="dr-strange",puerto="5108"} 1
```

## Límites y seguridad

- Body `POST /task` y `/upload`: máx **10 MB** (`E_PAYLOAD_TOO_LARGE`).
- `/audit`: `limit` con tope **1000** (`MOOVNET_AUDIT_LIMIT`).
- `POST/GET` `/task/{id}`: requiere `X-Bus-Token`.
- Rate limit: **240 req / 60 s por IP** (`MOOVNET_RATE_LIMIT`).
- Backlog del socket: **64** (`MOOVNET_BACKLOG`).
- CORS: `Access-Control-Allow-*` + preflight `OPTIONS`
  (`MOOVNET_CORS_ORIGINS`, default `*`).
- MIME whitelist en `/upload`.
- Path traversal bloqueado en nombre de archivo.
- Headers: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`,
  `Referrer-Policy: no-referrer`.

## Servicio

```
systemctl status moovex-moovnet
EnvironmentFile=/etc/moovex-moovnet.env
```

## Pendientes conocidos

- **Worker de cola**: `jobqueue.claim_next_job()` no tiene quién lo llame;
  hoy ninguna ruta es `async`, pero si se añade una se quedaría encolada.
- Carpetas `pipeline/`, `consolidators/`, `quality_gate/`, `failure_handler/`,
  `audit_log/` siguen vacías (el audit real va a `moovex-runtime/logs/audit/`).
