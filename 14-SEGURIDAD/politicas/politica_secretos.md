# Política de secretos — MOOVEX LATAM v3

Fecha: 2026-11-12
Aplica a: MOOVNET, 4 agentes, NEXUS, divisiones, integraciones.

## Reglas

1. **Ningún secreto en `global.env`.** `global.env` es para config no sensible.
2. **Ningún secreto en git.** `.gitignore` excluye `.env`, `*.key`, `*.pem`, `*.age`.
3. **Ningún secreto en logs.** `logutil.py` enmascara claves (regex `[A-Za-z0-9_-]{20,}` → `***`).
4. **Permisos mínimos:**
   - `.env` → 600 (solo dueño lee/escribe).
   - `14-SEGURIDAD/claves/` → 700.
   - `05-CONFIG/` → 750.
5. **Rotación:** cada secreto tiene fecha de creación. Se rota:
   - Cada 90 días (API keys).
   - Inmediatamente si se sospecha filtración.
   - Al cambiar de proveedor.
6. **Cifrado en reposo:** los backups se cifran con `age`. El `.env` va dentro del tarball cifrado.
7. **Separación de entornos:** `ENV=development` (logs verbosos, sin TLS local) vs `ENV=production` (logs estrictos, TLS si expone).
8. **Firma de mensajes:** HMAC-SHA256 con `HMAC_SECRET`. Obligatorio en producción. Opcional en development (por ahora `signature: null`).
9. **Acceso SSH:** solo llave, sin password. `PermitRootLogin no`. (Ya configurado.)
10. **Auditoría:** cada acceso a secretos se registra en `06-LOGS/audit/` (cuando el Audit Log exista).

## Ubicación de secretos

| Secreto | Archivo | Permisos |
|---|---|---|
| API keys de modelos | `05-CONFIG/.env` | 600 |
| Tokens de comunicación | `05-CONFIG/.env` | 600 |
| HMAC secret | `14-SEGURIDAD/claves/hmac.key` | 600 |
| age (pública) | `/etc/moovex/age.pub` | 644 |
| age (privada) | FUERA del servidor | — |
| SSH (llave) | `06-SEGURIDAD/ssh-key-*.key` (en equipos) | 600 |

## Procedimiento de rotación

1. Generar nuevo valor.
2. Actualizar `.env` o `hmac.key`.
3. Reiniciar el servicio afectado (MOOVNET o agente).
4. Verificar con `curl` que sigue funcionando.
5. Registrar en `10-DOCS/runbooks/rotacion_secretos.md` (fecha, qué se rotó, por qué).

## Incidente de filtración

1. Rotar el secreto inmediatamente.
2. Revisar `06-LOGS/audit/` para ver si hubo uso no autorizado.
3. Documentar en `28-EMERGENCIA/incidentes/`.
4. Si es API key, revocar en el proveedor.
