# SECURITY

Estado revisado: **2026-12-23**. Esta carpeta es deliberadamente pequeña.

## Estructura activa: solo dos directorios

| Directorio | Función | Archivo operativo |
|---|---|---|
| `PERMISSIONS/` | Política estática de permisos por defecto | `permissions_default.json` |
| `RISK_LIMITS/` | Límites de riesgo administrados por Einstein | `risk_limits.json` |

Solo existen estos dos directorios porque son los únicos componentes de seguridad que se mantienen como configuración versionada dentro de DR-STRANGE. El resto de controles se aplica en otros lugares del runtime.

## Por qué no existe `CREDENTIALS/`

`SECURITY/CREDENTIALS/` fue una plantilla documental sin secretos reales. Se retiró del árbol activo y está archivada en:

`12-BASURERO/2026-12-22-dr-strange-scaffolds/SECURITY/CREDENTIALS/`

No existe una carpeta activa de credenciales porque los secretos **no deben almacenarse en el repositorio**:

- Las claves de proveedores viven en `/etc/moovex-dr-strange.env` (permisos `root:opc 0640`), cargadas por systemd como `EnvironmentFile`.
- El servicio las recibe como variables de entorno y nunca las escribe en logs, JSON de respuesta ni fichas.
- No hay captura de credenciales de usuario ni almacenamiento de contraseñas en el cerebro.
- Las herramientas del LLM son una allowlist de solo lectura; no existen herramientas de escritura, trading o acceso a secretos.

Crear una carpeta `SECURITY/CREDENTIALS/` vacía o con plantillas puede inducir a error y facilitar que alguien deposite secretos en el repositorio. Por eso se mantiene retirada.

## Por qué no existe `SECURITY/AUDIT_LOGS/`

`SECURITY/AUDIT_LOGS/` también era una plantilla vacía y está archivada en:

`12-BASURERO/2026-12-22-dr-strange-scaffolds/SECURITY/AUDIT_LOGS/`

El audit trail activo ya existe fuera de esa carpeta:

- `logs/poderes.jsonl`: invocaciones de poderes y herramientas, estado y códigos de error.
- `logs/llm.jsonl`: proveedor, modelo, latencia, tokens, fallback y errores por intento.
- `journalctl -u moovex-dr-strange.service`: auditoría operativa del servicio systemd.

Mantener una copia paralela dentro de `SECURITY/` duplicaría la fuente de verdad y crearía riesgo de drift. La auditoría se mantiene centralizada en los logs reales.

Nota histórica: `DR_STRANGE_CORE_REGISTRY.json` conserva una entrada de roadmap para “Audit Engine” con la ruta antigua `SECURITY/AUDIT_LOGS`. Esa entrada está marcada como `PLANIFICADO`; no es un requisito de existencia del validador. La auditoría actual se implementa con los logs antes citados.

## Otros controles que no cuentan como carpeta

- Guardarraíles: `TESTS/VALIDATION/validar_guardarrailes.py` valida estructura, permisos y `real_execution:false`.
- Política de proveedores y fallback: `motor/llm.py`.
- Allowlist de herramientas del LLM: `poderes/herramientas_llm.py`.
- Servicio con usuario no-root `opc`, `NoNewPrivileges=true`, `PrivateTmp=true`, `UMask=0077`.
- Modelo y agentes activos están en `motor/`, `poderes/` y `FOUNDATIONS/`.

## Qué sería una regresión real

Sería una regresión:

- Reintroducir credenciales o claves reales en `SECURITY/CREDENTIALS/` o en cualquier archivo del repo.
- Reactivar `SECURITY/AUDIT_LOGS/` como supuesta fuente de verdad y dejar de usar los logs reales.
- Crear directorios vacíos para aparentar controles que no existen.
- Permitir `real_execution`, escritura o poderes fuera de la allowlist sin autorización de Einstein.
- Cambiar `permissions_default.json` para permitir ejecución real sin aprobación.

**No lo es:** mantener solo `PERMISSIONS/` y `RISK_LIMITS/`, porque son los dos componentes de configuración activos y los demás controles viven en las capas de ejecución, credenciales y logs indicadas.
