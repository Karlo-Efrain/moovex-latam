# Seguimiento de auditoría — DR-STRANGE

**Fecha:** 2026-12-23  
**Referencia:** `AUDITORIA_DR_STRANGE_2026-12-23.md`

## Resuelto en esta ronda

### 1. Git, push y CI real

- Commit **`b71d32b`** publicado en `origin/main`.
- El workflow **Connector Smoke (run 51431752939)** se ejecutó en GitHub Actions por push y terminó **success** en 17 s.
- Job `connector-smoke`: checkout, smoke de los 14 conectores y carga de artefacto completados.
- El estado local quedó sincronizado con `origin/main` al momento de la publicación.

### 2. Salud y métricas

- `GET /` ahora lee los conteos efectivos de los registries y devuelve **31 skills** (antes 152).
- `GET /health/detalle` ahora incluye:
  - comprobación de proveedores LLM: cantidad con clave, primario y cadena completa;
  - comprobación de `RESEARCH/INDEX.json` y número de hipótesis.
- La prueba real devolvió: `status:ok`, 22 poderes, 3 proveedores con clave, 3/3 cadena completa, research items=2.
- Si no hubiera ningún proveedor con clave, `/health/detalle` responde HTTP 503 `degradado`.

### 3. Memoria de decisiones v1

- Nuevo módulo `motor/memoria.py` con SQLite en:
  `/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3`
- `poderes.invocar` asigna `request_id` a `consultar_llm` y `ejecutar_skill`.
- Se registran:
  - tipo de invocación, skill, extracto de entrada/salida;
  - proveedor, modelo, tokens prompt/completion/total;
  - rondas, herramientas usadas, estado, error y latencia;
  - snapshot del estado del bot paper (`feedback_bot`) cuando cambia el último polling.
- Nuevo poder `consultar_memoria` (solo lectura, vía `/invocar`; no está en las 9 herramientas automáticas del LLM).
- Prueba real: una consulta mínima a `consultar_llm` generó `request_id` y quedó registrada con **81 tokens**; `consultar_memoria` devolvió 1 decisión y 1 snapshot del bot paper.
- Catálogo actualizado a **22 poderes**.
- Suite actual: **37 pruebas pasan**; validador `GUARDARRAILES OK`.

## Sigue pendiente

- La memoria v1 es **registro de decisiones y feedback operativo**. No es todavía aprendizaje causal ni ajuste automático de estrategias: no hay vínculo entre una recomendación y una operación/resultado del bot.
- **DRS-12, DRS-13 y DRS-14**: no existen especificaciones completas. Las únicas referencias son resúmenes de fundamento en Einstein (`drs_12_geopolitical_intelligence.md`, etc., ~5 KB) y fichas mínimas archivadas (~350 bytes); no se instalan como si fueran completas.
- **Gobernanza de costos**: previsión de tokens, autorización por presupuesto, selección de herramientas por solicitud y corte de gasto sigue sin implementarse.
- **12 servicios transversales CORE**: siguen `PLANIFICADO` y no existen como módulos activos.
- **Alertas**: no hay Alert Engine ni alertas operativas de E_LLM/fallbacks automáticos.
- **Scheduler**: corrección: `moovex-scheduler.service` es oneshot e `inactive` es normal; `moovex-scheduler.timer` está `active` y se dispara cada 5 minutos.
- **Hardening**: `moovex-dr-strange.service` conserva `NoNewPrivileges=no` y `PrivateTmp=no`.

## Porcentajes actualizados

Índice ponderado de madurez (estimación de auditoría no oficial):

| Dimensión | Peso | Antes | Ahora |
|---|---:|---:|---:|
| Núcleo operativo, servicios y LLM | 25% | 92 | 92 |
| Poderes y herramientas | 15% | 100 | 100 |
| Catálogo y cobertura | 15% | 49 | 49 |
| Gobernanza de costos | 15% | 20 | 20 |
| Memoria, aprendizaje y autonomía | 15% | 10 | 25 |
| Pruebas e integración | 10% | 60 | 80 |
| Seguridad y observabilidad | 5% | 65 | 75 |
| **Índice global ponderado** | **100%** | **≈58,1%** | **≈64,9%** |

**Lectura:** de ~58% a ~65% tras corregir salud/métricas, activar CI y crear la primera memoria trazable. El salto grande a 100% sigue dependiendo de gobernanza de costos, memoria/feedback causal completo, cobertura DRS-12/13/14 y los servicios CORE.

## Actualización: aprendizaje gobernado v1

- **Poder 23:** `gestionar_aprendizaje` (fuera del tool-calling automático).
- **Tablas:** resultados, evaluaciones_causales, lecciones, aprendizaje_eventos y seguimientos en la memoria SQLite runtime.
- **Flujo:** resultado vinculado a request → evaluación con contrafactual/supuestos/confounders → revisión por humano/Einstein → lección propuesta → aprobación solo para experimentación.
- **Reglas duras:** asociación no validable como causal; validación exige notas; lección solo desde evaluación validada; aprobar NO activa ni aplica cambios a skills/prompts/bot.
- **Seguimientos:** `programar_seguimiento`/`cerrar_seguimiento`; estados pendiente/atendido/cancelado; vencido se calcula por fecha y no se auto-cierra.
- **Estado producción:** tablas aprendizaje en cero; el framework está listo, falta ingresar y revisar resultados reales.
- **Suite:** 42 tests pasaban al cerrar esta capa; /health/detalle n=23; /poderes incluye gestionar_aprendizaje.
- **Corrección scheduler:** timer activo cada 5min; servicio oneshot inactivo es normal.

## Actualización: gobernanza de costos v1

- **Límites:** 120.000 tokens por solicitud por defecto, máximo autorizable 500.000, diario global 2.000.000 (UTC), alerta suave al 80%, reserva final del 25% para tool-calling. Configurables por variables de entorno.
- **Previsión:** `POST /presupuesto` estima y recomienda autorización sin llamar al LLM ni consumir tokens.
- **Selección:** `herramientas` se puede pasar a `/objetivo`, `/task`, `consultar_llm` y `ejecutar_skill`. Sin ese campo se conservan las 9 herramientas.
- **Control:** `autorizacion_tokens` explícito o valor por defecto; precheck antes de cada llamada; libro SQLite `costos.sqlite3`; `/metrics` muestra consumo diario y límites; cada respuesta incluye desglose `presupuesto`.
- **Anti-truncado:** no se cambia `max_tokens` ni se recorta texto. Si ya no cabe otra ronda con herramientas pero sí una final sin tools, se sintetiza con lo reunido. Si no cabe ni la final, se devuelve `E_PRESUPUESTO` antes de llamar.
- **Verificación real:** `listar_skills` habilitada como única herramienta; autorización 60.000; gasto real 3.332 tokens; respuesta correcta 31 skills. Con autorización de 1 token: E_PRESUPUESTO sin llamada y contador sin cambios.
- **Suite:** 51 tests pasan. Base histórica: pico diario observado ~422.000 tokens y máximo por llamada ~28.500.
- **Límite:** la estimación previa es heurística; el gasto definitivo es el `usage` reportado por el proveedor. No hay conciliación todavía con facturación monetaria real.

Índice estimado tras costos: **~76,6%** (gobernanza de costos 20→85, resto de dimensiones igual). Ya no queda ninguna de las tres brechas críticas originales: CI activo, salud/métricas corregidas y gobernanza de costos desplegada. Siguen cobertura DRS-12/13/14, servicios CORE planificados, memoria causal con resultados reales, alertas y hardening.

## Actualización: cobertura de fundamentos DRS-12/13/14

- **Nuevas skills maestras propias:** DRS-12-000 `geopolitical_systemic_risk_intelligence` (12.869 chars, 14 secciones), DRS-13-000 `financial_audit_performance_attribution` (11.587 chars, 14 secciones) y DRS-14-000 `investment_decision_intelligence_orchestrator` (11.616 chars, 13 secciones).
- **Procedencia:** elaboración nueva autorizada a partir del objetivo/responsabilidades de cada `FOUNDATION.json` y de los subtemas archivados. No se presentan como documentos originales importados.
- **Cobertura:** 14/14 fundamentos activos; 34 skills activas y ejecutables; 131 fichas mínimas siguen archivadas. Cobertura de fundamentos 100%; skills activas sobre el total activo+archivado 34/165 = 20,6%.
- **Registries:** `DR_STRANGE_FINANCIAL_SKILLS_REGISTRY` y `DR_STRANGE_FOUNDATIONS_REGISTRY` actualizados; los tres `FOUNDATION.json` en estado activo; docs y catálogo actualizados.
- **Validación real:** las tres skills se ejecutaron con `usar_herramientas:false` y autorización de 30.000 tokens cada una. Status ok, gasto real 3.712 / 3.881 / 3.671 tokens. Suite completa: 51 pruebas; `GUARDARRAILES OK`; `/` devuelve 34 skills; `listar_fundamentos` muestra 14/14 activos.
- **Cobertura de docs:** las nuevas skills declaran límites, metodología, reglas, salidas, relación con DRS-04-011/DRS-05-014 y real_execution=false.

Índice estimado tras cobertura: **~78,3%** (catálogo y cobertura 49→60,3; resto igual). La cobertura por fundamento ya es 100%, pero las 131 fichas mínimas archivadas no equivalen a skills completas y la autonomía/feedback real sigue dependiendo de resultados observados.

## Actualización: suite completa y pruebas nuevas en GitHub Actions

- **Workflow nuevo:** `.github/workflows/dr-strange-tests.yml`, disparado por push/PR que toquen DR-STRANGE y por `workflow_dispatch`.
- **Runner:** self-hosted Linux ARM64.
- **Pasos verificados:** suite completa `pytest TESTS/VALIDATION`; `validar_guardarrailes.py`; `test_new_skills_execution.py`; `test_api_endpoints.py`.
- **Pruebas añadidas:** 9 (de 51 a 60): 4 de ejecución simulada de las tres skills nuevas DRS-12/13/14 y 5 HTTP con `TestClient` para `/objetivo`, `/presupuesto` y `/metrics`.
- **Aislamiento:** las pruebas de API y skills usan LLM simulado, no consumen tokens reales y heredan la base de costos temporal del `conftest`.
- **Verificación real en GitHub Actions:** run `51450061077`, job `validation`, conclusión `success` en 11 s, con los cuatro bloques en verde. El mismo commit `8c55b50` pasó Security Scan: run `51450061106`, success en 35 s.

Índice estimado tras CI de validación: **~79,8%** (pruebas/integración 80→95; resto igual). La siguiente ganancia importante sigue en memoria/aprendizaje con resultados reales.

## Actualización: memoria estructurada v1

- **Nuevo módulo:** `motor/memoria_estructurada.py`.
- **Tesis de decisión:** tabla `tesis_decision` con pregunta, horizonte, alternativas, escenarios, supuestos, invalidación, métrica, resultado esperado y confianza. Se registra con `registrar_tesis`; el `request_id` se puede pasar a `/objetivo` y `/task` para vincular la decisión.
- **Evidencia congelada:** tabla `evidencias_congeladas` con fuente, endpoint, valor JSON, `fetched_at`, `vigencia_hasta`, limitaciones y hash SHA-256 verificable. Al consultar se recalculan `vigente` y `hash_valido`; un dato vencido o alterado se detecta.
- **Incidentes operativos:** tabla `incidentes_operativos` con severidad, estado, causa probable y resolución; acciones `registrar_incidente`/`cerrar_incidente`.
- **Mandato de inversión:** tabla `mandatos_inversion` con horizonte, tolerancia drawdown, liquidez, activos permitidos/prohibidos y restricciones; acciones `registrar_mandato`/`revocar_mandato`.
- **Lectura:** `consultar_memoria` incluye `memoria_estructurada` con tesis, evidencias, incidentes, mandatos, conteos y política.
- **Seguridad:** toda la escritura sigue fuera del tool-calling automático; la evidencia no se modifica en sitio y no se almacenan secretos.
- **Validación:** suite de 65 pruebas; validador OK; tablas de producción inicializadas en cero sin contaminarlas con tests. La suite sigue usando base temporal.

Índice estimado tras memoria estructurada: **~82,0%** (memoria/aprendizaje 45→60; resto igual). La memoria ya tiene estructura premium; lo que falta para más puntuación es usarla con decisiones, evidencia y resultados reales. Siguen pendientes entidades/relaciones, estrategias/versiones y auditoría de acceso.

## Actualización: primer piloto real de aprendizaje completado

- **Pregunta:** slug exacto de la skill maestra DRS-14. Verdad objetiva: `investment_decision_intelligence_orchestrator`.
- **Diseño:** comparación pareada prospectiva, misma pregunta/modelo/parámetros, sin caché, orden aleatorizado. Esta ejecución hizo control primero y tratamiento segundo.
- **Respuestas reales:** control sin herramientas = `drs-master-foundation-14` (incorrecto, 94 tokens); tratamiento con `listar_skills` = slug exacto (correcto, 933 tokens).
- **8 pasos:** tesis `TES-a50da59a97a4`; evidencia `EVI-add5d95b2934`; seguimiento `SEG-9f0db08db081`; resultado `RES-3c648e5985a9`; evaluación `EV-f06e661eb753` (cuasi_experimental, contrafactual 0, efecto 1) validada; lección `LEC-c012ffad0958` aprobada solo para experimentación; seguimiento atendido.
- **Estado de producción:** 1 tesis, 1 evidencia, 1 resultado, 1 evaluación, 1 lección y 1 seguimiento. Ya no hay cero aprendizaje empírico: hay una primera observación causal controlada.
- **Límite:** n=1; no prueba habilidad predictiva financiera ni superioridad estadística. La revisión se registró como `humano` bajo instrucción explícita del usuario; no es revisión independiente. Confounders: varianza del modelo/proveedor, posible fallback, una única réplica.
- **Informe:** `00-DOCS/audits/PILOTO_APRENDIZAJE_REAL_2026-12-23.md` + JSON del piloto.

Índice estimado tras piloto real: **~84,3%** (memoria/aprendizaje 60→75; resto igual). El avance es de evidencia real inicial; falta replicar con muestra mayor antes de cambiar defaults.

## Actualización: hardening systemd P1 aplicado

- Drop-in instalado: `/etc/systemd/system/moovex-dr-strange.service.d/10-hardening.conf`; copia versionada en `02-AGENTES/dr-strange/deploy/systemd/10-hardening.conf`.
- Valores efectivos verificados: `NoNewPrivileges=yes`, `PrivateTmp=yes`, `ProtectSystem=full`, `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes`, `PrivateDevices=yes`, `RestrictSUIDSGID=yes`, `LockPersonality=yes`, `RestrictRealtime=yes`.
- Tras reiniciar: servicio active, `/health/detalle` OK, lectura/escritura de memoria y logs correcta, sin errores recientes en journal.
- Sigue pendiente el resto de P1: alertas automáticas, scheduler de seguimientos vencidos, costos monetarios, autenticación/roles reales y formalización CORE.

## Actualización: alertas operativas integradas al scheduler

- **Motor:** `motor/alertas.py`; tabla `alertas` persistente con deduplicación y resolución automática.
- **Señales:** seguimientos vencidos, incidentes abiertos, costo diario al umbral suave/100%, LLM sin claves o cadena incompleta, service local sin health.
- **Scheduler:** `scheduler.py` llama `scripts/revisar_alertas.py` cada iteración del timer activo (cada 5 minutos), con timeout y log tolerante a fallos.
- **API:** `GET /alertas?estado=abierta|resuelta&limite=...`; `/metrics` incluye `alertas.abiertas` y conteo por severidad.
- **Verificación real:** START del scheduler produjo `drstrange.alertas {"status":"ok",...}` en `scheduler.log`; `/alertas` respondió `ok`; `/metrics` mostró `alertas.abiertas=0`.
- **Pruebas:** 4 nuevas en `test_alertas.py`; suite completa **69 pruebas**. Se cubrió también la inicialización de tablas en una base nueva.
- **Límite:** las alertas son internas/persistidas; no hay envío Telegram/email todavía. Si se desea notificación externa, falta conectar un canal autenticado.

Índice estimado tras alertas: **~84,8%** (seguridad/observabilidad 75→85; resto igual). P1 sigue incompleto: faltan costos monetarios, autenticación/roles reales y formalización CORE.

## Actualización: autenticación y roles reales de gobernanza

- **Tokens Bearer** en `/etc/moovex-dr-strange.env` (`root:opc 0640`), nunca en repo/documentación: operador, revisor humano y revisor Einstein.
- **Rol derivado del token** con comparación en tiempo constante; el cliente no puede imponer `revisor`/`actor` al autenticarse.
- **Separación de poderes:** operador registra tesis/evidencia/resultados/incidentes/mandatos y propuestas; revisor humano/Einstein solo validan evaluaciones y lecciones.
- **`gestionar_aprendizaje` por HTTP:** sin token 401 `E_AUTH`; token inválido 401; rol sin permiso 403 `E_FORBIDDEN`; token correcto pasa a validación del poder.
- **Lecturas:** `/health`, `/metrics`, `/alertas`, `consultar_memoria`, `/objetivo`, `consultar_llm`, `ejecutar_skill` siguen abiertas por loopback.
- **Verificación real:** con tokens de producción, operador escribe (error de validación controlado en llamada de prueba), revisor humano no puede escribir y ambos revisores llegan al poder; servicio sano. Suite: **74 pruebas**.
- **Límite:** no hay OAuth/login, rotación automática ni auditoría de tokens; el piloto anterior fue revisado antes de esta capa bajo instrucción explícita del usuario. Hay que mantener el servicio en red local/TLS externo.

Índice estimado tras autenticación: **~85,1%** (seguridad/observabilidad 85→90; resto igual). P1 sigue pendiente en costos monetarios y formalización CORE.

## Actualización: costos monetarios por proveedor/modelo

- **Tarifas versionadas:** `config/precios_llm.json` versión `2026-12-23.1`, fuentes públicas oficiales consultadas 2026-12-23.
- **Modelos:** Gemini 3.5 Flash-Lite $0.30/$2.50 por millón input/output; GPT-6 Luna corto $0.10/$0.50 y largo >272k $0.20/$0.75; Groq GPT-OSS 120B $0.33/$0.71. Cached input incluido; el descuento solo se aplica si el proveedor reporta `cached_tokens`.
- **Ledger:** columnas `cached_tokens`, `costo_usd`, `tarifa_version`, `tarifa_encontrada`, `tarifa_aplicada_json`; migración de base existente y backfill de históricos.
- **Verificación real:** 8 eventos históricos migrados; 8 cotizados, 0 sin tarifa; costo estimado del día USD 0,005022 (Gemini USD0,004603; OpenAI USD0,000419).
- **API:** `GET /costos`; `/metrics.costos` incluye versión, costo USD diario y desglose por modelo; `presupuesto` por respuesta incluye costo estimado, tokens cacheados y llamadas sin tarifa.
- **Límite:** tarifas estándar de lista, sin impuestos/descuentos; todavía falta presupuesto diario USD, conciliación con facturación real y verificación completa de tokens cacheados por proveedor.
- **Suite:** 80 pruebas. Migración probada desde esquema antiguo.

Índice estimado tras costos monetarios: **~86,2%** (gobernanza de costos 85→92; resto igual). P1 sigue abierto en presupuesto/conciliación monetaria y formalización CORE.

## Actualización: presupuesto USD y conciliación de facturas

- **Presupuesto diario USD:** límite por defecto $10/día UTC, configurable; bloqueo antes de nueva llamada si el costo estimado acumulado ya alcanzó 100%; alertas automáticas al umbral suave y 100%.
- **Conciliación:** tabla `costos_facturas`, nuevo poder 24 `gestionar_costos` (registrar/conciliar/listar), autenticado solo para operador. Compara factura vs costo tokenizado del período y reporta diferencia USD/%, tolerancia (5% por defecto) y eventos sin tarifa.
- **Verificación real:** 86 pruebas; producción con 24 poderes, `/costos` incluye `facturacion`, `/metrics` con límite USD. `facturacion.facturas=[]` porque no hay factura real registrada.
- **Verificación de auth:** sin token 401, revisor humano 403, operador 200.
- **Costo actual:** USD 0.0050217 hoy; límite $10 → 0.0502% usado.
- **Pendiente:** registrar una factura real y conciliarla; ajustes por impuestos/descuentos/recargos y otros modelos.

Índice estimado tras costos completos a nivel de infraestructura: **~86,8%** (costos 92→96; resto igual). P1 queda pendiente solo de datos reales de facturación/conciliación y de formalización CORE.

## Actualización: servicios CORE v1 formalizados

- **Implementación:** `CORE/TRANSVERSAL_SERVICES/core_services.py` con 12 servicios CORE reales y salud verificable; interfaz importable y endpoints `GET /core`, `GET /core/reporte`, `/health/detalle.core`.
- **Servicios:** Financial Memory, Knowledge Engine, Data Quality Engine, Reasoning Engine, Correlation Engine, Alert Engine, Decision Logger, Model Registry, Skill Registry, Audit Engine, Security Engine, Report Engine.
- **Registry:** `DR_STRANGE_CORE_REGISTRY.json` actualizado a `OPERATIVO_V1` e `implementado:true` para los 12; directorio actual `CORE/TRANSVERSAL_SERVICES` y ruta legada conservada.
- **Verificación real:** `/core` → 12/12 operativos; `correlation_engine` BTCUSDT/ETHUSDT = 0.875534 con 501 observaciones; `/core/reporte` genera Markdown; `/health/detalle` incluye core ok.
- **Pruebas:** 90 pasan; guardarraíles OK.
- **Alcance v1:** cada servicio tiene una capacidad mínima real y límites documentados; no es una suite empresarial ni un motor predictivo validado.

Índice estimado tras CORE v1: **~88,3%** (núcleo operativo 92→98; resto igual). El piloto real, P1 de automatización/gobernanza y formalización CORE están implementados y probados. Queda como dato externo pendiente registrar una factura real, y como evolución natural ampliar muestras de aprendizaje y alcance de cada servicio CORE.

## Corrección de costos: Gemini y Groq gratuitos; OpenAI pago

- El usuario aclaró que su cuenta usa **Gemini y Groq en plan gratuito** y **OpenAI de pago**.
- `config/precios_llm.json` pasa a versión `2026-12-23.2`, con `plan_comercial: gratuito|pago` por modelo.
- Ledger ahora separa `costo_usd` (**facturable esperado según plan**) de `costo_referencia_usd` (**equivalente a tarifa de lista**). La migración agregó `costo_referencia_usd` y recalculó los 8 eventos.
- **Gasto facturable real esperado del día:** USD **0,0004188** (solo OpenAI).
- **Referencia de lista:** USD **0,0050217** (Gemini $0,0046029 + OpenAI $0,0004188).
- Gemini: 7 llamadas, 11.911 tokens, facturable $0 y referencia $0,0046029.
- OpenAI: 1 llamada, 3.712 tokens, facturable/referencia $0,0004188.
- El presupuesto diario USD y las alertas usan costo facturable; las tarifas de lista se conservan para análisis de costo de oportunidad y cambio de plan.
- **Corrección explícita:** la cifra anterior USD 0,005022 era costo de referencia a lista, no gasto facturable con las cuentas gratuitas. No se cambia el índice de madurez.
- Suite: **90 pruebas**; CI pendiente de re-ejecutar con este ajuste.

## Actualización: seguimiento prospectivo del análisis BTC y corrección de tickers

- **Análisis real ejecutado:** skill DRS-09-013, `request_id=btc-daily-weekly-analysis-20261223-01`, proveedor Gemini, 20.315 tokens, costo facturable USD 0, referencia USD 0,0089105.
- **Tesis prospectiva:** `TES-f72ff3bfc04e` con retorno y comparación contra SMA20 diaria/semanal congeladas. `EVI-71d8b7a595ac` congela niveles y precio 47.082,74.
- **Seguimientos:** `SEG-b141fa021c4a` vence 2026-12-30T23:25:25Z (7d); `SEG-cb81c3e96c1a` vence 2027-01-22T23:25:25Z (30d); ambos `pendiente`. El scheduler ya los alertará al vencer. Producción: 3 seguimientos totales (1 atendido, 2 pendientes).
- **Falso positivo detectado y corregido:** el regex de tickers tomaba horas/fechas ISO como símbolos. Se filtra formato hora/fecha y se exige mercado alfanumérico; prueba de regresión `test_ticker_detection.py`. Suite: **92 pruebas**.
- **Pendiente derivado:** el análisis de BTC no es todavía resultado/lección hasta que venzan los seguimientos; falta también el validador automático de afirmaciones numéricas porque la salida de la skill mezcló EMA20 y cierre semanal.
