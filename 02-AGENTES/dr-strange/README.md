# DR-STRANGE — Inteligencia Financiera Global

Cerebro especializado de MOOVEX LATAM. **Servicio operativo** en `:5108`. Gobernanza: **Einstein**.

**Estado verificado:** 2026-12-23 · 14 fundamentos · **36 skills activas** · **24 poderes** · motor Gemini operativo.

## Catálogo real de skills

Hay **36 skills instaladas y ejecutables**:

- `DRS-01-001` — GLOBAL MARKET MONITOR
- `DRS-01-002` — GLOBAL MARKET ANALYSIS
- `DRS-01-003` — MARKET TREND DETECTOR
- `DRS-01-004` — MARKET VOLATILITY MONITOR
- `DRS-01-005` — MARKET SESSION ANALYZER
- `DRS-01-006` — GLOBAL MARKET REPORT GENERATOR
- `DRS-01-007` — GLOBAL MARKET INTELLIGENCE & CYCLE ANALYTICS
- `DRS-02-007` — ECONOMIC CYCLE DETECTION
- `DRS-02-008` — YIELD CURVE ANALYSIS
- `DRS-03-001` — INSTITUTIONAL FLOW ANALYSIS
- `DRS-03-006` — HEDGE FUND POSITION ANALYSIS
- `DRS-04-001` — SPOT PORTFOLIO MANAGER
- `DRS-04-002` — FUTURES PORTFOLIO MANAGER
- `DRS-04-005` — GLOBAL PORTFOLIO CONSOLIDATOR
- `DRS-04-007` — PORTFOLIO PERFORMANCE ANALYSIS
- `DRS-04-011` — PORTFOLIO INVESTMENT DECISION INTELLIGENCE
- `DRS-05-001` — TRADING STRATEGY GENERATOR
- `DRS-05-002` — TRADING STRATEGY SELECTOR
- `DRS-05-003` — ALGORITHMIC STRATEGY BUILDER
- `DRS-05-006` — TREND FOLLOWING ENGINE
- `DRS-05-009` — BACKTESTING ENGINE
- `DRS-05-012` — STRATEGY PERFORMANCE OPTIMIZER
- `DRS-05-013` — TREND & SPOT TRADING INTELLIGENCE ENGINE
- `DRS-05-014` — ALGORITHMIC TRADING BOT & AUTOMATED EXECUTION INTELLIGENCE (especificación, ejecución real desactivada)
- `DRS-06-001` — OPPORTUNITY SCANNER
- `DRS-07-015` — BLACK SWAN & WHITE SWAN SCENARIO SIMULATOR
- `DRS-08-000` — PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO
- `DRS-09-000` — TECHNICAL MARKET INTELLIGENCE & PRICE STRUCTURE MASTERY
- `DRS-09-013` — TREND, CHART & MARKET CYCLE INTELLIGENCE ENGINE
- `DRS-10-000` — QUANTITATIVE MODELING, MONTE CARLO & MACHINE LEARNING
- `DRS-11-000` — ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO
- `DRS-12-000` — INTELIGENCIA GEOPOLÍTICA Y RIESGO SISTÉMICO GLOBAL
- `DRS-13-000` — AUDITORÍA FINANCIERA, DESEMPEÑO Y ATRIBUCIÓN DE RESULTADOS
- `DRS-14-000` — INTELIGENCIA DE INVERSIÓN Y ORQUESTACIÓN DE DECISIONES FINANCIERAS

Las 131 fichas mínimas restantes se retiraron de `FOUNDATIONS` y del catálogo activo. Están archivadas en `12-BASURERO/2026-12-22-drstrange-skills-pendientes/` y **no se listan como disponibles**. Las tres nuevas maestras DRS-12-000, DRS-13-000 y DRS-14-000 son especificaciones propias elaboradas en la ampliación 2026-12-23 a partir de los fundamentos y subtemas archivados; no son documentos originales importados.

## Arranque y configuración

```bash
systemctl status moovex-dr-strange.service
# ejecución manual
set -a; . /etc/moovex-dr-strange.env; set +a
cd /home/opc/moovex-latam-v3/02-AGENTES/dr-strange
/usr/bin/python3 main.py
```

Las claves viven en `/etc/moovex-dr-strange.env` (`root:opc`, 640). No hay `.env` dentro del cerebro.
El motor usa Gemini como primario con fallback a OpenAI y Groq. Es solo análisis/simulación:
`real_execution=false`.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Identidad |
| GET | `/health` | Estado |
| GET | `/health/detalle` | Chequeo profundo |
| GET | `/poderes` | Poderes registrados |
| GET | `/metrics` | Fundamentos, skills y logs |
| POST | `/invocar` | `{"nombre":"...","args":{...}}` |
| POST | `/task` | Envelope MOOVNET (`task.request`) |
| POST | `/objetivo` | Objetivo textual |

## Poderes base (10)

- `consultar_llm` — consulta al motor LLM. Con `usar_herramientas=true` permite que el modelo llame a las 9 herramientas de solo lectura; `/objetivo` y `/task` lo activan automáticamente.
- `ejecutar_skill` — ejecuta las 36 skills activas con especificación completa (`DRS-01-001` a `DRS-01-007`, `DRS-02-007`, `DRS-02-008`, `DRS-03-001`, `DRS-03-006`, `DRS-04-001`, `DRS-04-002`, `DRS-04-005`, `DRS-04-007`, `DRS-04-011`, `DRS-05-001`, `DRS-05-002`, `DRS-05-003`, `DRS-05-006`, `DRS-05-009`, `DRS-05-012`, `DRS-05-013`, `DRS-05-014`, `DRS-06-001`, `DRS-07-015`, `DRS-08-000`, `DRS-09-000`, `DRS-09-013`, `DRS-10-000`, `DRS-11-000`, `DRS-12-000`, `DRS-13-000` y `DRS-14-000`).
- `listar_fundamentos` — los 14 fundamentos.
- `estado_fundamento` — detalle de un fundamento.
- `listar_skills` — devuelve solo las 36 skills reales activas; `invocable: true`.
- `consultar_investigacion` — lee `RESEARCH/INDEX.json` y devuelve hipótesis, estado, evidencia y restricciones de uso; solo investigación, nunca hechos validados.
- `consultar_memoria` — lee la memoria de decisiones v1 (SQLite runtime): últimas consultas, tokens, herramientas y snapshots del bot paper. No es aprendizaje automático.
- `gestionar_aprendizaje` — registra resultados, evaluaciones causales, lecciones y revisiones. Escribe con gobernanza; no está en tool-calling automático.
- `gestionar_costos` — registra y concilia facturas reales contra el costo tokenizado; autenticado solo para operador.
- `historico_activos` — consulta y filtra las series locales de `data/historicos/`.

`ejecutar_skill` acepta `entrada`, y opcionalmente `simbolos`, `cripto_ids`,
`simbolos_binance`, `productos_coinbase` y `fuentes_extra`. Devuelve resultado,
proveedor, modelo, usage, limitaciones y los datos externos usados. Carga fichas de hasta **80.000 caracteres**.

**Herramientas de solo lectura para tool-calling (9):** `consultar_investigacion`, `listar_skills`, `listar_fundamentos`, `estado_fundamento`, `historico_activos`, `datos_binance`, `datos_coingecko`, `datos_treasury`, `datos_sec`. El modelo solo puede llamar estas; no incluyen escritura, trading ni secretos. `ejecutar_skill` las usa por defecto (`usar_herramientas=true`); con `false` se conserva el flujo directo. Máximo 4 rondas; las llamadas con herramientas no se cachean y devuelven traza `herramientas_usadas`, `rondas_llm` y `usage_total`. `consultar_memoria` no está en esa lista de tools automáticas; se consulta por `/invocar`.

## Conectores de datos (14)

Agrupados en [`poderes/datos/`](poderes/datos/README.md). Son de solo lectura y no usan contraseñas.

| Poder | Fuente |
|---|---|
| `datos_tradingview` | TradingView público |
| `datos_coingecko` | CoinGecko API v3 |
| `datos_binance` | Binance público |
| `datos_coinbase` | Coinbase Exchange público |
| `datos_treasury` | U.S. Treasury — curva de rendimientos |
| `datos_sec` | SEC EDGAR — empresas y XBRL |
| `datos_kraken` | Kraken público |
| `datos_cftc` | CFTC Commitments of Traders |
| `datos_defillama` | DefiLlama — TVL y stablecoins |
| `datos_worldbank` | World Bank Indicators |
| `datos_coinmetrics` | Coin Metrics Community — on-chain |
| `datos_red_bitcoin` | mempool.space + Blockstream Esplora |
| `datos_dexscreener` | DexScreener — liquidez DEX |
| `datos_coinmarketcap` | CoinMarketCap — precios, índices y sentimiento |

CoinMarketCap usa la Keyless Public API (sin clave). Su límite es compartido por IP y puede dar 429;
para uso estable conviene una API key Basic gratuita en `COINMARKETCAP_API_KEY`. Si CoinGecko falla al
pedir precios por `cripto_ids`, `ejecutar_skill` hace fallback automático a CoinMarketCap.

## Estructura actual

```text
main.py                    FastAPI :5108
config.yaml                configuración sin secretos
motor/llm.py               cliente Gemini/OpenAI/Groq
poderes/                   poderes base (incluye ejecutor de skills) y helpers
poderes/datos/             14 conectores de solo lectura
FOUNDATIONS/               14 fundamentos · 36 skills activas (7 DRS-01, 2 DRS-02, 2 DRS-03, 5 DRS-04, 8 DRS-05, 1 DRS-06, 1 DRS-07, 1 DRS-08, 2 DRS-09, 1 DRS-10, 1 DRS-11, 1 DRS-12, 1 DRS-13, 1 DRS-14)
CORE/GOVERNANCE_INTERFACE/ gobernanza (GOVERNANCE.json)
SECURITY/                  PERMISSIONS, RISK_LIMITS
TESTS/VALIDATION/          validador de guardarraíles
data/llm_cache/            caché del motor
data/historicos/          7 series históricas reales (índice y README propios)
logs/                      logs del servicio y poderes
docs/ · manuales/          documentación y manuales
prompts/                   prompt del sistema
```

El andamiaje de servicios no implementados se archivó el 2026-12-22 en
`12-BASURERO/2026-12-22-dr-strange-scaffolds/`. No se borró nada.

## Verificación

```bash
/usr/bin/python3 TESTS/VALIDATION/validar_guardarrailes.py
curl -s http://127.0.0.1:5108/health/detalle
curl -s http://127.0.0.1:5108/poderes
```

Referencias: [`AGENTE.md`](AGENTE.md), [`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md),
[`docs/GUARDARRAILES.md`](docs/GUARDARRAILES.md) y
`00-DOCS/ARQUITECTURA_ACTUAL.md`.

## Aprendizaje gobernado

`gestionar_aprendizaje` implementa el ciclo resultado → evaluación causal → revisión → lección propuesta → aprobación solo para experimentación. Ver `docs/APRENDIZAJE_GOBERNADO.md`. No aplica cambios automáticamente a skills, prompts ni bot.

## Gobernanza de costos

Presupuesto por solicitud 120.000 tokens (máx. autorizable 500.000), límite diario 2.000.000 UTC, alerta suave al 80% y reserva final del 25% en tool-calling. `POST /presupuesto` da la previsión; `autorizacion_tokens` y `herramientas` permiten autorizar y elegir por solicitud. No se recorta texto ni se modifica `max_tokens`. Ver `docs/COSTOS.md`.

## CI de validación

El workflow `.github/workflows/dr-strange-tests.yml` ejecuta en GitHub Actions la suite completa (`pytest TESTS/VALIDATION`), `validar_guardarrailes.py`, las pruebas de ejecución de DRS-12-000/13-000/14-000 y las pruebas HTTP de `/objetivo`, `/presupuesto` y `/metrics`. Se dispara por push/PR en DR-STRANGE y por `workflow_dispatch`.

## Memoria estructurada

`gestionar_aprendizaje` ahora registra tesis completas, evidencia congelada con hash SHA-256 y vigencia, incidentes operativos y mandato de inversion. `/objetivo` y `/task` aceptan `request_id` para vincular la tesis con la decision. `consultar_memoria` devuelve `memoria_estructurada`. Ver `docs/MEMORIA_ESTRUCTURADA.md`.

## Alertas operativas

`GET /alertas` consulta alertas persistidas; `/metrics` reporta abiertas por severidad. El scheduler activo ejecuta cada 5 min `scripts/revisar_alertas.py` (seguimientos vencidos, incidentes abiertos, umbral costos, claves LLM, health local). No hay envio Telegram/email todavia. Ver `docs/ALERTAS.md`.

## Autenticación de gobernanza

Las escrituras de `gestionar_aprendizaje` por `/invocar` requieren `Authorization: Bearer <token>` y roles derivados del token: operador, revisor humano o revisor Einstein. Lecturas y consultas normales siguen abiertas. Tokens solo en `/etc/moovex-dr-strange.env`. Ver `docs/AUTENTICACION.md`.

## Costos monetarios

`GET /costos` y `/metrics.costos` muestran costo USD estimado por proveedor/modelo con tarifa versionada `config/precios_llm.json`. 8 eventos migrados; costo facturable USD0.0004188 (solo OpenAI pago); referencia de lista USD0.0050217 (Gemini/Groq gratuitos). Ver `docs/COSTOS_MONETARIOS.md`. Falta presupuesto USD y conciliación con facturas.

## Servicios CORE v1

Los 12 servicios transversales están formalizados en `CORE/TRANSVERSAL_SERVICES/core_services.py` con estado `OPERATIVO_V1`. `GET /core` devuelve salud y detalle; `GET /core/reporte` genera Markdown; `/health/detalle` incluye `core`. Ver `CORE/TRANSVERSAL_SERVICES/README.md` para alcance y límites.

**Planes reales:** Gemini y Groq son gratuitos en la cuenta actual; OpenAI es de pago. `costo_usd` es el gasto facturable esperado; `costo_referencia_usd` es el equivalente a tarifa de lista. Ver `docs/COSTOS_MONETARIOS.md` versión 2026-12-23.2.


**A-02 determinismo:** contiene 2 skills deterministas nuevas, `DRS-10-001 deterministic_financial_metrics` y `DRS-10-002 deterministic_position_sizing`, que se ejecutan en Python puro sin LLM ni red. Siguen sin ejecución real.
