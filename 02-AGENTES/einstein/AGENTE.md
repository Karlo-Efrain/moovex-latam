# Einstein — Agente Autónomo

## Identidad

| Campo | Valor |
|-------|-------|
| Nombre | Einstein |
| Puerto | 5106 |
| Versión | 0.2.0 |
| BASE de poderes | `/home/opc/moovex-latam-v3/` (rutas relativas a esta raíz) |
| Aislamiento | Autocontenido. Sin imports de `shared/` ni de otros cerebros. |
| Env vars | `/etc/moovex-einstein.env` (root:opc, 640) |

## Poderes activos (17)

### Programar / construir

| Poder | Guardrail | Descripción |
|-------|-----------|-------------|
| `poder_leer_archivo` | autonomo | Lee archivo de texto con guards (BASE, realpath, max_bytes, rango de líneas) |
| `poder_buscar_codigo` | autonomo | Busca archivos, funciones, clases, variables y referencias en el repo |
| `poder_crear_archivo` | confirmar | Escribe/sobrescribe archivos (overwrite, crear_dirs, cap 1MB) |
| `poder_editar_archivo` | confirmar | Reemplazo quirúrgico de bloques/líneas |
| `poder_ejecutar_comando` | confirmar | Shell con whitelist (`python3`, `ls`, `git`), `shell=False`, cwd=BASE, timeout 30s |
| `poder_lsp` | autonomo | Diagnósticos vía pyright CLI (o fallback `py_compile`+`ast`) |

### Crear infraestructura

| Poder | Guardrail | Descripción |
|-------|-----------|-------------|
| `poder_verificar_puerto_y_colision` | autonomo | Verifica puerto libre y colisión de nombre |
| `poder_crear_cerebro` | **bloquear** | Scaffold completo de cerebro nuevo en `02-AGENTES/<nombre>/`. No registra en bus. |
| `poder_validar_cerebro` | autonomo | Smoke test post-creación (AST/LSP, imports, archivos) |
| `poder_crear_comando` | **bloquear** | Genera script CLI/shell/web en `comandos/`. Valida sintaxis. |

### Corregir / reparar

| Poder | Guardrail | Descripción |
|-------|-----------|-------------|
| `poder_corregir` | confirmar | Ciclo diagnóstico → fix → re-diagnóstico. Propone fix (no aplica automático). |

### Control de tokens / sesión

| Poder | Guardrail | Descripción |
|-------|-----------|-------------|
| `poder_contexto_sesion` | autonomo | Lee `logs/usage.jsonl`: tokens, costo estimado, por proveedor, latencia |
| `poder_snapshot_o_rollback` | confirmar | Snapshot o rollback de archivo/dir |

### Comunicación / auditoría / mesh

| Poder | Guardrail | Descripción |
|-------|-----------|-------------|
| `poder_notificar` | autonomo | Log JSONL de acciones |
| `poder_notificar_orbi` | autonomo | Notifica a Orbi vía HTTP |
| `poder_guardrail_check` | autonomo | Valida acción propuesta contra guardrails |
| `poder_trazabilidad` | autonomo | Registra eventos en `logs/audit.jsonl` |
| `poder_skill_registry` | confirmar | Gestiona `data/skills_registry.json` |

**Bloqueos duros:** `poder_crear_cerebro`, `poder_crear_comando`. Nunca se ejecutan vía `tools.ejecutar` (siempre `bloquear`). Solo vía `poderes.invocar` directo o confirmación explícita.

## Endpoints HTTP (`:5106`, FastAPI)

| Método | Ruta | Body | Respuesta |
|--------|------|------|-----------|
| GET | `/` | — | info + lista de endpoints |
| GET | `/health` | — | `{"status":"ok","cerebro":"einstein","puerto":5106,"version":"0.2.0"}` |
| GET | `/poderes` | — | `{"ok":true,"poderes":[...21...],"schemas":[...21...]}` |
| POST | `/invocar` | `{"nombre":"leer_archivo","args":{...}}` | `tools.ejecutar(nombre, args)` |
| POST | `/objetivo` | `{"objetivo":"...","max_iter":15}` | `loop.ejecutar(objetivo, max_iter)` |
| GET | `/docs` | — | Swagger UI (auto) |
| GET | `/redoc` | — | ReDoc (auto) |

- Bind: `127.0.0.1:5106`
- Body max: 1 MB (413 si excede)
- Errores de validación Pydantic: 422

## Guardrails (5 capas)

| Capa | Qué es | Dónde |
|------|--------|-------|
| Guardarraíl | `autonomo` / `confirmar` / `bloquear` por poder | `security/guardrails/reglas.json` |
| RLHF | Registro de feedback (append-only, **no entrena modelo**) | `logs/rlhf.jsonl` |
| Adversarial | Suite de 15 casos (inyección, jailbreak, PII, keys, traversal, shell) | `security/prompt-injection/casos.json` |
| Sanitización | Regex PII/API keys/secrets/inyección. `solo_redactar=True` para resultados de poderes. | `security/prompt-injection/patrones.json` |
| Sandboxing | Reglas para `poder_ejecutar_comando`: `shell=False`, `cwd=BASE`, timeout 30s, whitelist `python3`/`ls`/`git` | `harness/guardrails.py` (`_SANDBOX`) |

## Harness

| Componente | Qué hace |
|------------|----------|
| `harness/llm.py` | Cliente LLM con fallback: OpenAI (`gpt-6-luna`) → DeepSeek (`deepseek-flash`) → Groq (`openai/gpt-oss-120b`). Tracking a `logs/usage.jsonl`. |
| `harness/tools.py` | 18 poderes como schemas OpenAI function-calling. `ejecutar` = guardrail + invocar + sanitizar (solo_redactar) + RLHF. |
| `harness/context.py` | Token budget + rolling summary (truncado, sin LLM). |
| `harness/guardrails.py` | 5 capas. `evaluar`, `sanitizar(solo_redactar)`, `registrar_rlhf`, `sandbox_reglas`. |
| `harness/loop.py` | Loop ReAct: objetivo → LLM piensa → tools → observa → repite. `max_iter` 15. |

- API keys: solo env vars (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `GROQ_API_KEY`), nunca en código ni `config.yaml`.
- `gpt-6-luna` requiere `reasoning_effort: none` para tools en Chat Completions (ya configurado en `config.yaml`).
- Timeout: 30s (`harness.timeout_s`). Token budget: 100000 (`harness.token_budget`).

## Logs

| Archivo | Qué contiene |
|---------|--------------|
| `logs/audit.jsonl` | Trazabilidad de eventos (de `poder_trazabilidad` + `loop._audit`) |
| `logs/usage.jsonl` | Uso de LLM por llamada (proveedor, modelo, tokens, latencia, ok/error) |
| `logs/rlhf.jsonl` | Feedback humano (append-only, no entrena) |
| `logs/notificaciones.log` | De `poder_notificar` |

## Reglas del ecosistema (no romper)

- No borrar nada. Si algo sobra, se mueve a `basurero/` con OK explícito.
- No crear cerebro `luna` — `gpt-6-luna` es un modelo de OpenAI, no un cerebro.
- API keys solo en env var.
- Import relativo, sin `shell=True`, sin `sys.path` (excepto `main.py` como entrypoint).
- Nuevo y limpio, no parches. Autocontenido.

## Estructura de archivos


## Skills registrados

| Skill | Archivo | Descripción |
|-------|---------|-------------|
| `programming_intelligence` | `skills/programming_intelligence.md` | Desarrollo de software, programación, código, funcionalidades (17 lenguajes) |
| `software_engineering_intelligence` | `skills/software_engineering_intelligence.md` | Ingeniería de software: análisis, diseño, arquitectura, programación, documentación |
| `software_architecture_intelligence` | `skills/software_architecture_intelligence.md` | Arquitectura de software: diseño, evaluación, componentes, patrones, escalabilidad, agentes IA |
| `database_intelligence` | `skills/database_intelligence.md` | Bases de datos: diseño, modelado, administración, optimización, integridad, replicación, respaldo |
| `api_integration_intelligence` | `skills/api_integration_intelligence.md` | APIs e integraciones: REST, GraphQL, gRPC, eventos, webhooks, auth, mensajería, versionamiento |
| `ai_brain_architecture_intelligence` | `skills/ai_brain_architecture_intelligence.md` | Arquitectura cognitiva: diseño/construcción/evolución de cerebros autónomos |
| `software_testing_intelligence` | `skills/software_testing_intelligence.md` | Testing y QA: unit/integration/system/e2e, automatización, APIs, BD, rendimiento, seguridad, IA, CI/CD |
| `systems_programming_languages` | `skills/systems_programming_languages.md` | Sistemas y lenguajes: conocimiento técnico de lenguajes, SO, runtimes, compiladores, frameworks, selección de tecnologías |
| `large_language_model_intelligence` | `skills/large_language_model_intelligence.md` | LLM: parámetros de inferencia, tokens, temperatura, contexto, multimodalidad, alucinaciones, latencia, evaluación |
| `vibe_coding_intelligence` | `skills/vibe_coding_intelligence.md` | Vibe Coding: desarrollo asistido por IA, lenguaje natural, construcción iterativa, generación de código, interfaces, validación progresiva |
| `skills_registry_intelligence` | `skills/skills_registry_intelligence.md` | Skills Registry (administrador del registro): administración, validación y mantenimiento de `skills_registry.json` |
| `debugging_intelligence` | `skills/debugging_intelligence.md` | Debugging: diagnóstico, análisis de fallos, causa raíz, investigación de errores de software y sistemas |

**Nota:** `programming_intelligence` es un skill de conocimiento (documento de diseño), no un poder ejecutable. El spec completo está en `skills/programming_intelligence.md` (204 líneas). El archivo coincide con el nombre del skill en el registry.

## Registry de skills

`data/skills_registry.json` — gestionado por `poder_skill_registry` (modos: `registrar`, `consultar`, `listar`).

