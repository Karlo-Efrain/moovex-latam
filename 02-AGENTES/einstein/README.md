# Einstein

Agente autónomo del ecosistema Moovex. Puerto **5106**. FastAPI + harness ReAct con 18 poderes.

## Arranque

~~
cd /home/opc/moovex-latam-v3/02-AGENTES/einstein
set -a; source /etc/moovex-einstein.env; set +a
python3 main.py
# einstein :5106 escuchando en 127.0.0.1
~~

Env vars necesarias (en `/etc/moovex-einstein.env`, root:opc 640):

~~
OPENAI_API_KEY=...
DEEPSEEK_API_KEY=...
GROQ_API_KEY=...
OPENROUTER_API_KEY=... (opcional, contexto_sesion lo reporta)
~~

## Endpoints

~~
# health
curl http://127.0.0.1:5106/health

# poderes (21 nombres + 21 schemas)
curl http://127.0.0.1:5106/poderes

# invocar un poder
curl -X POST http://127.0.0.1:5106/invocar \
  -H "Content-Type: application/json" \
  -d '{"nombre":"leer_archivo","args":{"ruta":"02-AGENTES/einstein/AGENTE.md"}}'

# objetivo (loop ReAct)
curl -X POST http://127.0.0.1:5106/objetivo \
  -H "Content-Type: application/json" \
  -d '{"objetivo":"Leé AGENTE.md y decime cuántos poderes activos hay","max_iter":5}'

# Swagger
open http://127.0.0.1:5106/docs
~~

## Estructura

~~
einstein/
├── main.py              FastAPI :5106
├── config.yaml          llm / harness / lsp / logging
├── AGENTE.md            contrato del agente
├── poderes/             18 poderes (autocontenidos, sin _comun.py)
├── harness/
│   ├── guardrails.py    5 capas
│   ├── llm.py           OpenAI → DeepSeek → Groq con fallback + tracking
│   ├── tools.py         18 poderes como schemas OpenAI function-calling
│   ├── context.py       token budget + rolling summary
│   └── loop.py          loop ReAct (max_iter 15)
├── comandos/            scripts generados por crear_comando
├── security/
│   ├── guardrails/reglas.json
│   └── prompt-injection/{patrones,casos}.json
├── logs/                audit.jsonl, usage.jsonl, rlhf.jsonl, notificaciones.log
├── snapshots/           backups pre-cambio
└── basurero/            archivos movidos con OK
~~

## Poderes (21 activos)

| Poder | Guardrail |
|-------|-----------|
| `leer_archivo` | autonomo |
| `buscar_codigo` | autonomo |
| `trazabilidad` | autonomo |
| `verificar_puerto_y_colision` | autonomo |
| `validar_cerebro` | autonomo |
| `notificar` | autonomo |
| `notificar_orbi` | autonomo |
| `guardrail_check` | autonomo |
| `lsp` | autonomo |
| `contexto_sesion` | autonomo |
| `skill_registry` | confirmar |
| `crear_archivo` | confirmar |
| `editar_archivo` | confirmar |
| `snapshot_o_rollback` | confirmar |
| `ejecutar_comando` | confirmar |
| `corregir` | confirmar |
| `crear_cerebro` | **bloquear** (duro) |
| `crear_comando` | **bloquear** (duro) |

## Cómo funciona el loop

~~
objetivo
  → context.recortar(historial, 100000)
  → llm.chat(mensajes, tools=21 schemas)
      → OpenAI (gpt-6-luna) [reasoning_effort=none si hay tools]
      → fallback DeepSeek (deepseek-flash)
      → fallback Groq (openai/gpt-oss-120b)
  → si tool_calls: tools.ejecutar(nombre, args) por cada uno
      → guardrails.evaluar → bloquear / confirmar / autonomo
      → poderes.invocar → resultado
      → sanitizar resultado (solo_redactar=True)
      → RLHF
  → observa tool result, repite
  → si sin tool_calls: respuesta final
  → si max_iter: corta
~~

## Guardrails

- **Guardarraíl:** `autonomo` / `confirmar` / `bloquear` por poder (`security/guardrails/reglas.json`).
- **RLHF:** `logs/rlhf.jsonl` append-only. **No entrena modelo**, solo registra.
- **Adversarial:** 15 casos en `security/prompt-injection/casos.json`. Suite de pruebas, no entrena.
- **Sanitización:** regex PII/keys/secrets/inyección (`security/prompt-injection/patrones.json`). Se aplica a args de poderes (marca `[BLOQUEADO]`) y a resultados de poderes (`solo_redactar=True`, sin marcar).
- **Sandboxing:** reglas para `poder_ejecutar_comando`: `shell=False`, `cwd=BASE`, timeout 30s, whitelist `python3`/`ls`/`git` (git solo subcomandos seguros).

## Testing

~~
# py_compile de todos los módulos
python3 -m py_compile main.py harness/*.py poderes/*.py

# test de poderes
python3 -c "from poderes import listar; print(len(listar()))"
# 21

# test de schemas
python3 -c "from harness.tools import listar_schemas; print(len(listar_schemas()))"
# 21
~~

Cada módulo tiene su `__main__` con test mínimo:

~~
python3 -m harness.guardrails
python3 -m harness.context
~~

## Reglas del ecosistema

- No borrar nada (basurero con OK).
- API keys en env var, nunca en código ni `config.yaml`.
- Import relativo, sin `shell=True`, sin `sys.path` (excepto `main.py`).
- Autocontenido: sin `shared/`, sin imports cruzados.
