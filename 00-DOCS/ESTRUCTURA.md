# Estructura de MOOVEX LATAM v3

Creada: 2026-11-12 (Fase 0)

## Árbol (31 nivel 1)

| # | Carpeta | Rol | Fase de uso |
|---|---|---|---|
| 00 | `00NACION-Z/` | Gobierno, auditorías, modelo seguridad | Desde inicio |
| 01 | `01-MOOVNET/` | Coordinador (Bus, Router, Quality Gate, Audit, Failure) | 1 |
| 02 | `02-AGENTES/` | Cerebros: einstein (constructor :5106), newton (orquestador :5107) | 2 |
| 03 | `03-DIVISIONES/` | 7 divisiones | 3 |
| 04 | `04-COMPARTIDO/` | Librería común | 0 |
| 05 | `05-CONFIG/` | Config app (global.env, .env) | 0 |
| 06 | `06-LOGS/` | Logs centralizados | 0 |
| 07 | `07-BACKUPS/` | Backups del sistema nuevo | 4 |
| 08 | `08-SCRIPTS/` | Scripts de operación | 1+ |
| 09 | `09-DATA/` | Datos persistentes | 1+ |
| 10 | `10-DOCS/` | Documentación del sistema | 0 |
| 11 | `11-SISTEMA/` | Config servidor (systemd, cron, firewall, SELinux) | 0 |
| 12 | `12-BASURERO/` | Archivos retirados (por fecha) | Continuo |
| 13 | `13-TESTING/` | Tests (unit, integration, fixtures) | 1+ |
| 14 | `14-SEGURIDAD/` | Claves, certs, políticas | 0 |
| 15 | `15-MONITOREO/` | Health checks, métricas | 1+ |
| 16 | `16-MIGRACION/` | Trazabilidad viejo → nuevo | 0 |
| 17 | `17-DOCS_EXTERNOS/` | Roadmap, handoffs, PDFs | Continuo |
| 18 | `18-COMUNICACIONES/` | Email, Telegram, WhatsApp, webhooks | 2+ |
| 19 | `19-PLUGINS/` | Sistema de plugins | 2+ |
| 20 | `20-OJOS/` | Observabilidad activa (trazas, alertas) | 1+ |
| 21 | `21-API/` | Contratos OpenAPI/JSON Schema | 1+ |
| 22 | `22-I18N/` | Traducciones, locales | Futuro |
| 23 | `23-WORKFLOWS/` | DAGs, orquestación | Futuro |
| 24 | `24-CAPACITACION/` | Tutoriales, runbooks | Futuro |
| 25 | `25-LEGAL/` | Términos, privacidad, cumplimiento | Futuro |
| 26 | `26-FINANZAS/` | Costos, márgenes, facturación | Futuro |
| 27 | `27-RRHH/` | Roles, permisos, onboarding | Futuro |
| 28 | `28-EMERGENCIA/` | Runbooks de incidentes, DR | Futuro |
| 29 | `29-REPOSITORIO/` | Releases, changelogs | Futuro |
| 30 | `30-INTEGRACIONES/` | OCI, Groq, DeepSeek, Gemini, Claude, Ollama | 1+ |

## Librería común (`04-COMPARTIDO/lib/`)

- `envelope.py` — sobre del protocolo MOOVNET ↔ agentes
- `logutil.py` — logging centralizado con rotación diaria + enmascarado de secretos

## Configuración (`05-CONFIG/`)

- `global.env` — variables globales (sin secretos)
- `.env` — secretos (600, en `.gitignore`)
- `.env.example` — plantilla sin secretos

## Seguridad (`14-SEGURIDAD/`)

- `claves/hmac.key` (600) — firma de mensajes HMAC-SHA256
- `politicas/politica_secretos.md` — reglas de manejo de secretos

## Secretos

Los secretos viven en `.env` (600) y `14-SEGURIDAD/claves/` (700).
NO van en `global.env`, NO van en git, NO van en logs.

---

## Hitos documentados

| Fecha | Hito | Documento |
|---|---|---|
| 2026-11-13 | Sistema nuevo operativo con DeepSeek solo | `00NACION-Z/08-ARQUITECTURA_MOOVNET/hito_2026-11-13_deepseek_only.md` |
