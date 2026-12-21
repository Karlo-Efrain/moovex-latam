# WORKFLOW MANAGEMENT INTELLIGENCE (v1)

Skill de Newton que gestiona el **ciclo de vida** de un workflow ya diseñado
por ROUTING & ORCHESTRATION INTELLIGENCE. No ejecuta tareas: es la máquina
de estados que coordina su avance.

- Poder: `workflow_management`
- Código: `poderes/poder_workflow_management.py`
- Registro: `data/skills_registry.json` → `newton.workflow_management`
- Persistencia: `data/workflow_management/<workflow_id>.json`
- **No usa cache**: el estado del workflow es mutable (cambia con cada
  accion) y vive en `data/workflow_management/`; no hay
  `workflow_management_cache/`. Por eso `/metrics` no lo reporta.
- Log: `logs/workflow_management.jsonl`

## 1. Cuándo usarla

| Quiero… | Acción |
|---|---|
| Crear el estado de un workflow desde un plan de routing | `iniciar` |
| Saber qué tarea sigue | `siguiente` |
| Cambiar el estado de una tarea | `marcar` |
| Consultar el workflow completo | `estado` |
| Listar workflow | `listar` |
| Cancelar un workflow | `cancelar` |
| Reintentar una tarea fallida | `reintentar` |

## 2. Modelo de estados

### Tarea

```
pending → ready → running → completed
                    ↘ failed → (reintentar) → ready
        → blocked (manual)
```

- `pending`: recién creada
- `ready`: todas sus dependencias están `completed` (se calcula solo)
- `running`: en ejecución
- `completed`: terminada (estado final)
- `failed`: falló (permite `reintentar` y cuenta `intentos`)
- `blocked`: detenida manualmente

### Workflow

`pending` · `running` · `blocked` · `completed` · `failed` · `cancelled`

Se recalcula solo tras cada cambio: completo si todas las tareas están
`completed`; `failed` si hay fallidas y no quedan pendientes; `blocked` si
hay tareas bloqueadas; `running` si hay completadas o en curso.

## 3. Transiciones legales (`marcar`)

| Desde | Se puede pasar a |
|---|---|
| `pending` | `ready`, `blocked` |
| `ready` | `running`, `pending`, `blocked` |
| `running` | `completed`, `failed`, `blocked` |
| `failed` | `ready`, `blocked`, `completed` |
| `blocked` | `pending`, `ready`, `running` |
| `completed` | — (final) |

Cualquier otra transición devuelve `E_INVALID` con el detalle de lo permitido.
No se puede saltar de `pending`/`ready` directamente a `completed`: hay que
pasar por `running`.

## 4. Garantías

1. **Validación del plan** en `iniciar`: tasks no vacío, `task_id` único y
   válido, dependencias existentes, **sin ciclos** (DFS), y cada tarea con
   `agent_id` o `destination_component`. Si no, `E_VALIDATION`.
2. **Precondición de dependencias**: marcar `running` exige que todas las
   dependencias estén `completed`; si no, `E_PRECONDITION` con las que faltan.
3. **Siguiente calculado**, no configurado: una tarea solo es `ready` cuando
   sus dependencias están `completed`.
4. **Dependencias fallidas** bloquean a sus dependientes:
   `siguiente` devuelve `bloqueadas_por_dependencia`.
5. **Escritura atómica** (tmp + `os.replace`): no se corrompe el estado.
6. **Id conflictivo**: `iniciar` con un `workflow_id` existente → `E_CONFLICT`.
7. **Trazabilidad**: cada cambio queda en `historial` con timestamp.

## 5. Acciones

### `iniciar`
```json
{"accion":"iniciar","plan":{ /* plan de routing: workflow_id, tasks, dependencies */ }}
```
Devuelve `workflow` con `siguiente` calculado y `estado: pending`.

### `siguiente`
```json
{"accion":"siguiente","workflow_id":"wf-123"}
```
Devuelve `siguiente` (lista de task_ids listas), `hay_siguiente`,
`bloqueadas_por_dependencia`.

### `marcar`
```json
{"accion":"marcar","workflow_id":"wf-123","task_id":"T1",
 "estado":"completed","nota":"opcional"}
```

### `reintentar`
```json
{"accion":"reintentar","workflow_id":"wf-123","task_id":"T1"}
```
Solo sobre una tarea `failed`; la pasa a `ready`.

### `estado` / `listar` / `cancelar`
```json
{"accion":"estado","workflow_id":"wf-123"}
{"accion":"listar"}
{"accion":"cancelar","workflow_id":"wf-123"}
```

## 6. Errores

| Código | Cuándo | Reintentable |
|---|---|---|
| `E_INVALID` | params mal formados, acción/estado inválido, transición ilegal | no |
| `E_VALIDATION` | plan inválido (deps inexistentes, ciclos, task sin destino) | no |
| `E_PRECONDITION` | `running` con dependencias sin completar | no |
| `E_NOT_FOUND` | workflow o task inexistente | no |
| `E_CONFLICT` | `workflow_id` ya existe | no |
| `E_INTERNAL` | fallo inesperado | sí |

## 7. Ejemplo HTTP

```bash
TOKEN=$(grep '^MOOVEX_AGENTS_TOKEN=' /etc/moovex-einstein.env | cut -d= -f2)
H=(-H 'Content-Type: application/json' -H "X-Newton-Token: $TOKEN")

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"workflow_management","args":{"accion":"iniciar","plan":{
       "workflow_id":"wf-demo","workflow_type":"linear",
       "tasks":[{"task_id":"T1","agent_id":"einstein"},
                {"task_id":"T2","agent_id":"einstein","dependencies":["T1"]}]}}}'

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"workflow_management","args":{"accion":"siguiente","workflow_id":"wf-demo"}}'

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"workflow_management","args":{"accion":"marcar","workflow_id":"wf-demo",
       "task_id":"T1","estado":"running"}}'

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"workflow_management","args":{"accion":"marcar","workflow_id":"wf-demo",
       "task_id":"T1","estado":"completed"}}'
```

## 8. Flujo completo del sistema

```
task_decomposition     → fases/tareas
       ↓
agent_selection        → agente por tarea
       ↓
routing_orchestration  → workflow_id, tasks, dependencies, strategy
       ↓
workflow_management    → ciclo de vida (este skill)
       ↓
delegar                → ejecución por cerebro
```
