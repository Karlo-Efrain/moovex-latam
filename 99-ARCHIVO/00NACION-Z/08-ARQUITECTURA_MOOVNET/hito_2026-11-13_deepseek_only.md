# Hito 2026-11-13 — Sistema nuevo operativo con DeepSeek solo

Fecha: 2026-11-13
Estado: MOOVNET + Orchestrator + O.R.B.I.E. funcionando end-to-end con DeepSeek.
Sistema raíz: `/home/opc/moovex-latam-v3/`

---

## 1. Resumen ejecutivo

El sistema nuevo está operativo. Flujo completo verificado:

Cliente -> POST /upload -> MOOVNET guarda archivo + PostgreSQL
       -> POST /task    -> MOOVNET encola en SQLite
                       -> Orchestrator toma el job
                       -> extract() -> texto del archivo
                       -> chunk() -> chunks
                       -> INSERT en PostgreSQL chunks
                       -> POST :5101/task -> O.R.B.I.E.
                                          -> DeepSeek API
                                          -> task.result con issues
                       -> INSERT report .md
                       -> job done
Cliente -> GET /task/<id> -> {status: done, total_issues: N}

**Decisión clave:** O.R.B.I.E. usa **solo DeepSeek**. Groq se descartó por:
- Complejidad innecesaria (router de dificultad, fallback, User-Agent).
- Free tier limitado (30 RPM, 1K req/día).
- Inestabilidad de modelos (gpt-oss-20b con content vacío).
- No está en el Roadmap.
- DeepSeek es barato (~$0.08/libro de 400 páginas).

---

## 2. Estado del sistema

### 2.1 Servicios activos

| Servicio | Puerto | Estado |
|---|---|---|
| moovex-moovnet.service | :5100 | active |
| moovex-orchestrator.service | — | active |
| moovex-orbie.service | :5101 | active |
| moovex-backup-v6.timer | — | active (diario 00:00) |

### 2.2 Componentes operativos

| Componente | Ubicación | Estado |
|---|---|---|
| Bus MOOVNET | 01-MOOVNET/bus/server.py | /upload, /task, /task/<id>, /audit, /health, /metrics |
| Cola SQLite | 01-MOOVNET/queue/jobqueue.py | jobs.db |
| Orchestrator | 01-MOOVNET/orchestrator/orchestrator.py | lee, chunkea, guarda PostgreSQL, llama O.R.B.I.E., genera reporte |
| Extractores | 01-MOOVNET/extractors/ | 11 formatos |
| Chunking | 01-MOOVNET/chunking/ | by_pages, by_tokens, by_chapter |
| O.R.B.I.E. | 02-AGENTES/orbie/ | DeepSeek solo |
| PostgreSQL + pgvector | — | 5 tablas, 3 índices HNSW |
| skills_base/ | 04-COMPARTIDO/skills_base/ | 41 skills en 6 subcarpetas |
| Backup | 08-SCRIPTS/moovex-backup-v6.sh | cifrado .age, rotación 7/4/12 |
| systemd | /etc/systemd/system/moovex-*.service | 3 services + 1 timer |

### 2.3 Estructura de O.R.B.I.E.

02-AGENTES/orbie/
├── orbie.py                    <- servidor HTTP :5101
├── brain/                      <- cerebro (models, prompts)
├── skills/                     <- skills (verify_book)
├── models/                     (vacía)
├── lib/                        (vacía)
├── prompts/                    (vacía)
├── handoff/                    (vacía)
├── backups/{daily,weekly,monthly}  (vacías)
├── basurero/                   (vacía)
├── data/{images,documents,uploads} (vacías)
├── tests/                      (vacía)
└── docs/                       (vacía)

17 carpetas creadas. brain/ y skills/ operativas. El resto pendiente.

---

## 3. Flujo end-to-end verificado

### 3.1 Test del 2026-11-13

Input:
- Archivo: test_reconexion.txt (32 bytes)
- Contenido: "Habia un dragon rojo. Era azul."
- file_id: db99c3fc-5ef4-4407-822e-63d2c4d21914
- job_id: baf4ed9b-8155-4047-8679-cdeaf90004c0

Output:
- status: done
- progress: 1.0
- subtasks_done: 1/1
- result.chunks: 1
- result.total_issues: 2
- result.report_path: /home/opc/moovex-latam-v3/09-DATA/reports/baf4ed9b-8155-4047-8679-cdeaf90004c0.md

Reporte generado:
> "Se detectó un error ortográfico (falta de tilde en 'Había'). Las inconsistencias lógicas (dragón rojo vs azul) son problemas de contenido, no de ortografía o gramática."

### 3.2 Latencias y costos

| Concepto | Valor |
|---|---|
| DeepSeek Flash input | $0.15 / 1M tokens |
| DeepSeek Flash output | $0.60 / 1M tokens |
| Libro 400 páginas (8 chunks) | ~$0.08 |
| Libro 400 páginas con reintentos | ~$0.10 |
| Latencia por chunk | 3,000-6,000 ms |

---

## 4. Cambios en esta sesión (2026-11-12 -> 2026-11-13)

### 4.1 Lo construido

- Bus MOOVNET :5100 v0.2.0
- Cola SQLite (jobs.db)
- Orchestrator real (lee, chunkea, guarda PostgreSQL)
- 11 extractores + 3 estrategias de chunking
- PostgreSQL + pgvector (5 tablas, 3 índices HNSW)
- 41 skills base en 6 subcarpetas
- Backup v6 (moovex-backup-v6.sh + timer)
- O.R.B.I.E. :5101 con DeepSeek
- O.R.B.I.E. reorganizado con brain/
- 17 carpetas creadas en O.R.B.I.E.

### 4.2 Lo descartado

- Groq (complejidad innecesaria, free tier limitado, no está en el Roadmap)
- Router por dificultad (reemplazado por DeepSeek solo)
- GROQ_API_KEY (eliminada de /etc/moovex-orbie.env)
- harness_deepseek.md (marcado como .OBSOLETO)

### 4.3 Lo corregido

- httputil.py no enviaba User-Agent (Cloudflare bloqueaba Python-urllib)
- yamlutil.py no parseaba listas inline [a, b, c]
- Orchestrator no pasaba difficulty al agente
- process_subtask usaba job_input sin definirlo
- Backup diario del 13: verificado que sí se disparó (00:00:01)
- .tar.gz sin cifrar del 12: borrado

---

## 5. Estado de skills_base/ — 41 skills

| Subcarpeta | Skills | Cantidad |
|---|---|---|
| utilidades/ | 10 originales + 6 nuevas | 16 |
| razonamiento/ | 7 | 7 |
| comunicacion/ | 3 + 4 nuevas | 7 |
| tiempo/ | 4 + _time_schema | 4 |
| documentos/ | 2 | 2 |
| infraestructura/ | 5 | 5 |
| **Total** | | **41** |

Cada subcarpeta tiene __init__.py que reexporta sus skills. skills_base/__init__.py reexporta las 6 subcarpetas.

---

## 6. Lo que falta

### 6.1 Alta prioridad

| Qué | Dónde | Tiempo |
|---|---|---|
| Completar O.R.B.I.E.: config.yaml, handoff/, docs/, prompts/*.md, 3 skills de código | 02-AGENTES/orbie/ | 2-3 h |
| A.R.I.E.H. (:5102) | 02-AGENTES/arieh/ | 30-45 min |
| S.A.S.H.A. (:5103) | 02-AGENTES/sasha/ | 30-45 min |
| N.E.O.H. (:5104) | 02-AGENTES/neoh/ | 30-45 min |
| NEXUS (:5105) | 03-DIVISIONES/nexus/ | 30 min |
| Completar MOOVNET: router.py, quality_gate.py, failure_handler.py, audit_log.py, consolidators.py | 01-MOOVNET/ | 3-4 h |

### 6.2 Media prioridad

| Qué | Dónde |
|---|---|
| Ojos (métricas, alertas, dashboards) | 20-OJOS/ |
| Tests e2e | 13-TESTING/e2e/ |
| 7 divisiones (SID, SCOUT, EARN, ARIE, SIAH, SPARK) | 03-DIVISIONES/ |
| Comunicaciones (email, Telegram, WhatsApp, webhooks) | 18-COMUNICACIONES/ |

### 6.3 Baja prioridad

| Qué | Dónde |
|---|---|
| Limpieza de /home/opc | /home/opc/ |
| 31-HARDWARE | 31-HARDWARE/ |
| 22-I18N, 23-WORKFLOWS, 24-CAPACITACION, 25-LEGAL, 26-FINANZAS, 27-RRHH, 28-EMERGENCIA, 29-REPOSITORIO | — |

---

## 7. Handoff para la próxima sesión

### 7.1 Punto de partida

El sistema está estable y operativo con DeepSeek solo. No hay bugs pendientes conocidos.

### 7.2 Próximo paso recomendado

Completar O.R.B.I.E. antes de pasar a los otros agentes:
1. config.yaml — config del agente (modelos, timeouts, límites).
2. handoff/HANDOFF_ORBIE.md — estado actual del agente.
3. docs/README.md, docs/skills.md — qué es O.R.B.I.E. y qué skills tiene.
4. prompts/verify_book.md — prompt en archivo separado.
5. 3 skills de código: code_analyzer.py, code_debugger.py, code_generator.py.
6. models/deepseek.py — wrapper del modelo (opcional, usa llm_client).
7. lib/validators.py — validación de input/output.

Después: A.R.I.E.H. (:5102), S.A.S.H.A. (:5103), N.E.O.H. (:5104), NEXUS (:5105).

### 7.3 Reglas de oro

- Un comando a la vez. No pegar bloques largos.
- Documentar antes de construir. El Roadmap lo exige.
- Verificar con curl cada agente antes de pasar al siguiente.
- No tocar el sistema viejo (solo está en backup).
- Backup manual antes de cambios grandes.

---

## 8. Archivos clave

| Archivo | Ruta |
|---|---|
| Bus MOOVNET | /home/opc/moovex-latam-v3/01-MOOVNET/bus/server.py |
| Orchestrator | /home/opc/moovex-latam-v3/01-MOOVNET/orchestrator/orchestrator.py |
| Cola SQLite | /home/opc/moovex-latam-v3/01-MOOVNET/queue/jobqueue.py |
| O.R.B.I.E. | /home/opc/moovex-latam-v3/02-AGENTES/orbie/orbie.py |
| Brain de O.R.B.I.E. | /home/opc/moovex-latam-v3/02-AGENTES/orbie/brain/ |
| Skills de O.R.B.I.E. | /home/opc/moovex-latam-v3/02-AGENTES/orbie/skills/ |
| Librería común | /home/opc/moovex-latam-v3/04-COMPARTIDO/lib/ |
| 41 skills base | /home/opc/moovex-latam-v3/04-COMPARTIDO/skills_base/ |
| Config | /home/opc/moovex-latam-v3/05-CONFIG/ |
| Backup script | /home/opc/moovex-latam-v3/08-SCRIPTS/moovex-backup-v6.sh |
| Datos | /home/opc/moovex-latam-v3/09-DATA/ |
| Documentación gobierno | /home/opc/moovex-latam-v3/00NACION-Z/ |

---

## 9. Comandos clave

Verificar servicios:
sudo systemctl is-active moovex-moovnet moovex-orchestrator moovex-orbie

Health:
curl -s http://127.0.0.1:5100/health | python3 -m json.tool
curl -s http://127.0.0.1:5101/health | python3 -m json.tool

Backup manual:
sudo /home/opc/moovex-latam-v3/08-SCRIPTS/moovex-backup-v6.sh

Ver jobs recientes:
sqlite3 -header -column /home/opc/moovex-latam-v3/09-DATA/jobs/jobs.db "SELECT id, skill, status FROM jobs ORDER BY created_at DESC LIMIT 5;"

Ver reportes:
ls -lh /home/opc/moovex-latam-v3/09-DATA/reports/ | tail -5

---

Fin del hito 2026-11-13. El sistema nuevo está operativo, simplificado a DeepSeek, y documentado. El siguiente paso es completar O.R.B.I.E. y construir los otros 4 agentes.
