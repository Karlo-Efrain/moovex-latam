# Constitución de MOOVEX LATAM v3

Este directorio contiene los **principios de gobernanza** del sistema.
Son la fuente de verdad para decisiones de diseño, código, datos y operación.

## Documentos

- [`principios.md`](principios.md) — los principios, con su justificación y cómo se aplican.
- [`enmiendas.md`](enmiendas.md) — registro de cambios a la constitución (fecha, quién, qué, por qué).

## Regla de oro

> Si una decisión de diseño contradice un principio de esta constitución,
> **o se cambia la decisión, o se enmienda la constitución**. Nunca se ignora.

## Cómo enmendar

1. Abrir un issue o proponer el cambio en el chat.
2. Documentar en `enmiendas.md`: fecha, autor, principio afectado, cambio, justificación.
3. Si el cambio es sustantivo, actualizar `principios.md`.
4. Backup + commit en el handoff.

## Principios actuales (resumen)

1. Simplicidad primero: HTML, CSS y JS. Sin dependencias, sin build.
2. Lógica separada de la interfaz.
3. Test como puerta.
4. Los datos del usuario son sagrados.
5. El sistema es observable y auditable.
6. El código es del sistema, no de un cerebro.
7. Los secretos no se codean, se inyectan.
8. La documentación vive junto al código.
9. La reversibilidad es un requisito, no un lujo.
10. El humano decide lo irreversible; la máquina ejecuta lo reversible.
