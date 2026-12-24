# Plan Quality Audit Intelligence — Newton 0.4.0

- **Poder:** `evaluar_plan`
- **Implementación:** `poderes/poder_avanzado.py::evaluar_calidad_plan`
- **Modo:** determinista, sin LLM ni red.
- **Entrada:** `workflow_id`, o un `workflow`/`plan` con `objetivo` y `tareas`/`tasks`.
- **Salida:** `score` 0-100, `grado` A/B/C/D, `problemas`, `recomendaciones` y métricas.

## Qué evalúa

- objetivo no vacío;
- al menos una tarea;
- `task_id` único con formato seguro;
- objetivo por tarea;
- dependencias existentes y sin ciclos;
- agente asignado a tareas activas.

No sustituye revisión humana ni la validación del contenido semántico del plan.
Sirve como gate estructural antes de ejecutar un workflow.
