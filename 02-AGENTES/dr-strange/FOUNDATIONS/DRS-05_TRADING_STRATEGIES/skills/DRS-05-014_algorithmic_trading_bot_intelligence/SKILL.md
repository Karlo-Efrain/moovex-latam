ALGORITHMIC TRADING BOT & AUTOMATED EXECUTION INTELLIGENCE
IDENTIFICACIÓN DEL SKILL
Campo	Definición
IDENTIFICADOR TÉCNICO	algorithmic_trading_bot_intelligence
NOMBRE	Algorithmic Trading Bot & Automated Execution Intelligence
VERSIÓN	1
ESTADO	Diseño técnico para implementación
TIPO	Skill especializado de trading algorítmico y ejecución automatizada
CATEGORÍA	Premium
ECOSISTEMA	MOOVEX LATAM
CEREBRO COORDINADOR	DR-STRANGE
MOTOR DE RAZONAMIENTO	Inteligencia algorítmica, financiera, cuantitativa, probabilística y computacional
INFRAESTRUCTURA	NEWTON
ESPECIALIDAD	Bots de trading, estrategias algorítmicas, automatización de operaciones, integración con exchanges, ejecución de órdenes, gestión de posiciones y control de riesgo
FECHA DE DISEÑO	23/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema especializado de inteligencia algorítmica capaz de diseñar, configurar, validar, ejecutar, supervisar y optimizar bots de trading para mercados financieros.
El Skill debe transformar estrategias de inversión y señales de mercado en instrucciones operativas estructuradas, utilizando reglas programadas, indicadores técnicos, modelos cuantitativos, algoritmos estadísticos y modelos de Machine Learning.
Debe tener capacidad para conectarse a plataformas de negociación autorizadas, recibir datos de mercado, analizar condiciones, evaluar reglas, generar órdenes y supervisar la ejecución de operaciones.
Su arquitectura debe permitir trabajar con diferentes clases de activos:
Criptomonedas.
Acciones.
Índices.
Divisas FIAT y Forex.
Oro.
Plata.
Metales preciosos.
Commodities.
Contratos de futuros.
Contratos perpetuos.
ETFs.
Otros instrumentos elegibles.
Objetivos estratégicos
1. Diseñar bots de trading.
2. Configurar estrategias algorítmicas.
3. Automatizar la evaluación de señales.
4. Integrar indicadores técnicos.
5. Integrar modelos cuantitativos y Machine Learning.
6. Conectar con exchanges y brokers autorizados.
7. Administrar órdenes de compra y venta.
8. Gestionar posiciones Spot y Futures.
9. Implementar stop-loss y take-profit.
10. Calcular tamaños de posición.
11. Administrar exposición y apalancamiento.
12. Ejecutar backtesting.
13. Ejecutar paper trading.
14. Optimizar estrategias.
15. Detectar errores de ejecución.
16. Supervisar bots activos.
17. Generar reportes y auditorías.
18. Proteger el capital mediante controles obligatorios.
Principio fundamental
El bot no debe ejecutar una operación simplemente porque detectó una señal.
Debe verificar que la estrategia esté autorizada, que los datos sean válidos, que las condiciones de mercado sean adecuadas y que la operación cumpla las restricciones de riesgo.
2. UNIVERSO DE APLICACIÓN
El Skill debe poder operar sobre diferentes mercados e instrumentos.
2.1 CRYPTOCURRENCY MARKET
Bitcoin.
Ethereum.
Altcoins.
Stablecoins.
Tokens DeFi.
Tokens de infraestructura.
Tokens de inteligencia artificial.
Tokens de activos reales.
2.2 EQUITY MARKET
Acciones NYSE.
Acciones NASDAQ.
Acciones internacionales.
ETFs.
Índices bursátiles.
2.3 FOREX & FIAT
EUR/USD.
GBP/USD.
USD/JPY.
USD/CHF.
AUD/USD.
USD/CAD.
USD/MXN.
Otros pares disponibles.
2.4 COMMODITIES
WTI.
Brent.
Natural Gas.
Copper.
Wheat.
Corn.
Soybeans.
2.5 PRECIOUS METALS
Gold.
Silver.
Platinum.
Palladium.
2.6 FUTURES MARKET
Crypto Futures.
Equity Index Futures.
Commodity Futures.
Currency Futures.
Metal Futures.
Interest Rate Futures.
El sistema debe verificar que cada instrumento esté disponible en el exchange o broker correspondiente y que sus condiciones contractuales sean conocidas.
3. ARQUITECTURA GENERAL DEL MOTOR
El Skill se divide en motores especializados.
Motor	Responsabilidad
Trading Bot Orchestrator	Coordinar bots y estrategias
Market Data Engine	Recibir datos del mercado
Technical Signal Engine	Procesar señales técnicas
Strategy Engine	Administrar reglas y estrategias
Quantitative Trading Engine	Aplicar modelos matemáticos
AI Trading Engine	Integrar Machine Learning
Entry & Exit Engine	Determinar condiciones de entrada y salida
Position Management Engine	Administrar posiciones
Risk Management Engine	Controlar riesgos
Order Execution Engine	Enviar y administrar órdenes
Exchange Connectivity Engine	Conectividad con plataformas
Backtesting Engine	Pruebas históricas
Paper Trading Engine	Simulación operativa
Optimization Engine	Ajustar parámetros
Monitoring Engine	Supervisar operaciones
Audit Engine	Registrar actividad y resultados
Flujo principal
MARKET DATA → SIGNAL DETECTION → STRATEGY EVALUATION → RISK VALIDATION → ORDER GENERATION → EXECUTION → POSITION MANAGEMENT → MONITORING → PERFORMANCE ANALYSIS.
4. CLASIFICACIÓN DE BOTS
4.1 SPOT TRADING BOTS
Bots especializados en activos al contado.
Funciones:
Compra.
Venta.
Acumulación.
Reducción.
Gestión de posiciones.
Rebalanceo.
Control de capital disponible.
4.2 FUTURES TRADING BOTS
Bots especializados en derivados.
Funciones:
Long.
Short.
Gestión de contratos.
Administración de margen.
Control de apalancamiento.
Funding.
Liquidación.
Cobertura.
4.3 FOREX TRADING BOTS
Especializados en pares de divisas y condiciones de mercado Forex.
4.4 EQUITY TRADING BOTS
Especializados en acciones, ETFs e índices negociables.
4.5 COMMODITY TRADING BOTS
Especializados en metales, energía y materias primas.
4.6 MULTI-ASSET TRADING BOTS
Bots capaces de evaluar y operar más de una clase de activos bajo políticas comunes y restricciones independientes.
4.7 HEDGING BOTS
Bots que ejecutan estrategias destinadas a reducir exposiciones de otras posiciones.
4.8 MARKET MAKING BOTS
Bots especializados en cotización y administración de órdenes bid/ask, cuando el mercado, la plataforma y las autorizaciones lo permitan.
5. MARKET DATA ENGINE
Responsable de recibir, procesar y validar información de los mercados.
Fuentes de datos
Exchanges.
Brokers.
APIs financieras.
WebSockets.
Market Data Providers.
Bases de datos internas.
Servicios de información financiera.
Datos recibidos
Last Price.
Bid.
Ask.
OHLCV.
Trading Volume.
Order Book.
Trades.
Spread.
Funding Rate.
Open Interest.
Liquidations.
Volatility.
Contract Information.
Timeframes
Tick.
1s, cuando esté disponible.
1m.
3m.
5m.
15m.
30m.
1h.
4h.
1d.
1w.
1M.
Validaciones
1. Timestamp.
2. Integridad.
3. Duplicados.
4. Datos faltantes.
5. Secuencia temporal.
6. Precios anómalos.
7. Desfase de reloj.
8. Estado de conexión.
9. Frescura de información.
No debe ejecutar estrategias con datos críticos desactualizados o inconsistentes.
6. EXCHANGE & BROKER CONNECTIVITY ENGINE
Conectar el sistema con exchanges y brokers.
Integraciones potenciales
Binance.
Coinbase Advanced.
Kraken.
OKX.
Bybit.
Interactive Brokers.
Alpaca.
Otros proveedores con APIs compatibles y autorizadas.
Protocolos
REST API.
WebSocket.
FIX Protocol, cuando corresponda.
API Keys.
OAuth.
Autenticación firmada.
Webhook, cuando el proveedor lo soporte.
Funciones
1. Autenticación.
2. Consulta de balances.
3. Consulta de posiciones.
4. Consulta de precios.
5. Consulta de órdenes.
6. Envío de órdenes.
7. Modificación de órdenes.
8. Cancelación de órdenes.
9. Consulta de operaciones ejecutadas.
10. Sincronización de posiciones.
11. Detección de desconexiones.
12. Reconexión controlada.
Seguridad
API Keys cifradas.
Nunca almacenar secretos en código.
Separar permisos de lectura y trading.
Deshabilitar retiros por defecto.
Restringir IP cuando sea posible.
Rotar credenciales.
Auditar accesos.
Aplicar mínimo privilegio.
La integración con un exchange no implica que el bot tenga autorización para operar con dinero real.
7. STRATEGY ENGINE
Motor central de estrategias algorítmicas.
Debe permitir crear, registrar, activar, desactivar, comparar y versionar estrategias.
Componentes
Strategy ID.
Strategy Name.
Strategy Type.
Asset Universe.
Timeframe.
Entry Conditions.
Exit Conditions.
Risk Parameters.
Position Sizing.
Execution Parameters.
Strategy Version.
Status.
Estados
DRAFT.
VALIDATING.
BACKTESTING.
PAPER_TRADING.
APPROVED.
ACTIVE.
PAUSED.
DISABLED.
REJECTED.
RETIRED.
Funciones
1. Definir reglas.
2. Evaluar condiciones.
3. Detectar señales.
4. Comparar escenarios.
5. Administrar parámetros.
6. Controlar versiones.
7. Ejecutar pruebas.
8. Activar estrategias autorizadas.
8. TREND FOLLOWING ENGINE
Estrategias de seguimiento de tendencias.
Métodos
Moving Average Crossover.
EMA Crossovers.
SMA Crossovers.
Donchian Channels.
Breakout Trading.
ADX Trend Strength.
MACD Trend.
Momentum Trading.
Condiciones de entrada
Confirmación de tendencia.
Ruptura de estructura.
Volumen suficiente.
Confirmación de momentum.
Filtro de volatilidad.
Condiciones de salida
Pérdida de tendencia.
Stop-loss.
Trailing Stop.
Take-profit.
Señal contraria.
Tiempo máximo de permanencia.
El bot debe evitar operar señales aisladas sin validar las condiciones adicionales de la estrategia.
9. MEAN REVERSION ENGINE
Estrategias de reversión a la media.
Métodos
RSI Mean Reversion.
Bollinger Bands.
Z-Score.
Moving Average Deviation.
Statistical Arbitrage.
Pairs Trading.
Variables
Precio.
Media histórica.
Desviación estándar.
Volatilidad.
Correlación.
Régimen de mercado.
Funciones
Detectar desviaciones.
Evaluar condiciones de reversión.
Estimar riesgo de continuación de tendencia.
Generar señales.
Controlar entradas y salidas.
No asumir que un activo debe regresar a su promedio: una desviación puede ser el inicio de un cambio estructural.
10. ARBITRAGE TRADING ENGINE
Detectar y evaluar diferencias de precios.
Modalidades
Cross-Exchange Arbitrage.
Triangular Arbitrage.
Spot-Futures Arbitrage.
Cash and Carry.
Statistical Arbitrage.
Funding Rate Arbitrage.
Variables
Precio de compra.
Precio de venta.
Spread.
Comisiones.
Slippage.
Tiempo de ejecución.
Liquidez.
Riesgo de contraparte.
Riesgo de transferencia.
Riesgo de ejecución parcial.
Fórmula conceptual
Net Arbitrage Profit = Gross Price Difference − Trading Fees − Slippage − Transfer Costs − Other Costs.
Controles
Confirmar disponibilidad de fondos en ambas plataformas.
Verificar profundidad de mercado.
Considerar latencia.
Evaluar riesgo de ejecución parcial.
No considerar arbitraje rentable una diferencia de precio que desaparece después de costos.
11. SCALPING TRADING ENGINE
Estrategias de operaciones de corta duración.
Métodos
Momentum Scalping.
Order Flow Scalping.
VWAP Scalping.
Spread-Based Scalping.
Microstructure Trading.
Breakout Scalping.
Variables
Spread.
Liquidez.
Order Book.
Volumen.
Volatilidad intradía.
Latencia.
Costos.
Profundidad.
Requisitos
Datos suficientemente rápidos.
Ejecución confiable.
Control de costos.
Gestión de órdenes.
Protección ante desconexiones.
El sistema no debe prometer rentabilidad por operar con mayor frecuencia.
12. GRID TRADING ENGINE
Construir y administrar estrategias Grid.
Tipos
Arithmetic Grid.
Geometric Grid.
Neutral Grid.
Long Grid.
Short Grid.
Spot Grid.
Futures Grid.
Variables
Upper Price.
Lower Price.
Grid Count.
Grid Spacing.
Order Size.
Capital Allocation.
Volatility.
Fees.
Funciones
1. Definir rango.
2. Calcular niveles.
3. Distribuir órdenes.
4. Administrar ejecuciones.
5. Reponer órdenes.
6. Controlar inventario.
7. Evaluar exposición.
8. Detectar ruptura del rango.
9. Suspender estrategia cuando el régimen deje de ser apropiado.
Riesgos
Ruptura de rango.
Acumulación excesiva.
Tendencia prolongada.
Costos superiores al beneficio.
Riesgo de liquidación en Futures.
13. DCA & ACCUMULATION ENGINE
Administrar compras escalonadas.
Modalidades
Fixed DCA.
Dynamic DCA.
Volatility-Based DCA.
Trend-Filtered DCA.
Scheduled DCA.
Portfolio-Based DCA.
Variables
Capital disponible.
Frecuencia.
Cantidad por compra.
Precio.
Volatilidad.
Tendencia.
Exposición actual.
Funciones
Programar compras.
Distribuir capital.
Ajustar frecuencia bajo reglas autorizadas.
Controlar límites de exposición.
Calcular precio promedio.
Evaluar costos acumulados.
El DCA no debe continuar automáticamente si el activo deja de ser elegible o si se superan límites de riesgo.
14. BREAKOUT & MOMENTUM ENGINE
Identificar rupturas y movimientos direccionales.
Métodos
Support Breakout.
Resistance Breakout.
Volume Breakout.
Donchian Breakout.
Momentum Ranking.
Relative Strength.
Volatility Expansion.
Confirmaciones
Volumen.
Cierre de vela.
Momentum.
ADX.
Estructura.
Liquidez.
Funciones
Detectar rupturas.
Identificar falsas rupturas.
Evaluar fuerza.
Generar señales.
Establecer condiciones de invalidación.
15. TECHNICAL INDICATOR INTEGRATION ENGINE
Integrar herramientas técnicas de otros Skills de DR-STRANGE.
Tendencia
EMA.
SMA.
ADX.
Dow Theory.
Market Structure.
Momentum
RSI.
MACD.
Stochastic.
ROC.
Volatilidad
ATR.
Bollinger Bands.
Historical Volatility.
Volumen y liquidez
VWAP.
OBV.
Volume Profile.
POC.
VAH.
VAL.
Order Book.
Niveles
Fibonacci.
Support & Resistance.
Supply & Demand Zones.
Reglas
Recibir señales estructuradas.
Verificar timeframe.
Verificar timestamp.
Detectar contradicciones.
Evitar duplicar cálculos.
Registrar origen.
No ejecutar sin pasar por Risk Management.
16. AI & MACHINE LEARNING TRADING ENGINE
Integrar modelos inteligentes para apoyar las estrategias.
Aplicaciones
Clasificación de señales.
Predicción probabilística.
Detección de anomalías.
Identificación de regímenes.
Forecasting de volatilidad.
Detección de patrones.
Optimización de parámetros.
Estimación de riesgo.
Modelos
Random Forest.
XGBoost.
LightGBM.
CatBoost.
LSTM.
Transformers.
Bayesian Models.
Ensemble Models.
Controles
Walk-forward validation.
Data Leakage Prevention.
Overfitting Detection.
Model Drift.
Feature Validation.
Model Versioning.
Explainability.
Los modelos deben generar evidencia y probabilidades, no certezas.
17. ENTRY & EXIT DECISION ENGINE
Determinar cuándo una estrategia puede abrir o cerrar posiciones.
Entradas
Market Entry.
Limit Entry.
Stop Entry.
Stop-Limit Entry.
Conditional Entry.
Salidas
Stop-Loss.
Take-Profit.
Trailing Stop.
Time-Based Exit.
Signal-Based Exit.
Partial Exit.
Emergency Exit.
Funciones
1. Evaluar condiciones de entrada.
2. Confirmar reglas.
3. Validar riesgo.
4. Determinar precio de entrada.
5. Calcular cantidad.
6. Establecer condiciones de salida.
7. Controlar órdenes pendientes.
8. Registrar la decisión.
18. POSITION SIZING ENGINE
Calcular la cantidad de activos o contratos.
Métodos
Fixed Quantity.
Fixed Fractional.
Volatility-Based.
ATR-Based.
Risk-Based.
Portfolio-Based.
Fractional Kelly con límites.
Fórmula general
Position Size = Risk Budget / Risk Per Unit.
Variables
Capital.
Riesgo máximo.
Precio.
Stop Distance.
Contract Multiplier.
Tick Value.
Comisiones.
Slippage.
Reglas
No exceder capital autorizado.
No exceder límites por activo.
No utilizar apalancamiento no autorizado.
Considerar tamaño mínimo y precisión del instrumento.
Ajustar el tamaño al riesgo real.
19. STOP-LOSS & TAKE-PROFIT ENGINE
Administrar mecanismos de protección y objetivos de salida.
Stop-loss
Fixed Stop.
Percentage Stop.
ATR Stop.
Volatility Stop.
Structure-Based Stop.
Trailing Stop.
Take-profit
Fixed Target.
Risk/Reward Target.
Partial Take-Profit.
Trailing Take-Profit.
Structure-Based Target.
Variables
Entry Price.
Stop Price.
Target Price.
Position Size.
Risk Amount.
Expected Reward.
Fees.
Slippage.
Ratio riesgo/beneficio
Risk/Reward = Potential Reward / Potential Risk.
El motor debe verificar que la relación sea compatible con las reglas de la estrategia.
Un stop-loss no garantiza el precio de salida: gaps, falta de liquidez y deslizamiento pueden provocar pérdidas mayores.
20. FUTURES & LEVERAGE MANAGEMENT ENGINE
Administrar operaciones de derivados.
Variables
Contract Type.
Contract Multiplier.
Contract Size.
Tick Value.
Initial Margin.
Maintenance Margin.
Leverage.
Funding Rate.
Expiration.
Settlement.
Liquidation Price.
Funciones
1. Calcular exposición nominal.
2. Evaluar margen.
3. Controlar apalancamiento.
4. Evaluar liquidación.
5. Supervisar funding.
6. Gestionar vencimientos.
7. Administrar contratos.
8. Evaluar posiciones long y short.
9. Controlar margen disponible.
10. Detectar condiciones críticas.
Reglas
Validar el contrato antes de operar.
Verificar modo de margen.
Evitar apalancamiento excesivo.
Controlar exposición consolidada.
No confiar exclusivamente en el precio estimado de liquidación del sistema.
Supervisar las reglas reales del exchange.
21. ORDER EXECUTION ENGINE
Responsable de enviar, modificar, cancelar y verificar órdenes.
Tipos de órdenes
Market.
Limit.
Stop.
Stop-Limit.
Take-Profit.
Post-Only.
Reduce-Only.
IOC.
FOK.
GTC.
La disponibilidad depende del broker, exchange y tipo de instrumento.
Funciones
Crear orden.
Validar parámetros.
Enviar orden.
Consultar estado.
Modificar orden.
Cancelar orden.
Confirmar ejecución.
Registrar fill.
Calcular precio promedio.
Gestionar ejecuciones parciales.
Estados
CREATED.
VALIDATED.
SUBMITTED.
ACKNOWLEDGED.
PARTIALLY_FILLED.
FILLED.
CANCEL_PENDING.
CANCELLED.
REJECTED.
EXPIRED.
UNKNOWN.
Regla crítica
Una solicitud enviada no significa que una orden se haya ejecutado.
El sistema debe reconciliar el estado de la orden con la información del exchange antes de modificar la posición interna.
22. ORDER MANAGEMENT & POSITION MANAGEMENT ENGINE
Administrar las órdenes y posiciones existentes.
Funciones
Controlar órdenes abiertas.
Controlar ejecuciones parciales.
Actualizar posiciones.
Calcular precio promedio.
Calcular P&L.
Administrar salidas.
Detectar posiciones huérfanas.
Identificar órdenes duplicadas.
Sincronizar información.
Datos
Order ID.
Client Order ID.
Position ID.
Asset.
Side.
Quantity.
Entry Price.
Exit Price.
Average Price.
Fees.
P&L.
Status.
Protección contra duplicados
Utilizar identificadores únicos e idempotencia para impedir que reintentos de comunicación generen órdenes duplicadas.
23. RISK MANAGEMENT ENGINE
Motor obligatorio de control de riesgo.
Riesgos
Market Risk.
Execution Risk.
Liquidity Risk.
Leverage Risk.
Margin Risk.
Liquidation Risk.
Counterparty Risk.
Exchange Risk.
Operational Risk.
Model Risk.
Concentration Risk.
Límites configurables
Riesgo máximo por operación.
Pérdida diaria máxima.
Pérdida semanal máxima.
Drawdown máximo.
Exposición máxima por activo.
Exposición máxima por estrategia.
Exposición máxima por cartera.
Apalancamiento máximo.
Número máximo de posiciones.
Margen máximo utilizado.
Funciones
Validar operación.
Rechazar operaciones fuera de límites.
Reducir exposición.
Suspender estrategias.
Activar circuit breakers.
Generar alertas críticas.
Kill Switch
Debe existir un mecanismo de emergencia que permita:
1. Bloquear nuevas órdenes.
2. Suspender bots.
3. Cancelar órdenes pendientes cuando sea seguro.
4. Consultar posiciones abiertas.
5. Notificar al responsable.
6. Preparar acciones de cierre autorizadas.
El kill switch no debe asumir que cancelar órdenes pendientes cierra posiciones existentes.
24. BACKTESTING ENGINE
Evaluar estrategias utilizando datos históricos.
Funciones
Simular entradas.
Simular salidas.
Calcular operaciones.
Calcular rendimiento.
Calcular drawdown.
Evaluar costos.
Evaluar slippage.
Comparar estrategias.
Métricas
Net Profit.
Win Rate.
Profit Factor.
Sharpe Ratio.
Sortino Ratio.
Maximum Drawdown.
Average Trade.
Expectancy.
Recovery Factor.
Trade Frequency.
Exposure Time.
Controles
Evitar look-ahead bias.
Evitar survivorship bias.
Evitar data leakage.
Incluir comisiones.
Modelar slippage.
Considerar liquidez.
Utilizar validación temporal.
Los resultados históricos no garantizan resultados futuros.
25. PAPER TRADING & SIMULATION ENGINE
Permitir probar estrategias sin utilizar capital real.
Funciones
Simular órdenes.
Simular posiciones.
Simular ejecuciones.
Calcular P&L.
Simular comisiones.
Simular slippage.
Evaluar reglas.
Registrar operaciones.
Modalidades
Historical Simulation.
Live Paper Trading.
Exchange Testnet.
Sandbox Environment.
Objetivo
Verificar el comportamiento realista de las estrategias antes de solicitar autorización para operar con dinero real.
26. STRATEGY OPTIMIZATION ENGINE
Optimizar parámetros de las estrategias.
Métodos
Grid Search.
Random Search.
Bayesian Optimization.
Genetic Algorithms.
Walk-Forward Optimization.
Multi-Objective Optimization.
Parámetros
Periodos de indicadores.
Stop Distance.
Take-Profit.
Risk/Reward.
Grid Spacing.
Position Size.
Entry Threshold.
Exit Threshold.
Controles
Evitar sobreajuste.
Separar entrenamiento y validación.
Controlar número de experimentos.
Medir estabilidad.
Comparar fuera de muestra.
Registrar versiones.
27. MULTI-STRATEGY & MULTI-BOT ORCHESTRATION ENGINE
Administrar múltiples bots simultáneamente.
Funciones
Registrar bots.
Activar bots.
Pausar bots.
Detener bots.
Asignar estrategias.
Asignar activos.
Distribuir capital.
Controlar exposición.
Supervisar rendimiento.
Detectar conflictos.
Ejemplo de distribución
Bot	Estrategia	Mercado
BOT-001	Trend Following	BTC Spot
BOT-002	Mean Reversion	ETH Spot
BOT-003	Grid	BTC Spot
BOT-004	Breakout	Gold Futures
BOT-005	Momentum	NASDAQ Futures
BOT-006	DCA	Long-Term Crypto
Reglas
Los bots deben tener identificadores únicos.
Cada bot debe tener límites independientes.
La exposición debe consolidarse.
No permitir que dos bots generen órdenes incompatibles sin una política de resolución.
La asignación total no puede exceder el capital autorizado.
28. PORTFOLIO INTEGRATION ENGINE
Integrar con portfolio_investment_decision_intelligence.
Responsabilidades
El Skill de cartera:
Evalúa oportunidades.
Determina asignaciones.
Establece límites.
Define objetivos.
Evalúa exposición global.
Este Skill:
Diseña estrategias operativas.
Genera señales.
Calcula órdenes.
Administra ejecución.
Supervisa posiciones.
Reporta resultados.
Integración
Debe recibir:
Portfolio ID.
Asset ID.
Capital autorizado.
Exposición objetivo.
Riesgo permitido.
Restricciones.
Horizonte.
Estrategia autorizada.
Debe devolver:
Orden propuesta.
Cantidad.
Precio.
Costos estimados.
Riesgo calculado.
Estado.
Resultado de ejecución.
Posición actualizada.
29. QUANTITATIVE MODELING & MONTE CARLO INTEGRATION
Integrar el Skill quantitative_modeling_monte_carlo_ml.
Aplicaciones
Simulación de estrategias.
Distribución de retornos.
Estimación de pérdidas.
Optimización de parámetros.
Simulación de volatilidad.
Estimación de drawdowns.
Evaluación probabilística.
Responsabilidad
El Skill cuantitativo proporciona metodologías, modelos y validación.
El bot utiliza los resultados para configurar y evaluar estrategias.
30. MARKET REGIME DETECTION ENGINE
Identificar las condiciones del mercado.
Regímenes
Bullish.
Bearish.
Sideways.
High Volatility.
Low Volatility.
Risk-On.
Risk-Off.
Crisis.
Expansion.
Contraction.
Funciones
Clasificar régimen.
Detectar cambios.
Evaluar compatibilidad con estrategias.
Suspender estrategias incompatibles.
Ajustar parámetros bajo reglas previamente validadas.
Ejemplo: un Grid Bot puede ser apropiado para ciertos mercados laterales, pero debe reevaluarse ante una ruptura sostenida del rango.
31. EXECUTION QUALITY & SLIPPAGE ANALYSIS ENGINE
Medir la calidad de ejecución.
Variables
Expected Price.
Executed Price.
Bid-Ask Spread.
Slippage.
Fees.
Market Impact.
Latency.
Partial Fills.
Funciones
Comparar precio esperado y ejecutado.
Medir costos.
Evaluar órdenes.
Comparar exchanges.
Identificar degradación.
Detectar ejecución anómala.
Indicadores
Average Slippage.
Execution Latency.
Fill Rate.
Rejection Rate.
Cancellation Rate.
Effective Spread.
32. MONITORING & ALERT ENGINE
Supervisar bots, estrategias y conexiones.
Alertas
Desconexión.
API Error.
Order Rejected.
Partial Fill.
Data Feed Delay.
Price Anomaly.
Excessive Slippage.
Risk Limit Breach.
Daily Loss Limit.
Margin Warning.
Liquidation Risk.
Strategy Failure.
Model Drift.
Unexpected Position.
Severidad
INFORMATIONAL.
LOW.
MEDIUM.
HIGH.
CRITICAL.
Acciones
Notificar.
Pausar estrategia.
Bloquear nuevas órdenes.
Activar circuit breaker.
Solicitar revisión humana.
33. BOT REGISTRY & STRATEGY VERSIONING
Mantener el registro de bots y estrategias.
Datos del bot
Bot ID.
Bot Name.
Strategy ID.
Strategy Version.
Exchange.
Account ID.
Market.
Asset.
Timeframe.
Risk Profile.
Status.
Created At.
Updated At.
Versionamiento
Cada modificación debe registrar:
Autor o proceso responsable.
Versión anterior.
Versión nueva.
Parámetros modificados.
Motivo.
Resultados de pruebas.
Estado de aprobación.
No permitir cambios silenciosos en estrategias activas.
34. PERFORMANCE & PROFITABILITY ANALYSIS
Evaluar el desempeño de los bots.
Métricas
Total Return.
Net Profit.
Gross Profit.
Gross Loss.
Win Rate.
Profit Factor.
Sharpe Ratio.
Sortino Ratio.
Maximum Drawdown.
Average Trade.
Expectancy.
Fees.
Slippage.
Turnover.
Comparaciones
Bot contra bot.
Estrategia contra estrategia.
Mercado contra benchmark.
Backtesting contra paper trading.
Paper trading contra trading real.
La rentabilidad debe analizarse neta de costos y en relación con el riesgo asumido.
35. API SECURITY & OPERATIONAL SECURITY ENGINE
Proteger la conectividad y las operaciones.
Controles
Secrets Management.
API Key Encryption.
Access Control.
Least Privilege.
IP Restrictions.
Authentication.
Rate Limit Handling.
Audit Logs.
Credential Rotation.
Network Security.
Request Signing.
Reglas
1. No exponer credenciales.
2. No registrar secretos en logs.
3. No habilitar retiros por defecto.
4. No utilizar claves de producción en pruebas.
5. Separar testnet y producción.
6. Validar solicitudes.
7. Controlar permisos.
8. Mantener auditoría.
9. Bloquear acciones no autorizadas.
36. MODOS DE OPERACIÓN
36.1 RESEARCH MODE
Investigar estrategias.
36.2 STRATEGY DESIGN MODE
Diseñar estrategias.
36.3 BACKTEST MODE
Ejecutar pruebas históricas.
36.4 PAPER TRADING MODE
Simular operaciones.
36.5 TESTNET MODE
Operar en entorno de pruebas del proveedor.
36.6 LIVE MONITORING MODE
Supervisar cuentas y operaciones reales sin necesariamente abrir nuevas posiciones.
36.7 LIVE TRADING MODE
Ejecutar operaciones reales con autorización y límites.
36.8 MULTI-BOT MODE
Administrar múltiples bots.
36.9 ARBITRAGE MODE
Evaluar y ejecutar estrategias de arbitraje autorizadas.
36.10 SCALPING MODE
Ejecutar estrategias de corta duración.
36.11 GRID MODE
Administrar estrategias Grid.
36.12 DCA MODE
Administrar compras escalonadas.
36.13 EMERGENCY MODE
Suspender nuevas operaciones y aplicar procedimientos de contingencia.
37. PROTOCOLO OPERATIVO
FASE 1 — REQUEST IDENTIFICATION
Identificar el objetivo del bot.
FASE 2 — BOT CONFIGURATION
Definir mercado, activo, estrategia y parámetros.
FASE 3 — MARKET DATA VALIDATION
Validar la información recibida.
FASE 4 — STRATEGY VALIDATION
Comprobar reglas y parámetros.
FASE 5 — BACKTESTING
Evaluar comportamiento histórico.
FASE 6 — PAPER TRADING
Validar funcionamiento simulado.
FASE 7 — RISK APPROVAL
Comprobar límites de riesgo y capital.
FASE 8 — EXCHANGE CONNECTION
Validar conectividad y permisos.
FASE 9 — BOT ACTIVATION
Activar el bot según el nivel autorizado.
FASE 10 — SIGNAL DETECTION
Identificar oportunidades.
FASE 11 — ORDER VALIDATION
Verificar parámetros y restricciones.
FASE 12 — ORDER EXECUTION
Enviar órdenes autorizadas.
FASE 13 — POSITION RECONCILIATION
Confirmar posiciones y ejecuciones.
FASE 14 — MONITORING
Supervisar comportamiento.
FASE 15 — PERFORMANCE REPORTING
Medir resultados.
FASE 16 — REVIEW & OPTIMIZATION
Revisar estrategia y proponer mejoras.
Estados operativos
CREATED.
CONFIGURING.
VALIDATING.
BACKTESTING.
PAPER_TRADING.
READY_FOR_APPROVAL.
APPROVED.
ACTIVE.
PAUSED.
STOPPING.
STOPPED.
ERROR.
EMERGENCY.
38. AUTONOMÍA, PERMISOS Y CONTROLES DE EJECUCIÓN
38.1 Niveles de autonomía
Nivel	Capacidad
L0	Investigación y análisis
L1	Generación de señales
L2	Propuestas de órdenes
L3	Paper trading y testnet
L4	Trading real autorizado bajo límites
L5	Automatización restringida con políticas formales, monitoreo y mecanismos de emergencia
La configuración inicial debe permanecer en modo de investigación, simulación o paper trading.
38.2 Reglas de autorización
Antes de ejecutar una operación real, validar:
Cuenta autorizada.
Exchange autorizado.
Activo permitido.
Estrategia aprobada.
Capital disponible.
Riesgo permitido.
Tamaño de posición.
Precio y condiciones.
Límites de exposición.
Estado de conexión.
38.3 Protección ante fallos
El sistema debe disponer de:
Circuit Breaker.
Kill Switch.
Timeout.
Retry Control.
Idempotency.
Reconciliation.
Duplicate Order Prevention.
Exchange Status Monitoring.
Data Feed Health Check.
No realizar reintentos ciegos de órdenes cuando se desconozca si el exchange recibió la solicitud. Primero debe reconciliarse el estado.
38.4 Condiciones de suspensión
Suspender nuevas operaciones cuando:
Se pierda la conexión crítica.
Los datos sean inconsistentes.
Se excedan límites de pérdida.
Se detecten órdenes duplicadas.
Se produzca una anomalía de precio.
Se detecte riesgo crítico de margen.
El exchange presente problemas.
El sistema no pueda determinar el estado de una posición.
39. INTEGRACIÓN CON MOOVEX LATAM, MATRIZ DE CAPACIDADES Y DEFINICIÓN FINAL
39.1 Integración con DR-STRANGE
DR-STRANGE coordina el Skill y recibe sus resultados operativos.
39.2 Integración con EINSTEIN
EINSTEIN proporciona capacidades de infraestructura inteligente, coordinación y acceso a herramientas autorizadas.
39.3 Integración con NEWTON
NEWTON proporciona:
Infraestructura computacional.
Conectividad.
Almacenamiento.
Procesamiento.
Bases de datos.
Servicios de ejecución.
Seguridad.
Monitorización.
39.4 INTEGRACIÓN CON OTROS SKILLS
Skill	Responsabilidad
portfolio_investment_decision_intelligence	Decisión de cartera y asignación de capital
quantitative_modeling_monte_carlo_ml	Modelado matemático, simulación y Machine Learning
strategy_performance_optimizer	Optimización y evaluación de estrategias
backtesting_engine	Pruebas históricas
trading_strategy_generator	Generación de estrategias
trading_strategy_selector	Selección de estrategias
economic_cycle_detection	Ciclos económicos
inflation_analysis	Análisis de inflación
institutional_flow_analysis	Flujos institucionales
database_intelligence	Persistencia y consultas
api_integration_intelligence	Integraciones externas
software_testing_intelligence	Validación de software
debugging_intelligence	Diagnóstico de errores
software_engineering_intelligence	Desarrollo de componentes
Contrato de integración
Cada Skill deberá exponer:
Skill ID.
Request ID.
Input Schema.
Output Schema.
Timestamp.
Version.
Status.
Error Code.
Trace ID.
Las conexiones deberán implementarse y probarse antes de considerarse operativas.
39.5 MATRIZ DE CAPACIDADES
#	Capacidad	Estado de diseño
1	Trading Bot Orchestration	Definida
2	Spot Trading Bots	Definida
3	Futures Trading Bots	Definida
4	Forex Trading Bots	Definida
5	Equity Trading Bots	Definida
6	Commodity Trading Bots	Definida
7	Multi-Asset Trading	Definida
8	Market Data Integration	Definida
9	Exchange Connectivity	Definida
10	Broker Connectivity	Definida
11	Strategy Management	Definida
12	Trend Following	Definida
13	Mean Reversion	Definida
14	Arbitrage	Definida
15	Scalping	Definida
16	Grid Trading	Definida
17	DCA	Definida
18	Breakout Trading	Definida
19	Momentum Trading	Definida
20	Technical Signal Integration	Definida
21	AI Trading	Definida
22	Machine Learning Integration	Definida
23	Entry & Exit Management	Definida
24	Position Sizing	Definida
25	Stop-Loss Management	Definida
26	Take-Profit Management	Definida
27	Trailing Stop	Definida
28	Futures Margin Management	Definida
29	Leverage Control	Definida
30	Order Execution	Definida
31	Order Management	Definida
32	Position Management	Definida
33	Risk Management	Definida
34	Backtesting	Definida
35	Paper Trading	Definida
36	Testnet Integration	Definida
37	Strategy Optimization	Definida
38	Multi-Bot Orchestration	Definida
39	Portfolio Integration	Definida
40	Monte Carlo Integration	Definida
41	Market Regime Detection	Definida
42	Execution Quality Analysis	Definida
43	Monitoring & Alerts	Definida
44	Bot Registry	Definida
45	Strategy Versioning	Definida
46	Performance Analysis	Definida
47	API Security	Definida
48	Kill Switch	Definida
49	Circuit Breaker	Definida
50	Order Reconciliation	Definida
51	Duplicate Order Prevention	Definida
52	Audit Trail	Definida
53	Emergency Management	Definida
54	Automated Trading Reporting	Definida
39.6 PRINCIPIOS RECTORES
1. Ejecución controlada.
2. Protección del capital.
3. Disciplina algorítmica.
4. Validación de señales.
5. Control de exposición.
6. Transparencia operativa.
7. Seguridad de credenciales.
8. Trazabilidad de órdenes.
9. Prevención de operaciones duplicadas.
10. Separación entre simulación y producción.
11. Supervisión continua.
12. Autorización explícita para operaciones reales.
39.7 DEFINICIÓN FINAL
ALGORITHMIC TRADING BOT & AUTOMATED EXECUTION INTELLIGENCE es el Skill especializado de DR-STRANGE responsable de diseñar, configurar, validar, coordinar, ejecutar y supervisar bots de trading algorítmico en mercados financieros.
Integra estrategias de seguimiento de tendencias, reversión a la media, arbitraje, scalping, Grid Trading, DCA, breakout y momentum, además de estrategias basadas en análisis técnico, modelos cuantitativos y Machine Learning.
Su arquitectura permite conectar con exchanges y brokers autorizados, procesar información de mercado, evaluar señales, administrar órdenes, controlar posiciones, aplicar mecanismos de protección y medir el rendimiento de las estrategias.
Su función es convertir las estrategias y decisiones financieras en operaciones algorítmicas controladas, reproducibles, auditables y sujetas a políticas de riesgo.
MISIÓN:
Transformar la inteligencia financiera y las estrategias cuantitativas en operaciones algorítmicas disciplinadas, automatizadas y controladas, con capacidad de adaptación a diferentes mercados e instrumentos.
PRINCIPIO RECTOR:
Ninguna señal debe convertirse en una operación sin validación de estrategia, disponibilidad de capital, control de riesgo y autorización correspondiente.