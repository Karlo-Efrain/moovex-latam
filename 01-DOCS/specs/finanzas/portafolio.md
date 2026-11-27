# Especificacion: Portafolio

## Proposito
Gestionar portafolio de activos.

## Restricciones
- Postgres, pgvector

## Criterios de aceptacion
- Dado un portafolio, cuando se consulta, entonces retorna holdings.
- Dado un trade, cuando se registra, entonces actualiza holdings.

## Depende de
- infra/db.md
