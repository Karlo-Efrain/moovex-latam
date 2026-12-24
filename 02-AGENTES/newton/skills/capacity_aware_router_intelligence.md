# Capacity Aware Router Intelligence — Newton 0.4.0

- **Poder:** `recomendar_ruta`
- **Implementación:** `poderes/poder_avanzado.py::recomendar_ruta_por_carga`
- **Modo:** determinista; lee descubrimiento de cerebros y workflows locales.
- **Entrada:** `requisito` (texto de capacidad).
- **Salida:** candidatos ordenados con `match_score`, `carga_activa`, `score_total`, motivo y `recomendado`.

Combina coincidencia léxica en skills/capacidades reales, disponibilidad y carga
de tareas activas en `data/workflow_management`. No ejecuta asignaciones ni llama al LLM.
No es un ranking semántico ni reemplaza `agent_selection`.
