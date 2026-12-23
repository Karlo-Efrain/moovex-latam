# CORE

Núcleo transversal de DR-STRANGE.

- `GOVERNANCE_INTERFACE/`: gobierno y autoridad superior (Einstein).
- `TRANSVERSAL_SERVICES/`: 12 servicios CORE v1 con implementación real, salud verificable y documentación.

`GET /core` expone el estado de los 12 servicios; `GET /core/reporte` genera un informe Markdown. La interfaz está en `motor`/`CORE.TRANSVERSAL_SERVICES.core_services`.

Estado del registry: `OPERATIVO_V1`, `implementado:true`. Es una capa mínima verificable, no una suite empresarial completa; alcance y límites en `TRANSVERSAL_SERVICES/README.md`.
