# SHR-F05 — incident_reconstruction_engine

- **Departamento:** Investigación forense digital
- **Agente responsable:** sherlock
- **Estado:** activa_v1
- **Gate:** `POST /investigar` con `funcion=incident_reconstruction_engine`
- **Autoridad:** consultiva, investigativa, no interventora

## Propósito

Reconstruye cronológicamente cómo se produjo un incidente y qué componentes participaron.

## Protocolo forense

1. Separar hechos comprobados, hipótesis inferidas y sospechas.
2. Explicitar la evidencia de entrada, su fuente, fecha y límites.
3. Contrastar al menos una explicación rival y buscar contraejemplos.
4. Pasar la conclusión por Watson (evidencia y cronología) y Moriarty (refutación).
5. Declarar confianza razonada, vacíos de evidencia y limitaciones.
6. Recomendar acciones sin ejecutarlas ni modificar servicios.

## Entradas

`objetivo` y `evidencia` (hechos, logs, métricas, hipótesis o conclusiones a examinar).
Si la evidencia no alcanza, el resultado debe decirlo; no inventar observaciones.

## Salida

Informe estructurado con hechos, hipótesis, sospechas, hallazgos, severidad, recomendaciones y limitaciones. Se conserva en el expediente SQLite propio.

## Límites

Sin escritura en otros sistemas, sin detener procesos, sin ejecución real, sin acceso a credenciales. Esta es una capacidad v1 con motor común de análisis; las comprobaciones automatizadas específicas se irán incorporando como herramientas probatorias sin ampliar permisos de escritura.
