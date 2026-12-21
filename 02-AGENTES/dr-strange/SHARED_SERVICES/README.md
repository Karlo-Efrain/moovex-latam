# SHARED_SERVICES

Servicios transversales compartidos por los 14 fundamentos.

## Contenido esperado

- `DATA_QUALITY/`
- `CORRELATION_ENGINE/`
- `ALERT_ENGINE/`
- `MODEL_REGISTRY/`
- `REPORT_ENGINE/`
- `SECURITY_ENGINE/`
- `SKILL_REGISTRY/`

## Reglas (guardarrailes)

- `real_execution: false` por defecto: analisis y simulacion, nunca ejecucion real sin autorizacion de Einstein.
- Toda salida declara fuentes, nivel de confianza y limitaciones.
- No se almacenan credenciales ni claves privadas aqui.
- Los cambios se registran en `SECURITY/AUDIT_LOGS/`.
