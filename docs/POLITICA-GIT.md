# Política de Git — MOOVEX LATAM v3

> Qué se trackea, qué se ignora y por qué.

## En git (se versiona)

- Código: `*.py`, `*.sh`, `*.yaml`, `*.yml`, `*.json`, `*.md`, `*.txt`
- Config: `config.yaml`, `requirements.txt`, `.gitignore`
- Tests: `tests/`, `conftest.py`
- Docs: `docs/`, `README*.md`
- Backups de código: `backups/monthly/*/`
- Scripts: `08-SCRIPTS/`, `scripts/`

## Fuera de git pero en el server (documentado)

- Backups cifrados (978 MB): `/home/opc/moovex-runtime/backups/`
- Datos de runtime (2.2 MB): `/home/opc/moovex-runtime/data/`
- Logs (3.2 MB): `/home/opc/moovex-runtime/logs/`
- Backups históricos: `/home/opc/moovex-runtime/backups-history/`

**Razón:** son artefactos de runtime que cambian frecuentemente y/o pesan demasiado
para versionar. Viven fuera del repo, en una ruta documentada y accesible.

## Ignorado (solo regenerable o sensible)

- Secretos: `.env`, `*.env` (NUNCA se versionan)
- Python regenerable: `venv/`, `__pycache__/`, `*.pyc`, `*.pyo`, `*.egg-info/`, `.pytest_cache/`
- Node regenerable: `node_modules/`, `npm-debug.log*`
- IDE: `.vscode/`, `.idea/`
- OS: `.DS_Store`, `Thumbs.db`

## Excepciones

- `!.env.example` — el ejemplo de `.env` sí se versiona
