# Estructura de Newton

```
newton/
├── main.py                 # servidor FastAPI :5107
├── _comun.py
├── memoria.py              # memoria corto/largo plazo
├── logs.py                 # registro de ordenes y auditoria
├── config.yaml             # configuracion principal
├── AGENTE.md README.md
├── config/                 # sub-configs por area
├── docs/                   # ARQUITECTURA.md, ESTRUCTURA.md
├── manuales/               # USO.md
├── poderes/                # poderes (orquestar, memoria, leer_archivo)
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
