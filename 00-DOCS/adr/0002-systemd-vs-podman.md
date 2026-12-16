# ADR 0002 — systemd vs. podman para los agentes

## Estado
Propuesto

## Contexto
Los 5 agentes corren como servicios systemd nativos. Podman está instalado pero no se usa (el contenedor freellmapi fue eliminado).

## Decisión
Mantener systemd nativo. Justificación:
- Menos overhead en ARM (2 vCPU / 10 Gi RAM).
- systemd ya está integrado con logs (journalctl) y timers (backups).
- Containerizar requeriría reescribir las units y manejar volúmenes.

## Consecuencias
- Positivas: simple, ligero, integrado con el SO.
- Negativas: sin portabilidad inmediata a otros hosts.

## Alternativa evaluada
podman-compose con 5 contenedores. Descartado por ahora.
