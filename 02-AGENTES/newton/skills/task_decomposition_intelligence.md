# TASK DECOMPOSITION INTELLIGENCE (v1)

Skill del cerebro **Newton** (orquestador de MOOVEX LATAM) para transformar
objetivos y solicitudes complejas en estructuras jerarquicas de trabajo
(fases, tareas, subtareas, actividades) con dependencias, secuencias,
entregables y criterios de aceptacion verificables.

> Implementacion ejecutable: `poderes/poder_task_decomposition.py`
> Poder registrado en Newton: `task_decomposition`
> Guardrail: **autonomo** - solo analiza y devuelve la estructura; NO ejecuta
> tareas, NO delega, NO modifica archivos.

---

## 1. Funcion

Recibe un objetivo (y contexto opcional) y devuelve un **plan estructurado**
en JSON con:

- objetivo original y normalizado,
- alcance (dentro / fuera),
- nivel de complejidad (1-5),
- fases (`main_phases`) con tareas,
- cada tarea con sus 15+ atributos,
- secuencia de ejecucion, grupos de paralelizacion,
- riesgos, supuestos, decisiones pendientes y estado de validacion.

## 2. Reglas operativas

1. No modificar el objetivo original del usuario.
2. No confundir objetivos con actividades.
3. No generar tareas sin proposito identificable.
4. No dividir innecesariamente tareas simples.
5. No omitir requisitos obligatorios.
6. No inventar informacion faltante; marcar supuestos explicitamente.
7. No crear dependencias circulares.
8. No recomendar paralelizacion sin comprobar independencia.
9. No confundir prioridad con secuencia.
10. Cada tarea debe tener: Task ID, nombre, descripcion, objetivo, entradas,
    actividades, dependencias, resultado esperado, entregable, criterios de
    aceptacion, prioridad, esfuerzo estimado, recursos, restricciones, riesgos.
11. Detener la descomposicion cuando la tarea sea atomica (objetivo concreto,
    accion identificable, resultado definido, entradas identificables,
    criterios de aceptacion, condiciones de finalizacion).
12. Mantener trazabilidad entre objetivo, tareas y entregables.

## 3. Esquema de salida (JSON)

```json
{
  "decomposition_id": "string",
  "original_objective": "string",
  "normalized_objective": "string",
  "scope": {"dentro": [], "fuera": []},
  "complexity_level": 1,
  "main_phases": [
    {
      "phase_id": "P1",
      "name": "string",
      "deliverables": [],
      "tasks": [
        {
          "task_id": "T1.1",
          "parent_task_id": "P1",
          "name": "string",
          "description": "string",
          "objective": "string",
          "inputs": [],
          "activities": [],
          "dependencies": [],
          "expected_output": "string",
          "deliverable": "string",
          "acceptance_criteria": [],
          "priority": "P0|P1|P2|P3|P4",
          "estimated_effort": "string",
          "required_resources": [],
          "required_expertise": "string",
          "constraints": [],
          "risks": [],
          "completion_conditions": []
        }
      ]
    }
  ],
  "execution_sequence": [],
  "parallelization_groups": [],
  "risks": [],
  "assumptions": [],
  "pending_decisions": [],
  "validation_status": "pending|validated"
}
```

## 4. Uso

### 4.1 Como poder de Newton (HTTP)

```bash
curl -s -X POST http://127.0.0.1:5107/invocar \
  -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{
    "nombre": "task_decomposition",
    "args": {
      "objetivo": "Lanzar una tienda online de abarrotes importados en El Salvador",
      "contexto": {
        "restricciones": ["presupuesto 5k USD"],
        "decisiones": []
      }
    }
  }'
```

### 4.2 Parametros

| Parametro | Tipo | Requerido | Default | Descripcion |
|---|---|---|---|---|
| `objetivo` | str | si | - | Objetivo o solicitud a descomponer. |
| `contexto` | dict | no | - | Restricciones, decisiones confirmadas, estado actual, etc. |
| `max_tokens` | int | no | 16000 | Presupuesto de tokens de salida (minimo 4000). |
| `timeout_s` | int | no | 300 | Timeout por proveedor LLM (minimo 30). |
| `usar_cache` | bool | no | `true` | Si existe un plan cacheado para el mismo objetivo+contexto, se devuelve sin llama al LLM. |

### 4.3 Respuesta OK

```json
{
  "status": "ok",
  "cerebro": "newton",
  "data": {
    "plan": { },
    "decomposition_id": "string",
    "cache": false,
    "proveedor": "openai|deepseek|groq",
    "modelo": "...",
    "intentos": [],
    "validacion": {"ok": true, "problemas": [], "truncated": false}
  },
  "mensaje": ""
}
```

Si el plan se recupero de cache: `cache` = `true`, `validacion.truncated` = `false`,
`intentos` = `[]`. Si el JSON del LLM vino truncado y hubo que repararlo:
`validation_status` del plan = `"truncated"` y `validacion.truncated` = `true`.

### 4.4 Errores

| Codigo | Causa |
|---|---|
| `E_INVALID` | Falta `objetivo` o `params` no es dict. (`reintentable: false`) |
| `E_CONFIG` | No hay ninguna API key de LLM en el entorno. (`reintentable: false`) |
| `E_LLM` | Todos los proveedores fallaron (incluye respuesta vacia). (`reintentable: false`; en la practica pudo ser fallo de red, revisar `detail`) |
| `E_PARSE` | El LLM no devolvio JSON valido extraible. (`reintentable: false`) |
| `E_VALIDATION` | El plan no paso la validacion: esquema, ids, dependencias inexistentes, ciclos, `execution_sequence` invalida. (`reintentable: false`) |
| `E_IO` | Error de I/O. (`reintentable: true`) |

Cada error incluye `error.reintentable` (bool) para que el orquestador decida
si conviene volver a invocar el poder.

## 5. Proveedores LLM

Cadena con fallback (mismo patron que `find_skills`):

1. **OpenAI** - `OPENAI_API_KEY`, modelo `gpt-6-luna`.
2. **DeepSeek** - `DEEPSEEK_API_KEY`, modelo `deepseek-flash`.
3. **Groq** - `GROQ_API_KEY`, modelo `openai/gpt-oss-120b`.

En systemd las claves se inyectan con `moovex-newton.service.d/llm-keys.conf`
(`EnvironmentFile=/etc/moovex-einstein.env`).

> **Nota operativa:** `gpt-6-luna` y `deepseek-flash` son modelos de
> razonamiento: consumen tokens en razonamiento oculto antes de emitir
> `content`. Con `max_tokens` bajo (< ~4000) devuelven `content` vacio con
> `finish_reason="length"`. El poder por defecto usa 8000 y fuerza minimo 4000.

## 6. Registro / evidencia

- Registro de find_skills (registro por busqueda): `data/find_skills_registry.json`.
- No existe `data/skills_registry.json` todavia; si se crea, registrar:

```json
{
  "cerebro": "newton",
  "skill": "task_decomposition",
  "version": "1.0",
  "estado": "activo",
  "poder": "task_decomposition",
  "archivo_skill": "skills/task_decomposition_intelligence.md",
  "archivo_poder": "poderes/poder_task_decomposition.py"
}
```


## 7. Validacion del plan (`E_VALIDATION`)

Antes de devolver un plan, `_validar_plan` comprueba:

- `main_phases` presente y no vacio; cada fase con `phase_id`.
- Cada tarea con `task_id` unico, `objective` y `acceptance_criteria` no vacios.
- `parent_task_id` coherente con `phase_id` de su fase.
- Dependencias que referencien `task_id` existentes.
- **Sin ciclos** en el grafo de dependencias (DFS).
- `execution_sequence` solo con ids de tareas o fases existentes.

Si falla, la respuesta es `status: error`, `error.code: E_VALIDATION` y
`error.detail` lista hasta 10 problemas (los 20 primeros se registran en el log).

## 8. Cache, logging y metricas

- **Cache**: `data/task_decomposition_cache/<clave>.json`, donde la clave es
  `sha256(objetivo + contexto)[:24]`. Se escribe solo cuando el plan paso la
  validacion y **no** fue reparado. Se puede desactivar con `usar_cache: false`.
- **Log**: `logs/task_decomposition.jsonl` (una linea JSON por invocacion) con
  `ts`, `clave`, `objetivo` (200 chars), `estado`, `duracion_s`, `proveedor`,
  `modelo`, `intentos`, `reparado`, `n_fases`, `n_tareas`, `complexity_level`.
  Los errores registran `error`, `detalle` y `reintentable`.
- El log no contiene el plan completo (solo el plan en cache). Para auditar
  un plan concreto, usar `decomposition_id` y la copia en cache.
