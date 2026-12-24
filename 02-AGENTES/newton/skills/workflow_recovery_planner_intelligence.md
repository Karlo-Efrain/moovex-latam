# Workflow Recovery Planner Intelligence — Newton 0.4.0

- **Poder:** `recuperar_workflow`
- **Implementación:** `poderes/poder_avanzado.py::planificar_recuperacion`
- **Modo:** determinista, solo lectura del workflow.
- **Entrada:** `workflow_id` o `workflow` en estado fallido.
- **Salida:** `tareas_fallidas`, `acciones_propuestas` (reintentar o esperar dependencias), `en_espera`.

Detecta tareas en estado `failed`, `error` o `fallido`. Propone reintentar solo
cuando sus dependencias están `done`; no modifica estados ni reintenta.
Cualquier reintento real requiere autorización explícita y ejecución posterior.
