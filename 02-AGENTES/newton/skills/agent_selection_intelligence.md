# AGENT SELECTION INTELLIGENCE (v1)

Skill del cerebro **Newton** (orquestador de MOOVEX LATAM) para analizar los
requisitos de una tarea y evaluar los agentes registrados, identificando cual
posee las capacidades, especialidades, skills, compatibilidad tecnica,
permisos y condiciones operativas mas adecuadas.

> Implementacion ejecutable: `poderes/poder_agent_selection.py`
> Poder registrado en Newton: `agent_selection`
> Guardrail: **autonomo** - solo evalua y recomienda; NO asigna ni ejecuta.

---

## 1. Funcion

Recibe una tarea (o un objetivo) y una lista de agentes con su perfil, y
devuelve una **evaluacion estructurada** en JSON con:

- requisitos derivados de la tarea (`task_requirements`),
- agentes candidatos evaluados (`candidate_agents`) con `selection_score`,
  `suitability` (S0-S4) y justificacion,
- criterios de seleccion ponderados (`selection_criteria`),
- `primary_candidate`, `alternative_candidates` y `rejected_candidates`,
- `multidisciplinary_requirements` (si hace falta mas de un agente),
- `selection_confidence`, riesgos, informacion faltante y decisiones pendientes.

## 2. Reglas operativas

1. No inventar agentes.
2. No inventar capacidades.
3. No inventar skills registrados.
4. No atribuir especialidades sin evidencia.
5. No seleccionar solo por coincidencia de palabras clave.
6. No confundir registro con disponibilidad.
7. No confundir disponibilidad con capacidad.
8. No confundir experiencia con especializacion.
9. No asumir que un agente puede ejecutar todos los skills.
10. No recomendar agentes que incumplan requisitos obligatorios.
11. No ignorar restricciones de seguridad.
12. No ignorar permisos.
13. No utilizar informacion desactualizada como vigente.
14. No presentar inferencias como informacion confirmada.
15. No ocultar incertidumbres.
16. No generar puntuaciones sin criterios definidos.
17. No permitir que una puntuacion compense permisos obligatorios inexistentes.
18. No seleccionar agentes incompatibles para tareas criticas.
19. No incorporar especialistas innecesarios.
20. No duplicar responsabilidades.
21. No modificar perfiles oficiales sin autorizacion.
22. No modificar permisos.
23. No crear agentes automaticamente.
24. No ejecutar tareas asignadas a los agentes.
25. No distribuir tareas.
26. No sustituir las funciones de MOOVNET.
27. No sustituir las decisiones de Einstein.
28. No afirmar que un agente fue asignado sin confirmacion.
29. Mantener trazabilidad de las evaluaciones.
30. Justificar las recomendaciones.
31. Identificar alternativas cuando existan.
32. Informar cuando ningun agente sea adecuado.
33. Si ningun agente cubre la tarea: `primary_candidate = null` y
    `multidisciplinary_requirements.required = true` indicando en `specialists`
    el `agent_id` de los candidatos evaluados que cubren cada especialidad.
    Un plan sin `primary_candidate` y sin `specialists` con `agent_id` se
    considera invalido.

## 3. Esquema de salida (JSON)

```json
{
  "selection_id": "string",
  "task_id": "string",
  "request_id": "string",
  "project_id": "string",
  "original_task": "string",
  "task_requirements": {
    "objective": "string",
    "expected_output": "string",
    "operation_type": "string",
    "domain": "string",
    "complexity": 1,
    "required_capabilities": [],
    "required_skills": [],
    "required_expertise": [],
    "required_tools": [],
    "dependencies": [],
    "constraints": [],
    "security_requirements": [],
    "permissions_needed": [],
    "criticality": "low|medium|high|critical",
    "acceptance_conditions": []
  },
  "candidate_agents": [
    {
      "agent_id": "string",
      "name": "string",
      "type": "generalist|specialist|technical|research|analytical|operational|security|devops|development|validation|coordinator|multimodal",
      "primary_expertise": "string",
      "secondary_expertise": [],
      "capabilities": [],
      "skills": [],
      "tools": [],
      "permissions": [],
      "availability": "available|busy|limited|unavailable|maintenance|disabled|unknown",
      "workload": "string",
      "historical_performance": "string",
      "capability_matching": {},
      "skill_coverage": {},
      "technical_compatibility": "confirmed|unknown|incompatible",
      "permission_compatibility": "confirmed|unknown|incompatible",
      "suitability": "S0|S1|S2|S3|S4",
      "selection_score": 0,
      "selection_justification": "string",
      "risks": [],
      "missing_information": []
    }
  ],
  "selection_criteria": [
    {"criterion": "capability_match", "weight": 25, "score": 0},
    {"criterion": "expertise_match", "weight": 20, "score": 0},
    {"criterion": "skill_coverage", "weight": 15, "score": 0},
    {"criterion": "technical_compatibility", "weight": 10, "score": 0},
    {"criterion": "experience_evidence", "weight": 10, "score": 0},
    {"criterion": "permission_compatibility", "weight": 10, "score": 0},
    {"criterion": "availability_workload", "weight": 5, "score": 0},
    {"criterion": "historical_performance", "weight": 5, "score": 0}
  ],
  "primary_candidate": "string|null",
  "alternative_candidates": [],
  "multidisciplinary_requirements": {
    "required": true,
    "specialists": [{"agent_id": "...", "specialty": "..."}],
    "combination": [],
    "coverage": "string"
  },
  "selection_confidence": "low|medium|high",
  "identified_risks": [],
  "missing_information": [],
  "rejected_candidates": [{"agent_id": "...", "reason": "..."}],
  "pending_decisions": [],
  "validation_status": "pending|validated",
  "selection_version": "1"
}
```

## 4. Uso

### 4.1 Como poder de Newton (HTTP)

```bash
curl -s -X POST http://127.0.0.1:5107/invocar \
  -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{
    "nombre": "agent_selection",
    "args": {
      "objetivo": "Migrar una base de datos a Postgres 17",
      "contexto": {"prioridad": "alta"}
    }
  }'
```

Si no se pasa `agentes`, el poder usa `descubrir_cerebros()` (perfil real de
cada cerebro: `skills`, `capacidades`, `rol` y `estado`).

### 4.2 Parametros

| Parametro | Tipo | Requerido | Default | Descripcion |
|---|---|---|---|---|
| `tarea` | dict | no* | - | Tarea ya descompuesta (de `task_decomposition`). |
| `objetivo` | str | no* | - | Objetivo a evaluar. (*) debe venir `tarea` u `objetivo`. |
| `agentes` | list | no | descubiertos | Agentes con perfil (skills, capacidades, rol, estado). |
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
    "selection_id": "string",
    "primary_candidate": "string|null",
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
| `E_INVALID` | Falta `tarea` u `objetivo`, o `params` no es dict. |
| `E_CONFIG` | No hay ninguna API key de LLM en el entorno. |
| `E_LLM` | Todos los proveedores fallaron (incluye respuesta vacia). |
| `E_PARSE` | El LLM no devolvio JSON valido extraible. |
| `E_VALIDATION` | Plan sin seleccion verificable: `primary_candidate` vacio/inexistente y `specialists` sin `agent_id` de `candidate_agents`; falta `selection_id`, `task_requirements` o `candidate_agents`. |

## 5. Validacion del plan (`E_VALIDATION`)

`_validar_plan` comprueba:

- `selection_id`, `task_requirements` y `candidate_agents` presentes.
- `primary_candidate` textual nulo (`"none"`, `"null"`, `""`, `"ninguno"`...)
  se normaliza a vacio.
- Si hay `primary_candidate`, debe existir en `candidate_agents`.
- Si **no hay** `primary_candidate`:
  - exige `multidisciplinary_requirements.required = true`, y
  - al menos un `specialists` que resuelva a un agente de `candidate_agents`
    (`{"agent_id": "einstein"}` o `"einstein"`). Especialidades descriptivas
    sueltas ("logistica") **no** cuentan como seleccion.
- `candidate_agents` vacio -> error de validacion.

## 6. Proveedores LLM

Cadena con fallback:

1. **OpenAI** - `OPENAI_API_KEY`, modelo `gpt-6-luna` (`reasoning_effort: none`).
2. **DeepSeek** - `DEEPSEEK_API_KEY`, modelo `deepseek-flash`.
3. **Groq** - `GROQ_API_KEY`, modelo `openai/gpt-oss-120b`.

Claves por systemd: `moovex-newton.service.d/llm-keys.conf`
(`EnvironmentFile=/etc/moovex-einstein.env`).

## 7. Cache y logging

- **Cache**: `data/agent_selection_cache/<clave>.json`; clave
  `sha256(tarea+objetivo+agentes+contexto)[:24]`. Solo guarda planes validados
  y no reparados. `usar_cache: false` lo desactiva.
- **Log**: `logs/agent_selection.jsonl` con `ts`, `objetivo`, `estado`,
  `duracion_s`, `cache`, `clave`, `selection_id`, `primary_candidate`,
  `proveedor`, `modelo`, `intentos`, `reparado`, `n_candidatos`,
  `selection_confidence`, `multidisciplinary_required`.
- **Agentes**: el prompt solo reconoce los agentes de la lista AGENTES
  DISPONIBLES (no inventa MOOVNET, Cybersecurity Intelligence, DevOps
  Intelligence ni otros). Si no hay cobertura, deja `primary_candidate = null`
  y lo refleja en `missing_information`/`pending_decisions`.

## 8. Registro / evidencia

- Registro de skills de Newton: `data/skills_registry.json` (clave
  `newton.agent_selection`).
- Log por invocacion: `logs/agent_selection.jsonl`.
