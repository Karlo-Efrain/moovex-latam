# DR-STRANGE — Inteligencia Financiera Global

Cerebro especializado de inteligencia financiera de MOOVEX LATAM.

> **Motor definido: Gemini** (`gemini-3.5-flash-lite`). Servicio activo en
> :5108 con poder `consultar_llm`. Ver `docs/LLM_PENDIENTE.md`.
Subordinado a la gobernanza de **Einstein**.

- Puerto: **5108**
- Servicio: `moovex-dr-strange.service`
- 14 fundamentos · 152 skills · 12 servicios transversales
- Principio: *inteligencia antes que ejecución; evidencia antes que conclusiones;
  protección del capital antes que búsqueda de rentabilidad.*

## Arranque

```
cd /home/opc/moovex-latam-v3/02-AGENTES/dr-strange
python3 main.py            # escucha en 127.0.0.1:5108
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Identidad |
| GET | `/health` | Estado |
| GET | `/health/detalle` | Chequeo profundo |
| GET | `/poderes` | Poderes registrados |
| GET | `/metrics` | Fundamentos, skills, logs |
| POST | `/invocar` | `{"nombre": "...", "args": {...}}` |

## Poderes

- `listar_fundamentos` — los 14 fundamentos
- `estado_fundamento` — detalle de un fundamento (`fundamento_id`)
- `listar_skills` — skills (todos o de un fundamento)

## Estructura

```
CORE/            IDENTITY, REASONING_ENGINE, FINANCIAL_MEMORY, ...
FOUNDATIONS/     DRS-01..DRS-14 (cada uno con FOUNDATION.json y skills/<id>/SKILL.json)
SHARED_SERVICES/ DATA_QUALITY, CORRELATION_ENGINE, ALERT_ENGINE, ...
DATA_INFRASTRUCTURE/  MARKET_DATA, HISTORICAL_DATA, BLOCKCHAIN_DATA, ...
INTEGRATIONS/    EXCHANGES, BROKERS, DATA_PROVIDERS, CENTRAL_BANKS, ...
SECURITY/        CREDENTIALS, PERMISSIONS, RISK_LIMITS, AUDIT_LOGS
REPORTS/         DAILY, WEEKLY, MONTHLY, EVENT_BASED
TESTS/           UNIT, INTEGRATION, BACKTESTING, STRESS_TESTING, VALIDATION
```

Otros directorios: `prompts/` (prompts que cargan los poderes), `data/`
(con `llm_cache/`), `memoria/` (corto/largo plazo), `snapshots/` (backups),
`config/` (configuración adicional), `manuales/` (manuales de uso).

Registros globales: `DR_STRANGE_FOUNDATIONS_REGISTRY.json`,
`DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json`, `DR_STRANGE_CORE_REGISTRY.json`.
