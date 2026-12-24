# Handoff — estado actual de MOOVEX LATAM v3

**Fecha:** 2026-12-21 (CST)
**Responsable siguiente:** leer `00-DOCS/ARQUITECTURA_ACTUAL.md` antes de operar.
**Estado general:** sistema operativo y estable; chat vía DSH disponible.

## 1. Estado verificado

- Servicios activos: `moovex-moovnet`, `moovex-moovnet-worker`, `moovex-router`,
  `moovex-newton`, `moovex-einstein`, `moovex-dr-strange`, `moovex-harness`,
  `moovex-exporter`, PostgreSQL, nginx, Prometheus, Grafana, node_exporter,
  Ollama.
- Timers activos: `moovex-backup.timer`, `moovex-scheduler.timer`,
  `moovex-einstein-aprendizaje.timer`.
- `systemctl --failed`: vacío.
- Prometheus: **5/5 targets UP**, **0 alertas activas**.
- Einstein: **27 poderes**, **27 schemas**, **27 skills** (13 técnicas + 14 financieras importadas), 7 chequeos en
  `/health/detalle` OK. Memoria: 0 corto plazo, 11 largo plazo (incluye
  lecciones de aprendizaje).
- Reportes de aprendizaje recientes en
  `02-AGENTES/einstein/data/aprendizaje/`; el servicio de aprendizaje corrió
  vía systemd el 2026-12-21 17:50 CST con éxito (4 lecciones nuevas, 7 s).
- Backups: el 2026-12-21 18:00 CST (00:00Z) el timer ejecutó el backup;
  `moovex_memory` salió **DB OK**, tamaño 2055 bytes, 6 tablas,
  `pg_restore_list` OK, cifrado age y OFFSITE OK. Se había forzado también un
  backup completo a las 17:50 CST con el mismo resultado.

## 2. Cambios recientes que el próximo operador debe conocer

- **Backup**: script `/usr/local/bin/moovex-backup.sh` reemplazado. Dumps
  PostgreSQL validados con `pg_restore --list`; SQLite con integridad; cifrado
  age y subida OCI. Los errores históricos de `moovex_memory` ya no ocurren.
- **Einstein**: agregados `/health/detalle`, `/metrics`, `POST /task`; loop con
  recuperación de memoria y de skills; 13 skills técnicas con fichas operativas y
  metadatos en `data/skills_registry.json`; herramienta `calcular` (AST seguro);
  aprendizaje diario por timer.
- **Monitoreo**: `15-MONITOREO/moovex_exporter.py` expone `moovex_*`; Prometheus
  5 targets; dashboard Grafana provisionado. No hay Alertmanager.
- **Orquestación**: Newton `/task` corregido para `orquestar`/`delegar`;
  timeouts de esas rutas en 300 s; worker de cola marca fallo de quality gate.
- **Auth**: Newton protegido con token para endpoints sensibles; bus y
  scheduler usan headers de token. Einstein y Dr-Strange no tienen middleware
  de auth y escuchan solo en loopback.
- **Scheduler**: revisa tareas vencidas y `in_progress`, despacha por el bus y
  marca done/failed. Timer cada 5 min.
- **DSH**: perfil activo en `/home/opc/.dsh/profiles/web/cordis.patch.yml`;
  default `deepseek-official / deepseek-flash`; no usa local-router.
  `settings.yaml.imported` fue archivado y retirado. `LOCAL_ROUTER_KEY` está en
  `/etc/moovex-router.env` y espejado en `05-CONFIG/.env` (600, gitignored).
- **Skills Dr-Strange**: importación completa con copia exacta, export JSON/MD
  y 14 skills agregadas (`drs_*`); registro total 27.
- **Andamiaje Einstein**: 30 directorios de plantilla (23 de primer nivel y 7
  anidados) se movieron a `12-BASURERO/2026-12-21-scaffolds-einstein/`; no se
  borró nada. Se conserva `memoria/corto_plazo/`.
- **Skills ejecutables (histórico, SUPERADO 2026-12-22)**: Dr-Strange agrega `ejecutar_skill` (20 poderes, con seis fuentes prioritarias nuevas y el trío Coin Metrics/Bitcoin/DexScreener: `datos_treasury`, `datos_sec`, `datos_kraken`, `datos_cftc`, `datos_defillama`, `datos_worldbank`) y
  Einstein agrega `skill_dr_strange` (27 poderes/schemas): cualquier skill de
  las 152 se invoca por ID/nombre en modo análisis/simulación. Probado en vivo
  con `DRS-08-005 drawdown_monitor`: 33.33% vía Gemini y luego end-to-end desde
  Einstein por `/objetivo`. **SUPERADO: esta prueba usó una ficha mínima (DRS-08-005); hoy ese catálogo está archivado y solo DRS-01-001 y DRS-01-002 son skills activas.**
- **TradingView**: conector `datos_tradingview` (lectura, endpoint publico no oficial) en Dr-Strange; `ejecutar_skill` y `skill_dr_strange` aceptan `simbolos`. Probado AAPL/BTC/oro con fuente, hora y `update_mode`.
- **CoinGecko**: conector `datos_coingecko` (API v3, solo lectura) en Dr-Strange; acciones `precios`, `mercado`, `global`; `cripto_ids` en `ejecutar_skill` y `skill_dr_strange`. Probado BTC/ETH y GMM.
- **Binance/Coinbase**: conectores publicos `datos_binance` y `datos_coinbase` (solo lectura, sin claves); GMM los usa con `simbolos_binance` y `productos_coinbase` tambien desde `skill_dr_strange`. Probado BTCUSDT y ETH-USD.
- **Fuentes prioritarias**: Treasury, SEC EDGAR, Kraken, CFTC, DefiLlama y Banco Mundial registrados como poderes; `fuentes_extra` en `ejecutar_skill` y `skill_dr_strange`. Probadas las seis en GMM.
- **Históricos automáticos**: `data/historicos/` + actualizador diario `moovex-dr-strange-historicos.timer` (06:20 CST) + poder `historico_activos`.
- **Trío GMM**: `datos_coinmetrics`, `datos_red_bitcoin`, `datos_dexscreener`; `fuentes_extra` los acepta.
- **Documentación**: README raíz, arquitectura actual, estructura actual,
  README/AGENTE de Einstein y este handoff actualizados el 2026-12-21.
 
## 3. Incidencias que no son fallas actuales

- `moovex-backup.service`, `moovex-scheduler.service` y
  `moovex-einstein-aprendizaje.service` aparecen `inactive dead` entre
  ejecuciones: son oneshot y los dispara su timer. Revisar `Result=success`.
- Los `ERROR pg_dump db=moovex_memory` del log son anteriores a la corrección
  (último: 2026-12-21T00:00Z); desde 18:58Z hay 0 errores.
- No existe hook `post-commit`/`commit-msg` personalizado en los repos
  revisados; no hay bloqueo de commit por esa vía.
- Un 401 del router (17:40:10 CST) ocurrió antes de guardar el perfil actual
  (17:40:58). DSH no llama al router en la configuración activa.

## 4. Pendientes / decisiones

- **Tarea abierta:** `Verificar libro 400 páginas` (id
  `c032d0d8-6b74-46ab-9ff1-a9be0e346c3b`), estado `pending`, asignada a
  `orbie` (no existe en `02-AGENTES/`), sin `due_date`. Decidir si se
  reasigna/cancela.
- **Git:** hay cambios sin commitear en muchos archivos (cambios de Einstein,
  MOOVNET, scheduler, docs, etc.). Antes de commitear revisar el diff; no hay
  hook bloqueante.
- **Alertmanager:** no instalado; las alertas solo se pueden ver en
  Prometheus/Grafana.
- **Observabilidad**: el worker de cola está activo pero las rutas async no
  están habilitadas en `routes.yaml`; la cola está en espera.
- **Seguridad**: no hay auth en Einstein ni Dr-Strange; están en loopback,
  pero conviene decidirlo antes de exponerlos.

## 5. Verificación mínima al retomar

```bash
systemctl --failed
systemctl list-timers 'moovex*' --no-pager
curl -s http://127.0.0.1:5106/health/detalle
curl -s http://127.0.0.1:5106/metrics
curl -s http://127.0.0.1:9900/metrics | grep '^moovex_'
curl -s 'http://127.0.0.1:9090/api/v1/targets?state=active'
tail -5 /home/opc/moovex-backup.log
```

Referencias: `00-DOCS/ARQUITECTURA_ACTUAL.md`, `00-DOCS/ESTRUCTURA.md`,
`02-AGENTES/einstein/README.md`, `02-AGENTES/einstein/AGENTE.md`.

- **Organizacion Dr-Strange**: los 10 conectores de datos estan agrupados en `02-AGENTES/dr-strange/poderes/datos/` con README propio.

- **CoinMarketCap**: poder `datos_coinmarketcap` (20 poderes), keyless; fallback de CoinGecko si falla.

- **GLOBAL MARKET ANALYSIS completa**: `DRS-01-002` actualizada desde spec de diseño a skill completa (47101 chars, 728 lineas, 22 secciones, 39 dominios, 87 capacidades, 60 reglas). Registros actualizados.

- **Aclaración de catálogo (2026-12-22)**: 152 fichas registradas; solo DRS-01-001 y DRS-01-002 tienen especificación completa y son ejecutables. Las otras 150 son fichas mínimas de 8 líneas, ahora marcadas PENDIENTE_DE_ESPECIFICACION. listar_skills las muestra invocable=false y ejecutar_skill las rechaza con E_SKILL_PENDIENTE_DE_ESPECIFICACION.

- **Catálogo real (2026-12-22)**: se retiraron 150 fichas mínimas de FOUNDATIONS y del registro activo; luego se instaló DRS-01-003 MARKET TREND DETECTOR completa. Activas: DRS-01-001 GLOBAL MARKET MONITOR, DRS-01-002 GLOBAL MARKET ANALYSIS y DRS-01-003 MARKET TREND DETECTOR. Restan 149 fichas mínimas archivadas en 12-BASURERO/2026-12-22-drstrange-skills-pendientes/. listar_skills devuelve total=3.

- **MARKET VOLATILITY MONITOR completa (2026-12-22)**: instalada como DRS-01-004, 30.118 chars, 549 líneas, 20 secciones, 30 dominios, 73 capacidades, 50 reglas. Catálogo activo:4 skills; archivo:148 fichas mínimas.

- **MARKET SESSION ANALYZER completa (2026-12-22)**: instalada como DRS-01-005, 30.425 chars, 549 líneas, 20 secciones, 30 dominios, 94 capacidades, 50 reglas. Catálogo activo:5 skills; archivo:147 fichas mínimas.

- **GLOBAL MARKET REPORT GENERATOR completa (2026-12-22)**: instalada como DRS-01-006, 15.991 chars, 146 líneas, 13 secciones, 86 capacidades documentadas. Catálogo activo:6 skills; archivo:146 fichas mínimas.

- **GMA texto original fiel (2026-12-22)**: DRS-01-002 actualizada desde el mensaje original del usuario (normalizado solo espacios en blanco): 54.484 chars, 1.590 lineas. Restaura columnas explicativas de la matriz (Control principal) y descripciones de indicadores que faltaban en la version condensada.

- **Revisión de fidelidad 003-006 (2026-12-22)**: reemplazadas las fichas condensadas por el texto original normalizado del mensaje del usuario. Nuevos tamaños: DRS-01-003 43.192 chars/1.188 líneas; DRS-01-004 35.399/982; DRS-01-005 36.606/1.098; DRS-01-006 14.823/96. DRS-01-001 no se modificó: fue instalada por el usuario y no hay texto fuente en el historial para comparar.

- **Auditoría de fidelidad DRS-01-001 (2026-12-22)**: restaurados SKILL.md y SKILL.json originales del backup gmm-skill-before-verify-20261222-132537. La fuente declara 38 responsabilidades/35 dominios/65 capacidades, pero sus listas contienen 37/33/64. No se alteró la fuente; se reporta la inconsistencia. SHA-256 SKILL.md=6dec00275982b59fde088e27c6ea02ed400ad96628327d66a1dd533677d37090.

- **Conteos de DRS-01-001 corregidos (2026-12-22)**: encabezados y metadatos ajustados a los elementos reales enumerados: 37 responsabilidades (antes declaraba 38), 33 dominios (antes 35), 64 capacidades (antes 65). No se añadieron ni eliminaron elementos; solo se corrigieron conteos. Nuevo SHA-256 SKILL.md=e32829134528597a351e5da5657407cb6b880f70f2c16eea10f2e12bc51e4e07.

- **YIELD CURVE ANALYSIS completa (2026-12-22)**: instalada como DRS-02-008 desde su ficha archivada, con texto original completo del usuario: 55.942 chars, 1.161 líneas, 24 secciones, 42 dominios, 41 capacidades, 50 reglas. Catálogo activo:7 skills; archivo:145 fichas mínimas.

- **ECONOMIC CYCLE DETECTION completa (2026-12-22)**: instalada como DRS-02-007 desde su ficha archivada, con texto original completo del usuario: 54.657 chars, 1.195 líneas, 24 secciones, 44 dominios, 44 capacidades, 50 reglas. Catálogo activo:8 skills; archivo:144 fichas mínimas.

- **INSTITUTIONAL FLOW ANALYSIS completa (2026-12-22)**: instalada como DRS-03-001 desde su ficha archivada, con texto original completo: 60.756 chars, 1.283 líneas, 24 secciones, 52 dominios, 51 capacidades, 53 reglas. Se amplió el límite de ficha del ejecutor de 60.000 a 80.000 caracteres. Catálogo activo:9 skills; archivo:143 fichas mínimas.

- **HEDGE FUND POSITION ANALYSIS completa (2026-12-22)**: instalada como DRS-03-006 desde su ficha archivada, con texto original completo: 51.222 chars, 885 líneas, 29 secciones, 20 dominios, 45 capacidades, 50 reglas. Catálogo activo:10 skills; archivo:142 fichas mínimas.

- **SPOT PORTFOLIO MANAGER completa (2026-12-22)**: instalada como DRS-04-001 desde su ficha archivada, con texto original completo: 66.848 chars, 1.692 líneas, 28 secciones, 48 dominios, 59 capacidades, 65 reglas. Catálogo activo:11 skills; archivo:141 fichas mínimas.

- **FUTURES PORTFOLIO MANAGER completa (2026-12-22)**: instalada como DRS-04-002 desde su ficha archivada, con texto original completo: 45.461 chars, 784 líneas, 29 secciones, 11 categorías de mercado, 20 capacidades y 10 prohibiciones operativas. Catálogo activo:12 skills; archivo:140 fichas mínimas.

- **GLOBAL PORTFOLIO CONSOLIDATOR completa (2026-12-22)**: instalada como DRS-04-005 desde su ficha archivada, con texto original completo: 42.204 chars, 755 líneas, 29 secciones, 16 categorías de activos, 20 capacidades y 10 principios de protección. Catálogo activo:13 skills; archivo:139 fichas mínimas.

- **PORTFOLIO PERFORMANCE ANALYSIS completa (2026-12-22)**: instalada como DRS-04-007 desde su ficha archivada, con texto original completo: 42.820 chars, 780 líneas, 33 secciones, 16 categorías de activos, 24 capacidades y 12 principios de integridad. Catálogo activo:14 skills; archivo:138 fichas mínimas.

- **TRADING STRATEGY GENERATOR completa (2026-12-22)**: instalada como DRS-05-001 desde su ficha archivada, con texto original completo: 37.612 chars, 569 líneas, 32 secciones, 11 clases de activos, 18 tipos de estrategia, 28 capacidades y 10 restricciones fundamentales. Catálogo activo:15 skills; archivo:137 fichas mínimas.

- **ALGORITHMIC STRATEGY BUILDER completa (2026-12-22)**: instalada como DRS-05-003 desde su ficha archivada, con texto original completo: 34.566 chars, 700 líneas, 31 secciones, 11 clases de activos, 18 tipos de algoritmo, 14 capas de arquitectura, 32 capacidades y 7 modos de operación. Catálogo activo:16 skills; archivo:136 fichas mínimas. Registrada como análisis/diseño; no se conectó ejecución real ni exchanges.

- **TRADING STRATEGY SELECTOR completa (2026-12-22)**: instalada como DRS-05-002 desde su ficha archivada, con texto original completo: 32.821 chars, 555 líneas, 28 secciones, 11 clases de activos, 17 estrategias candidatas, 12 filtros obligatorios y 30 capacidades. Catálogo activo:17 skills; archivo:135 fichas mínimas.

- **TREND FOLLOWING ENGINE completa (2026-12-22)**: instalada como DRS-05-006 desde su ficha archivada, con texto original completo: 38.062 chars, 757 líneas, 37 secciones, 10 clases de activos, 16 módulos, 16 tipos de estrategia, 36 capacidades y 10 controles obligatorios. Catálogo activo:18 skills; archivo:134 fichas mínimas.

- **STRATEGY PERFORMANCE OPTIMIZER completa (2026-12-22)**: instalada como DRS-05-012 desde su ficha archivada, con texto original completo: 42.759 chars, 976 líneas, 39 secciones, 11 clases de activos, 21 módulos, 16 tipos de optimización, 40 capacidades y 14 controles obligatorios. Catálogo activo:19 skills; archivo:133 fichas mínimas.

- **BACKTESTING ENGINE completa (2026-12-22)**: instalada como DRS-05-009 desde su ficha archivada, con texto original completo: 42.485 chars, 949 líneas, 40 secciones, 11 clases de activos, 20 módulos, 13 tipos de backtesting, 42 capacidades y 14 controles obligatorios. Catálogo activo:20 skills; archivo:132 fichas mínimas.

- **OPPORTUNITY SCANNER completa (2026-12-22)**: instalada como DRS-06-001 desde su ficha archivada, con texto original completo: 47.539 chars, 851 líneas, 23 secciones, 12 dominios de conocimiento, 23 capacidades, 11 tipos de alerta, 10 estados de oportunidad y 12 reglas generales. Catálogo activo:21 skills; archivo:131 fichas mínimas.

- **ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO completa (2026-12-22)**: instalada como DRS-11-000, ID nuevo asignado porque no existía placeholder con ese identificador compuesto. Texto original completo: 37.880 chars, 982 líneas, 27 secciones, 8 motores, 22 capacidades, 16 objetivos, 22 reglas y 12 controles de validación. Las 14 fichas individuales DRS-11-001..014 permanecen archivadas. Catálogo activo:22 skills; archivo:131 fichas mínimas.

- **PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO completa (2026-12-22)**: instalada como DRS-08-000, ID nuevo asignado porque no existía placeholder con ese identificador compuesto. Texto original completo: 39.451 chars, 917 líneas, 26 secciones, 8 motores funcionales, 15 objetivos, 20 reglas. Verificación: el encabezado declara 13 herramientas, pero la matriz de la sección 22 enumera 14, incluida emergency_kill_switch; también hay dos secciones posteriores tituladas motor (riesgo macro y stress testing). El texto original se conserva sin cambios. Las 14 fichas individuales DRS-08-001..014 permanecen archivadas. Catálogo activo:23 skills; archivo:131 fichas mínimas.

- **TECHNICAL MARKET INTELLIGENCE & PRICE STRUCTURE MASTERY completa (2026-12-22)**: instalada como DRS-09-000, ID nuevo asignado porque no existía placeholder compuesto. Texto original completo: 32.773 chars (medición Python del servidor; incluye una línea CSS Mermaid de 8.200 chars), 608 líneas, 18 secciones, 8 escuelas metodológicas, 87 capacidades, 14 reglas, 9 temporalidades. La tabla de identificación original venía sin valores; se usó el slug del JSON de salida del propio mensaje. Las 12 fichas individuales DRS-09-001..012 permanecen archivadas. Catálogo activo:24 skills; archivo:131 fichas mínimas.

- **TREND, CHART & MARKET CYCLE INTELLIGENCE ENGINE completa (2026-12-22)**: instalada como DRS-09-013, ID nuevo siguiente al rango archivado 001..012 y a la maestra 000. Texto original completo: 59.159 chars, 813 líneas, 19 secciones, 14 motores, 132 capacidades funcionales, 12 pilares, 10 familias taxonómicas, 9 temporalidades, 11 factores de score, 8 fases y 14 reglas. Incluye 2 líneas CSS Mermaid (8.154 y 8.049 chars), preservadas. Catálogo activo:25 skills; archivo:131 fichas mínimas.

- **TREND & SPOT TRADING INTELLIGENCE ENGINE completa (2026-12-22)**: instalada como DRS-05-013, ID nuevo asignado. Texto original completo: 45.458 chars, 724 líneas, 18 secciones, 12 motores, 140 capacidades funcionales, 4 pilares, 22 objetivos, 9 dimensiones de score, 10 categorías de cobertura y 18 reglas. Incluye una línea CSS Mermaid (~8.016 chars), preservada. Catálogo activo:26 skills; archivo:131 fichas mínimas.

- **E_LLM por entorno ausente en invocación directa (2026-12-22 22:24 CST)**: el log mostró GEMINI_API_KEY/OPENAI_API_KEY/GROQ_API_KEY ausentes en las tres fallas. No hubo POST /invocar al servicio en esa marca; el proceso systemd sí tenía las claves y volvió a responder. Se añadió a motor/llm.py la carga de /etc/moovex-dr-strange.env como fallback para procesos directos (sin sobrescribir env existente) y el error final ahora resume los fallos por proveedor. Verificado con env -i: llamada directa OK y smoke HTTP DRS-01-001 OK.

- **GLOBAL MARKET INTELLIGENCE & CYCLE ANALYTICS completa (2026-12-22)**: instalada como DRS-01-007, ID nuevo siguiente al rango activo de DRS-01. Texto original completo: 47.033 chars, 666 líneas, 18 secciones, 12 motores, 121 filas de capacidad, 120 identificadores únicos (market_cycle_forecasting aparece en motores 4 y 10), 3 pilares, 15 objetivos, 8 dimensiones de score, 10 categorías de cobertura y 15 reglas. Incluye una línea CSS Mermaid (~8.175 chars), preservada. Catálogo activo:27 skills; archivo:131 fichas mínimas.

- **QUANTITATIVE MODELING, MONTE CARLO & MACHINE LEARNING completa (2026-12-22)**: instalada como DRS-10-000, ID nuevo sin placeholder. Texto original completo: 35.763 chars, 1.186 líneas, 39 secciones, 9 motores, 48 capacidades etiquetadas Definida (no desplegadas), 13 dominios, 11 modos, 12 fases y 10 principios. Versión 2. Catálogo activo:28 skills; archivo:131 fichas mínimas.

- **BLACK SWAN & WHITE SWAN SCENARIO SIMULATOR completa (2026-12-22)**: instalada como DRS-07-015, ID nuevo siguiente a DRS-07-014 archivada. Texto original completo: 47.702 chars, 1.309 líneas, 39 secciones, 28 módulos, 40 capacidades, 17 ámbitos, 15 modos, 10 fases, 18 KPIs. Versión 1, fecha de diseño 22/12/2026. Catálogo activo:29 skills; archivo:131 fichas mínimas.

- **PORTFOLIO INVESTMENT DECISION INTELLIGENCE completa (2026-12-23)**: instalada como DRS-04-011, ID nuevo siguiente a DRS-04-010. Texto original completo: 41.280 chars, 1.382 líneas, 39 secciones, 13 motores, 48 capacidades Definida, 6 tipos de cartera, 13 modos, 13 fases, 18 KPIs, 12 principios. Versión 1, fecha de diseño 22/12/2026. Catálogo activo:30 skills; archivo:131 fichas mínimas.

- **ALGORITHMIC TRADING BOT & AUTOMATED EXECUTION INTELLIGENCE completa (2026-12-23)**: instalada como DRS-05-014, ID nuevo siguiente a DRS-05-013. Texto original completo: 33.538 chars, 1.289 líneas, 39 secciones, 16 motores, 54 capacidades Definida, 8 tipos de bot, 13 modos, 16 fases, 6 niveles de autonomía y 12 principios. Versión 1, fecha de diseño 23/12/2026. Es solo especificación: live_trading_enabled=false, sin conectores de exchanges ni claves; no se habilitó ejecución real. Catálogo activo:31 skills; archivo:131 fichas mínimas.

- **Bot algorítmico paper BTCUSDT (2026-12-23)**: nuevo servicio real en ejecución `moovex-algo-bot-paper.service` en `/home/opc/moovex-trading-bot`; datos públicos Binance Spot, 1h, cuenta virtual 10.000 USDT, SQLite en `/home/opc/moovex-runtime/data/trading-bot/`, polling 30s. Estrategia long-only EMA56/100 + ADX pullback, stop 2ATR, objetivo 2R, riesgo 0.5% por operación, tope 25% posición, límite pérdida diaria 1%. Backtest 5.000 velas: 7 trades, +0.737% vs buyhold -32.527%, maxDD 0.963%, PF 1.71, muestra insuficiente. `execution_mode=paper_only`; sin conectores de exchanges, claves, cortos ni ejecución real. 13 tests OK.

- **Carpeta RESEARCH de DR-STRANGE (2026-12-23)**: creada `02-AGENTES/dr-strange/RESEARCH/` como cuaderno de hipótesis separado de skills. Registro `H-BTC-CICLO-2025-2028-001` bajo DRS-01-007 con estado `partially_refuted`, uso en decisiones prohibido, imagen original, hypothesis.json y evidencia Binance de 478 velas diarias cerradas. Incluye reglas de promoción y ruteo a DRS-09-000/013, DRS-10-000, DRS-07-015, DRS-04-011 y DRS-05-014. Catálogo activo sin cambios:31/131.

- **Hipótesis horaria H-BTC-VENTANAS-HORARIAS-001 (2026-12-23)**: nueva sección RESEARCH/SESSION_HYPOTHESES bajo DRS-01-005 Market Session Analyzer. Primera validación con 34.854 velas horarias cerradas BTCUSDT Spot Binance 2023-01-01 a 2026-12-23: bloque 07-11 CST rango mediano 0.754% vs0.508% global (1.48x), volumen1.73x, top5 set estable por año; fin de semana menor actividad; sin sesgo direccional relevante. Manual de calendario contiene errores DST/zona; CME y Asia específicos no respaldados a resolución horaria. Estado in_validation; no modifica skill ni bot. Catálogo 31/131.

- **Poder consultar_investigacion (2026-12-23)**: nuevo poder de solo lectura registrado en `poderes/__init__.py` (21 poderes). Lee `RESEARCH/INDEX.json`, devuelve hipótesis+estado+evidencia+restricciones, con etiqueta fija no hecho validado, flags de uso operativo falsos y advertencia de datos no confiables. Acepta id,q,estado,propietario,tipo; bloquea path traversal. 12 tests pasan; HTTP list/detail/filter/E_NOT_FOUND verificados. README, AGENTE, docs y manual actualizados. Catálogo 31/131.

- **Tool-calling automático consultar_investigacion (2026-12-23)**: `consultar_llm` acepta `usar_herramientas=true`; `/objetivo` y `/task` lo activan. Bucle acotado max4 rondas, solo permite consultar_investigacion, sin cache con herramientas, devuelve traza y usage_total. Prueba real via /objetivo: Gemini llamó correctamente la hipótesis H-BTC-VENTANAS-HORARIAS-001, respondió in_validation, no hecho validado, restricción de uso. 16 tests pasan entre poder y tool loop. Servicio activo; 21 poderes.

- **Set inicial de 9 herramientas de solo lectura para LLM (2026-12-23)**: registro gobernado `poderes/herramientas_llm.py`: consultar_investigacion, listar_skills, listar_fundamentos, estado_fundamento, historico_activos, datos_binance, datos_coingecko, datos_treasury, datos_sec. `consultar_llm` mantiene directo por defecto y con usar_herramientas=true usa tools; /objetivo,/task true; ejecutar_skill usa tools por defecto y permite false. Allowlist estricta, max4 rondas, sin cache cuando tools, salidas con traza. Pruebas:22 passed, validador OK, smoke real9 tools OK, /objetivo real con2 tools OK, ejecutar_skill DRS-01-005 llamo consultar_investigacion y respondio con evidencia. Catálogo21 poderes,31 skills.

- **Mejoras opcionales aplicadas 2026-12-23**: (1) DRS-12/13/14 NO instaladas: solo hay fichas mínimas archivadas (~350 bytes) y se requieren especificaciones completas. (2) SECURITY/README.md ampliado explicando por qué solo PERMISSIONS/ y RISK_LIMITS/; referencias obsoletas corregidas en READMEs activos. (3) CMC: backoff exponencial ya existía (intentos 1s,2s + Retry-After); se añadieron pruebas unitarias. (4) smoke_conectores.py para los 14 conectores, 29 tests totales pasan; workflow connectors-smoke.yml por push/PR semanal. Smoke real estricto 14/14 OK. (5) E_LLM: único evento 04:24:45Z; después 19 llamadas exitosas (Gemini18/OpenAI1), un 503 absorbido por fallback, cero E_LLM nuevos; arreglo de entorno se mantiene. Servicios activos.

- **Auditoría profunda DR-STRANGE 2026-12-23**: informe en `00-DOCS/audits/AUDITORIA_DR_STRANGE_2026-12-23.md`. Veredicto: operativo pero no100%. Brechas: política de costo/autorización tokens no implementada;12 servicios CORE planificados sin implementar;DRS12-14 solo fichas mínimas;CI nuevo sin commit/push; health no verifica LLM;root devuelve152 skills (real31);sin contador persistente request_id; scheduler inactivo; systemd DrStrange débil. Fortalezas:21 poderes,9 tools,31 skills,14 fundamentos,29 tests,GUARDARRAILES OK, servicios activos,bot paper activo,E_LLM sin recurrencia. No se aplicaron correcciones en esta auditoría.

- **Memoria de decisiones v1 y seguimiento de auditoría (2026-12-23)**: commit b71d32b pusheado a origin/main; Connector Smoke ejecutado y exitoso en Actions (run51431752939). `/` ya devuelve31 skills; `/health/detalle` verifica llm (3 claves) y research. Nuevo `motor/memoria.py` SQLite runtime+`consultar_memoria` (22 poderes, no tool automática); request_id por invocación, tokens, herramientas y snapshot bot; prueba real registró81 tokens. 37 tests pasan. Queda pendiente: gobernanza de costos, specs completas DRS12-14, feedback causal y hardening.

- **Aprendizaje gobernado v1 desplegado (2026-12-23)**: `motor/aprendizaje.py` + `gestionar_aprendizaje` (poder23, fuera de tool-calling). Tablas resultados/evaluaciones_causales/lecciones/eventos en memoria.sqlite3 runtime. Flujo decisión→resultado→evaluación con contrafactual/revisión→lección propuesta→aprobación solo para experimentación; nunca aplica automáticamente. Validado con41 tests. Producción tiene tablas en0, pendiente ingresar resultados reales. Documento `docs/APRENDIZAJE_GOBERNADO.md`. Corrección de auditoría: scheduler.timer activo cada5min; service oneshot inactivo es normal.

- **Seguimientos de tareas v1 (2026-12-23)**: tabla `seguimientos` + acciones `programar_seguimiento`/`cerrar_seguimiento` en `gestionar_aprendizaje`. Estado pendiente/atendido/cancelado; vencido se calcula por fecha y no se auto-cierra. Cierre puede vincular resultado del mismo request. 42 tests.

- **Gobernanza de costos v1 desplegada (2026-12-23)**: motor/costos.py, tabla costos_consumo, endpoints /presupuesto y /metrics costos. Límites 120k por solicitud (máx500k), diario2M UTC, alerta80%, reserva25% tools. Selección herramientas/autorizacion_tokens en /objetivo,/task,consultar_llm,ejecutar_skill. Prueba real listar_skills costó3332 tokens con auth60k; auth1 devolvió E_PRESUPUESTO sin llamar y contador no cambió. 51 tests. Docs docs/COSTOS.md. Pendiente: conciliación facturación monetaria y revisar límites con uso real.

- **Cobertura DRS-12/13/14 cerrada por fundamento (2026-12-23)**: nuevas skills maestras propias DRS-12-000 inteligencia geopolítica y riesgo sistémico, DRS-13-000 auditoría/desempeño/atribución y DRS-14-000 orquestación de decisión. 34 skills activas, 14/14 fundamentos activos, 131 fichas mínimas siguen archivadas. Son elaboración nueva autorizada (no originales importados). Docs/registries actualizados. Validación real: las tres respondieron con status ok, autorización30000 y gasto3712/3881/3671. 51 tests, GUARDARRAILES OK. Índice estimado ~78.3%.

- **CI de validación DR-STRANGE (2026-12-23)**: nuevo `.github/workflows/dr-strange-tests.yml` (push/PR/workflow_dispatch): pytest completo, validador de guardarraíles, test_new_skills_execution.py y test_api_endpoints.py. Suite ampliada de 51 a60 tests. Pruebas HTTP usan TestClient y LLM simulado; sin gasto. Verificado en Actions: run51450061077 DRStrange Validation success11s; run51450061106 Security Scan success35s; commit8c55b50.

- **Memoria estructurada v1 (2026-12-23)**: motor/memoria_estructurada.py + acciones en gestionar_aprendizaje: registrar_tesis, congelar_evidencia, registrar_incidente, cerrar_incidente, registrar_mandato, revocar_mandato. consultar_memoria incluye tesis, evidencias con vigencia/hash SHA-256, incidentes y mandatos. /objetivo y /task aceptan request_id. Tablas nuevas en produccion en0; pruebas en base temporal. 65 tests pasan. Docs `docs/MEMORIA_ESTRUCTURADA.md`.

- **Primer piloto real de aprendizaje completado (2026-12-23)**: piloto pareado prospectivo, orden aleatorio, control primero. Pregunta slug de DRS-14: control sin herramientas respondió drs-master-foundation-14 (incorrecto,94 tokens); tratamiento con listar_skills respondió investment_decision_intelligence_orchestrator (correcto,933 tokens). Tesis TES-a50da59a97a4, evidencia EVI-add5d95b2934, seguimiento SEG-9f0db08db081 atendido, resultado RES-3c648e5985a9, evaluación EV-f06e661eb753 validada (cuasi_experimental,n=1), lección LEC-c012ffad0958 aprobada solo para experimentación. Revisión registrada como humano bajo instrucción expresa del usuario. Producción learning: 1 cada uno. Informe en 00-DOCS/audits/PILOTO_APRENDIZAJE_REAL_2026-12-23.md. No generalizar n=1.

- **Hardening systemd DR-STRANGE aplicado (2026-12-23)**: drop-in /etc/systemd/system/moovex-dr-strange.service.d/10-hardening.conf con NoNewPrivileges, PrivateTmp, ProtectSystem=full, PrivateDevices, RestrictSUIDSGID, LockPersonality, RestrictRealtime, ProtectKernel*. Servicio active, health OK, memoria/logs funcionando. Copia versionada deploy/systemd. P1 restante: alerts, scheduler seguimientos, costos monetarios, auth/roles, CORE.

- **Alertas operativas integradas al scheduler (2026-12-23)**: motor/alertas.py, tabla alertas, GET /alertas y /metrics.alertas. scheduler.py llama scripts/revisar_alertas.py cada iteracion; verificado en scheduler.log. Detecta seguimientos vencidos, incidentes abiertos, umbral de costo, sin claves LLM y health caido; deduplica y auto-resuelve. 69 tests pasan. Sin envio Telegram/email aun. Resto P1: costos monetarios, auth/roles, CORE.

- **Autenticación y roles reales de gobernanza (2026-12-23)**: tokens Bearer en /etc/moovex-dr-strange.env (root:opc0640) para operador, revisor humano y revisor Einstein; rol derivado por hmac.compare_digest. POST /invocar gestionar_aprendizaje exige token y separa escritura de revisión. Sin token401, inválido401, rol insuficiente403. Lecturas abiertas. 74 tests. Docs AUTENTICACION.md. Pendiente costos monetarios y CORE.

- **Costos monetarios por modelo (2026-12-23)**: config/precios_llm.json version2026-12-23.1 con tarifas públicas oficiales. Ledger migrado: cached_tokens,costo_usd,tarifa_version,tarifa_encontrada,tarifa_aplicada_json. GET /costos y /metrics.costos; presupuesto por respuesta incluye USD. Backfill 8 eventos, 8 tarifados, USD0.005022 hoy. 80 tests. Falta presupuesto diario USD e invoices.

- **Presupuesto diario USD y conciliación de facturas (2026-12-23)**: límite USD10/día configurable con bloqueo/alertas 80/100; poder24 gestionar_costos (solo operador auth) con registrar/conciliar/listar facturas; tolerancia5%; /costos incluye facturacion. 86 tests,24 poderes. Producción facturas[] simbólicas; falta factura real. Docs COSTOS_MONETARIOS.md.

- **Servicios CORE v1 formalizados (2026-12-23)**: CORE/TRANSVERSAL_SERVICES/core_services.py con12 servicios reales de salud verificable (memoria, conocimiento, calidad de datos, razonamiento, correlación, alertas, decisiones, modelos, skills, auditoría, seguridad, reportes). Endpoints /core y /core/reporte, health.detalle.core. Registry CORE OPERATIVO_V1 implementado true. Correlación BTC/ETH 0.875534 n501. 90 tests. Límites v1 documentados. Objetivo completo tras CI.

- **Corrección de planes gratuitos (2026-12-23)**: usuario aclara Gemini/Groq gratuitos y OpenAI pago. precios_llm version2026-12-23.2; ledger separa costo_usd facturable vs costo_referencia_usd lista. 8 eventos recalculados: facturable USD0.0004188 (solo OpenAI), referencia USD0.0050217. Presupuesto/alerts usan facturable. 90 tests. La cifra previa 0.005022 era referencia, no gasto real con planes gratuitos.

- **Seguimiento prospectivo BTC y fix tickers (2026-12-23)**: análisis DRS-09-013 real con20.315 tokens (Gemini gratis); tesis TES-f72ff3bfc04e, evidencia EVI-71d8b7a595ac, seguimientos pendientes SEG-b141fa021c4a(7d vence dic30 23:25Z) y SEG-cb81c3e96c1a(30d vence ene22 2027). Falso positivo de ticker por horas corregido y test agregado. 92 tests. Aún no hay resultado/lección del BTC.

- **SHERLOCK HOLMES instalado (2026-12-23)**: cerebro forense digital en 02-AGENTES/sherlock-holmes, puerto5109, moovex-sherlock.service activo. 3 agentes (Sherlock/Watson/Moriarty), 6 departamentos,30 funciones activas v1, expediente SQLite con evidencia SHA256, API FastAPI, solo lectura externa (health/logs/systemctl show), sin escritura ni intervención. Newton lo descubre con rol,30 skills y4 capacidades. Primer caso real SHR-CASE-20261223T235800-fc2d8f/INF-1/ EVI-1 con Gemini2042 tokens. 5 tests+guardarrailes OK, CI Sherlock Validation. Límites: 30 funciones con motor común LLM, sin tracing interno avanzado ni cost ledger propio aún. Docs auditorias/AUDITORIA_INSTALACION_SHERLOCK_2026-12-23.md.

- **NEWTON PREMIUM 0.2.0 (2026-12-23)**: cadena Gemini gratuito→Groq gratuito→OpenAI pago→DeepSeek opt-in; llamada real Gemini OK0.6s. Diagnostico errores por ventana /diagnostico/errores y /metrics.errores; health degrada solo por fallos reales24h. Tests hermeticos con NEWTON_LOGS_DIR/DATA_DIR, logs prod sin cambio antes/despues. DR-STRANGE skills visibles34 (antes0). Nuevos poderes centro_mando y buscar_cerebro (18→20), endpoints /centro-mando y /buscar-cerebro. TA_MAX_POR_AGENTE default1→2; prod4. Pruebas reales orchestrate:5a16.76s, luego2a21.85s, luego4 tareas/4 asignadas en13.32s (wf-audit-four-brains-001), sin ejecutar. 107 tests, CI newton-premium-validation.yml. Docs docs/PREMIUM_0.2.0.md y auditorias/AUDITORIA_NEWTON_PREMIUM_2026-12-23.md.

- **NEWTON 0.3.0 costos/trazabilidad/delegación real (2026-12-24 UTC)**: ledger SQLite y GET /costos con tokens/USD y tarifas gratuitas vs referencia; NEWTON_COST_DAILY_USD=10 bloquea OpenAI pagado al agotarse; X-Request-ID en middleware,respuesta,logs,ledger y delegación; delegar conserva funcion/evidencia para Sherlock. Delegación real INF-3/CASO SHR-CASE-20261224T002600-aa86c3 2.82s. Orquestación real con request_id req-premium-e2e-20261223-01:16.75s wf-audit-brains-readonly-001,4/4 asignadas,0 sin asignar,sin ejecutar;4 llamadas Gemini15449 tokens costo0 refUSD0.0227627; request id en6 logs. 110 tests. Docs docs/MADUREZ_0.3.0.md y auditorias/AUDITORIA_NEWTON_0.3.0_2026-12-23.md.

- **Cierre A-02/A-05/A-06/M-06 (2026-12-24)**: DR-STRANGE36 skills (2 deterministas nuevas DRS-10-001/002 sin LLM); middleware solicitudes.jsonl en los4 cerebros con X-Request-ID; traza cruzada Newton→Sherlock verificada INF-4 caso SHR-CASE-20261224T011242-19e556; Newton logs solicitudes.jsonl; tokens separados: NEWTON_TOKEN propio rotado, MOOVEX_AGENTS_TOKEN rotado solo Newton/MOOVNET, Einstein sin tokens. DRStrange95 tests,Newton110,Sherlock5. Documentación actualizada.

- **NEWTON 0.4.0 (2026-12-24)**: +5 skills deterministas (evaluar_plan, optimizar_ruta_critica, recomendar_ruta, recuperar_workflow, diagnosticar_errores), 25 poderes,11 skills,115 tests. evaluar_plan detecto workflow real con objetivo vacío (75/B); se corrigió orchestrate para inyectar objetivo y workflow_management añadió reparar_objetivo solo para vacíos. Antiguo wf-audit-four-brains-001 reparado→100/A; nuevo wf-quality-fix-20261224-01→100/A. Errores24h siguen0; ultimo error21dic. Docs docs/PREMIUM_0.4.0.md y auditorias/AUDITORIA_NEWTON_0.4.0_2026-12-24.md.

- **E_NOT_ALLOWED: caller identificado (2026-12-24)**: los136 eventos hasta01:10Z los generaba la suite de aprendizaje de DR-STRANGE llamando in-process gestionar_aprendizaje con rol operador para probar rechazos de revisión. El conftest no aislaba logs. Corregido: motor/registro respeta DR_STRANGE_LOG_DIR y conftest lo fija temporal antes de importar. Suite96 tests; producción antes/después 2044 líneas/136ENA sin cambio. No se da token revisor a Newton: separación de funciones. Auditoría auditorias/CIERRE_E_NOT_ALLOWED_20261224.md.
