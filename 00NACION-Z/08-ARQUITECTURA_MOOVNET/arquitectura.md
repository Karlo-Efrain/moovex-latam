# ARQUITECTURA DE MOOVNET

## Qué es MOOVNET

MOOVNET es el sistema nervioso central del ecosistema. NO es un agente, es la capa de coordinación que conecta a los 4 agentes, despacha las tareas, controla la calidad de las respuestas y garantiza que todo sea trazable, auditable y reproducible.

**Principio de oro:** "Ningún cerebro actúa solo. Todo pasa por MOOVNET."

## Componentes

### 1. Bus de mensajes (:5100)
- Canal de comunicación entre MOOVNET y los 4 agentes
- Puerto: 5100 (solo 127.0.0.1, no expuesto)
- Protocolo: HTTP/JSON

### 2. Task Router
- Recibe cada solicitud y decide qué agente (o combinación) debe resolverla
- Según especialidad del modelo y carga de trabajo

### 3. Quality Gate
- Revisa la respuesta de cada agente antes de devolverla
- Si no cumple el estándar: la rechaza, la reasigna o la marca para revisión humana

### 4. Audit Log
- Registra cada interacción: quién pidió qué, qué agente respondió, en cuánto tiempo, con qué resultado
- Trazabilidad completa

### 5. Failure Handler
- Si un agente falla, reintenta la tarea en otro agente o la escala a un humano

## Los 4 agentes

| Agente | Infraestructura | Modelo |
|---|---|---|
| O.R.B.I.E. | ORBIE | DeepSeek + APIs gratuitas |
| A.R.I.E.H. | ARIEH | GPT-6 Luna + APIs gratuitas |
| S.A.S.H.A. | SASHA | Claude Haiku 5.5 + APIs gratuitas |
| N.E.O.H. | NEOH | Google Gemini + APIs gratuitas |

## Flujo de una tarea

1. Solicitud llega a MOOVNET (:5100)
2. Task Router decide qué agente(s) deben resolverla
3. Agente(s) procesan la tarea
4. Quality Gate valida la respuesta
5. Audit Log registra la interacción
6. Respuesta vuelve al solicitante

## Puertos

| Componente | Puerto | Bind | Expuesto |
|---|---|---|---|
| MOOVNET Bus | 5100 | 127.0.0.1 | ❌ No |
| O.R.B.I.E. | 5101 | 127.0.0.1 | ❌ No |
| A.R.I.E.H. | 5102 | 127.0.0.1 | ❌ No |
| S.A.S.H.A. | 5103 | 127.0.0.1 | ❌ No |
| N.E.O.H. | 5104 | 127.0.0.1 | ❌ No |
| NEXUS (aduana) | 5105 | 0.0.0.0 | ✅ Sí (con auth) |

## Estado actual (2026-11-12)

| Componente | Estado |
|---|---|
| MOOVNET | ❌ No existe |
| O.R.B.I.E. | ❌ No existe |
| A.R.I.E.H. | ❌ No existe |
| S.A.S.H.A. | ❌ No existe |
| N.E.O.H. | ❌ No existe |
| NEXUS | ❌ No existe |

**Todo está por construir.**

## Orden de construcción

1. MOOVNET (bus + router + quality gate + audit log + failure handler)
2. O.R.B.I.E. (agente 1 — DeepSeek)
3. A.R.I.E.H. (agente 2 — GPT-6 Luna)
4. S.A.S.H.A. (agente 3 — Claude Haiku 5.5)
5. N.E.O.H. (agente 4 — Google Gemini)
6. NEXUS (aduana digital)
7. Divisiones (SID, SCOUT, EARN, ARIE, SIAH, SPARK)

## Notas

- O.R.B.I.S. (backend viejo) NO forma parte de este sistema
- Se queda en /home/opc/moovex-latam como referencia
- El sistema nuevo se construye desde cero en /home/opc/moovex-latam-v3
