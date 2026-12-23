# GOVERNANCE_INTERFACE

Conexion con Einstein: autorizaciones, limites y permisos.

## Contenido esperado

- (documentacion, configuracion y resultados de este componente)

## Reglas (guardarrailes)

- `real_execution: false` por defecto: analisis y simulacion, nunca ejecucion real sin autorizacion de Einstein.
- Toda salida declara fuentes, nivel de confianza y limitaciones.
- No se almacenan credenciales ni claves privadas aqui.
- Los cambios se auditan en `logs/poderes.jsonl`, `logs/llm.jsonl` y el journal de `moovex-dr-strange.service`; no se usa una carpeta local antigua.
