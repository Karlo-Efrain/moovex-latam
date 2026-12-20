# Manual de uso — Newton

## Arranque

```
cd /home/opc/moovex-latam-v3/02-AGENTES/newton
python3 main.py
```

Servicio: `sudo systemctl start moovex-newton` (`:5107`)

## Endpoints

| Método | Ruta | Uso |
|---|---|---|
| GET | `/health` | estado |
| GET | `/cerebros` | cerebros vivos + health |
| GET | `/poderes` | poderes registrados |
| GET | `/ordenes?limite=N` | últimas órdenes |
| POST | `/invocar` | `{"nombre":..,"args":{..}}` |
| POST | `/orden` | `{"objetivo":..,"tareas":[{"cerebro":..,"payload":{..}}]}` |
| POST | `/task` | envelope MOOVNET |

## Autenticación

Por defecto los endpoints están abiertos. La auth es **opt-in**: se activa
con `NEWTON_AUTH=on` en el entorno del servicio. Con ella activa, añade el
token a toda llamada salvo `/health`, `/` y `/poderes`:

- `-H "X-Newton-Token: $NEWTON_TOKEN"`
- `-H "X-Bus-Token: $NEWTON_TOKEN"`
- `-H "Authorization: Bearer $NEWTON_TOKEN"`
- `?token=$NEWTON_TOKEN`
- `"token": "..."` en el body JSON

```
curl -X POST http://127.0.0.1:5107/invocar \
  -H 'Content-Type: application/json' \
  -d '{"nombre":"task_decomposition","args":{"objetivo":"..."}}'
```

## Skills

```
# descomponer
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"task_decomposition","args":{"objetivo":"..."}}'
# seleccionar agente
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"agent_selection","args":{"objetivo":"..."}}'
# armar routing
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"routing_orchestration","args":{"objetivo":"..."}}'
```

Cada skill acepta `usar_cache: false` para saltar el cache.
Logs: `logs/task_decomposition.jsonl`, `logs/agent_selection.jsonl`,
`logs/routing_orchestration.jsonl`.

## Workflow management

```
# iniciar un workflow desde el plan de routing
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{"nombre":"workflow_management","args":{"accion":"iniciar","plan":{...}}}'
# que sigue
curl ... -d '{"nombre":"workflow_management","args":{"accion":"siguiente","workflow_id":"wf1"}}'
# marcar una tarea
curl ... -d '{"nombre":"workflow_management","args":{"accion":"marcar","workflow_id":"wf1","task_id":"T1","estado":"completed"}}'
# estado / listar / cancelar
curl ... -d '{"nombre":"workflow_management","args":{"accion":"estado","workflow_id":"wf1"}}'
curl ... -d '{"nombre":"workflow_management","args":{"accion":"listar"}}'
curl ... -d '{"nombre":"workflow_management","args":{"accion":"cancelar","workflow_id":"wf1"}}'
```

Estados de tarea: `pending|ready|running|completed|failed|blocked`.
Estados de workflow: `pending|running|blocked|completed|failed|cancelled`.
Persistencia: `data/workflow_management/<workflow_id>.json`.

## Ejemplo de orden

```
curl -X POST http://127.0.0.1:5107/orden -H 'Content-Type: application/json' \
  -d '{"objetivo":"saludar","tareas":[{"cerebro":"einstein","payload":{"objetivo":"hola"}}]}'
```

## Memoria

Tipos: `corto` (TTL 24 h por defecto) y `largo` (sin TTL). El directorio se
puede cambiar con `MOOVEX_MEMORIA_DIR` (útil para tests/entornos aislados).

```
# guardar
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"memoria_guardar","args":{"tipo":"largo","clave":"clave1","valor":{"x":1}}}'
# leer
curl ... -d '{"nombre":"memoria_leer","args":{"tipo":"largo","clave":"clave1"}}'
# listar
curl ... -d '{"nombre":"memoria_listar","args":{"tipo":"largo"}}'
# buscar por texto
curl ... -d '{"nombre":"memoria_buscar","args":{"tipo":"largo","texto":"palabra"}}'
# purgar expirados (o por patrón de clave)
curl ... -d '{"nombre":"memoria_purgar","args":{"tipo":"largo"}}'
curl ... -d '{"nombre":"memoria_purgar","args":{"tipo":"largo","patron":"prefijo_"}}'
# estado
curl ... -d '{"nombre":"memoria_info","args":{}}'
```
