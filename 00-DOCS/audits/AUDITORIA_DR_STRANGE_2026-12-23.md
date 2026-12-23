# Auditoría profunda — DR-STRANGE

**Fecha:** 2026-12-23 (America/El_Salvador)  
**Alcance:** servicio DR-STRANGE, catálogo de skills/fundamentos, poderes, tool-calling, LLM, seguridad, observabilidad, pruebas, CI y bot paper asociado.  
**Tipo:** auditoría de solo lectura. No se corrigieron los hallazgos durante la auditoría.

## Veredicto

**DR-STRANGE está operativo como cerebro analítico con tool-calling, pero NO está al 100% como sistema completo.**

Es una plataforma funcional y defendible para análisis financiero asistido y consulta de investigación. Todavía le faltan componentes de autonomía, aprendizaje, gobernanza de costos, cobertura y operación de grado producción.

## Lo que está funcionando

| Área | Evidencia | Estado |
|---|---|---:|
| Servicio DR-STRANGE | `moovex-dr-strange.service` activo, :5108 | OK |
| Salud básica | `/health` y `/health/detalle` responden `ok` | OK |
| Catálogo activo | 31 skills, todas `invocable:true` | OK |
| Fundamentos | 14 fundamentos; 11 con al menos una skill activa | Parcial |
| Poderes | 21 poderes registrados y listados por `/poderes` | OK |
| Herramientas LLM | 9 herramientas de solo lectura con allowlist | OK |
| Tool-calling | Contrato con `tool_calls`, máximo 4 rondas, traza y `usage_total` | OK |
| Cadena LLM | Gemini → OpenAI → Groq; claves presentes en los 3 | OK |
| Pruebas | 29 pruebas pasan (`pytest TESTS/VALIDATION`) | OK |
| Validador | `GUARDARRAILES OK: 14 fundamentos · 31 skills` | OK |
| Compilación | `compileall` de todo el árbol Python: rc=0 | OK |
| Tokenizer / conteo | Se devuelve `usage_total`; falta presupuesto previo y acumulado | Parcial |
| Bot paper | Servicio activo, sin error, BTCUSDT 1h, 10.000 USDT virtuales | OK/paper |
| Observabilidad | Prometheus exporter activo y logs JSONL | Parcial |
| Seguridad de secretos | Archivo de entorno `root:opc 0640`; sin patrones de claves en código auditado | OK |
| Respaldos | Backups recientes en `backups-deploy` | OK |

## Hallazgos con severidad

### CRÍTICO / ALTO

1. **Política de costo y autorización no implementada.**  
   En el código no existe `autorizacion_tokens`, `presupuesto_tokens`, `estimar_consulta` ni contador acumulado por consulta. `/objetivo`, `/task` y `ejecutar_skill` activan tool-calling automáticamente con las 9 herramientas. El usuario todavía no puede autorizar un monto máximo antes de gastar. La única evidencia de costo es `usage`/`usage_total` después de la llamada.

2. **Los 12 servicios transversales del CORE están planificados, no implementados.**  
   `DR_STRANGE_CORE_REGISTRY.json` declara `PLANIFICADO, implementado:false` para:
   Financial Memory, Knowledge Engine, Data Quality Engine, Reasoning Engine, Correlation Engine, Alert Engine, Decision Logger, Model Registry, Skill Registry, Audit Engine, Security Engine y Report Engine.  
   Solo existe físicamente `CORE/GOVERNANCE_INTERFACE/`. Algunas funciones están cubiertas de forma parcial por otros módulos, pero el núcleo de memoria/decisión/autoaprendizaje no existe como servicio.

3. **Cobertura incompleta de fundamentos.**  
   DRS-12 Geopolítica (10 fichas), DRS-13 Auditoría (11) y DRS-14 Decisión de Inversión (10) están sin skills activas. Solo tienen fichas mínimas archivadas de ~350 bytes; faltan las especificaciones completas. La cobertura de fundamentos con alguna skill es 11/14 = 78,6%; queda 21,4% sin cubrir. En el archivo hay 131 fichas mínimas que no son invocables.

4. **CI nuevo no está activo todavía.**  
   El repositorio está en `main`, 45 commits por delante de `origin/main` y con 579 entradas de estado modificado/no versionado. `.github/workflows/connectors-smoke.yml`, `smoke_conectores.py` y `herramientas_llm.py` no están trackeados; otros cambios están sin commit. Mientras no se haga commit/push, GitHub Actions no ejecuta el smoke nuevo.

### MEDIO

5. **`/health/detalle` no verifica la cadena LLM.**  
   Durante el incidente E_LLM el servicio seguía informando `ok`: su chequeo solo mira archivos de poderes, fundamentos, skills y estructura. No comprueba claves de proveedores ni capacidad de generar respuesta. Un fallo de todos los proveedores no se refleja en salud.

6. **`/` informa un catálogo falso.**  
   `GET /` devuelve `"skills":152`, mientras el catálogo real es 31 skills activas. Puede confundir dashboards, auditores o clientes; el dato correcto está en `/metrics` y `listar_skills`.

7. **No hay contador persistente de tokens por solicitud.**  
   `logs/llm.jsonl` registra tokens por intento de proveedor, pero no hay `request_id` que agrupe las rondas de una consulta ni un resumen acumulado diario/mensual. El `usage_total` se pierde para el cliente salvo que lo guarde. No se puede auditar cuánto consumió una consulta con varias herramientas tras reinicio.

8. **Corrección posterior: el scheduler sí tiene timer activo.**  
   `moovex-scheduler.service` aparece `inactive` porque es un servicio oneshot; `moovex-scheduler.timer` está `active` y lo dispara cada 5 minutos (última ejecución 15:40:13, próxima 15:45:00). No es una brecha de scheduler inactivo. Queda por verificar qué tareas de aprendizaje/revisión continua están registradas en él.

9. **Endurecimiento systemd insuficiente en el servicio del cerebro.**  
   `moovex-dr-strange.service` tiene `NoNewPrivileges=no`, `PrivateTmp=no`, `ProtectSystem=no`, `ProtectHome=no`. El bot paper sí tiene `NoNewPrivileges=yes` y `PrivateTmp=yes`. No es una brecha crítica por sí sola, pero sí una brecha de defensa en profundidad.

### BAJO

10. **Documentación de seguridad corregida, pero el registro CORE mantiene una ruta histórica.**  
    `DR_STRANGE_CORE_REGISTRY.json` conserva `Audit Engine` con `directorio: SECURITY/AUDIT_LOGS` y `PLANIFICADO`. El README de seguridad ya lo explica; no debe confundirse con una regresión si no existe ese directorio.

11. **Cobertura de pruebas limitada a nivel unidad/contrato.**  
    29 pruebas pasan, pero no hay suite de integración end-to-end de endpoints HTTP con LLM o de persistencia/restauración de punta a punta. Las pruebas actuales cubren bien el tool-calling y los conectores, pero no garantizan toda la operación.

## evidencia observada relevante

- **E_LLM:** un único evento `2026-12-23T04:24:45Z`; luego 19 llamadas LLM exitosas (18 Gemini, 1 OpenAI); un `server 503` de Gemini a las 05:56 absorbido por fallback; cero `E_LLM` posteriores. La causa fue variables de entorno ausentes en una invocación directa; `motor/llm.py` ahora carga también `/etc/moovex-dr-strange.env`.
- **Uso real de herramientas:** `/objetivo` con dos herramientas consumió 20.189 tokens totales en 2 rondas; `ejecutar_skill DRS-01-005` con `consultar_investigacion` consumió 39.963 tokens totales en 2 rondas.
- **Bot paper:** activo desde 00:38 CST; heartbeat reciente, `last_error:null`, 10.000 USDT virtuales, 0 operaciones cerradas, sin posición abierta al momento de la foto.
- **Escaneo de secretos:** 0 archivos con patrones tipo API key en el árbol auditado de DR-STRANGE.
- **Poderes y herramientas:** 21 poderes registrados; 9 herramientas disponibles para el LLM: `consultar_investigacion`, `listar_skills`, `listar_fundamentos`, `estado_fundamento`, `historico_activos`, `datos_binance`, `datos_coingecko`, `datos_treasury`, `datos_sec`.

## Qué falta para estar “al 100%”

### Prioridad 0 — inmediata

1. **Implementar presupuesto previo de tokens y autorización explícita.**
   - `POST /presupuesto` o equivalente con herramienta(s) seleccionada(s).
   - `herramientas` como lista de botones/perfiles por consulta.
   - `autorizacion_tokens` por solicitud.
   - Corte de rondas al acercarse al límite.
   - `request_id` en logs y contador acumulado por usuario/día/modelo.

2. **Versionar y publicar los cambios.**  
   Hacer commit y push de la integración de herramientas, smoke tests, workflow y documentación de seguridad; confirmar ejecución del workflow en GitHub Actions.

3. **Corregir `/` y `/health/detalle`.**
   - `/` debe leer `skills` del registry o informar 31.
   - `/health/detalle` debe comprobar presencia de claves de proveedores y, si se quiere, un `ping` LLM opcional.

4. **Añadir alertas de fallos.**  
   Al menos alerta por `E_LLM`, fallos de todos los proveedores, latencia anormal y heartbeat caído.

### Prioridad 1 — cobertura funcional

5. Instalar DRS-12/13/14 con especificaciones completas originales.
6. Implementar Financial Memory / Decision Logger y hacer que el bot alimente resultados al cerebro.
7. Implementar presupuesto de tokens y contabilidad persistente.
8. Revisar las tareas registradas en el scheduler activo y añadir revisiones de aprendizaje con costos controlados cuando corresponda.
9. Añadir pruebas de integración HTTP con LLM simulado y restauración de DB/logs.

### Prioridad 2 — madurez premium

10. Knowledge Engine y Reasoning Engine con orquestación de skills y resolución de contradicciones.
11. Evaluación de calidad: calibración, acierto de diagnósticos, drifting.
12. Model Registry y Skill Registry con versionado y aprobación.
13. Alert/Report Engine y auditoría centralizada.
14. Endurecer systemd de DR-STRANGE (`NoNewPrivileges`, `PrivateTmp`, protección de disco, límites de recursos).
15. Convertir los 9 conectores restantes/otros poderes de solo lectura en herramientas con la misma política de costo.

## Respuesta corta

**No está al 100%.** Está **operativo y bien encaminado**, con un núcleo analítico funcional y pruebas verdes. Lo que falta no es “más inteligencia”: es **gobernanza de costos, memoria/feedback, cobertura documental, observabilidad de proveedores y despliegue real de su CI**.
