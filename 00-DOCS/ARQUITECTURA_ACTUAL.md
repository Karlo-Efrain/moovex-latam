# Arquitectura actual — MOOVEX LATAM v3

**Verificado:** 2026-12-21 18:32 CST
**Repositorio:** `/home/opc/moovex-latam-v3`
**Runtime:** `/home/opc/moovex-runtime`

Este documento reemplaza las descripciones históricas que hablaban de 31
carpetas planificadas y de un `.env` en la raíz. Describe lo que está
operativo hoy y cómo verificarlo.

## 1. Vista general

```text
                                 +---------------------------+
Scheduler (timer 5 min) -------->| MOOVNET bus :5100        |
  (04-COMPARTIDO/.../scheduler.py) | /task, /health, /metrics |
                                 +-------------+-------------+
                                               |
                         +---------------------+-------------------+
                         |                                         |
                 Newton :5107                              Queue worker
                 cerebro orquestador                       (jobs async;
                 /task, /objetivo                          sin rutas async
                 auth por token                             activadas hoy)
                         |
            +------------+-------------+
            |                          |
     Einstein :5106             Dr-Strange :5108
     constructor                finanzas
     ReAct + herramientas       LLM + fundamentos

Harness DSH :3080 (loopback) ---> API DeepSeek oficial (deepseek-official)
  web UI                                               (default actual; no local-router)

Exporter :9900 <--- health/metrics de los tres cerebros
Prometheus :9090 ---> scrape :9900, bus, router, node_exporter
Grafana :3000 ---> dashboard MOOVEX LATAM — Estado
```

Ollama (`:11434`), PostgreSQL (`:5432`) y nginx completan la plataforma.

## 2. Servicios

| Unidad | Puerto | Rol |
|---|---:|---|
| `moovex-moovnet.service` | 5100 | Bus MOOVNET: tareas, eventos, auth de bus |
| `moovex-moovnet-worker.service` | — | Worker de cola de jobs (drena `jobs`) |
| `moovex-router.service` | 8000 | Router LLM OpenAI-compatible; requiere token |
| `moovex-newton.service` | 5107 | Cerebro orquestador |
| `moovex-einstein.service` | 5106 | Cerebro constructor; ReAct + herramientas |
| `moovex-dr-strange.service` | 5108 | Cerebro financiero; consulta a Gemini |
| `moovex-harness.service` | 3080 (loopback) | DeepSeek Harness Web UI |
| `moovex-exporter.service` | 9900 (loopback) | Exportador Prometheus propio |
| `moovex-backup.service` | oneshot | Backup consolidado |
| `moovex-scheduler.service` | oneshot | Disparo de tareas programadas |
| `moovex-einstein-aprendizaje.service` | oneshot | Aprendizaje diario de Einstein |

Instalaciones de sistema: `prometheus` (9090), `grafana` (3000),
`node_exporter` (9100), `postgresql` (5432), `nginx`, `ollama` (11434).

### Tareas programadas (timers)

| Timer | Cuándo | Nota |
|---|---|---|
| `moovex-scheduler.timer` | cada 5 min | ejecuta tareas vencidas y `in_progress` |
| `moovex-backup.timer` | cada hora al minuto 00 | backup LITE + runtime; DB cada 6 h |
| `moovex-einstein-aprendizaje.timer` | diario 23:55 CST | `OnCalendar=*-*-* 23:55:00` |

Los servicios oneshot quedan `inactive dead` entre ejecuciones; eso **no** es
una caída. Verificar el timer y `systemctl show -p Result ...`.

## 3. Flujos principales

### 3.1 Trabajo asíncrono y programado

- El bus expone `POST /task` para envelopes `task.request` de MOOVNET.
- `routes.yaml` (en `05-CONFIG/`) enruta `orquestar` y `delegar` a Newton con
  `timeout_s: 300`; `dr_strange` va directo a Dr-Strange con `timeout_s: 60`.
- El scheduler (`04-COMPARTIDO/skills_base/tiempo/scheduler.py`) toma tareas
  vencidas o `in_progress`, arma un envelope `delegar` con el asignado y llama
  al bus; el resultado marca `done`/`failed`.
- El worker de cola (`01-MOOVNET/queue/worker.py`) procesa jobs. El Quality Gate
  marca `failed` con `E_QUALITY_GATE` y emite `job.failed` si no pasa.
- A la fecha no hay rutas `type: async` en `routes.yaml`, por lo que la cola
  permanece en espera; el worker está activo para cuando se habilite.

### 3.2 Einstein

Flujo de `/objetivo` y `/task`:

1. Lee el objetivo y recupera memorias relevantes (corto/largo plazo).
2. Selecciona skills: `razonamiento_analitico_intelligence` siempre + una skill
   técnica según los `activadores` curados de `data/skills_registry.json`.
3. Construye el prompt con reglas, protocolo analítico y conocimiento.
4. `harness/loop.py` llama al LLM con 27 schemas de herramientas.
5. Ejecuta herramientas con guardrails, sanitización y registro RLHF.
6. Repite hasta respuesta final o `max_iter` (15 por defecto).
7. Guarda un episodio corto (TTL 7 días) y devuelve uso total.

Endpoints de Einstein:

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | info y lista de endpoints |
| GET | `/health` | estado simple |
| GET | `/health/detalle` | 7 chequeos; 200 o 503 `degradado` |
| GET | `/poderes` | 27 nombres + 27 schemas |
| GET | `/metrics` | métricas JSON del cerebro |
| POST | `/invocar` | invoca un poder directo |
| POST | `/objetivo` | loop ReAct con objetivo textual |
| POST | `/task` | envelope MOOVNET (`payload.objetivo`) |
| GET | `/docs`, `/redoc` | Swagger / ReDoc |

Einstein tiene **27 poderes** y **27 skills** documentadas: 13 técnicas propias y
14 fundamentos financieros: 34 skills activas (31 originales y 3 maestras nuevas) y 131 fichas mínimas archivadas. Las 131 fichas mínimas restantes están archivadas y no forman parte del catálogo activo.
Las originales están copiadas en `data/imports/dr_strange_skills/`; el contrato completo
está en `02-AGENTES/einstein/AGENTE.md` y la operación en
`02-AGENTES/einstein/README.md`.

### 3.3 Dr-Strange y Newton

- **Dr-Strange**: **24 poderes** (`consultar_llm`, `ejecutar_skill`, `consultar_investigacion`, `consultar_memoria`, `gestionar_aprendizaje`, `gestionar_costos`, `datos_tradingview`,
  `datos_coingecko`, `datos_binance`, `datos_coinbase`, `datos_treasury`, `datos_sec`,
  `datos_kraken`, `datos_cftc`, `datos_defillama`, `datos_worldbank`,
  `datos_coinmetrics`, `datos_red_bitcoin`, `datos_dexscreener`, `historico_activos`,
  `estado_fundamento`, `listar_fundamentos`, `listar_skills`),
  14 fundamentos; 34 skills activas (`DRS-01-001` a `DRS-01-007`, `DRS-02-007`, `DRS-02-008`, `DRS-03-001`, `DRS-03-006`, `DRS-04-001`, `DRS-04-002`, `DRS-04-005`, `DRS-04-007`, `DRS-04-011`, `DRS-05-001`, `DRS-05-002`, `DRS-05-003`, `DRS-05-006`, `DRS-05-009`, `DRS-05-012`, `DRS-05-013`, `DRS-05-014`, `DRS-06-001`, `DRS-07-015`, `DRS-08-000`, `DRS-09-000`, `DRS-09-013`, `DRS-10-000`, `DRS-11-000`, `DRS-12-000`, `DRS-13-000` y `DRS-14-000`) son
  ejecutables por `skill_id`/nombre mediante `ejecutar_skill`. Las 131 fichas mínimas
  restantes fueron retiradas del catálogo y archivadas; no se listan ni se ejecutan
  (análisis/simulación; `real_execution=false`).
  Usa Gemini como motor principal. No persiste memoria.
- **Newton**: orquestador; `/task` acepta `skill` `orquestar` o `delegar`.
  Está protegido con token (`/health`, `/`, `/poderes`, `/metrics` son la
  lista blanca). `orquestar`/`delegar` tienen timeout 300 s.

### 3.4 Harness / DeepSeek Harness

- Servicio `moovex-harness.service`; queda escuchando en `127.0.0.1:3080`.
- Perfil activo: `/home/opc/.dsh/profiles/web/cordis.patch.yml` (350 bytes,
  actualizado 17:40:58 CST).
- Dump compuesto: `agent-default-model` = `deepseek-official / deepseek-flash`,
  con bloque adicional `llm-pi-ai` para el proveedor `deepseek` directo.
- **No referencia `local-router`**. El archivo legado
  `/home/opc/.dsh/settings.yaml.imported` (8 oct, apuntaba a local-router) fue
  archivado en `backups-deploy` y retirado el 2026-12-21.
- `LOCAL_ROUTER_KEY` pertenece a `/etc/moovex-router.env` (32 chars). También
  está espejado en `05-CONFIG/.env` (600, gitignored), que es el `.env` del
  proyecto. No hay `.env` en la raíz.

### 3.5 Conector de datos de mercado — TradingView

Dr-Strange expone el poder `datos_tradingview` (lectura, sin credenciales).
Usa el endpoint público no oficial `https://scanner.tradingview.com/global/scan`.
No tiene SLA; los datos pueden estar retrasados (el campo `update_mode` e
`is_delayed` lo indican). No se usa para ejecutar operaciones.

- Acepta `simbolos` como lista o texto separado por comas, por ejemplo
  `NASDAQ:AAPL`, `FX:EURUSD`, `BITSTAMP:BTCUSD`, `TVC:GOLD` (máximo 50).
- Devuelve por símbolo: `close`, `open`, `high`, `low`, `volume`, `change_pct`,
  `change_abs`, `description`, `currency`, `exchange`, `update_mode`,
  `is_delayed`, `market_cap_basic`; más `fetched_at`, `source`, `missing` y
  `total_requested`/`total_returned`.
- Un símbolo sin datos se devuelve en `missing`; nunca se rellena con valores
  inventados. Caché de 15 s por consulta.
- `ejecutar_skill` de Dr-Strange acepta `simbolos` opcional (o los detecta en
  `entrada` como `EXCHANGE:TICKER`) y añade las cotizaciones de TradingView al
  prompt de la skill. El resultado incluye `datos_tradingview`.
- El puente `skill_dr_strange` de Einstein acepta `simbolos` y lo transmite.
  Probado con GLOBAL MARKET MONITOR y BTCUSD/AAPL/oro.

### 3.6 Conector de datos cripto — CoinGecko

Dr-Strange expone `datos_coingecko` (solo lectura). Usa la API pública v3 de
CoinGecko; si existen `COINGECKO_API_KEY` (Demo) o `COINGECKO_PRO_API_KEY`, el
conector envía el header correspondiente; sin clave usa el tier público con
rate limit. Caché de 30 s.

- Acciones: `precios` (`/simple/price`; ids `bitcoin`, `ethereum`, `solana`),
  `mercado` (`/coins/markets`) y `global` (`/global`).
- Devuelve precios, capitalización, volumen 24h, variación 24h, timestamp,
  `source`, `fetched_at`, `missing_ids` y `cached`.
- IDs con sintaxis inválida se descartan; un ID válido inexistente queda en
  `missing_ids`. Un 429 devuelve `E_RATE_LIMIT`; no se inventan datos.
- `ejecutar_skill` y `skill_dr_strange` aceptan `cripto_ids` (p. ej.
  `["bitcoin","ethereum"]`) y adjuntan los datos de CoinGecko al prompt de la
  skill, igual que `simbolos` hace con TradingView.

### 3.7 Conectores de exchange — Binance y Coinbase

Ambos son de solo lectura y usan endpoints públicos sin contraseñas ni acceso a
cuentas, balances u órdenes.

- `datos_binance` (`api.binance.com` / `data-api.binance.vision`): acciones
  `ticker` y `precio`; símbolos como `BTCUSDT`, `ETHUSDT`. Devuelve último
  precio, apertura, máximo, mínimo, variación 24h, volumen, bid/ask, trades,
  `fetched_at`, `missing` y `cached`. Caché 15 s.
- `datos_coinbase` (`api.exchange.coinbase.com`): acciones `ticker`, `stats` o
  `resumen`; productos como `BTC-USD`, `ETH-USD`. Devuelve precio, bid/ask,
  máximo/mínimo/apertura 24h, volumen y timestamp, más `missing`. Caché 15 s.
- `ejecutar_skill` acepta `simbolos_binance` y `productos_coinbase` opcionales y
  adjunta esos datos al prompt de GLOBAL MARKET MONITOR. El puente
  `skill_dr_strange` de Einstein acepta los mismos parámetros.
- Un símbolo inexistente se reporta en `missing`; un 429 devuelve
  `E_RATE_LIMIT`; nunca se inventan cotizaciones.
- Para datos privados o trading se necesita una clave API de solo lectura (o
  permisos restringidos); las contraseñas de cuenta no se usan.

### 3.8 Fuentes prioritarias sin claves

Seis poderes adicionales de solo lectura, todos probados por HTTP desde el servidor:

- `datos_treasury`: curva de rendimientos diaria oficial (Daily Treasury Par
  Yield Curve). Parámetro `ultimos` (1–30). Devuelve `observations` con fecha y
  tenores (1m, 3m, 2y, 10y, 30y, etc.).
- `datos_sec`: SEC EDGAR. Resuelve ticker o CIK (`identificador`). Acción
  `empresa` (perfil y últimos filings) o `hecho` (`concepto` XBRL, p. ej.
  Revenues). Requiere User-Agent identificable (`SEC_USER_AGENT`, hay default).
- `datos_kraken`: ticker público; pares como `XBTUSD`, `ETHUSD`; `missing` si
  no existe. Es una fuente cripto independiente de Binance/Coinbase.
- `datos_cftc`: Commitments of Traders Legacy Futures Only (dataset 6dca-aqww);
  parámetro `mercado` (texto; p. ej. GOLD); devuelve open interest, posiciones
  no comerciales/comerciales y neto no comercial.
- `datos_defillama`: `tvl_global` (últimos N días) o `stablecoins` (top N por
  circulante).
- `datos_worldbank`: indicadores oficiales del Banco Mundial; parámetros
  `pais` (p. ej. USA o USA;CHN) e `indicador` (p. ej. NY.GDP.MKTP.CD).

`ejecutar_skill` acepta `fuentes_extra` (objeto) con las claves `treasury`,
`kraken`, `sec`, `cftc`, `defillama` y/o `worldbank`; añade sus datos al prompt
y los devuelve en `datos_extra`. El puente `skill_dr_strange` de Einstein pasa
el mismo objeto. Los errores de fuente se reportan y el modelo debe declararlos
sin inventar datos.

## 4. Datos, estado y persistencia

| Ruta | Contenido |
|---|---|
| `/home/opc/moovex-runtime/data/jobs/jobs.db` | SQLite de jobs/eventos |
| `/home/opc/moovex-runtime/data/workspace/db/skills.sqlite` | tareas y lecciones |
| `/home/opc/moovex-runtime/data/watchlist/reports.db` | reportes watchlist |
| PostgreSQL `moovex` | base principal (10 tablas de aplicación) |
| PostgreSQL `moovex_memory` | memoria legacy/esquemas (6 tablas en dump) |
| `02-AGENTES/einstein/memoria/{corto_plazo,largo_plazo}/` | memoria JSON de Einstein |
| `02-AGENTES/einstein/data/skills_registry.json` | registro de 27 skills con metadatos |
| `02-AGENTES/einstein/data/imports/dr_strange_skills/` | copia histórica: 14 fundamentos y 152 fichas originales (2 completas, 150 mínimas) |
| `02-AGENTES/einstein/data/imports/dr_strange_skills_export.json` | export portable (JSON) del catálogo |
| `02-AGENTES/einstein/skills/dr_strange/` | 14 skills agregadas `drs_*` para el loop de Einstein |
| `02-AGENTES/einstein/data/aprendizaje/` | reportes diarios de aprendizaje |
| `02-AGENTES/einstein/logs/` | `audit.jsonl`, `usage.jsonl`, `rlhf.jsonl`, `aprendizaje.jsonl` |

`memoria` corto plazo contiene episodios automáticos con TTL 7 días; largo plazo
tiene identidad, lecciones y preferencias. A la fecha: 0 corto, 11 largo.

## 5. Backups

Script: `/usr/local/bin/moovex-backup.sh` (systemd lo invoca por timer).

- **Cada hora:** copia LITE del código y archivo de runtime cifrado con age.
  Runtime incluye `data`, `logs`, `/etc/moovex-*.env`, age público, credenciales
  DSH y perfil activo; excluye jobs DB, skills DB, backups-deploy y reportes
  watchlist (se respaldan como snapshots SQLite).
- **Cada 6 horas** (00, 06, 12, 18 CST): `pg_dump` de `moovex` y
  `moovex_memory`; `.backup` de SQLite de jobs, skills y watchlist;
  `PRAGMA integrity_check` y `pg_restore --list`; cifrado age y subida a OCI
  (`moovex-backups`, instance principal).
- Retención: runtime 7 días; DB diaria 30 días, semanal 84, mensual 365.
- **Regla normal:** no leer ni borrar los dumps históricos; los errores de
  `moovex_memory` anteriores al 2026-12-21 18:58Z son anteriores a la corrección.
- Prueba de restauración aprobada: restaurar como superusuario `postgres`
  (por `CREATE EXTENSION vector`); los conteos coinciden con el origen.

## 6. Monitoreo

- `15-MONITOREO/moovex_exporter.py` (Python stdlib) publica `moovex_*` en
  `127.0.0.1:9900/metrics`.
- Prometheus en `127.0.0.1:9090` con targets: prometheus, node_exporter,
  moovnet, moovex_router y moovex_exporter.
- Reglas en `/etc/prometheus/moovex_alerts.yml` (3 grupos, 8 reglas).
- Grafana en `:3000`, dashboard provisionado `moovex-latam-overview`.
- No hay Alertmanager: las alertas solo se ven en Prometheus/Grafana.
- Einstein expone sus métricas JSON y el exporter emite `moovex_einstein_*`
  (poderes, schemas, skills, memoria, reportes de aprendizaje, logs, claves LLM).
- Verificación actual: exporter 200, 5/5 targets UP, 0 alertas activas.

## 7. Configuración

| Fuente | Uso |
|---|---|
| `/etc/moovex-einstein.env` | LLM de Einstein y Newton; `NEWTON_TOKEN` y `MOOVEX_AGENTS_TOKEN` |
| `/etc/moovex-moovnet.env` | `BUS_TOKEN`, `MOOVEX_AGENTS_TOKEN` |
| `/etc/moovex-router.env` | `LOCAL_ROUTER_KEY`, proveedores y router |
| `/etc/moovex-harness.env` | `DEEPSEEK_API_KEY` del harness |
| `05-CONFIG/.env` | espejo local 600, no versionado; mismo `LOCAL_ROUTER_KEY` |
| `05-CONFIG/.env.example` | plantilla de variables sin secretos |
| `05-CONFIG/routes.yaml` | mapping y timeouts del bus |
| `05-CONFIG/endpoints.yaml` | catálogo de endpoints externos |

Los servicios usan `EnvironmentFile`; no leen `05-CONFIG/.env`. Si se cambia
la clave del router, actualizar `/etc/moovex-router.env` y reiniciar solo el
router; mantener el espejo local actualizado sin imprimir el valor.

## 8. Guardrails y seguridad

- Guardrail por poder en `02-AGENTES/einstein/security/guardrails/reglas.json`:
  16 autónomos, 8 con confirmación y 2 bloqueos duros
  (`crear_cerebro`, `crear_comando`).
- Herramienta `calcular`: evaluador AST seguro, sin shell; whitelist de
  funciones y límite de exponente. Permite verificar cálculos (p. ej. Bayes)
  sin utilizar `ejecutar_comando` (que pide confirmación).
- Sanitización de prompts/secretos: `security/prompt-injection/`.
- RLHF/logs: append-only; no entrena modelos.
- Tokens de bus/Newton: no imprimir; usar los env files.

## 9. Diagnóstico: falsos positivos frecuentes

- **Servicios oneshot `inactive dead`**: normal entre ejecuciones; revisar el
  timer y `Result=success`.
- **`ERROR pg_dump db=moovex_memory`**: errores históricos anteriores al
  2026-12-21; verificar que no existan nuevos desde 18:58Z.
- **`LOCAL_ROUTER_KEY` fuera de `.env` de raíz**: el archivo correcto del repo
  es `05-CONFIG/.env`; la fuente de runtime es `/etc/moovex-router.env`.
- **`settings.yaml.imported`**: archivo legado retirado; no es leído por DSH.
- **DSH no usa router local por defecto**: `deepseek-official/deepseek-flash`;
  un 401 aislado del router anterior a la configuración actual no es del flujo.
- **Directorios con README**: los 23 andamiajes sin uso se archivaron el
  2026-12-21; no son parte de la arquitectura activa.
- **No hay hook `post-commit`**: no se encontraron hooks personalizados ni en
  el repo principal ni en los repositorios anidados.

## 10. Cómo mantener esta documentación

Actualizar este archivo y el handoff vigente cuando cambie un puerto, servicio,
ruta crítica, timer, endpoint, cantidad de poderes/skills o fuente de
configuración. Verificar siempre con comandos reales antes de escribir una cifra.

Los conectores de datos viven agrupados en `02-AGENTES/dr-strange/poderes/datos/`.

- **Históricos de activos Dr-Strange:** `02-AGENTES/dr-strange/data/historicos/` (índice + 7 series reales: crypto, FX, curva Tesoro, COT oro, PIB EE.UU., fundamentales Apple).
