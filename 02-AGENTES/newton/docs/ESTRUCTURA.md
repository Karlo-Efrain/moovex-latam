# Estructura de Newton

```
newton/
├── main.py                 # servidor FastAPI :5107 (lee config.yaml)
├── memoria.py              # memoria corto/largo plazo
├── logs.py                 # registro de ordenes y auditoria
├── config.yaml             # configuracion principal
├── AGENTE.md README.md
├── config/                 # sub-configs por area
├── docs/                   # ARQUITECTURA.md, ESTRUCTURA.md
├── manuales/               # USO.md
├── poderes/                # poderes (orquestar, memoria, leer_archivo, skills LLM)
│   ├── _llm_comun.py       # helpers compartidos LLM/cache/log/parseo
│   └── _validacion.py      # validaciones compartidas (RE_TASK_ID, parece_task_id)
├── memoria/                # corto_plazo/ largo_plazo/
├── logs/                   # ordenes.jsonl audit.jsonl
├── test/                   # smoke test
├── skills/                 # orquestacion.md
├── security/guardrails/    # reglas.json
├── infra/systemd/          # unit file de referencia
├── prompts/system/         # orquestador.md
├── quality/                # criterios de calidad
├── data/  db/  api/  ...
```

## Directorios reservados (sin contenido funcional)

Los siguientes directorios existen como scaffold de la convención MOOVEX
(README + .gitkeep) y **no tienen contenido funcional** hoy:

`api/`, `codigo_fuente/`, `comandos/`, `config/`, `cuarentena/`, `db/`,
`documentos/`, `downloads/`, `evals/`, `harness/`, `integrations/`,
`metrics/`, `models/`, `notebooks/`, `plugins/`, `preprocessing/`,
`quality/`, `RAG/`, `sandbox/`, `templates/`, `vector/`.

No se borran para mantener la estructura canónica; cada uno tiene su
`README.md` describiendo el uso previsto.
