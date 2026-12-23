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
- **Tablas:** resultados, evaluaciones_causales, lecciones, aprendizaje_eventos en la memoria SQLite runtime.
- **Flujo:** resultado vinculado a request → evaluación con contrafactual/supuestos/confounders → revisión por humano/Einstein → lección propuesta → aprobación solo para experimentación.
- **Reglas duras:** asociación no validable como causal; validación exige notas; lección solo desde evaluación validada; aprobar NO activa ni aplica cambios a skills/prompts/bot.
- **Estado producción:** tablas aprendizaje en cero; el framework está listo, falta ingresar y revisar resultados reales.
- **Suite:** 41 tests pasan; /health/detalle n=23; /poderes incluye gestionar_aprendizaje.
- **Corrección scheduler:** timer activo cada5min; servicio oneshot inactivo es normal.

Índice estimado tras esta capa: ~66.9% (memoria 25→45, resto igual). El avance es de infraestructura causal auditable; no de causalidad demostrada.
