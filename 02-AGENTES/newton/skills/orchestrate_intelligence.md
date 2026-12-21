# ORCHESTRATION PIPELINE (v1)

Skill de Newton que ejecuta el **pipeline completo fin-a-fin** en una sola
llamada:

```
task_decomposition → agent_selection → routing_orchestration
        → workflow_management → task_assignment [→ delegar]
```

Responde a «dame el plan completo para este objetivo» sin encadenar poderes
a mano. Cada etapa queda trazada.

- Poder: `orchestrate`
- Código: `poderes/poder_orchestrate.py`
- Log: `logs/orchestrate.jsonl`

## 1. Uso

```json
{"objetivo":"Escribir un modulo Python con tests unitarios"}
```

Opcionales: `contexto` (dict), `ejecutar` (bool, delega la primera tarea
lista), `workflow_id` (reutiliza uno existente), `usar_cache` (default true).

## 2. Qué devuelve

```json
{
  "objetivo": "...",
  "workflow_id": "workflow-...",
  "etapas": {
    "task_decomposition": {"ok": true, "cache": false, "n_fases": 1},
    "agent_selection":    {"ok": true, "primary": "einstein"},
    "routing_orchestration": {"ok": true, "n_tareas": 1},
    "workflow_management": {"ok": true, "estado": "pending", "siguiente": ["task-..."]},
    "task_assignment":    {"ok": true, "proveedor": "openai", "modelo": "gpt-6-luna",
                           "n_propuestas": 2, "n_aplicadas": 2,
                           "aplicadas": [{"task_id":"task-1","agent_id":"einstein"}]}
  },
  "workflow": {...},
  "asignacion": {...},
  "ejecucion": null
}
```

## 3. Garantías

1. **Error con etapa visible**: si algo falla devuelve
   `"fallo en routing_orchestration: ..."`, no un error genérico.
2. **Flujo de datos real**: cada etapa consume la anterior (no se re-pide).
3. **No ejecuta** salvo `ejecutar=true` (delega la primera tarea lista y la
   marca `running` en el workflow).
4. **Idempotente**: si el `workflow_id` ya existe (`E_CONFLICT`), toma su
   estado en vez de fallar.
5. **Trazabilidad**: log por invocación con etapa y estado.
6. **Asignación con LLM + reglas**: la etapa 5 llama a `task_assignment.planificar`
   con `aplicar=true` (LLM propone el reparto de todas las tareas listas; las
   reglas deterministas validan y aplican). Si `planificar` falla, cae a
   `asignar` determinista de la primera tarea (fallback).
7. **Retry por etapa**: las etapas LLM (`task_decomposition`, `agent_selection`,
   `routing_orchestration`) reintentan hasta `reintentos` (default 2, max 5)
   con backoff exponencial (0.5s, 1s, 2s) cuando el error es una respuesta
   LLM inválida/transitoria (`E_PARSE`, `E_VALIDATION`, `E_INTERNAL`, `E_LLM`,
   `E_TIMEOUT`, `E_UPSTREAM`). Los reintentos van **sin cache** y cada etapa
   reporta `intentos`.

## 4. Relación con los otros skills

| Skill | Rol en el pipeline |
|---|---|
| `task_decomposition` | fases/tareas |
| `agent_selection` | agente por tarea |
| `routing_orchestration` | workflow_id, tasks, dependencies |
| `workflow_management` | ciclo de vida |
| `task_assignment` | asigna tarea lista a agente real |
| `delegar` | ejecución (opcional con `ejecutar=true`) |

## 5. Endpoints premium

- `GET /health/detalle` — health profundo (poderes, dirs, LLM, cerebros,
  escritura); 200 ok / 503 degradado.
- `GET /metrics` — conteo por log JSONL, caches, workflows.

## 6. Ejemplo

```bash
curl -s -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"orchestrate","args":{"objetivo":"Escribir un modulo Python con tests"}}'
```
