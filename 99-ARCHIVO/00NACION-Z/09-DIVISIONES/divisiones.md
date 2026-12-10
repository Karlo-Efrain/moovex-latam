# MOOVEX LATAM v3 — Las 7 Divisiones

Fecha: 2026-11-12
Estado: Documentación (Prioridad 1.1). Implementación pendiente.
Depende de: MOOVNET (bus :5100, router, quality gate, audit log, failure handler) + 4 agentes (O.R.B.I.E., A.R.I.E.H., S.A.S.H.A., N.E.O.H.) + NEXUS (:5105).

Regla de oro del Roadmap: "Primero se documenta el modelo, luego se implementa, luego se verifica."

---

## 1. SID — Sistema de Inteligencia Decisiva

**Propósito:** Capa de decisión. Recibe señales de las demás divisiones y produce decisiones priorizadas (qué hacer, cuándo, con qué recursos).

**Entradas:**
- Señales de SCOUT (mercado), ARIE (nervioso), SIAH (seguridad), SPARK (innovación).
- Estado de EARN (capital disponible).

**Salidas:**
- Decisiones priorizadas hacia MOOVNET (Task Router).
- Órdenes de ejecución a EARN, SCOUT, SPARK.

**Depende de:** MOOVNET + los 4 agentes.
**Puerto:** — (lógica, no servicio propio en Fase 1; se expone vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** recibe una señal JSON de cada división y devuelve una decisión priorizada validada por Quality Gate.

---

## 2. SCOUT — Detective de Mercado

**Propósito:** Recolectar y filtrar señales de mercado (precios, competencia, demanda, oportunidades).

**Entradas:** fuentes externas (APIs gratuitas, scraping permitido, feeds).
**Salidas:** señales normalizadas hacia SID.
**Depende de:** SID.
**Puerto:** — (vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** entrega ≥1 señal estructurada por ciclo y SID la consume sin error.

---

## 3. NEXUS — Aduana Digital

**Propósito:** Puerta de entrada/salida de datos entre MOOVEX y el exterior. Valida, autentica y audita todo lo que cruza el perímetro.

**Entradas:** peticiones externas (clientes, APIs, webhooks).
**Salidas:** peticiones validadas hacia MOOVNET; rechazos auditados.
**Depende de:** MOOVNET.
**Puerto:** `5105`.
**Estado:** ❌ Por construir.
**Criterio de hecho:** `curl :5105` responde con validación (200/401/403) y registra en Audit Log.

---

## 4. EARN — Capital Productivo

**Propósito:** Gestionar el capital (ingresos, costos, márgenes). Ejecuta las decisiones económicas de SID.

**Entradas:** órdenes de SID; datos de mercado de SCOUT.
**Salidas:** transacciones, reportes de margen, alertas a SID.
**Depende de:** SID + NEXUS.
**Puerto:** — (vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** ejecuta una orden simulada de SID y reporta margen sin tocar producción real.

---

## 5. ARIE — Sistema Nervioso + Fundición

**Propósito:** Integrar señales internas (logs, métricas, salud de agentes) y "fundir" datos heterogéneos en un estado coherente del sistema.

**Entradas:** métricas de MOOVNET y de los 4 agentes; logs.
**Salidas:** estado consolidado hacia SID y SPARK.
**Depende de:** SID.
**Puerto:** — (vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** consolida métricas de los 4 agentes en un snapshot consultable.

---

## 6. SIAH — Seguridad Integral

**Propósito:** Vigilancia de seguridad end-to-end: accesos, integridad, anomalías, cumplimiento de las 8 capas.

**Entradas:** logs de Nginx, SSH, systemd, DBs; alertas de SELinux/firewall.
**Salidas:** alertas a SID; reportes de cumplimiento.
**Depende de:** SID.
**Puerto:** — (vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** detecta un intento de acceso no autorizado simulado y alerta a SID.

---

## 7. SPARK — Innovación

**Propósito:** Generar y evaluar nuevas ideas (productos, procesos, mejoras). Propone experimentos de bajo costo.

**Entradas:** estado de ARIE; señales de SCOUT; decisiones de SID.
**Salidas:** propuestas priorizadas hacia SID.
**Depende de:** SID + ARIE.
**Puerto:** — (vía MOOVNET).
**Estado:** ❌ Por construir.
**Criterio de hecho:** entrega ≥1 propuesta evaluada (costo/beneficio) por ciclo a SID.

---

## Matriz de dependencias

| División | Depende de | Puerto | Estado |
|---|---|---|---|
| SID | MOOVNET + 4 agentes | — | ❌ |
| SCOUT | SID | — | ❌ |
| NEXUS | MOOVNET | 5105 | ❌ |
| EARN | SID + NEXUS | — | ❌ |
| ARIE | SID | — | ❌ |
| SIAH | SID | — | ❌ |
| SPARK | SID + ARIE | — | ❌ |

## Orden de construcción (Fase 3)

1. SID (núcleo de decisión).
2. SCOUT (alimenta a SID).
3. NEXUS (perímetro).
4. ARIE (estado del sistema).
5. SIAH (seguridad).
6. EARN (capital).
7. SPARK (innovación).

Regla: cada división se verifica con `curl` antes de pasar a la siguiente.
