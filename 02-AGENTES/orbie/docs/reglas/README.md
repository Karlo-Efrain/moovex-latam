# Reglas de O.R.B.I.E. — Indice

Este directorio contiene las reglas propias del agente O.R.B.I.E.,
organizadas para mantener orden y evolucion controlada.

## Estructura

- `vigentes/REGLAS_ORBIE.md` — reglas activas (fuente de verdad).
- `retiradas/` — versiones obsoletas (se conservan, no se borran).
- `CHANGELOG.md` — historial de cambios de las reglas.

## Orden de lectura

1. `CHANGELOG.md` — para saber que cambio recientemente.
2. `vigentes/REGLAS_ORBIE.md` — reglas actuales.
3. `retiradas/` — solo si necesitas contexto historico.

## Regla de evolucion

- Ninguna regla se borra: se mueve a `retiradas/` con fecha.
- Todo cambio se registra en `CHANGELOG.md`.
- La version vigente siempre se llama `REGLAS_ORBIE.md`.
- Cambios requieren aprobacion y verificacion (ver seccion 12).

## Ambito

Solo O.R.B.I.E. Las reglas globales estan en `00NACION-Z/`.
En conflicto, prevalecen las globales.
