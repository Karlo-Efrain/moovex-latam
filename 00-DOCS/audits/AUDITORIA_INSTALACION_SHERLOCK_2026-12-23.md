# Instalación de SHERLOCK HOLMES — cerebro forense digital

**Fecha:** 2026-12-23  
**Servicio:** `moovex-sherlock.service`  
**Directorio:** `/home/opc/moovex-latam-v3/02-AGENTES/sherlock-holmes`  
**Puerto:** `127.0.0.1:5109`  
**Versión instalada:** `0.1.0`  
**Autoridad:** consultiva, investigativa y no interventora · `real_execution=false`

## Resultado

SHERLOCK quedó instalado como cerebro nuevo con la misma disciplina de DR-STRANGE:
identidad, fundamentos, skills, poderes, motor, permisos, registro de evidencia,
pruebas, documentación, servicio y CI. No se le dio capacidad de escribir, detener,
modificar ni ejecutar correcciones en otros componentes.

## Arquitectura instalada

- **3 agentes:** SHERLOCK HOLMES (dirección forense), DR. WATSON (evidencia y documentación) y PROFESOR JAMES MORIARTY (adversario intelectual controlado).
- **6 departamentos:** SHR-D01 a SHR-D06.
- **30 funciones:** SHR-F01 a SHR-F30, cada una con `SKILL.json`, `SKILL.md`, fundamento y estado `activa_v1`.
- **Registro canónico:** `SHERLOCK_FUNCTIONS_REGISTRY.json`.
- **Descubrimiento Newton:** `data/skills_registry.json` con las 30 skills.
- **Expediente propio SQLite:** casos, evidencias con SHA-256, hallazgos, informes y línea de tiempo.
- **Poderes:** `metadatos`, `expediente`, `forense`, `investigar`.
- **API:** `/`, `/health`, `/health/detalle`, `/agentes`, `/funciones`, `/poderes`, `/metrics`, `/casos`, `/casos/{id}`, `POST /invocar`, `POST /investigar`, `POST /objetivo`.

## Permisos y no intervención

- GET `/health` de moovnet, einstein, newton y dr-strange.
- Lectura de logs autorizados de dr-strange/newton/einstein/sherlock; sin traversal y sin escritura.
- `systemctl show` de servicios autorizados; no existe start/stop/restart.
- Escritura exclusivamente en su propio runtime SQLite y logs.
- Claves LLM en `/etc/moovex-sherlock.env` con permisos `root:opc 640`; solo se copiaron variables de API.
- No se copiaron tokens de gobernanza de DR-STRANGE.
- Servicio systemd con `NoNewPrivileges`, `PrivateTmp`, `ProtectSystem=full`, `PrivateDevices`, `ProtectKernel*`, `RestrictSUIDSGID`, `LockPersonality`, `RestrictRealtime`.
- API enlazada a loopback.

## Verificación real

- Servicio `active/running`.
- `/health` → `ok`, puerto 5109.
- `/health/detalle` → 30 funciones, 6 departamentos, 3 agentes, expediente OK, 3 LLM con clave, permisos sin escritura externa.
- Newton descubre `sherlock-holmes` con puerto 5109, rol “Detective forense digital”, 30 skills y capacidades `expediente, forense, investigar, metadatos`, estado `available`.
- Inventario forense real: moovnet, einstein, newton y dr-strange respondieron `vivo:true`/`status:ok`.
- Lectura real de `dr-strange/logs/poderes.jsonl`: 3 líneas devueltas, `solo_lectura:true`.
- **Primer caso real:** `SHR-CASE-20261223T235800-fc2d8f`
  - Función `SHR-F06 ecosystem_audit_engine`.
  - Evidencia `EVI-1` con sondeo health de cuatro cerebros.
  - Informe `INF-1`, 5.517 caracteres.
  - Gemini `gemini-3.5-flash-lite`, 2.042 tokens (646 entrada + 1.396 salida).
  - El informe separa hechos, hipótesis, lagunas, Watson y Moriarty; aclara que un health check no prueba salud profunda.
- **Pruebas SHERLOCK:** 5 pasan; `SHERLOCK GUARDARRAILES OK`.

## Límites de esta v1

- Las 30 funciones están activas mediante un motor común de razonamiento; no todas tienen todavía una herramienta determinista específica.
- La “infiltración” v1 es sondeo de health y lectura de logs; no hay trazas internas instrumentadas ni trazabilidad distribuida automática.
- La investigadora no tiene aún presupuesto/ledger de costos propio; usa la cadena LLM con Gemini gratuito como primario y fallback OpenAI/Groq.
- No hay autenticación de usuario final; solo aislamiento loopback. Antes de exposición externa se requiere TLS y control de acceso.
- El expediente prueba integridad de lo registrado, no veracidad de la fuente externa.
- El análisis forense es consultivo y no equivale a peritaje legal ni garantiza descubrir todas las fallas.

## Artefactos

- Código y documentación: `sherlock-holmes/` (espejo local) y `02-AGENTES/sherlock-holmes/` en el repo remoto.
- Caso real: `auditorias/SHERLOCK_PRIMER_CASO_2026-12-23.json`.
- Workflow: `.github/workflows/sherlock-tests.yml`.
