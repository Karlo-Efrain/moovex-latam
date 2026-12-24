# Arquitectura actual — DR-STRANGE

**Actualizado:** 2026-12-22. Servicio operativo en `:5108`; gobernanza de Einstein.

## Capas

```text
Einstein (gobernanza y autoridad superior)
        ↓
DR-STRANGE :5108 — motor Gemini + 24 poderes
        ↓
FOUNDATIONS: 14 fundamentos · 36 skills activas (DRS-01 a DRS-14)
        ↓
poderes/datos/: 14 conectores públicos de solo lectura
```

## Qué está implementado

- Motor LLM con fallback: `motor/llm.py` (Gemini → OpenAI → Groq).
- 24 poderes: 7 base, 1 de históricos y 14 conectores de datos (ver `README.md`).
- 36 skills activas y ejecutables: `DRS-01-001` a `DRS-01-007` en DRS-01, `DRS-02-007` y `DRS-02-008` en DRS-02, `DRS-03-001` y `DRS-03-006` en DRS-03, `DRS-04-001`, `DRS-04-002`, `DRS-04-005` y `DRS-04-007` y `DRS-04-011` en DRS-04, `DRS-05-001`, `DRS-05-002`, `DRS-05-003`, `DRS-05-006`, `DRS-05-009`, `DRS-05-012`, `DRS-05-013` y `DRS-05-014` en DRS-05, `DRS-06-001` en DRS-06, `DRS-07-015` en DRS-07, `DRS-08-000` en DRS-08, `DRS-09-000` y `DRS-09-013` en DRS-09, `DRS-10-000` en DRS-10, `DRS-11-000` en DRS-11, `DRS-12-000` en DRS-12, `DRS-13-000` en DRS-13 y `DRS-14-000` en DRS-14.
- `ejecutar_skill`: una skill por ID o nombre, con 49 KB de ficha como máximo.
- Enriquecimiento de GMM con TradingView, CoinGecko, Binance, Coinbase, Treasury,
  SEC, CFTC, Kraken, DefiLlama y World Bank.
- Guardarraíles y validador ejecutable en `TESTS/VALIDATION/`.

Los 14 fundamentos viven en `FOUNDATIONS/`. DRS-01 tiene 7, DRS-02 tiene 2, DRS-03 tiene 2, DRS-04 tiene 5, DRS-05 tiene 8, DRS-06 tiene 1, DRS-07 tiene 1, DRS-08 tiene 1, DRS-09 tiene 2, DRS-10 tiene 1 y DRS-11 tiene 1; los otros 3 figuran sin skills instaladas. Los registros globales
son `DR_STRANGE_FOUNDATIONS_REGISTRY.json` y `DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json`.
El manifiesto actualizado es `DR_STRANGE_STRUCTURE_MANIFEST.json`.

## Servicios transversales

Los 12 servicios transversales del diseño original (Financial Memory, Knowledge Engine,
Data Quality, Reasoning Engine, Correlation Engine, Alert Engine, Decision Logger,
Model Registry, Skill Registry, Audit Engine, Security Engine, Report Engine) **son
planificados y no están implementados**. Su andamiaje se archivó el 2026-12-22 en
`12-BASURERO/2026-12-22-dr-strange-scaffolds/`. No se anuncian como activos.

Lo implementado relacionado es: gobernanza (`CORE/GOVERNANCE_INTERFACE`), permisos
(`SECURITY/PERMISSIONS`), límites de riesgo (`SECURITY/RISK_LIMITS`), validador
(`TESTS/VALIDATION`) y logs en `logs/`.

## Límites

Análisis/simulación únicamente (`real_execution=false`). Las fuentes públicas pueden
tener retraso o rate limits; cada respuesta debe declarar fuente, hora y limitaciones.

## Datos históricos

`historico_activos` consulta el almacén y `moovex-dr-strange-historicos.timer` lo actualiza a diario (06:20 CST).

`data/historicos/` contiene el almacén histórico real: índice JSON, series diarias de BTC/ETH, USD/EUR, curva del Tesoro 2024–2026, COT del oro, PIB de EE.UU. y fundamentales de Apple. Formato y fuentes en `data/historicos/README.md`.

CoinMarketCap (Keyless Public API) aporta precios, listados, Fear & Greed, Altseason y CMC100; también sirve de fallback de CoinGecko.


**A-02 determinismo:** contiene 2 skills deterministas nuevas, `DRS-10-001 deterministic_financial_metrics` y `DRS-10-002 deterministic_position_sizing`, que se ejecutan en Python puro sin LLM ni red. Siguen sin ejecución real.
