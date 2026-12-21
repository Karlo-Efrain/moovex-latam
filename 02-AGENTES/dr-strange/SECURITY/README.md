# SECURITY

Seguridad, permisos y auditoria.

## Contenido esperado

- `CREDENTIALS/`
- `PERMISSIONS/`
- `RISK_LIMITS/`
- `AUDIT_LOGS/`

## Reglas (guardarrailes)

- `real_execution: false` por defecto: analisis y simulacion, nunca ejecucion real sin autorizacion de Einstein.
- Toda salida declara fuentes, nivel de confianza y limitaciones.
- No se almacenan credenciales ni claves privadas aqui.
- Los cambios se registran en `SECURITY/AUDIT_LOGS/`.
