# DATA_INFRASTRUCTURE

Capas de datos e integraciones de mercado.

## Contenido esperado

- `MARKET_DATA/`
- `HISTORICAL_DATA/`
- `BLOCKCHAIN_DATA/`
- `ECONOMIC_DATA/`
- `INSTITUTIONAL_DATA/`
- `GEOPOLITICAL_DATA/`

## Reglas (guardarrailes)

- `real_execution: false` por defecto: analisis y simulacion, nunca ejecucion real sin autorizacion de Einstein.
- Toda salida declara fuentes, nivel de confianza y limitaciones.
- No se almacenan credenciales ni claves privadas aqui.
- Los cambios se registran en `SECURITY/AUDIT_LOGS/`.
