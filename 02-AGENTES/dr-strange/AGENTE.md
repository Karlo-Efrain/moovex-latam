# DR-STRANGE — Inteligencia Financiera Global

| Campo | Valor |
|-------|-------|
| Nombre | DR-STRANGE |
| Rol | Cerebro especializado de inteligencia financiera global |
| Puerto | 5108 |
| Versión | 0.1.0 |
| Servicio | `moovex-dr-strange.service` |
| Gobernanza | Subordinado a **Einstein** (autoridad central) |

## Identidad

`DR-STRANGE GLOBAL FINANCIAL INTELLIGENCE · 14 Strategic Foundations · MOOVEX LATAM`

Naturaleza: cerebro especializado de inteligencia financiera global.
Propósito: investigar, analizar, comprender, modelar, anticipar y evaluar los mercados y las oportunidades de inversión internacionales.
Capacidad distintiva: integrar inteligencia financiera global con simulación de múltiples escenarios y optimización de decisiones de inversión.
Principio: **inteligencia antes que ejecución; evidencia antes que conclusiones; protección del capital antes que búsqueda de rentabilidad.**

## Los 14 fundamentos

| ID | Fundamento | Skills |
|----|-----------|--------|
| DRS-01 | Global Financial Intelligence | 6 |
| DRS-02 | Macroeconomic Intelligence | 9 |
| DRS-03 | Institutional Intelligence | 9 |
| DRS-04 | Portfolio Management | 10 |
| DRS-05 | Trading Strategies | 12 |
| DRS-06 | Opportunity & Threat Intelligence | 9 |
| DRS-07 | Scenario Intelligence | 14 |
| DRS-08 | Risk Management | 14 |
| DRS-09 | Asset & Market Intelligence | 12 |
| DRS-10 | Quantitative Intelligence | 12 |
| DRS-11 | Market Microstructure | 14 |
| DRS-12 | Geopolitical Intelligence | 10 |
| DRS-13 | Financial Audit | 11 |
| DRS-14 | Investment Decision Intelligence | 10 |

Cada fundamento vive en `FOUNDATIONS/DRS-XX_<NOMBRE>/` con `FOUNDATION.json` y
una carpeta por skill (`skills/<SKILL_ID>_<slug>/SKILL.json` + `SKILL.md`).

## Motor

**Definido: Gemini** (`gemini-3.5-flash-lite`, endpoint OpenAI-compatible).
Cliente en `motor/llm.py`, poder `consultar_llm`. Solo análisis y simulación
(`real_execution: false`). Ver `docs/LLM_PENDIENTE.md`.

## Qué NO hace

- No asume la gobernanza central (eso es Einstein).
- No ejecuta acciones financieras reales (`real_execution: false`).
- No almacena credenciales ni claves privadas en memoria.
- No toma decisiones de inversión sin evidencia y autorización.

## Endpoints

- `GET /health`
- `GET /health/detalle`
- `GET /poderes`
- `GET /metrics`
- `POST /invocar`
