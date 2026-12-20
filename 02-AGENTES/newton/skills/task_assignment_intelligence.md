# TASK ASSIGNMENT INTELLIGENCE (v1)

Skill de Newton que **asigna tareas de un workflow a agentes reales**.

Es el eslabón entre WORKFLOW MANAGEMENT (que dice qué tarea está lista) y
DELEGAR (que ejecuta). Responde: «esta tarea lista, ¿a qué agente real se
asigna, con qué perfil y con qué evidencia?».

- Poder: `task_assignment`
- Código: `poderes/poder_task_assignment.py`
- Registro: `data/skills_registry.json` → `newton.task_assignment`
- Persistencia: `data/task_assignment/<workflow_id>.json`
- Log: `logs/task_assignment.jsonl`

## 1. Cuándo usarla

| Quiero… | Acción |
|---|---|
| Ver qué tareas del workflow no tienen agente asignado | `pendientes` |
| Asignar una tarea a un agente | `asignar` |
| Cambiar de agente una tarea ya asignada | `reasignar` |
| Ver todas las asignaciones | `listar` |
| Proponer asignaciones con LLM (con justificación) | `planificar` |

## 1.1 Dos modos

- **Determinista (CRUD)**: `asignar`, `reasignar`, `listar`, `pendientes`.
  Reglas fijas, sin costo de LLM. Es la vía para ejecutar decisiones ya tomadas.
- **LLM (`planificar`)**: propone la asignación de TODAS las tareas listas con
  justificación, compatibilidad y confianza. Usa la cadena
  OpenAI → DeepSeek → Groq (con cache 7 días). **El LLM propone, las reglas
  deciden**: cada propuesta se valida con las mismas reglas deterministas
  (agente real, skills requeridas, no caído) y las rechazadas se devuelven en
  `sin_asignar` con su motivo.

Respuesta de `planificar`:
```json
{
  "assignments": [{"task_id":"T1","agent_id":"einstein",
                   "justificacion":"...","confianza":"alta"}],
  "sin_asignar": [{"task_id":"T2","motivo":"..."}],
  "assignment_batch_id": "b-000001",
  "proveedor": "openai", "modelo": "gpt-6-luna", "cache": false
}
```

## 2. Garantías

### Validación de las propuestas LLM (`planificar`)

El LLM propone; estas reglas deterministas deciden (cada rechazo va a
`sin_asignar` con su motivo):

1. **Schema**: `task_id`/`agent_id` strings; `confianza` ∈ {alta, media, baja}
   (si no, se normaliza a `null`).
2. **Existencia**: `task_id` en el workflow y `agent_id` entre los reales.
3. **Aptitud**: skills requeridas presentes y agente no caído.
4. **Sin duplicados**: una tarea propuesta más de una vez → rechazo.
5. **Estado asignable**: tarea `ready`/`pending` y **dependencias completadas**.
6. **Carga**: un agente no excede `max_por_agente` tareas activas
   (`TA_MAX_POR_AGENTE`, default 1; cuenta las ya asignadas + las propuestas).
7. **Re-validación al aplicar**: si el estado cambió entre `planificar` y
   `aplicar`, no se persiste nada inválido.
8. **Cache con estado**: la clave incluye las asignaciones actuales, así un
   plan obsoleto no se reutiliza.

1. **Solo agentes reales**: `agent_id` debe existir entre los cerebros vivos
   (`descubrir_cerebros()`). Si no → `E_NOT_FOUND` con los candidatos aptos.
2. **Aptitud verificada**: si la tarea trae `required_skills` /
   `skills_requeridas`, todas deben aparecer en el perfil del agente (rol,
   skills, capacidades). Si falta alguna → `E_PRECONDITION` con las que faltan.
3. **Disponibilidad**: no se asigna a un agente caído (`down`, `unavailable`,
   `caido`, `muerto`, `error`, `failed`). `available` y `unknown` se aceptan.
4. **Estado de la tarea**: no se asigna si no está `ready` o `pending`, salvo
   `forzar=true` → `E_PRECONDITION`.
5. **Un agente a la vez**: un agente con otra tarea activa no recibe una
   segunda, salvo `allow_parallel=true` → `E_CONFLICT`.
6. **Sin duplicados**: asignar una tarea ya asignada → `E_CONFLICT`
   (para cambiarla: `reasignar`).
7. **Reasignación registrada**: guarda `reasignado_de` con el agente anterior.
8. **Escritura atómica** (tmp + `os.replace`): no corrompe el estado.

## 3. Acciones

### `pendientes`
```json
{"accion":"pendientes","workflow_id":"wf-123"}
```
Devuelve las tareas sin asignar, con sus `candidatos_aptos` (agentes reales
que cumplen las skills requeridas).

### `asignar`
```json
{"accion":"asignar","workflow_id":"wf-123","task_id":"T1",
 "agent_id":"einstein","forzar":false,"allow_parallel":false,"nota":"..."}
```
Si no se pasa `agent_id`, usa el `agente` sugerido por el workflow.

### `reasignar`
```json
{"accion":"reasignar","workflow_id":"wf-123","task_id":"T1","agent_id":"newton"}
```

### `listar`
```json
{"accion":"listar"}
```

### `planificar` (LLM)
```json
{"accion":"planificar","workflow_id":"wf-123","aplicar":true,"usar_cache":true}
```
Propone asignaciones para las tareas `ready`/`pending` sin asignar. Devuelve
`assignments` + `sin_asignar` + `proveedor`/`modelo`.

Con `aplicar: true`, las propuestas que pasan las reglas se persisten como
asignaciones (campo `aplicadas`) y se actualiza el workflow; lo que ya estaba
asignado o no es asignable va a `omitidas`. El LLM propone, las reglas deciden.

## 4. Errores

| Código | Cuándo | Reintentable |
|---|---|---|
| `E_INVALID` | acción/params inválidos | no |
| `E_NOT_FOUND` | workflow, tarea o agente inexistente | no |
| `E_PRECONDITION` | tarea no lista, agente no apto, skills faltantes | no |
| `E_CONFLICT` | tarea ya asignada, agente ocupado | no |
| `E_INTERNAL` | fallo inesperado | sí |

## 5. Flujo completo

```
task_decomposition     → fases/tareas
       ↓
agent_selection        → agente por tarea
       ↓
routing_orchestration  → workflow_id, tasks, dependencies, strategy
       ↓
workflow_management    → ciclo de vida (pending→ready→running→…)
       ↓
task_assignment        → asigna tarea lista a agente real  ★ ESTE SKILL
       ↓
delegar                → ejecución por cerebro
```

## 6. Ejemplo HTTP

```bash
H=(-H 'Content-Type: application/json')

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"task_assignment","args":{"accion":"pendientes","workflow_id":"wf-demo"}}'

curl -s -X POST http://127.0.0.1:5107/invocar "${H[@]}" \
  -d '{"nombre":"task_assignment","args":{"accion":"asignar","workflow_id":"wf-demo",
       "task_id":"T1","agent_id":"einstein"}}'
```
