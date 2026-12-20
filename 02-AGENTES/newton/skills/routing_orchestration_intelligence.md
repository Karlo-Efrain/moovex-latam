# ROUTING & ORCHESTRATION INTELLIGENCE (v1)

Skill del cerebro **Newton** (orquestador de MOOVEX LATAM) para disenar la
logica de enrutamiento, distribucion, coordinacion y supervision de tareas
entre agentes, cerebros, skills, herramientas y servicios.

> Implementacion ejecutable: `poderes/poder_routing_orchestration.py`
> Poder registrado en Newton: `routing_orchestration`
> Guardrail: **autonomo** - solo disena rutas y workflows; NO ejecuta ni modifica.

---

## 1. Funcion

Recibe tareas descompuestas (de `task_decomposition`) o un objetivo, mas la
lista de agentes disponibles, y devuelve un **plan de routing** en JSON con:

- `workflow_type` y `routing_strategy`,
- `tasks`: cada una con `task_id`, agente destino, `dependencies`,
  `input_payload`, `expected_output`, `validation_requirements`, etc.,
- `execution_sequence` y `parallelization_groups`,
- `synchronization_points`, riesgos, supuestos y decisiones pendientes.

## 2. Reglas operativas

1. No enrutar a agentes inexistentes.
2. No asumir capacidades no documentadas.
3. Respetar recomendaciones de AGENT SELECTION INTELLIGENCE.
4. Respetar estructura de TASK DECOMPOSITION INTELLIGENCE.
5. No alterar la descomposicion original sin autorizacion.
6. No modificar permisos.
7. No omitir validaciones de seguridad.
8. No distribuir informacion innecesaria.
9. No generar dependencias circulares.
10. No iniciar tareas bloqueadas por dependencias obligatorias.
11. No usar paralelismo con dependencias incompatibles.
12. No asumir disponibilidad sin evidencia.
13. No generar despachos duplicados.
14. No ejecutar reintentos ilimitados.
15. No declarar ejecucion completada sin confirmacion.
16. No inventar endpoints ni mecanismos.
17. No sustituir la autoridad de EINSTEIN.
18. Mantener trazabilidad.
19. Diferenciar decisiones planificadas de operaciones ejecutadas.
20. Usar solo interfaces y servicios realmente disponibles.

## 3. Esquema de salida (JSON)

```json
{
  "routing_id": "string",
  "request_id": "string",
  "workflow_id": "string",
  "workflow_type": "linear|parallel|conditional|hierarchical|distributed|event_driven|cyclic|hybrid|human_in_the_loop|recovery",
  "routing_strategy": "direct|intelligent|dynamic|multi_agent|sequential|parallel|conditional|priority|fallback|event_based|load_aware|human_assisted",
  "tasks": [
    {
      "task_id": "string",
      "destination_component": "string",
      "agent_id": "string",
      "priority": "critical|high|normal|low|background",
      "dependencies": [],
      "required_context": {},
      "input_payload": {},
      "expected_output": "string",
      "execution_constraints": [],
      "security_requirements": [],
      "fallback_strategy": {},
      "validation_requirements": [],
      "routing_status": "pending|validating|ready|queued|dispatched|accepted|running|waiting|completed|failed|retrying|cancelled|timeout|blocked"
    }
  ],
  "execution_sequence": [],
  "parallelization_groups": [],
  "synchronization_points": [],
  "risks": [],
  "assumptions": [],
  "pending_decisions": [],
  "validation_status": "pending|validated"
}
```

### Nota sobre `input_payload`

Para que `delegar` pueda entregar la tarea al cerebro destino, el
`input_payload` debe llevar el contrato utilizable:

```json
{
  "objective": "string",
  "requested_scope": ["..."],
  "additional_constraints": ["..."],
  "expected_output": "string",
  "acceptance_criteria": ["..."]
}
```

`poder_orquestar._objetivo_desde_payload` arma el objetivo del cerebro con
estos campos (mas `deliverable`, `contexto`, `task_id` y el resto de claves).

## 4. Uso

### 4.1 Como poder de Newton (HTTP)

```bash
curl -s -X POST http://127.0.0.1:5107/invocar \
  -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{
    "nombre": "routing_orchestration",
    "args": {
      "tareas": [
        {"task_id": "T1.1", "objective": "Definir requisitos funcionales",
         "expected_output": "Especificacion funcional",
         "acceptance_criteria": ["documento revisado"]}
      ],
      "contexto": {"agentes": ["einstein"]}
    }
  }'
```

### 4.2 Parametros

| Parametro | Tipo | Requerido | Default | Descripcion |
|---|---|---|---|---|
| `tareas` | list | no* | - | Tareas ya descompuestas (de `task_decomposition`). |
| `objetivo` | str | no* | - | Objetivo a enrutar. (*) debe venir `tareas` u `objetivo`. |
| `agentes_disponibles` | list | no | descubiertos | Agentes con perfil (skills, capacidades, rol, estado). |
| `contexto` | dict | no | - | Restricciones, prioridades, etc. |
| `max_tokens` | int | no | 16000 | Presupuesto de tokens de salida (minimo 4000). |
| `timeout_s` | int | no | 90 | Timeout por proveedor LLM (minimo 30). |

### 4.3 Respuesta OK

```json
{
  "status": "ok",
  "cerebro": "newton",
  "data": {
    "plan": { },
    "routing_id": "string",
    "proveedor": "openai|deepseek|groq",
    "modelo": "...",
    "intentos": [],
    "validacion": {"ok": true, "problemas": [], "truncated": false}
  },
  "mensaje": ""
}
```

### 4.4 Errores

| Codigo | Causa |
|---|---|
| `E_INVALID` | Falta `tareas` u `objetivo`, o `params` no es dict. |
| `E_CONFIG` | No hay ninguna API key de LLM en el entorno. |
| `E_LLM` | Todos los proveedores fallaron (incluye respuesta vacia). |
| `E_PARSE` | El LLM no devolvio JSON valido extraible. |
| `E_VALIDATION` | Plan invalido: falta `routing_strategy`, `workflow_type` o `tasks`, o una tarea sin `task_id` ni `agent_id`/`destination_component`. |

## 5. Validacion del plan (`E_VALIDATION`)

`_validar_plan` comprueba:

- `routing_strategy` y `workflow_type` presentes.
- `tasks` es lista no vacia; cada tarea con `task_id` (unico) y
  `agent_id` o `destination_component`.
- `dependencies`: lista; cada dependencia referencia un `task_id` existente.
- **Sin dependencias circulares** (DFS sobre el grafo de dependencias).
- `execution_sequence`: si un item parece un id (`T1`, `P2`, `task-*`),
  debe existir entre las tareas.
- `parallelization_groups`: idem para sus miembros.

## 5.1 Cache y logging

- **Cache**: `data/routing_orchestration_cache/<clave>.json`; clave
  `sha256(tareas+objetivo+agentes+contexto)[:24]`. Solo guarda planes
  validados y no reparados. `usar_cache: false` lo desactiva.
- **Log**: `logs/routing_orchestration.jsonl` con `ts`, `objetivo`,
  `estado`, `duracion_s`, `cache`, `clave`, `routing_id`, `proveedor`,
  `modelo`, `intentos`, `reparado`, `n_tareas`, `workflow_type`,
  `routing_strategy`. Errores: `error`, `problemas` o `detalle`.

## 6. Proveedores LLM

Cadena con fallback:

1. **OpenAI** - `OPENAI_API_KEY`, modelo `gpt-6-luna` (`reasoning_effort: none`).
2. **DeepSeek** - `DEEPSEEK_API_KEY`, modelo `deepseek-flash`.
3. **Groq** - `GROQ_API_KEY`, modelo `openai/gpt-oss-120b`.

Claves por systemd: `moovex-newton.service.d/llm-keys.conf`
(`EnvironmentFile=/etc/moovex-einstein.env`).

## 7. Registro / evidencia

- Registro de skills de Newton: `data/skills_registry.json` (clave
  `newton.routing_orchestration`).
- Log por invocacion: `logs/routing_orchestration.jsonl`.
