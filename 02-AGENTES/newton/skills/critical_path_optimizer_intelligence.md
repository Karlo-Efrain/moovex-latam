# Critical Path Optimizer Intelligence — Newton 0.4.0

- **Poder:** `optimizar_ruta_critica`
- **Implementación:** `poderes/poder_avanzado.py::optimizar_ruta_critica`
- **Modo:** determinista, sin LLM ni red.
- **Entrada:** `workflow_id` o tareas; opcional `duracion_por_tarea` o `duracion_default_s`.
- **Salida:** `ruta_critica`, `duracion_estimada_s`, `niveles_paralelos`, `max_paralelismo`, cuellos de botella.

Calcula el camino más largo del DAG usando duraciones estimadas y niveles de paralelismo por dependencias.
No modifica tareas. Las duraciones son supuestos aportados o default 60 s, no mediciones reales.
Si hay ciclo devuelve `E_INVALID`.
