# Error Triage Intelligence — Newton 0.4.0

- **Poder:** `diagnosticar_errores`
- **Implementación:** `poderes/poder_avanzado.py::diagnosticar_errores`
- **Modo:** determinista, lee logs JSONL; sin LLM.
- **Entrada:** `horas` (1-720, default 24).
- **Salida:** errores de la ventana, errores controlados, fallos reales, por código/archivo, último error y última entrada.

Clasifica como controlados E_INVALID, E_VALIDATION, E_NOT_FOUND, E_CONFLICT,
E_PRECONDITION. E_CONFIG/E_INTERNAL y códigos desconocidos son fallos reales.
Un histórico de pruebas no debe confundirse con errores actuales.
