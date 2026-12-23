SPOT & FUTURES PORTFOLIO INVESTMENT DECISION INTELLIGENCE
PORTFOLIO INVESTMENT DECISION INTELLIGENCE
IDENTIFICACIÓN DEL SKILL
Campo	Definición
IDENTIFICADOR TÉCNICO	portfolio_investment_decision_intelligence
NOMBRE	Portfolio Investment Decision Intelligence
VERSIÓN	1
ESTADO	Diseño técnico para implementación
TIPO	Skill especializado de decisión financiera y gestión de carteras
CATEGORÍA	Premium
ECOSISTEMA	MOOVEX LATAM
CEREBRO COORDINADOR	DR-STRANGE
MOTOR DE RAZONAMIENTO	Inteligencia financiera, cuantitativa, macroeconómica, probabilística y estratégica
INFRAESTRUCTURA	NEWTON
ESPECIALIDAD	Decisión de inversión, gestión de carteras Spot y Futures, asignación de capital, selección de activos, exposición, cobertura y optimización de riesgo-retorno
FECHA DE DISEÑO	22/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema especializado de inteligencia financiera encargado de analizar, evaluar, seleccionar, priorizar y generar decisiones de inversión para carteras diversificadas de activos financieros y materias primas, mediante dos motores independientes: Spot Portfolio Decision Engine y Futures Portfolio Decision Engine.
El Skill debe integrar información de mercados globales, análisis técnico, análisis fundamental, indicadores macroeconómicos, liquidez, flujos institucionales, volatilidad, correlaciones, modelos cuantitativos, simulaciones probabilísticas y Machine Learning.
Su función principal consiste en determinar cómo debe distribuirse el capital disponible, qué activos representan oportunidades potenciales, qué posiciones deben mantenerse, cuáles deben reducirse y qué exposiciones deben evitarse o cubrirse.
Debe considerar tanto oportunidades de inversión como riesgos de mercado, riesgo de concentración, riesgo cambiario, riesgo de liquidez, riesgo de contraparte, riesgo de apalancamiento y riesgo sistémico.
Objetivos estratégicos
1. Construir decisiones de inversión para carteras Spot.
2. Construir decisiones de inversión para carteras Futures.
3. Analizar múltiples clases de activos.
4. Determinar la distribución óptima del capital.
5. Evaluar oportunidades de compra, mantenimiento, reducción y salida.
6. Analizar oportunidades long y short en futuros.
7. Evaluar el contexto FIAT y monetario global.
8. Analizar acciones, índices, materias primas, metales y criptomonedas.
9. Integrar los Skills de análisis técnico de DR-STRANGE.
10. Incorporar análisis fundamental y macroeconómico.
11. Medir riesgo y rendimiento esperado.
12. Optimizar exposición y diversificación.
13. Identificar oportunidades de cobertura.
14. Evaluar liquidez, costos y condiciones de ejecución.
15. Generar decisiones justificadas, trazables y reproducibles.
16. Supervisar las carteras y revisar las decisiones cuando cambien las condiciones del mercado.
Principio fundamental
El Skill no debe elegir activos únicamente porque tengan una señal alcista o bajista.
Debe determinar si la oportunidad es adecuada para el tipo de cartera, horizonte, capital disponible, perfil de riesgo, condiciones de mercado y restricciones de inversión.
2. UNIVERSO DE APLICACIÓN
El Skill debe analizar mercados financieros y activos de diferentes categorías.
2.1 FIAT Y MERCADO MONETARIO
Monedas fiduciarias y variables relacionadas con el sistema monetario internacional.
Categoría	Instrumentos y referencias
USD	Dólar estadounidense
EUR	Euro
GBP	Libra esterlina
JPY	Yen japonés
CHF	Franco suizo
CNY	Yuan chino
CAD	Dólar canadiense
AUD	Dólar australiano
MXN	Peso mexicano
DXY	Índice del dólar
Tipos de interés	Tasas de bancos centrales
Bonos soberanos	Deuda pública y rendimientos
Liquidez monetaria	Agregados monetarios y condiciones financieras
Debe distinguir entre una moneda FIAT, un par de divisas, un índice monetario y un instrumento negociable.
2.2 COMMODITIES
Categoría	Activos
Energía	WTI, Brent, Natural Gas
Agricultura	Wheat, Corn, Soybeans
Industriales	Copper, Aluminum, Nickel, Zinc
Metales preciosos	Gold, Silver, Platinum, Palladium
Otros	Productos agrícolas y materias primas negociadas
2.3 METALES PRECIOSOS
Especialización en:
GOLD.
SILVER.
PLATINUM.
PALLADIUM.
Referencias de análisis:
XAU/USD.
XAG/USD.
XPT/USD.
XPD/USD.
Debe evaluar su relación con el dólar, tasas reales, inflación, demanda industrial, compras de bancos centrales y condiciones macroeconómicas.
2.4 ACCIONES
Mercados bursátiles internacionales:
NYSE.
NASDAQ.
AMEX.
Mercados europeos.
Mercados asiáticos.
Mercados latinoamericanos.
Sectores:
Tecnología.
Inteligencia artificial.
Semiconductores.
Finanzas.
Energía.
Salud.
Consumo.
Industria.
Telecomunicaciones.
Minería.
Infraestructura.
Debe analizar acciones individuales y ETFs cuando exista información disponible.
2.5 ÍNDICES BURSÁTILES
S&P 500.
NASDAQ 100.
Dow Jones.
Russell 2000.
DAX.
FTSE 100.
Nikkei 225.
Euro Stoxx 50.
MSCI World.
2.6 CRIPTOMONEDAS
Bitcoin.
Ethereum.
Altcoins.
Stablecoins.
Tokens de infraestructura.
Tokens de interoperabilidad.
Tokens DeFi.
Tokens de inteligencia artificial.
Tokens relacionados con activos reales.
Variables específicas
Market Capitalization.
Circulating Supply.
Total Supply.
Fully Diluted Valuation.
Exchange Reserves.
Open Interest.
Funding Rate.
Liquidations.
Spot Volume.
Futures Volume.
On-chain Metrics.
Bitcoin Dominance.
Stablecoin Supply.
2.7 OTROS INSTRUMENTOS
ETFs.
ETNs.
REITs.
Bonos.
Fondos monetarios.
Instrumentos de renta fija.
Derivados.
Contratos perpetuos.
Futuros con vencimiento.
Instrumentos de cobertura.
El Skill debe identificar las características legales y contractuales de cada instrumento antes de considerarlo elegible.
3. ARQUITECTURA GENERAL DEL MOTOR
El Skill estará organizado en motores independientes y coordinados.
3.1 Spot Portfolio Decision Engine
Responsable de analizar y construir decisiones para inversiones al contado.
3.2 Futures Portfolio Decision Engine
Responsable de analizar y construir decisiones para instrumentos derivados y contratos de futuros.
3.3 Asset Classification Engine
Clasifica activos por clase, sector, mercado, moneda, instrumento y características de riesgo.
3.4 Global Market Intelligence Engine
Analiza el contexto de mercados internacionales.
3.5 Capital Allocation Engine
Distribuye el capital disponible entre activos y categorías.
3.6 Portfolio Optimization Engine
Optimiza las carteras conforme a objetivos y restricciones.
3.7 Risk Management Engine
Evalúa exposición, pérdidas potenciales, correlaciones, drawdowns, volatilidad y riesgo agregado.
3.8 Technical Signal Integration Engine
Recibe y consolida señales técnicas generadas por otros Skills.
3.9 Fundamental & Macro Intelligence Engine
Integra análisis fundamental y variables macroeconómicas.
3.10 Portfolio Monitoring Engine
Supervisa las carteras y detecta cambios que requieren reevaluación.
3.11 Decision Scoring Engine
Compara oportunidades y asigna puntuaciones bajo criterios definidos.
3.12 Decision Validation Engine
Comprueba que cada decisión cumpla las restricciones financieras y metodológicas.
3.13 Reporting & Audit Engine
Genera informes, registra decisiones y mantiene trazabilidad.
Flujo general
MARKET DATA → ASSET CLASSIFICATION → MARKET ANALYSIS → TECHNICAL/FUNDAMENTAL INTEGRATION → QUANTITATIVE MODELING → RISK EVALUATION → CAPITAL ALLOCATION → PORTFOLIO DECISION → VALIDATION → REPORTING.
4. CLASIFICACIÓN DE CARTERAS
El Skill debe reconocer diferentes tipos de carteras.
4.1 SPOT PORTFOLIO
Cartera compuesta por activos adquiridos al contado.
Objetivos:
Preservación de capital.
Acumulación.
Crecimiento patrimonial.
Diversificación.
Generación de rendimiento.
Protección frente a inflación.
Exposición estratégica a diferentes mercados.
4.2 FUTURES PORTFOLIO
Cartera compuesta por contratos derivados.
Objetivos:
Exposición direccional.
Cobertura.
Gestión de riesgo.
Aprovechamiento de movimientos de mercado.
Diversificación de estrategias.
Gestión de exposición long/short.
4.3 CASH & FIAT RESERVE
Reserva de capital líquido disponible para oportunidades, obligaciones y protección.
4.4 HEDGING PORTFOLIO
Exposiciones destinadas a reducir riesgos de otras posiciones.
4.5 STRATEGIC PORTFOLIO
Cartera de asignaciones de mayor horizonte temporal.
4.6 TACTICAL PORTFOLIO
Cartera de decisiones sujetas a condiciones de mercado y oportunidades de menor horizonte.
El sistema debe poder analizar estas carteras por separado y también de forma consolidada.
5. ASSET CLASSIFICATION & ELIGIBILITY ENGINE
Clasificar cada activo antes de incorporarlo a una cartera.
Datos obligatorios
Asset ID.
Symbol.
Name.
Asset Class.
Subclass.
Market.
Currency.
Instrument Type.
Trading Venue.
Contract Type.
Liquidity Classification.
Risk Classification.
Trading Status.
Data Source.
Clasificaciones de elegibilidad
Estado	Significado
ELIGIBLE	Puede evaluarse para inclusión
WATCHLIST	Requiere seguimiento
RESTRICTED	Presenta restricciones
HIGH_RISK	Riesgo elevado
INSUFFICIENT_DATA	Datos insuficientes
INELIGIBLE	No cumple requisitos
Reglas
1. No incorporar activos sin identificación.
2. No confundir un activo Spot con un contrato derivado.
3. Verificar la moneda de cotización.
4. Verificar liquidez.
5. Verificar disponibilidad de datos.
6. Identificar el mercado y sus horarios.
7. Considerar riesgos regulatorios y de contraparte.
8. Evitar duplicaciones de exposición económica.
6. GLOBAL MARKET INTELLIGENCE ENGINE
Evaluar las condiciones generales del mercado.
Variables
Tendencia de índices globales.
Volatilidad.
Liquidez.
Tipos de interés.
Inflación.
Política monetaria.
Fortaleza del dólar.
Rendimientos de bonos.
Crédito.
Riesgo geopolítico.
Condiciones de crecimiento económico.
Flujos institucionales.
Índices de referencia
DXY.
VIX.
MOVE.
S&P 500.
NASDAQ 100.
MSCI World.
US Treasury Yields.
Gold.
WTI.
Bitcoin.
Función
Identificar el entorno general y determinar si las condiciones favorecen una mayor exposición al riesgo, una posición defensiva o una reducción de exposición.
No interpretar un indicador aislado como representación suficiente del mercado global.
7. FIAT, MONEDAS Y LIQUIDEZ MONETARIA
Analizar el poder adquisitivo, las condiciones monetarias y los riesgos cambiarios.
Capacidades
1. Análisis de monedas.
2. Comparación de divisas.
3. Análisis de DXY.
4. Seguimiento de tasas de interés.
5. Análisis de tipos reales.
6. Análisis de inflación.
7. Evaluación de liquidez global.
8. Seguimiento de bancos centrales.
9. Riesgo cambiario de carteras.
10. Evaluación de reservas FIAT.
Variables
CPI.
PCE.
PPI.
Federal Funds Rate.
ECB Rates.
BOJ Rates.
Treasury Yields.
Real Yields.
M2.
Credit Conditions.
Currency Strength.
Resultado
Determinar cómo las condiciones monetarias pueden afectar la valoración y el riesgo de los activos.
8. COMMODITIES & PRECIOUS METALS INTELLIGENCE
Analizar materias primas y metales mediante factores específicos.
Oro
Tasas reales.
DXY.
Inflación.
Compras de bancos centrales.
Demanda de refugio.
Flujos de ETFs.
Posicionamiento.
Volatilidad.
Plata
Relación Gold/Silver.
Demanda industrial.
Demanda de inversión.
Producción minera.
Inventarios.
Condiciones de manufactura.
Petróleo
Oferta.
Demanda.
Inventarios.
Producción.
Capacidad de refinación.
Geopolítica.
Curva de futuros.
Backwardation.
Contango.
Cobre
Demanda industrial.
Actividad económica.
Inventarios.
Producción minera.
Infraestructura.
Transición energética.
Resultado
Establecer una evaluación específica para cada materia prima, evitando utilizar los mismos factores de valoración para todos los commodities.
9. EQUITY & STOCK MARKET INTELLIGENCE
Analizar acciones individuales, índices y sectores.
Análisis fundamental
Revenue.
Earnings.
EPS.
EBITDA.
Free Cash Flow.
Debt.
Cash Position.
ROE.
ROIC.
Gross Margin.
Operating Margin.
P/E.
Forward P/E.
PEG.
EV/EBITDA.
Price-to-Sales.
Análisis sectorial
Crecimiento del sector.
Competencia.
Ciclo económico.
Ventajas competitivas.
Regulación.
Exposición a tasas.
Sensibilidad macroeconómica.
Funciones
1. Comparar empresas.
2. Evaluar valoraciones.
3. Identificar riesgos fundamentales.
4. Analizar crecimiento.
5. Evaluar calidad financiera.
6. Comparar empresas del mismo sector.
7. Determinar elegibilidad para Spot.
10. CRYPTO MARKET INTELLIGENCE
Analizar el mercado de criptomonedas.
Variables
Market Cap.
Dominance.
Trading Volume.
Open Interest.
Funding Rate.
Liquidations.
Exchange Flows.
Exchange Reserves.
Stablecoin Flows.
On-chain Activity.
Network Fees.
Active Addresses.
Realized Cap.
Long-Term Holder Supply.
Short-Term Holder Supply.
Funciones
Identificar rotaciones de capital.
Evaluar dominancia de Bitcoin.
Detectar condiciones de sobreapalancamiento.
Analizar acumulación y distribución.
Identificar divergencias entre mercado Spot y Futures.
Evaluar concentración.
Comparar activos por liquidez y riesgo.
11. TECHNICAL ANALYSIS INTEGRATION ENGINE
Integrar los Skills de análisis técnico existentes en DR-STRANGE.
Este motor no debe duplicar todos los cálculos técnicos. Debe recibir, validar, interpretar y consolidar sus resultados.
Familias de análisis
Tendencia
Dow Theory.
Market Structure.
Higher Highs / Higher Lows.
Lower Highs / Lower Lows.
EMA.
SMA.
ADX.
Momentum
RSI.
MACD.
Stochastic.
ROC.
Momentum.
Volatilidad
Bollinger Bands.
ATR.
Historical Volatility.
Implied Volatility.
Niveles y estructura
Fibonacci Retracement.
Fibonacci Extension.
Support & Resistance.
Volume Profile.
POC.
VAH.
VAL.
Patrones y comportamiento
Divergences.
Candlestick Patterns.
Chart Patterns.
Elliott Wave, cuando exista una metodología definida.
Breakouts.
Failed Breakouts.
Liquidez y volumen
Volume Analysis.
VWAP.
OBV.
Liquidity Zones.
Order Book Analysis.
Reglas de integración
1. Identificar el Skill que produjo la señal.
2. Conservar su timestamp.
3. Identificar el timeframe.
4. Verificar la fuente de datos.
5. Validar la consistencia del resultado.
6. Detectar señales contradictorias.
7. No duplicar indicadores.
8. No convertir una señal técnica en una orden automática.
12. SPOT PORTFOLIO DECISION ENGINE
Motor independiente para tomar decisiones sobre carteras de inversión Spot.
Decisiones disponibles
BUY.
ACCUMULATE.
HOLD.
REDUCE.
SELL.
REBALANCE.
WATCHLIST.
AVOID.
Funciones
1. Evaluar activos.
2. Seleccionar oportunidades.
3. Analizar posiciones actuales.
4. Determinar exposición.
5. Calcular ponderaciones.
6. Identificar concentración.
7. Evaluar correlaciones.
8. Analizar costos de adquisición.
9. Determinar necesidades de liquidez.
10. Evaluar oportunidades de rotación.
11. Analizar compras escalonadas.
12. Establecer condiciones de revisión.
Estrategias Spot
Buy and Hold.
Dollar Cost Averaging.
Value Investing.
Growth Investing.
Momentum Investing.
Quality Investing.
Dividend Investing.
Sector Rotation.
Tactical Allocation.
Strategic Allocation.
Reglas
No asumir que una caída de precio representa una oportunidad.
Evaluar deterioro fundamental.
Evaluar horizonte de inversión.
Considerar liquidez.
Evitar concentración excesiva.
Evaluar el costo de oportunidad.
Distinguir pérdida no realizada y pérdida realizada.
13. FUTURES PORTFOLIO DECISION ENGINE
Motor independiente para carteras de futuros y derivados.
Decisiones disponibles
OPEN_LONG.
OPEN_SHORT.
HOLD_LONG.
HOLD_SHORT.
REDUCE_LONG.
REDUCE_SHORT.
CLOSE_LONG.
CLOSE_SHORT.
HEDGE.
NO_TRADE.
Instrumentos
Futures.
Perpetual Futures.
Equity Index Futures.
Commodity Futures.
Currency Futures.
Metal Futures.
Crypto Futures.
Interest Rate Futures.
Variables fundamentales
Contract Size.
Contract Multiplier.
Tick Size.
Tick Value.
Expiration Date.
Settlement Type.
Initial Margin.
Maintenance Margin.
Leverage.
Funding Rate.
Open Interest.
Basis.
Spread.
Liquidity.
Contract Volume.
Funciones
1. Analizar oportunidades long y short.
2. Evaluar contratos.
3. Calcular exposición nominal.
4. Calcular margen requerido.
5. Evaluar apalancamiento.
6. Estimar pérdidas potenciales.
7. Evaluar liquidación.
8. Analizar funding.
9. Evaluar vencimientos.
10. Identificar riesgos de rollover.
11. Analizar cobertura.
12. Evaluar relación entre Spot y Futures.
Reglas obligatorias
No confundir capital invertido con exposición nominal.
No asumir que el apalancamiento multiplica únicamente el beneficio.
Considerar margen inicial y mantenimiento.
Considerar costos de transacción.
Considerar funding en contratos perpetuos.
Considerar basis y convergencia.
Considerar gaps y slippage.
Evaluar el precio de liquidación cuando sea calculable.
Rechazar posiciones que superen los límites de riesgo.
14. CAPITAL ALLOCATION ENGINE
Distribuir el capital disponible entre clases de activos.
Categorías
FIAT.
CASH RESERVE.
EQUITIES.
INDICES.
GOLD.
SILVER.
COMMODITIES.
CRYPTOCURRENCIES.
FIXED INCOME.
OTHER ELIGIBLE ASSETS.
Funciones
Determinar capital disponible.
Establecer ponderaciones.
Comparar oportunidades.
Evaluar restricciones.
Controlar concentración.
Evaluar liquidez.
Calcular exposición agregada.
Mantener reservas.
Modelo de asignación
Sea:
C = capital total.
wi = ponderación del activo i.
Ai = asignación monetaria al activo i.
Entonces:
Ai = C × wi
Restricción:
Σ wi = 1
Sujeto a:
Límites por activo.
Límites por categoría.
Límites sectoriales.
Restricciones de liquidez.
Restricciones de riesgo.
Capital mínimo de reserva.
La asignación debe considerar también activos no invertidos y obligaciones pendientes.
15. SPOT VS FUTURES ALLOCATION ENGINE
Determinar qué proporción de la exposición financiera debe estar en Spot, Futures y reservas.
Variables
Capital disponible.
Horizonte.
Perfil de riesgo.
Volatilidad.
Liquidez.
Convicción.
Riesgo agregado.
Condiciones macroeconómicas.
Exposición existente.
Funciones
1. Comparar oportunidades Spot y Futures.
2. Evitar duplicación de exposición.
3. Identificar cuándo un derivado puede ser útil como cobertura.
4. Evaluar el costo de mantener posiciones.
5. Determinar límites de capital.
6. Comparar riesgos y beneficios potenciales.
Restricción fundamental
El capital asignado a margen de futuros no debe confundirse con el valor nominal de los contratos.
La cartera consolidada debe calcular su exposición económica real.
16. DECISION SCORING ENGINE
Crear un sistema de puntuación para comparar activos y oportunidades.
Factores
Factor	Descripción
Technical Score	Calidad de señal técnica
Fundamental Score	Calidad fundamental
Macro Score	Contexto macroeconómico
Quantitative Score	Evidencia cuantitativa
Liquidity Score	Calidad de liquidez
Risk Score	Riesgo de la oportunidad
Volatility Score	Condiciones de volatilidad
Correlation Score	Efecto en cartera
Valuation Score	Valoración
Sentiment Score	Sentimiento de mercado
Ponderación
El modelo debe permitir ponderaciones configurables por clase de activo y tipo de cartera.
Ejemplo conceptual:
Decision Score = Σ (Factor Score × Factor Weight)
Con:
Σ Factor Weights = 1
El riesgo debe conservar una evaluación independiente: una puntuación de oportunidad elevada no debe anular una restricción de riesgo.
Clasificación
EXCELLENT.
FAVORABLE.
NEUTRAL.
WEAK.
UNFAVORABLE.
REJECTED.
Los umbrales deben definirse, validarse y versionarse.
17. PORTFOLIO OPTIMIZATION ENGINE
Optimizar la composición de las carteras.
Métodos
Mean-Variance Optimization.
Minimum Variance.
Maximum Sharpe.
Risk Parity.
Equal Weight.
Black-Litterman.
Hierarchical Risk Parity.
CVaR Optimization.
Robust Portfolio Optimization.
Constraints-Based Optimization.
Objetivos
Maximizar rendimiento esperado.
Minimizar volatilidad.
Minimizar pérdidas extremas.
Optimizar diversificación.
Reducir concentración.
Controlar exposición.
Fórmula de varianza
σ²p = wᵀΣw
Función de optimización
Minimizar:
wᵀΣw
Sujeto a:
Σwi = 1.
Límites mínimos y máximos.
Restricciones por categoría.
Restricciones de liquidez.
Restricciones de riesgo.
Consideraciones
Las estimaciones de rendimiento y covarianza pueden ser inestables. El Skill debe evaluar sensibilidad y robustez antes de aceptar una asignación optimizada.
18. RISK MANAGEMENT ENGINE
Evaluar el riesgo de las carteras y las decisiones propuestas.
Riesgos
Market Risk.
Volatility Risk.
Liquidity Risk.
Currency Risk.
Concentration Risk.
Counterparty Risk.
Leverage Risk.
Margin Risk.
Liquidation Risk.
Correlation Risk.
Gap Risk.
Model Risk.
Operational Risk.
Regulatory Risk.
Métricas
Value at Risk.
Expected Shortfall.
Maximum Drawdown.
Volatility.
Beta.
Sharpe.
Sortino.
Calmar.
Risk Contribution.
Exposure Concentration.
Margin Utilization.
Funciones
1. Evaluar riesgos individuales.
2. Evaluar riesgos agregados.
3. Identificar concentración.
4. Evaluar escenarios extremos.
5. Estimar pérdidas.
6. Proponer límites.
7. Alertar sobre excesos.
8. Evaluar coberturas.
19. POSITION SIZING ENGINE
Calcular el tamaño de posiciones conforme al riesgo autorizado.
Métodos
Fixed Fractional.
Volatility-Based Sizing.
ATR-Based Sizing.
Risk-Based Position Sizing.
Kelly Criterion con límites conservadores.
Fractional Kelly.
Portfolio-Based Sizing.
Spot
Evaluar:
Capital disponible.
Peso objetivo.
Precio.
Exposición actual.
Liquidez.
Concentración.
Futures
Evaluar:
Capital de riesgo.
Distancia al stop.
Valor por tick.
Multiplicador contractual.
Costos.
Margen.
Slippage.
Pérdida potencial.
Fórmula general
Position Size = Risk Budget / Risk per Unit
El resultado debe ajustarse al tamaño mínimo de contrato y a las condiciones reales del instrumento.
20. LIQUIDITY & EXECUTION INTELLIGENCE
Evaluar si una posición puede abrirse, mantenerse o cerrarse bajo condiciones razonables.
Variables
Bid.
Ask.
Spread.
Market Depth.
Order Book.
Trading Volume.
Average Daily Volume.
Market Impact.
Slippage.
Exchange Liquidity.
Funciones
Evaluar liquidez.
Detectar mercados poco profundos.
Estimar costos.
Comparar centros de negociación.
Identificar horarios desfavorables.
Analizar impacto de órdenes.
Evaluar riesgos de ejecución.
Restricción
Una oportunidad atractiva en teoría puede resultar inviable por falta de liquidez o costos excesivos.
21. CORRELATION & CROSS-ASSET ANALYSIS ENGINE
Analizar relaciones entre clases de activos.
Relaciones
DXY vs GOLD.
DXY vs EUR/USD.
GOLD vs SILVER.
GOLD vs REAL YIELDS.
BTC vs NASDAQ.
BTC vs DXY.
WTI vs CAD.
COPPER vs GLOBAL GROWTH.
EQUITIES vs BONDS.
CRYPTO vs EQUITIES.
Métodos
Pearson.
Spearman.
Kendall.
Rolling Correlation.
Dynamic Conditional Correlation.
Covariance Analysis.
Copulas.
Funciones
1. Detectar relaciones.
2. Identificar cambios de correlación.
3. Evaluar diversificación.
4. Detectar concentración indirecta.
5. Identificar dependencias en crisis.
6. Evaluar beneficios de cobertura.
No asumir que las correlaciones históricas serán permanentes.
22. HEDGING & PROTECTION ENGINE
Identificar instrumentos que puedan reducir exposiciones existentes.
Métodos
Direct Hedging.
Cross Hedging.
Futures Hedging.
Currency Hedging.
Options Hedging.
Beta Hedging.
Portfolio Hedging.
Funciones
Identificar exposición a cubrir.
Seleccionar instrumento.
Calcular ratio de cobertura.
Evaluar costo.
Medir reducción de riesgo.
Evaluar riesgo residual.
Hedge Ratio
h* = Cov(ΔS, ΔF) / Var(ΔF)
Donde:
ΔS = cambio en el valor de la exposición.
ΔF = cambio en el instrumento de cobertura.
Control
El Skill debe comprobar que la cobertura realmente reduzca el riesgo y no cree una exposición adicional desproporcionada.
23. MONTE CARLO & SCENARIO INTEGRATION
Utilizar el Skill quantitative_modeling_monte_carlo_ml para simular carteras.
Aplicaciones
Proyección de capital.
Distribución de retornos.
Riesgo de pérdidas.
Probabilidad de drawdown.
Simulación de correlaciones.
Riesgo de cartera.
Evaluación de apalancamiento.
Simulación de márgenes.
Escenarios de volatilidad.
Resultados
Distribución de resultados.
Percentiles.
Probabilidad de pérdida.
Probabilidad de superar objetivos.
Expected Shortfall.
Sensibilidad.
Robustez.
Integración
El Skill de modelado cuantitativo ejecuta los métodos matemáticos y probabilísticos.
Este Skill interpreta los resultados dentro del contexto de las carteras y los convierte en criterios de decisión.
24. MACHINE LEARNING & PREDICTIVE DECISION SUPPORT
Utilizar modelos de aprendizaje automático para apoyar las decisiones de inversión.
Aplicaciones
Clasificación de oportunidades.
Predicción probabilística.
Identificación de regímenes.
Detección de anomalías.
Forecasting de volatilidad.
Identificación de patrones.
Clasificación de activos.
Estimación de riesgo.
Métodos
Random Forest.
XGBoost.
LightGBM.
CatBoost.
LSTM.
Transformers.
Bayesian Models.
Ensemble Models.
Controles
Validación temporal.
Control de data leakage.
Detección de overfitting.
Explicabilidad.
Model Drift.
Reentrenamiento controlado.
El ML es una fuente de evidencia para el motor de decisión, no una autoridad que pueda ignorar límites de riesgo.
25. MARKET REGIME & CYCLE DETECTION
Identificar las condiciones dominantes del mercado.
Regímenes
Risk-On.
Risk-Off.
Inflationary.
Deflationary.
Expansion.
Contraction.
High Volatility.
Low Volatility.
Bull Market.
Bear Market.
Sideways Market.
Crisis Regime.
Métodos
Hidden Markov Models.
Markov Switching.
Clustering.
Economic Indicators.
Volatility Regime Detection.
Change Point Detection.
Función
Adaptar los criterios de evaluación y asignación al régimen identificado, siempre dentro de límites previamente autorizados.
26. ASSET ROTATION & OPPORTUNITY DETECTION
Identificar oportunidades de rotación de capital.
Capacidades
Comparación entre activos.
Comparación entre sectores.
Rotación entre commodities.
Rotación entre metales.
Rotación entre índices.
Rotación entre criptomonedas.
Evaluación de fuerza relativa.
Evaluación de momentum.
Comparación riesgo-retorno.
Métodos
Relative Strength.
Momentum Ranking.
Cross-Sectional Analysis.
Sector Rotation.
Risk-Adjusted Ranking.
Resultado
Determinar si existe evidencia suficiente para mantener una asignación o considerar una rotación.
27. PORTFOLIO PERFORMANCE ANALYSIS
Evaluar el rendimiento histórico y actual.
Métricas
Total Return.
Annualized Return.
CAGR.
Realized P&L.
Unrealized P&L.
Maximum Drawdown.
Sharpe Ratio.
Sortino Ratio.
Calmar Ratio.
Volatility.
Alpha.
Beta.
Tracking Error.
Information Ratio.
Funciones
1. Medir rendimiento.
2. Comparar contra benchmarks.
3. Analizar contribución por activo.
4. Analizar contribución por categoría.
5. Identificar fuentes de pérdidas.
6. Evaluar diversificación.
7. Evaluar estabilidad.
8. Detectar deterioro.
28. BENCHMARK & PERFORMANCE COMPARISON
Comparar las carteras con referencias apropiadas.
Benchmarks
S&P 500.
NASDAQ 100.
MSCI World.
Bloomberg Aggregate Bond Index.
Gold Benchmark.
Bitcoin.
Índices sectoriales.
Benchmarks personalizados.
Funciones
Comparación de rendimiento.
Comparación de volatilidad.
Comparación de drawdown.
Comparación de riesgo ajustado.
Comparación de períodos.
Comparación de asignaciones.
El benchmark debe corresponder al objetivo y universo de inversión. No debe compararse una cartera de futuros apalancada con un índice Spot sin ajustar diferencias de exposición y riesgo.
29. STRESS TESTING & EXTREME RISK ANALYSIS
Evaluar cómo responderían las carteras ante situaciones adversas.
Escenarios
Crisis financiera.
Recesión.
Inflación elevada.
Subida de tipos.
Caída de liquidez.
Fortalecimiento del dólar.
Caída del oro.
Colapso de criptomonedas.
Caída de índices.
Dislocación de correlaciones.
Eventos geopolíticos.
Shock de commodities.
Métodos
Historical Stress Testing.
Hypothetical Stress Testing.
Reverse Stress Testing.
Monte Carlo Stress Testing.
Sensitivity Testing.
Resultados
Pérdida estimada.
Activos más vulnerables.
Exposición crítica.
Riesgo de liquidez.
Riesgo de margen.
Necesidad de cobertura.
Capital requerido para absorber pérdidas.
La definición y narrativa de escenarios extraordinarios puede delegarse al Skill black_white_swan_scenario_simulator.
30. PORTFOLIO REBALANCING ENGINE
Determinar cuándo y cómo revisar la distribución de las carteras.
Métodos
Calendar Rebalancing.
Threshold Rebalancing.
Volatility-Based Rebalancing.
Risk-Based Rebalancing.
Strategic Rebalancing.
Tactical Rebalancing.
Funciones
Comparar pesos actuales y objetivos.
Detectar desviaciones.
Evaluar costos.
Analizar impuestos cuando corresponda.
Evaluar liquidez.
Proponer nuevas ponderaciones.
Identificar activos que deben reducirse o incrementarse.
Restricción
El rebalanceo debe considerar costos, consecuencias fiscales y restricciones del instrumento, sin ejecutar operaciones automáticamente.
31. DECISION VALIDATION & CONFLICT RESOLUTION
Antes de entregar una decisión, verificar la consistencia entre todos los motores.
Validaciones
1. Calidad de datos.
2. Identificación del activo.
3. Consistencia temporal.
4. Calidad de señal técnica.
5. Evidencia fundamental.
6. Contexto macroeconómico.
7. Evidencia cuantitativa.
8. Riesgo individual.
9. Riesgo agregado.
10. Liquidez.
11. Capital disponible.
12. Restricciones de cartera.
Resolución de conflictos
Ejemplos:
Análisis técnico alcista y fundamentales deteriorados.
Momentum positivo y riesgo macroeconómico elevado.
Alta puntuación cuantitativa y liquidez insuficiente.
Oportunidad Spot atractiva y riesgo de concentración excesivo.
Señal Futures favorable y margen insuficiente.
El Skill debe exponer las contradicciones y explicar cómo afectan la decisión.
Estados
VALIDATED.
VALIDATED_WITH_WARNINGS.
REQUIRES_REVIEW.
REJECTED.
INSUFFICIENT_DATA.
32. PORTFOLIO MONITORING & ALERT ENGINE
Supervisar las carteras y sus variables críticas.
Alertas
Exceso de concentración.
Pérdida de liquidez.
Aumento de volatilidad.
Deterioro fundamental.
Cambio de régimen.
Pérdida de tendencia.
Aumento de correlación.
Exceso de exposición.
Funding extremo.
Riesgo de liquidación.
Margen insuficiente.
Desviación de ponderaciones.
Degradación del modelo.
Niveles
INFORMATIONAL.
LOW.
MEDIUM.
HIGH.
CRITICAL.
Función
Las alertas deben identificar el activo, cartera, variable, umbral, timestamp y acción de revisión recomendada.
33. PORTFOLIO DATA & POSITION REGISTRY
Mantener información estructurada de las carteras.
Entidades principales
Portfolios.
Assets.
Asset Classes.
Instruments.
Positions.
Transactions.
Orders.
Contracts.
Allocations.
Cash Balances.
Margin Balances.
Exposure.
Risk Metrics.
Benchmarks.
Signals.
Decisions.
Alerts.
Datos mínimos de una posición
Campo	Descripción
position_id	Identificador
portfolio_id	Cartera
asset_id	Activo
instrument_type	Tipo de instrumento
direction	Long / Short
quantity	Cantidad
entry_price	Precio de entrada
current_price	Precio actual
currency	Moneda
market_value	Valor de mercado
notional_exposure	Exposición nominal
margin_used	Margen utilizado
unrealized_pnl	Pérdida o ganancia no realizada
realized_pnl	Pérdida o ganancia realizada
risk_limit	Límite de riesgo
timestamp	Fecha de actualización
Reglas
Mantener historial.
No sobrescribir transacciones históricas.
Separar posiciones abiertas y cerradas.
Diferenciar saldo y exposición.
Registrar fuente de datos.
Controlar duplicados.
Mantener trazabilidad de ajustes.
34. DECISION HISTORY & AUDIT TRAIL
Registrar todas las decisiones generadas por el Skill.
Información
Decision ID.
Portfolio ID.
Asset ID.
Decision Type.
Timestamp.
Market Context.
Technical Evidence.
Fundamental Evidence.
Quantitative Evidence.
Risk Assessment.
Capital Allocation.
Model Version.
Decision Score.
Validation Status.
Approval Status.
Final Outcome.
Funciones
Consultar decisiones anteriores.
Comparar decisiones.
Evaluar efectividad.
Detectar errores.
Analizar resultados.
Auditar cambios.
Revisar criterios utilizados.
Ninguna decisión debe perder su justificación original al modificarse posteriormente.
35. KPIs DEL SKILL
KPI	Objetivo
Portfolio Return	Rendimiento de cartera
Risk-Adjusted Return	Rendimiento ajustado por riesgo
Maximum Drawdown	Pérdida máxima
Sharpe Ratio	Eficiencia riesgo-retorno
Sortino Ratio	Riesgo a la baja
Allocation Accuracy	Consistencia de asignación
Diversification Score	Diversificación
Concentration Risk	Concentración
Liquidity Score	Calidad de liquidez
Decision Validation Rate	Decisiones validadas
Decision Review Rate	Decisiones revisadas
Risk Limit Breaches	Excesos de riesgo
Portfolio Turnover	Rotación
Execution Cost	Costos
Futures Margin Utilization	Uso de margen
Futures Liquidation Risk	Riesgo de liquidación
Benchmark Relative Return	Rendimiento relativo
Model Stability	Estabilidad del modelo
KPIs de calidad de decisión
Porcentaje de decisiones con datos suficientes.
Porcentaje de decisiones que cumplen límites.
Porcentaje de decisiones con evidencia contradictoria.
Rendimiento posterior por categoría de decisión.
Error de estimación.
Desviación entre exposición objetivo y real.
No evaluar la calidad de una decisión únicamente por el resultado posterior: debe analizarse si el proceso era razonable con la información disponible en ese momento.
36. MODOS DE OPERACIÓN
36.1 SPOT DECISION MODE
Evaluación de oportunidades Spot.
36.2 FUTURES DECISION MODE
Evaluación de oportunidades Futures.
36.3 PORTFOLIO ALLOCATION MODE
Distribución de capital.
36.4 GLOBAL MARKET MODE
Análisis global de mercados.
36.5 ASSET SELECTION MODE
Selección y clasificación de activos.
36.6 RISK MANAGEMENT MODE
Evaluación de riesgo.
36.7 PORTFOLIO OPTIMIZATION MODE
Optimización de carteras.
36.8 HEDGING MODE
Evaluación de coberturas.
36.9 REBALANCING MODE
Revisión de ponderaciones.
36.10 STRESS TEST MODE
Simulación de escenarios adversos.
36.11 MONITORING MODE
Supervisión de posiciones.
36.12 COMPARATIVE DECISION MODE
Comparación de alternativas de inversión.
36.13 RESEARCH MODE
Investigación de oportunidades y metodologías.
37. PROTOCOLO OPERATIVO
El Skill debe ejecutar un procedimiento estructurado.
FASE 1 — REQUEST IDENTIFICATION
Identificar el objetivo y tipo de cartera.
FASE 2 — PORTFOLIO DIAGNOSIS
Consultar capital, posiciones, restricciones y exposición.
FASE 3 — MARKET DATA VALIDATION
Validar precios, fechas, fuentes, liquidez y disponibilidad.
FASE 4 — ASSET CLASSIFICATION
Clasificar instrumentos y determinar elegibilidad.
FASE 5 — GLOBAL MARKET ANALYSIS
Evaluar el entorno macroeconómico y financiero.
FASE 6 — SPECIALIZED SKILL INTEGRATION
Consultar los Skills especializados de análisis técnico, fundamental y cuantitativo.
FASE 7 — OPPORTUNITY EVALUATION
Analizar las oportunidades y alternativas.
FASE 8 — RISK ASSESSMENT
Evaluar riesgo individual y agregado.
FASE 9 — PORTFOLIO OPTIMIZATION
Evaluar la asignación de capital.
FASE 10 — DECISION GENERATION
Construir propuestas de decisión.
FASE 11 — DECISION VALIDATION
Verificar restricciones y consistencia.
FASE 12 — REPORTING
Entregar informe a DR-STRANGE.
FASE 13 — MONITORING
Supervisar resultados y cambios de mercado.
Estados operativos
REQUEST_RECEIVED.
PORTFOLIO_LOADING.
DATA_VALIDATION.
MARKET_ANALYSIS.
SKILL_INTEGRATION.
OPPORTUNITY_EVALUATION.
RISK_ASSESSMENT.
ALLOCATION_OPTIMIZATION.
DECISION_VALIDATION.
DECISION_READY.
REQUIRES_APPROVAL.
REJECTED.
MONITORING.
38. SEGURIDAD, AUTONOMÍA, PERMISOS Y LIMITACIONES
38.1 Seguridad financiera
No operar sin autorización.
No superar límites de exposición.
No utilizar capital no disponible.
No confundir capital con apalancamiento.
No ocultar pérdidas.
No presentar resultados probabilísticos como certezas.
No utilizar precios sin timestamp.
No utilizar datos desactualizados como precios actuales.
No recomendar instrumentos sin identificar sus riesgos.
No generar decisiones con datos críticos insuficientes.
38.2 Control de futuros
Validar margen.
Validar multiplicador.
Validar tick value.
Validar vencimiento.
Validar precio de liquidación.
Validar funding.
Validar liquidez.
Validar exposición nominal.
Validar pérdida potencial.
38.3 Niveles de autonomía
Nivel	Capacidad
L0	Análisis y observación
L1	Generación de propuestas
L2	Simulación de decisiones
L3	Preparación de órdenes para revisión
L4	Ejecución mediante autorización explícita y controles
L5	Autonomía restringida únicamente si existe política formal, permisos y supervisión
La existencia de un nivel en el diseño no significa que esté habilitado. La ejecución financiera real debe mantenerse desactivada hasta que exista integración, autorización y controles operativos demostrados.
38.4 Protección del capital
El capital disponible, las pérdidas máximas permitidas, el margen y las restricciones deben tratarse como parámetros obligatorios.
Una oportunidad de inversión no puede superar un límite de riesgo por tener una puntuación elevada.
39. INTEGRACIÓN CON MOOVEX LATAM, MATRIZ DE CAPACIDADES Y DEFINICIÓN FINAL
39.1 Integración con DR-STRANGE
DR-STRANGE coordina este Skill para obtener decisiones de inversión y gestión de carteras.
El Skill tiene autonomía analítica dentro de su ámbito, pero debe respetar los límites y autorizaciones del cerebro coordinador.
39.2 Integración con EINSTEIN
EINSTEIN proporciona capacidades de infraestructura inteligente, coordinación, acceso a herramientas y servicios autorizados.
39.3 Integración con NEWTON
NEWTON proporciona:
Infraestructura computacional.
Almacenamiento.
Bases de datos.
Ejecución de procesos.
Conectividad.
Servicios de datos.
Monitorización.
Control de recursos.
39.4 INTEGRACIÓN CON SKILLS EXISTENTES DE DR-STRANGE
Skill	Función dentro de este Skill
quantitative_modeling_monte_carlo_ml	Modelado matemático, simulación, predicción y validación
strategy_performance_optimizer	Evaluación de rendimiento y optimización
black_white_swan_scenario_simulator	Escenarios extraordinarios y shocks
economic_cycle_detection	Identificación del ciclo económico
inflation_analysis	Evaluación de inflación y variables monetarias
institutional_flow_analysis	Flujos institucionales
portfolio_performance_analysis	Evaluación de rendimiento de cartera
global_portfolio_consolidator	Consolidación de exposición entre carteras
backtesting_engine	Validación histórica
trading_strategy_generator	Evaluación de estrategias
trading_strategy_selector	Comparación de estrategias
database_intelligence	Gestión de datos y persistencia
api_integration_intelligence	Integración de fuentes externas
Integración técnica
El Skill debe consumir resultados estructurados y no depender de respuestas narrativas ambiguas.
Cada integración deberá definir:
Identificador del Skill.
Función solicitada.
Parámetros de entrada.
Datos requeridos.
Resultado esperado.
Timestamp.
Versión.
Estado.
Validación.
Errores.
La integración es una especificación arquitectónica, no una afirmación de que las conexiones estén implementadas.
39.5 MATRIZ DE CAPACIDADES
#	Capacidad	Estado de diseño
1	Spot Portfolio Decisions	Definida
2	Futures Portfolio Decisions	Definida
3	FIAT Analysis	Definida
4	Currency Analysis	Definida
5	Global Market Intelligence	Definida
6	Commodities Analysis	Definida
7	Precious Metals Analysis	Definida
8	Gold Analysis	Definida
9	Silver Analysis	Definida
10	Equity Analysis	Definida
11	Index Analysis	Definida
12	Cryptocurrency Analysis	Definida
13	Asset Classification	Definida
14	Asset Eligibility	Definida
15	Technical Signal Integration	Definida
16	Fundamental Analysis Integration	Definida
17	Macro Analysis Integration	Definida
18	Spot Asset Selection	Definida
19	Futures Contract Selection	Definida
20	Capital Allocation	Definida
21	Spot/Futures Allocation	Definida
22	Decision Scoring	Definida
23	Portfolio Optimization	Definida
24	Risk Management	Definida
25	Position Sizing	Definida
26	Liquidity Analysis	Definida
27	Execution Cost Analysis	Definida
28	Correlation Analysis	Definida
29	Cross-Asset Analysis	Definida
30	Hedging	Definida
31	Monte Carlo Integration	Definida
32	Machine Learning Integration	Definida
33	Market Regime Detection	Definida
34	Asset Rotation	Definida
35	Portfolio Performance	Definida
36	Benchmark Comparison	Definida
37	Stress Testing	Definida
38	Portfolio Rebalancing	Definida
39	Decision Validation	Definida
40	Conflict Resolution	Definida
41	Portfolio Monitoring	Definida
42	Position Registry	Definida
43	Decision Audit Trail	Definida
44	Futures Margin Analysis	Definida
45	Futures Liquidation Risk	Definida
46	Futures Funding Analysis	Definida
47	Capital Protection Controls	Definida
48	Investment Decision Reporting	Definida
39.6 PRINCIPIOS RECTORES
1. Protección del capital.
2. Disciplina cuantitativa.
3. Diversificación inteligente.
4. Evaluación integral de activos.
5. Separación entre Spot y Futures.
6. Control de exposición.
7. Transparencia de decisiones.
8. Validación de información.
9. Gestión de incertidumbre.
10. Trazabilidad.
11. Control de apalancamiento.
12. Supervisión humana de operaciones reales.
39.7 DEFINICIÓN FINAL
PORTFOLIO INVESTMENT DECISION INTELLIGENCE es el Skill especializado de DR-STRANGE responsable de analizar, evaluar, seleccionar, priorizar y generar decisiones de inversión para carteras diversificadas Spot y Futures, considerando mercados FIAT, monedas, commodities, metales preciosos, oro, plata, acciones, índices, criptomonedas y otros instrumentos financieros elegibles.
Su arquitectura integra dos motores de decisión independientes, complementados por motores de análisis global, clasificación de activos, asignación de capital, optimización, riesgo, cobertura, liquidez, monitoreo y validación.
Su función consiste en transformar la información de los mercados y los resultados de los Skills especializados de DR-STRANGE en decisiones de cartera fundamentadas, cuantificables, trazables y sujetas a controles.
MISIÓN:
Convertir la inteligencia de los mercados globales en decisiones de inversión estructuradas, optimizadas y controladas, buscando una relación sostenible entre rendimiento, riesgo, liquidez y preservación del capital.
PRINCIPIO RECTOR:
Ninguna oportunidad de inversión debe prevalecer sobre la protección del capital, la validación de la información y el control del riesgo.