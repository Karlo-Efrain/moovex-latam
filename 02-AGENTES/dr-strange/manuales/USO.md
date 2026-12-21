# Manual de uso — DR-STRANGE

## Arranque

```
systemctl start moovex-dr-strange     # :5108
curl http://127.0.0.1:5108/health
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Identidad |
| GET | `/health` | Estado |
| GET | `/health/detalle` | Chequeo profundo |
| GET | `/poderes` | Poderes registrados |
| GET | `/metrics` | Fundamentos, skills, logs |
| POST | `/invocar` | `{"nombre": "...", "args": {...}}` |
| POST | `/task` | Envelope MOOVNET (`task.request`) — delegación |
| POST | `/objetivo` | `{"objetivo": "..."}` — objetivo textual |

## Poderes

### `listar_fundamentos`
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_fundamentos","args":{}}'
```

### `estado_fundamento`
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"estado_fundamento","args":{"fundamento_id":"DRS-07"}}'
```

### `listar_skills`
```bash
# todos
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_skills","args":{}}'
# por fundamento (DRS-99 -> E_NOT_FOUND)
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"listar_skills","args":{"fundamento_id":"DRS-08"}}'
```

### `consultar_llm` (motor Gemini)
```bash
curl -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_llm","args":{"pregunta":"Que es el VaR?"}}'
```
Opciones: `usar_cache` (default `true`, cache 24h en `data/llm_cache/`),
`sistema` (sobrescribe el prompt de `prompts/system_dr_strange.txt`).

Respuesta:
```json
{"status":"ok","data":{"respuesta":"...","proveedor":"gemini",
 "modelo":"gemini-3.5-flash-lite","usage":{...},"latencia_ms":1200,
 "real_execution":false,"cache":false}}
```

## Reglas

- Gobernanza: **Einstein** es la autoridad superior.
- `real_execution: false` — solo análisis y simulación.
- Las credenciales viven en `/etc/moovex-dr-strange.env` (no en el cerebro).
- Cada invocación se registra en `logs/` (audit trail).

## Delegación (MOOVNET)

Newton delega con `POST /task` (envelope `task.request`):

```bash
curl -X POST localhost:5108/task -H 'Content-Type: application/json' -d '{
  "id": "t1", "from": "newton", "to": "dr-strange",
  "type": "task.request",
  "payload": {"objetivo": "analiza el oro"}
}'
```

Respuesta: `{"ok":true,"status":"ok","resultado":"...","proveedor":"gemini",...}`.

`POST /objetivo` acepta `{"objetivo": "..."}` (+ `max_iter` opcional) y usa el
mismo motor. Ambos ejecutan solo análisis (`real_execution: false`).
