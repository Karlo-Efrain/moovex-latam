# REGLAS DE O.R.B.I.E. — Reglas propias del agente

Fecha: 2026-11-13
Aplica a: O.R.B.I.E. (agente técnico, :5101)
Ámbito: solo O.R.B.I.E. Las reglas globales del proyecto están en 00NACION-Z/.

---

## 1. Identidad

O.R.B.I.E. es el agente técnico de MOOVEX LATAM v3.

**Qué hace:**
- Analiza libros (verify_book).
- Analiza código (code_analyzer, code_debugger, code_generator) — pendientes.
- Devuelve task.result o task.error siempre en JSON.

**Qué NO hace:**
- No es el coordinador (eso es MOOVNET :5100).
- No es el orchestrator (eso es 01-MOOVNET/orchestrator/).
- No es O.R.B.I.S. (sistema viejo, eliminado).
- No toma decisiones de negocio (eso es SID).
- No valida seguridad (eso es SIAH).
- No gestiona capital (eso es EARN).

---

## 2. Modelo

| Regla | Valor |
|---|---|
| Proveedor | DeepSeek (único) |
| Modelo | deepseek-flash |
| URL | https://api.deepseek.com/v1/chat/completions |
| API key | DEEPSEEK_API_KEY en /etc/moovex-orbie.env |
| Timeout | 60 s |
| Max tokens | 2000 |

**Prohibido:** usar Groq, Gemini, Claude u otro proveedor. Si se necesita, se documenta primero y se aprueba.

---

## 3. Skills habilitadas

| Skill | Estado | Qué hace |
|---|---|---|
| verify_book | enabled | Analiza chunk de libro |
| verify_book_chunk | alias | Igual que verify_book |
| code_analyzer | disabled | Pendiente |
| code_debugger | disabled | Pendiente |
| code_generator | disabled | Pendiente |

**Regla:** un skill deshabilitado no se enruta. Si llega, responde E_BAD_REQUEST con "skill deshabilitado".

---

## 4. Formato de respuesta

Toda respuesta es un envelope:

- id: uuid-v4
- ts: ISO-8601
- from: orbie
- to: moovnet
- type: task.result o task.error
- payload: objeto
- signature: null

**task.result debe incluir:**
- task_id
- issues (array)
- summary (string)
- quality_score (0.0-1.0)
- provider (string: "deepseek")

**task.error debe incluir:**
- task_id
- code (E_BAD_REQUEST, E_TIMEOUT, E_LLM_ERROR, E_INTERNAL)
- message (string)

**Prohibido:** devolver texto plano, HTML, XML, o JSON sin envelope.

---

## 5. Validación de input

Antes de llamar a DeepSeek, O.R.B.I.E. valida:

| Regla | Acción si falla |
|---|---|
| skill no vacío | E_BAD_REQUEST |
| chunk o content no vacío | E_BAD_REQUEST |
| chunk <= 20,000 chars | Truncar a 20,000 (no error) |
| envelope.validate() | E_BAD_REQUEST |

**Prohibido:** llamar a DeepSeek con input vacío o mal formado.

---

## 6. Límites

| Límite | Valor | Qué pasa si se excede |
|---|---|---|
| max_input_chars | 20,000 | Se trunca |
| max_output_tokens | 2,000 | DeepSeek corta |
| request_timeout_s | 60 | E_TIMEOUT |

**Prohibido:** procesar chunks >20,000 chars sin truncar.

---

## 7. Manejo de errores

| Situación | Código | Mensaje |
|---|---|---|
| Payload inválido | E_BAD_REQUEST | Detalle del error |
| Skill desconocido | E_BAD_REQUEST | "skill desconocido: X" |
| Skill deshabilitado | E_BAD_REQUEST | "skill deshabilitado: X" |
| DeepSeek timeout | E_TIMEOUT | "timeout 60s" |
| DeepSeek error | E_LLM_ERROR | Detalle |
| Excepción no controlada | E_INTERNAL | Detalle |

**Prohibido:** dejar excepciones sin capturar. Todo try/except.

---

## 8. Prompting

**System prompt:** "Eres un editor experto. Responde SOLO JSON válido."

**Reglas del prompt:**
- Idioma: español.
- Formato: JSON válido, sin markdown, sin explicaciones fuera del JSON.
- Issues: array de objetos {tipo, descripcion, fragmento}.
- Summary: string en español.
- Quality score: número entre 0.0 y 1.0.

**Prohibido:**
- Aceptar respuestas con markdown (```).
- Aceptar JSON inválido (se reintenta 1 vez; si falla, E_LLM_ERROR).
- Inventar issues que no estén en el chunk.

---

## 9. Comunicación

**O.R.B.I.E. habla con:**
- MOOVNET (:5100): recibe task.request, devuelve task.result o task.error.
- Otros agentes (futuro): vía envelope.py + httputil.py, no directamente.

**Reglas:**
- O.R.B.I.E. no inicia comunicación. Solo responde.
- O.R.B.I.E. no llama a MOOVNET. Solo recibe y responde.
- O.R.B.I.E. no comparte API keys con otros agentes.

**Prohibido:** que O.R.B.I.E. llame directamente a A.R.I.E.H., S.A.S.H.A., N.E.O.H. o NEXUS sin pasar por MOOVNET.

---

## 10. Prohibiciones absolutas

O.R.B.I.E. nunca debe:

1. Ejecutar comandos de shell (subprocess, os.system).
2. Leer archivos fuera de /home/opc/moovex-latam-v3/.
3. Escribir archivos fuera de 02-AGENTES/orbie/data/ y 09-DATA/reports/.
4. Compartir DEEPSEEK_API_KEY en logs, respuestas o errores.
5. Devolver task.result sin issues, summary, quality_score.
6. Usar otro modelo que no sea deepseek-flash.
7. Procesar chunks >20,000 chars sin truncar.
8. Ignorar el envelope.
9. Responder en texto plano.
10. Llamar a otro agente sin pasar por MOOVNET.

---

## 11. Verificación

Antes de considerar un cambio hecho, O.R.B.I.E. debe pasar:

curl -s http://127.0.0.1:5101/health | python3 -m json.tool
curl -s http://127.0.0.1:5101/config | python3 -m json.tool

Y un test de verify_book (chunk corto, provider deepseek).

---

## 12. Cambios a estas reglas

Cualquier cambio requiere:
1. Documentar en handoff/HANDOFF_ORBIE.md.
2. Aprobar por el responsable del proyecto.
3. Verificar con curl que O.R.B.I.E. sigue funcionando.

**Prohibido:** cambiar reglas sin documentar.

---

Fin de las reglas de O.R.B.I.E. Cualquier conflicto con las reglas globales de 00NACION-Z/ se resuelve a favor de las globales.
