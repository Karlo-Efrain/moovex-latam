HEDGE FUND POSITION ANALYSIS
Skill especializado en identificación, análisis, seguimiento e interpretación de posiciones de fondos de cobertura en los mercados financieros globales.
IDENTIFICACIÓN DEL SKILL
Campo Información
Nombre HEDGE FUND POSITION ANALYSIS
Identificador técnico hedge_fund_position_analysis
Versión 1.0
Estado Documento de diseño para implementación
Tipo Skill especializado
Categoría Premium
Ecosistema MOOVEX LATAM
Cerebro responsable DR-STRANGE
Motor de análisis EINSTEIN
Especialidad Inteligencia institucional y posicionamiento de hedge funds
Cobertura geográfica Global
Mercados FIAT, renta fija, acciones, índices, commodities, oro, plata, metales, divisas, criptomonedas y derivados
Fecha 21-12-2026
1. PROPÓSITO DEL SKILL
HEDGE FUND POSITION ANALYSIS tiene como propósito identificar, examinar, clasificar e interpretar las posiciones de los hedge funds en los mercados financieros globales, con el objetivo de comprender cómo los fondos de cobertura distribuyen su capital, construyen exposiciones, modifican sus estrategias y administran sus riesgos.
El Skill debe transformar información institucional dispersa en inteligencia accionable, permitiendo identificar:
Posiciones largas (Long) y cortas (Short).
Exposición neta y bruta de los fondos.
Acumulación y distribución de activos.
Cambios en el posicionamiento institucional.
Concentración de capital en determinados activos.
Estrategias de cobertura y arbitraje.
Operaciones apalancadas.
Posicionamiento especulativo y direccional.
Rotación entre mercados y clases de activos.
Posibles procesos de entrada, salida y liquidación de posiciones.
Diferencias entre el posicionamiento institucional y el comportamiento del mercado.
Riesgos derivados de posiciones congestionadas y operaciones de consenso.
Su función no consiste únicamente en conocer qué activos poseen los hedge funds, sino en interpretar qué estrategias podrían estar desarrollando, qué exposición mantienen y qué implicaciones puede tener su posicionamiento sobre los mercados.
Objetivo central: convertir los datos de posicionamiento de hedge funds en inteligencia institucional estructurada, verificable y contextualizada.
2. DOMINIOS DE CONOCIMIENTO
Dominio Capacidad
Hedge Funds Intelligence Identificación y seguimiento de fondos de cobertura.
Institutional Positioning Análisis de posiciones institucionales.
Long/Short Analysis Identificación de exposiciones largas y cortas.
Net Exposure Analysis Cálculo de exposición neta.
Gross Exposure Analysis Cálculo de exposición bruta.
Portfolio Concentration Análisis de concentración de carteras.
Position Change Detection Detección de modificaciones en posiciones.
13F Intelligence Interpretación de declaraciones regulatorias 13F.
CFTC Positioning Análisis de posicionamiento reportado en mercados de futuros.
Prime Brokerage Intelligence Interpretación de datos agregados de prime brokerage cuando estén disponibles.
Equity Hedge Fund Analysis Análisis de posiciones en acciones.
Macro Hedge Fund Analysis Análisis de posiciones macroeconómicas.
Commodity Positioning Análisis de posiciones en materias primas.
Forex Positioning Análisis de exposición en divisas.
Fixed Income Positioning Análisis de posiciones en renta fija.
Crypto Hedge Fund Analysis Análisis de exposición institucional en criptoactivos.
Derivatives Intelligence Análisis de exposición mediante derivados.
Risk Exposure Analysis Identificación de riesgos asociados al posicionamiento.
Crowded Trades Detection Detección de operaciones congestionadas.
Institutional Flow Correlation Relación entre posiciones y flujos institucionales.
3. IDENTIFICACIÓN Y CLASIFICACIÓN DE HEDGE FUNDS
3.1. Tipología de fondos
Categoría Descripción Enfoque de análisis
Global Macro Funds Fondos que operan a partir de variables macroeconómicas globales. Tasas, divisas, bonos, commodities y ciclos económicos.
Equity Long/Short Funds Fondos que mantienen posiciones largas y cortas en acciones. Exposición neta, selección de empresas y sectores.
Market Neutral Funds Fondos que buscan reducir la exposición direccional al mercado. Neutralidad, correlación y diferencias de valoración.
Multi-Strategy Funds Fondos que combinan diferentes estrategias de inversión. Distribución de capital y diversificación estratégica.
Quantitative Funds Fondos que utilizan modelos matemáticos y estadísticos. Señales cuantitativas, factores y exposición algorítmica.
Event-Driven Funds Fondos que operan ante acontecimientos corporativos. Fusiones, adquisiciones, reestructuraciones y eventos.
Distressed Debt Funds Fondos especializados en deuda en dificultades. Riesgo crediticio, recuperación y valoración.
Relative Value Funds Fondos que buscan diferencias de valoración entre instrumentos relacionados. Spreads, arbitraje y convergencia.
CTA / Managed Futures Fondos que utilizan estrategias sistemáticas en futuros. Tendencias, volatilidad y posicionamiento en futuros.
Activist Hedge Funds Fondos que buscan influir en decisiones corporativas. Participaciones relevantes, gobierno corporativo y cambios estratégicos.
Crypto Hedge Funds Fondos especializados en activos digitales. Spot, futuros, opciones, staking y exposición on-chain.
3.2. Clasificación según estrategia operativa
Estrategia Descripción Variables principales
Directional Long Exposición alcista a un activo. Capital invertido, exposición y variación.
Directional Short Exposición bajista a un activo. Valor corto, riesgo de recompra y apalancamiento.
Long/Short Combinación de posiciones largas y cortas. Exposición neta y bruta.
Pair Trading Operación simultánea en activos relacionados. Spread, correlación y convergencia.
Statistical Arbitrage Explotación de desviaciones estadísticas. Desviación, volatilidad y reversión.
Volatility Trading Operaciones sobre volatilidad. VIX, volatilidad implícita y realizada.
Merger Arbitrage Operaciones relacionadas con fusiones. Spread de adquisición y riesgo de cierre.
Carry Trade Obtención de rendimiento por diferenciales financieros. Tasas, financiación y divisas.
Trend Following Seguimiento de tendencias de mercado. Momentum y persistencia.
Relative Value Explotación de diferencias de valoración. Spreads y relaciones históricas.
3.3. Identificación institucional
El Skill deberá identificar, cuando la información esté disponible:
Nombre del hedge fund.
Sociedad administradora.
Gestor o administrador responsable.
Entidad legal relacionada.
Jurisdicción de registro.
Estrategia declarada.
Activos bajo gestión (AUM).
Tipo de vehículo de inversión.
Mercados donde opera.
Frecuencia de divulgación.
Fuente de información.
Fecha de reporte.
Fecha de publicación.
Nivel de transparencia de sus posiciones.
Debe evitar confundir una sociedad administradora, un fondo específico, una filial y una entidad declarante como si fueran necesariamente el mismo participante económico.
4. ANÁLISIS DE POSICIONES LONG Y SHORT
El Skill deberá identificar y analizar la dirección de las posiciones de los hedge funds.
4.1. Posiciones largas
Variable Descripción Interpretación
Long Position Posición compradora. Exposición favorable a una subida del activo.
Long Value Valor declarado o estimado de la posición. Capital expuesto.
Long Weight Peso de la posición dentro de la cartera reportada. Importancia relativa.
Long Variation Cambio respecto al periodo anterior. Incremento o reducción de exposición.
Long Concentration Concentración en una posición larga. Dependencia del activo.
4.2. Posiciones cortas
Variable Descripción Interpretación
Short Position Posición vendedora o exposición bajista. Expectativa de caída o cobertura.
Short Value Valor de la exposición corta. Magnitud de la posición.
Short Weight Peso de la exposición corta. Importancia relativa.
Short Variation Cambio de la posición corta. Incremento o reducción de exposición.
Short Concentration Concentración de posiciones cortas. Riesgo de exposición bajista concentrada.
Short Squeeze Exposure Exposición potencial a recompras forzadas. Vulnerabilidad ante subidas rápidas.
El Skill deberá diferenciar entre una posición corta directa, una exposición sintética mediante derivados y una cobertura de otra posición.
5. ANÁLISIS DE EXPOSICIÓN NETA Y BRUTA
5.1. Exposición neta
La exposición neta permite estimar la orientación direccional de una cartera.
\[ Exposición\ Neta = Exposición\ Long - Exposición\ Short \]
Cuando ambas exposiciones se expresan como porcentaje del capital de referencia:
\[ Net\ Exposure(\%) = Long(\%) - Short(\%) \]
Clasificación Interpretación
Neta positiva Mayor exposición larga.
Neta negativa Mayor exposición corta.
Neta cercana a cero Posicionamiento direccional reducido.
Neta creciente Aumento de exposición larga o reducción de cortos.
Neta decreciente Reducción de largos o aumento de cortos.
5.2. Exposición bruta
\[ Exposición\ Bruta = Exposición\ Long + Exposición\ Short \]
Clasificación Interpretación
Bruta baja Menor exposición agregada.
Bruta moderada Exposición combinada intermedia.
Bruta elevada Mayor utilización de capital y posiciones.
Bruta creciente Incremento de actividad o apalancamiento de cartera.
Bruta decreciente Reducción de exposición total.
5.3. Evaluación conjunta
Exposición neta Exposición bruta Interpretación
Positiva Alta Posicionamiento largo con exposición agregada elevada.
Positiva Baja Orientación larga relativamente moderada.
Negativa Alta Posicionamiento corto con exposición agregada elevada.
Negativa Baja Orientación corta relativamente moderada.
Neutral Alta Posibles estrategias Long/Short, arbitraje o cobertura.
Neutral Baja Exposición direccional y agregada reducida.
Regla de interpretación: una exposición neta cercana a cero no significa necesariamente ausencia de riesgo. Un fondo puede mantener posiciones largas y cortas muy elevadas simultáneamente.
6. DETECCIÓN DE CAMBIOS EN EL POSICIONAMIENTO
El Skill deberá comparar las posiciones reportadas entre periodos para detectar modificaciones relevantes.
Variable Descripción
New Positions Posiciones incorporadas recientemente.
Closed Positions Posiciones que dejaron de aparecer en el reporte.
Increased Positions Posiciones incrementadas.
Reduced Positions Posiciones reducidas.
Unchanged Positions Posiciones sin cambios detectables.
Position Rotation Traslado de exposición entre activos.
Sector Rotation Redistribución de posiciones entre sectores.
Asset Rotation Redistribución entre clases de activos.
Net Position Change Variación de exposición neta.
Gross Position Change Variación de exposición bruta.
6.1. Clasificación de movimientos
Movimiento Interpretación Señal analítica
Nueva posición larga Entrada declarada en un activo. Interés institucional potencial.
Incremento de posición larga Mayor exposición compradora. Acumulación potencial.
Reducción de posición larga Disminución de exposición compradora. Desinversión parcial potencial.
Cierre de posición larga Salida de la exposición declarada. Desinversión completa reportada.
Nueva posición corta Entrada en exposición bajista. Posicionamiento bajista potencial.
Incremento de posición corta Mayor exposición corta. Refuerzo de exposición bajista.
Reducción de posición corta Disminución de exposición corta. Menor exposición bajista.
Cierre de posición corta Salida de la posición corta reportada. Recompra o cierre de exposición.
El Skill deberá evitar afirmar que un fondo compró o vendió un activo cuando los datos únicamente permiten observar una variación de valor declarado. Los cambios pueden deberse a movimientos de precio, operaciones corporativas, modificaciones de valoración o cambios en la estructura de reporte.
7. ANÁLISIS DE CONCENTRACIÓN DE CARTERA
El Skill deberá identificar los activos, empresas, sectores y mercados que concentran una proporción significativa de las posiciones de los hedge funds.
7.1. Concentración por activo
Variable Descripción
Top Holdings Principales posiciones declaradas.
Top 5 Concentration Participación conjunta de las cinco mayores posiciones.
Top 10 Concentration Participación conjunta de las diez mayores posiciones.
Largest Position Mayor posición individual.
Position Weight Peso de cada activo en la cartera.
Portfolio Concentration Concentración general de las posiciones observadas.
7.2. Concentración sectorial
Sector Variables de análisis
Tecnología Software, semiconductores, inteligencia artificial y hardware.
Finanzas Bancos, aseguradoras, servicios financieros y fintech.
Energía Petróleo, gas, renovables y servicios energéticos.
Salud Farmacéuticas, biotecnología y dispositivos médicos.
Industria Manufactura, maquinaria, transporte e infraestructura.
Consumo Consumo básico, discrecional y comercio.
Materiales Metales, minería, químicos y materias primas.
Comunicaciones Telecomunicaciones, medios y plataformas digitales.
Bienes raíces REITs, inmobiliario y activos relacionados.
7.3. Indicadores de concentración
Indicador Función
HHI Medición de concentración de posiciones.
Top Holdings Ratio Participación de las mayores posiciones.
Sector Concentration Ratio Concentración por sector.
Asset Concentration Ratio Concentración por clase de activo.
Concentration Change Variación de concentración entre periodos.
8. ANÁLISIS DE DECLARACIONES REGULATORIAS 13F
El Skill deberá interpretar los formularios 13F presentados ante la SEC por gestores institucionales sujetos a esta obligación.
8.1. Variables de análisis
Variable Descripción
Filing Manager Entidad que presenta el formulario.
Reporting Period Periodo de referencia de las posiciones.
Filing Date Fecha de presentación.
CUSIP Identificador de valores reportados.
Issuer Emisor del instrumento.
Security Class Clase de valor.
Shares Acciones o unidades declaradas.
Market Value Valor reportado.
Put/Call Clasificación de determinadas posiciones de opciones.
Other Manager Identificación de otros gestores declarados.
8.2. Interpretación de los formularios
El Skill deberá:
1. Identificar al gestor declarante.
2. Validar el periodo de referencia.
3. Extraer las posiciones declaradas.
4. Identificar emisores e instrumentos.
5. Calcular pesos relativos cuando existan denominadores adecuados.
6. Comparar con periodos anteriores.
7. Identificar nuevas posiciones y posiciones desaparecidas.
8. Detectar concentraciones.
9. Identificar variaciones de valor y cantidad.
10. Señalar limitaciones regulatorias y de cobertura.
8.3. Limitaciones de información 13F
Limitación Impacto analítico
Retraso de publicación La posición puede haber cambiado desde la fecha de referencia.
Cobertura limitada No representa necesariamente toda la cartera.
Posiciones cortas no reportadas como inventario completo No permite reconstruir directamente la exposición neta.
Derivados no completamente representados La exposición económica puede ser diferente del valor declarado.
Posiciones internacionales No ofrece una representación universal de todos los activos.
Cambios de valoración Una variación monetaria no demuestra una operación.
Confidencialidad temporal Algunos reportes pueden utilizar tratamiento confidencial autorizado.
Regla fundamental: un formulario 13F no debe interpretarse como una fotografía completa y actualizada de la cartera de un hedge fund.
9. ANÁLISIS DE POSICIONAMIENTO EN FUTUROS Y CFTC
El Skill deberá analizar los reportes de posicionamiento publicados por la Commodity Futures Trading Commission (CFTC), especialmente los informes Commitment of Traders (COT).
9.1. Categorías de participantes
Categoría Descripción
Managed Money Participantes clasificados como gestores de dinero.
Leveraged Funds Categoría de participantes apalancados según la clasificación del reporte.
Asset Managers Administradores de activos institucionales.
Dealers Intermediarios y participantes clasificados como dealers.
Other Reportables Otros participantes con posiciones reportables.
Nonreportable Traders Posiciones que no alcanzan los umbrales de reporte individual.
Las categorías dependen del tipo de informe y contrato. No todos los participantes clasificados en estas categorías son hedge funds.
9.2. Variables COT
Variable Descripción
Long Contracts Contratos largos.
Short Contracts Contratos cortos.
Spreading Posiciones de spread.
Net Contracts Contratos largos menos cortos.
Open Interest Interés abierto total.
Weekly Change Variación semanal.
Historical Percentile Posicionamiento frente a su distribución histórica.
Positioning Extreme Posicionamiento en niveles extremos.
9.3. Indicadores de posicionamiento
Indicador Fórmula o criterio Utilidad
Net Position Long - Short Identificar orientación neta.
Net Position Change Net actual - Net anterior Detectar cambios.
Long/Short Ratio Long / Short Medir relación entre posiciones.
Position Percentile Percentil histórico Identificar extremos.
Open Interest Share Posición / Open Interest Medir participación relativa.
Position Z-Score Desviación respecto a media histórica Detectar anomalías estadísticas.
El Skill deberá diferenciar las categorías CFTC de los hedge funds individuales. Los reportes agregados no permiten atribuir automáticamente una posición a un fondo específico.
10. ANÁLISIS DE ESTRATEGIAS MACRO DE HEDGE FUNDS
El Skill deberá identificar las exposiciones que reflejan posibles estrategias macroeconómicas.
Variable Análisis
Interest Rate Trades Posicionamiento ante cambios en tasas de interés.
Yield Curve Trades Operaciones sobre pendientes y diferenciales de curvas.
Currency Trades Exposición a apreciación o depreciación de divisas.
Inflation Trades Posicionamiento ante expectativas inflacionarias.
Growth Trades Exposición a expectativas de crecimiento económico.
Recession Trades Posiciones asociadas a riesgos de recesión.
Central Bank Trades Operaciones vinculadas a decisiones monetarias.
Sovereign Debt Trades Exposición a deuda soberana.
Liquidity Trades Posicionamiento ante cambios de liquidez global.
Geopolitical Trades Exposición asociada a riesgos geopolíticos.
10.1. Interpretación macroeconómica
El Skill deberá relacionar las posiciones identificadas con:
Política monetaria de la Reserva Federal.
Decisiones del Banco Central Europeo.
Política monetaria del Banco de Japón.
Política monetaria del Banco de Inglaterra.
Política monetaria de bancos centrales emergentes.
Diferenciales de tasas de interés.
Inflación general y subyacente.
Crecimiento económico.
Empleo.
Endeudamiento soberano.
Liquidez internacional.
Riesgo de recesión.
Cambios en expectativas económicas.
La relación entre una posición y una hipótesis macroeconómica deberá clasificarse como observada, inferida o no verificable.
11. ANÁLISIS DE POSICIONES EN RENTA FIJA
El Skill deberá examinar las posiciones de hedge funds en instrumentos de deuda pública y privada.
11.1. Instrumentos
Instrumento Variables de análisis
Treasury Bills Exposición a deuda estadounidense de corto plazo.
Treasury Notes Posiciones en deuda estadounidense de mediano plazo.
Treasury Bonds Exposición a deuda estadounidense de largo plazo.
Government Bonds Deuda soberana internacional.
Corporate Bonds Deuda corporativa.
High Yield Bonds Deuda de alto rendimiento.
Investment Grade Deuda con grado de inversión.
Emerging Market Debt Deuda de mercados emergentes.
Credit Default Swaps Exposición a riesgo de crédito.
Interest Rate Swaps Exposición a tasas de interés.
11.2. Estrategias de posicionamiento
Estrategia Interpretación
Long Duration Exposición favorable a determinados movimientos de precios de bonos de duración elevada.
Short Duration Exposición desfavorable a determinados movimientos de precios de bonos.
Curve Steepener Posicionamiento ante un aumento de la pendiente de la curva.
Curve Flattener Posicionamiento ante una reducción de la pendiente.
Credit Spread Tightening Exposición a una reducción de diferenciales de crédito.
Credit Spread Widening Exposición a un incremento de diferenciales de crédito.
Sovereign Relative Value Comparación de valoración entre deudas soberanas.
El Skill deberá identificar si una estrategia es direccional, relativa o de cobertura, sin deducirla exclusivamente de una variación aislada de posiciones.
12. ANÁLISIS DE POSICIONES EN ACCIONES E ÍNDICES
El Skill deberá examinar las exposiciones de hedge funds en mercados bursátiles globales.
12.1. Cobertura geográfica
Mercado Ámbito
Estados Unidos NYSE, NASDAQ y principales índices.
Europa Euro Stoxx 50, DAX, CAC 40, FTSE y otros.
Asia Perspectivas de Japón, China, Hong Kong, Corea del Sur e India.
América Latina Brasil, México, Chile, Colombia y otros mercados.
Mercados emergentes Exposición a economías emergentes.
Mercados desarrollados Exposición a economías desarrolladas.
12.2. Activos de referencia
Categoría Activos
Índices estadounidenses S&P 500, Nasdaq 100, Dow Jones y Russell 2000.
Índices europeos DAX, CAC 40, FTSE 100 y Euro Stoxx 50.
Índices asiáticos Nikkei 225, Hang Seng y Shanghai Composite.
ETF de mercado SPY, QQQ, IWM y otros ETF relevantes.
Acciones individuales Empresas de gran, mediana y pequeña capitalización.
ETF sectoriales Instrumentos que representan sectores económicos.
12.3. Variables de análisis
Exposición por empresa.
Exposición por sector.
Exposición por capitalización.
Exposición por índice.
Concentración en grandes tecnológicas.
Posiciones en acciones de crecimiento.
Posiciones en acciones de valor.
Exposición a dividendos.
Exposición a volatilidad.
Correlación con índices de referencia.
13. ANÁLISIS DE POSICIONES EN COMMODITIES
El Skill deberá examinar las posiciones de hedge funds en materias primas y mercados relacionados.
13.1. Cobertura de activos
Categoría Activos
Energía Petróleo WTI, Brent, gas natural y combustibles.
Metales preciosos Oro y plata.
Metales industriales Cobre, aluminio, níquel, zinc y otros.
Agricultura Maíz, trigo, soja, café, azúcar y algodón.
Ganadería Ganado bovino y porcino.
Commodities energéticos Productos refinados y contratos energéticos.
13.2. Variables de posicionamiento
Variable Descripción
Long Exposure Exposición larga.
Short Exposure Exposición corta.
Net Position Posición neta.
Open Interest Interés abierto.
Commercial Position Posicionamiento comercial.
Non-Commercial Position Posicionamiento no comercial.
Managed Money Position Posicionamiento de gestores de dinero.
Weekly Change Cambio semanal.
Historical Extreme Posicionamiento extremo histórico.
13.3. Interpretación
El Skill deberá identificar posibles relaciones entre el posicionamiento institucional y:
Oferta y demanda.
Inventarios.
Costos de producción.
Estacionalidad.
Riesgos geopolíticos.
Restricciones comerciales.
Expectativas de crecimiento.
Inflación.
Tipos de interés.
Fortaleza del dólar.
Costos de transporte y almacenamiento.
14. ANÁLISIS DE POSICIONES EN ORO, PLATA Y METALES
14.1. Oro
Variables Interpretación
Managed Money Net Position Posicionamiento neto de gestores de dinero.
ETF Holdings Participaciones y flujos de ETF respaldados por oro.
Futures Open Interest Interés abierto en futuros.
Central Bank Demand Demanda de bancos centrales.
Long/Short Ratio Relación entre posiciones largas y cortas.
Positioning Percentile Posición frente a niveles históricos.
14.2. Plata
Variables Interpretación
Net Speculative Position Posición especulativa neta.
Industrial Demand Exposición relacionada con demanda industrial.
ETF Holdings Participaciones de ETF.
Futures Positioning Posiciones en futuros.
Gold/Silver Ratio Relación de valoración entre oro y plata.
14.3. Metales industriales
Metal Variables de análisis
Cobre Posicionamiento especulativo, inventarios y demanda industrial.
Aluminio Oferta, producción y exposición a ciclos industriales.
Níquel Posiciones, inventarios y demanda de baterías.
Zinc Oferta minera y demanda industrial.
Platino Posiciones especulativas y demanda industrial.
Paladio Exposición a industria automotriz y oferta minera.
15. ANÁLISIS DE POSICIONES EN DIVISAS Y FOREX
El Skill deberá examinar las posiciones de hedge funds en monedas internacionales.
15.1. Divisas principales
Divisa Identificación
USD Dólar estadounidense.
EUR Euro.
JPY Yen japonés.
GBP Libra esterlina.
CHF Franco suizo.
CAD Dólar canadiense.
AUD Dólar australiano.
NZD Dólar neozelandés.
CNY Yuan chino.
15.2. Pares de divisas
Par Enfoque
EUR/USD Diferencial monetario y expectativas económicas.
GBP/USD Política monetaria y crecimiento británico.
USD/JPY Diferencial de tasas y política monetaria japonesa.
USD/CHF Refugio financiero y diferenciales de tasas.
AUD/USD Commodities y crecimiento asiático.
USD/CAD Energía y diferencial monetario.
USD/CNH Política monetaria y economía china.
15.3. Indicadores
Indicador Función
Net Currency Position Exposición neta por divisa.
Currency Futures Position Posicionamiento en futuros de divisas.
Long/Short Ratio Relación entre posiciones.
Currency Carry Exposure Exposición a diferenciales de tasas.
Dollar Index Positioning Posicionamiento relacionado con el dólar.
Historical Positioning Comparación histórica.
16. ANÁLISIS DE POSICIONES EN CRIPTOMONEDAS
El Skill deberá analizar las posiciones de hedge funds en activos digitales, incluyendo exposición directa, derivados y vehículos institucionales.
16.1. Activos
Categoría Activos
Criptomonedas principales BTC, ETH.
Altcoins SOL, XRP y otros activos relevantes.
Stablecoins USDT, USDC y otras monedas estables.
ETF de criptomonedas ETF spot y otros vehículos regulados.
Productos derivados Futuros, opciones y contratos perpetuos.
Activos tokenizados Instrumentos financieros representados mediante tokens.
16.2. Variables de posicionamiento
Variable Descripción
Spot Holdings Exposición directa al activo.
Futures Long Posiciones largas en futuros.
Futures Short Posiciones cortas en futuros.
Open Interest Interés abierto.
Funding Rate Costo o ingreso asociado a contratos perpetuos.
Options Positioning Exposición a opciones.
ETF Holdings Participaciones institucionales en ETF.
Exchange Netflows Flujos netos hacia y desde exchanges.
On-chain Holdings Exposición identificable en direcciones y entidades.
Basis Prima o descuento entre instrumentos relacionados.
16.3. Identificación de estrategias
Estrategia Descripción
Long Spot Exposición compradora directa.
Short Futures Exposición bajista mediante futuros.
Cash and Carry Arbitraje entre mercado spot y futuros.
Basis Trading Operaciones sobre diferenciales de precios.
Delta Neutral Reducción de exposición direccional.
Options Hedging Cobertura mediante opciones.
Funding Arbitrage Operaciones sobre diferenciales de financiación.
Market Making Provisión de liquidez en mercados.
Cross-Exchange Arbitrage Arbitraje entre plataformas.
16.4. Precauciones de interpretación
El Skill no deberá asumir que una dirección blockchain pertenece a un hedge fund sin evidencia verificable de atribución.
Tampoco deberá interpretar automáticamente el incremento de posiciones en ETF como compras directas de un fondo específico.
17. ANÁLISIS DE DERIVADOS Y EXPOSICIÓN SINTÉTICA
El Skill deberá identificar exposiciones que no aparecen necesariamente como tenencias directas de activos.
Instrumento Variable Interpretación
Futures Contratos y exposición nocional Exposición direccional o cobertura.
Options Calls y Puts Exposición asimétrica.
Swaps Valor nocional y contraparte Exposición contractual.
Total Return Swaps Exposición al rendimiento de activos Posicionamiento sintético.
CFD Contratos por diferencia Exposición a movimientos de precios.
Credit Default Swaps Protección crediticia Riesgo de crédito.
Interest Rate Swaps Diferenciales de tasas Exposición a renta fija.
Variance Swaps Volatilidad Exposición a volatilidad realizada.
17.1. Variables críticas
Valor nocional.
Valor de mercado.
Delta.
Gamma.
Vega.
Theta.
Rho.
Fecha de vencimiento.
Precio de ejercicio.
Contraparte.
Margen requerido.
Garantías.
Exposición neta equivalente.
Riesgo de contraparte.
El Skill deberá distinguir entre valor nocional y capital realmente invertido. No son magnitudes equivalentes.
18. DETECCIÓN DE CROWDED TRADES
El Skill deberá detectar operaciones en las que numerosos participantes institucionales mantienen exposiciones similares.
18.1. Variables de detección
Indicador Descripción
Positioning Concentration Concentración de participantes en una misma dirección.
Historical Percentile Posicionamiento respecto a niveles históricos.
Long/Short Imbalance Desbalance entre posiciones largas y cortas.
Open Interest Growth Crecimiento del interés abierto.
Volatility Expansion Expansión de volatilidad.
Liquidity Depth Profundidad de liquidez.
Funding Extremes Tasas de financiación extremas.
Position Correlation Similitud de exposiciones entre participantes.
Unwind Risk Riesgo potencial de salida simultánea.
18.2. Clasificación
Nivel Interpretación
Bajo No se identifican concentraciones relevantes.
Moderado Existe coincidencia parcial de posicionamiento.
Elevado Se observa concentración significativa.
Extremo Posicionamiento muy congestionado y potencial vulnerabilidad ante cambios de mercado.
18.3. Riesgos asociados
Liquidaciones simultáneas.
Reversiones abruptas.
Short squeezes.
Long squeezes.
Reducción de liquidez.
Incremento de volatilidad.
Desapalancamiento.
Ventas forzadas.
Correlaciones que aumentan durante episodios de estrés.
19. ANÁLISIS DE APALANCAMIENTO Y RIESGO INSTITUCIONAL
El Skill deberá evaluar los riesgos derivados de la construcción de posiciones de los hedge funds.
Variable Descripción
Leverage Ratio Relación entre exposición y capital.
Gross Exposure Exposición bruta.
Net Exposure Exposición neta.
Margin Utilization Uso de margen.
Funding Cost Costo de financiación.
Liquidity Risk Riesgo de liquidez.
Counterparty Risk Riesgo de contraparte.
Concentration Risk Riesgo de concentración.
Drawdown Reducción desde un máximo de valoración.
Volatility Exposure Exposición a volatilidad.
Correlation Risk Riesgo derivado de correlaciones.
Tail Risk Riesgo de movimientos extremos.
19.1. Señales de vulnerabilidad
Señal Posible implicación
Aumento de exposición bruta Mayor exposición agregada.
Caída de liquidez Mayor dificultad para cerrar posiciones.
Concentración excesiva Dependencia de pocos activos.
Financiación más costosa Presión sobre estrategias apalancadas.
Aumento de volatilidad Mayor incertidumbre y riesgo de pérdidas.
Correlaciones crecientes Menor eficacia de la diversificación.
Reducción de margen disponible Mayor vulnerabilidad a liquidaciones.
El Skill deberá indicar cuándo la información disponible no permite calcular el apalancamiento real de un fondo.
20. CORRELACIÓN ENTRE POSICIONES Y COMPORTAMIENTO DEL MERCADO
El Skill deberá comparar los cambios de posicionamiento institucional con los movimientos observados en los mercados.
Variable Función
Price Trend Identificación de la tendencia del activo.
Position Trend Evolución del posicionamiento institucional.
Volume Actividad negociada.
Open Interest Contratos abiertos.
Volatility Volatilidad del activo.
Liquidity Liquidez disponible.
Market Breadth Amplitud del mercado.
Relative Strength Fuerza relativa.
Position-Price Divergence Divergencia entre precio y posicionamiento.
20.1. Matriz de interpretación
Precio Posicionamiento Interpretación posible
Sube Aumentan largos Confirmación potencial del movimiento.
Sube Aumentan cortos Posible divergencia o cobertura.
Baja Aumentan cortos Confirmación potencial de presión bajista.
Baja Aumentan largos Posible acumulación o estrategia de cobertura.
Sube Disminuyen largos Posible toma de beneficios.
Baja Disminuyen cortos Posible cierre de posiciones bajistas.
Lateral Posicionamiento extremo Posible desequilibrio no reflejado aún en precio.
Estas relaciones son hipótesis de análisis, no pruebas de causalidad.
21. FUENTES DE INFORMACIÓN Y VALIDACIÓN
El Skill deberá priorizar fuentes institucionales, regulatorias y de mercado con trazabilidad.
Fuente Información Utilidad
SEC EDGAR Formularios regulatorios y declaraciones 13F. Posiciones reportadas por gestores sujetos a divulgación.
CFTC Commitment of Traders y datos de futuros. Posicionamiento agregado por categorías.
CME Group Contratos, interés abierto y estadísticas de mercado. Validación de actividad en futuros.
ICE Información de contratos y mercados. Posicionamiento y actividad en derivados.
Nasdaq Información de mercado y divulgaciones. Análisis de activos cotizados.
NYSE Información de mercados bursátiles. Seguimiento de instrumentos.
BIS Estadísticas financieras internacionales. Contexto de derivados y exposiciones globales.
FRED Series económicas y financieras. Contexto macroeconómico.
Bancos centrales Información monetaria y financiera. Interpretación macro.
Gestores de fondos Cartas, informes y publicaciones. Información institucional declarada.
Morningstar Información de fondos y carteras cuando esté disponible. Análisis complementario.
HFR Información sobre industria y estrategias de hedge funds. Contexto sectorial.
Preqin Información de fondos y gestores según disponibilidad. Identificación y análisis de la industria.
LSEG Información financiera institucional según licencia. Análisis de mercado.
Bloomberg Información financiera institucional según licencia. Validación y comparación.
FactSet Información financiera y de carteras según licencia. Análisis de posiciones.
CoinGlass Derivados y métricas de mercados cripto. Posicionamiento y apalancamiento.
Glassnode Datos on-chain según disponibilidad. Análisis de entidades y actividad.
Nansen Información blockchain y etiquetado de entidades. Seguimiento de carteras identificadas.
21.1. Jerarquía de fuentes
Nivel Clasificación Criterio
1 Fuente regulatoria Información oficial y declaraciones obligatorias.
2 Fuente institucional primaria Publicaciones directas de fondos y gestores.
3 Fuente oficial de mercado Bolsas, cámaras de compensación y proveedores oficiales.
4 Proveedor financiero especializado Datos estructurados con metodología documentada.
5 Fuente secundaria Análisis e interpretaciones de terceros.
6 Fuente no verificada Información sin trazabilidad suficiente.
21.2. Validación de datos
Cada registro deberá contener, cuando corresponda:
Nombre de la fuente.
Identificador del documento.
Fecha de publicación.
Fecha de referencia.
Frecuencia de actualización.
Activo o instrumento.
Unidad de medida.
Moneda.
Clasificación del participante.
Metodología.
Nivel de confiabilidad.
Limitaciones conocidas.
22. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
HEDGE FUND POSITION ANALYSIS se integrará dentro del sistema de inteligencia financiera de MOOVEX LATAM, bajo la coordinación de DR-STRANGE y la infraestructura NEWTON
Componente Función dentro de la integración
DR-STRANGE Orquestación del análisis institucional y financiero.
EINSTEIN Razonamiento, evaluación de hipótesis e interpretación de resultados.
GLOBAL MARKET MONITOR Seguimiento de condiciones generales del mercado.
GLOBAL MARKET REPORT GENERATOR Generación de reportes globales.
INSTITUTIONAL FLOW ANALYSIS Análisis de flujos institucionales agregados.
ECONOMIC INDICATOR ANALYSIS Interpretación de indicadores macroeconómicos.
ECONOMIC CYCLE DETECTION Identificación de fases del ciclo económico.
YIELD CURVE ANALYSIS Interpretación de curvas de rendimiento.
RISK INTELLIGENCE Evaluación de riesgos financieros.
DATA INTELLIGENCE Validación, estructuración y calidad de datos.
NEWS INTELLIGENCE Seguimiento de acontecimientos relevantes.
INFLATION ANALYSIS Interpretación de inflación y expectativas.
ROUTING & ORCHESTRATION INTELLIGENCE Enrutamiento y coordinación de tareas.
MOOVNET Distribución de solicitudes y resultados entre servicios.
MEMORY SYSTEM Almacenamiento de contexto y resultados autorizados.
AUDIT SYSTEM Trazabilidad de operaciones, fuentes y resultados.
22.1. Relaciones funcionales
Skill relacionado Intercambio de información
Institutional Flow Analysis Comparte señales de flujos y movimientos institucionales.
Global Market Monitor Recibe contexto de mercado y volatilidad.
Economic Cycle Detection Recibe clasificación del ciclo económico.
Yield Curve Analysis Recibe señales de posicionamiento en renta fija.
Risk Intelligence Transfiere concentraciones, apalancamiento y riesgos.
Inflation Analysis Relaciona posiciones con expectativas inflacionarias.
News Intelligence Contrasta movimientos con acontecimientos económicos.
Data Intelligence Valida consistencia y procedencia de los datos.
Global Market Report Generator Proporciona resultados para reportes globales.
22.2. Principio de integración
El Skill no deberá duplicar las funciones de los demás motores. Su especialidad será el análisis de posiciones de hedge funds, mientras que los demás componentes proporcionarán contexto, validación, interpretación complementaria y distribución de resultados.
23. FORMATO DE SALIDA Y ESTRUCTURA DEL REPORTE
Cada análisis deberá generar una salida estructurada y verificable.
23.1. Identificación del análisis
Campo Descripción
skill hedge_fund_position_analysis
analysis_id Identificador único del análisis.
timestamp Fecha y hora de ejecución.
fund_name Nombre del hedge fund.
manager Administrador o entidad gestora.
reporting_period Periodo analizado.
filing_date Fecha de publicación.
source Fuente de información.
asset_class Clase de activo.
market Región o mercado.
23.2. Posicionamiento
Campo Descripción
long_exposure Exposición larga.
short_exposure Exposición corta.
net_exposure Exposición neta.
gross_exposure Exposición bruta.
top_positions Principales posiciones.
new_positions Nuevas posiciones.
increased_positions Posiciones incrementadas.
reduced_positions Posiciones reducidas.
closed_positions Posiciones cerradas o ausentes en el reporte.
concentration_level Nivel de concentración.
leverage_estimate Estimación de apalancamiento, si existe información suficiente.
23.3. Evaluación institucional
Campo Descripción
positioning_bias Orientación del posicionamiento.
institutional_strategy Estrategia identificada o inferida.
market_alignment Relación con la tendencia del mercado.
positioning_extreme Identificación de niveles extremos.
crowded_trade_risk Riesgo de operaciones congestionadas.
liquidity_risk Riesgo de liquidez.
counterparty_risk Riesgo de contraparte.
macro_alignment Relación con el contexto macroeconómico.
risk_assessment Evaluación general del riesgo.
23.4. Clasificación de evidencia
Clasificación Definición
OBSERVED Dato directamente observado en una fuente.
CALCULATED Indicador calculado a partir de datos observados.
ESTIMATED Valor estimado mediante metodología identificada.
INFERRED Interpretación derivada de evidencia disponible.
HYPOTHETICAL Escenario o hipótesis que requiere validación.
UNAVAILABLE Información no disponible.
UNVERIFIED Información sin verificación suficiente.
23.5. Conclusión
Campo Descripción
executive_summary Resumen ejecutivo.
key_findings Hallazgos principales.
positioning_interpretation Interpretación del posicionamiento.
potential_implications Posibles implicaciones de mercado.
risk_factors Factores de riesgo.
data_limitations Limitaciones de información.
confidence_level Nivel de confianza del análisis.
recommended_monitoring Variables que deben continuar bajo seguimiento.
24. INDICADORES DE RENDIMIENTO DEL SKILL
Indicador Objetivo
Data Accuracy Precisión de extracción y estructuración.
Source Reliability Calidad de las fuentes utilizadas.
Position Change Detection Capacidad de identificar cambios.
Position Classification Exactitud en clasificación de posiciones.
Exposure Calculation Precisión de cálculos de exposición.
Concentration Detection Identificación de concentraciones.
Crowded Trade Detection Detección de operaciones congestionadas.
Historical Comparison Consistencia de comparaciones temporales.
Reporting Latency Control del retraso de información.
Evidence Traceability Trazabilidad de cada conclusión.
False Signal Rate Reducción de señales incorrectas.
Coverage Ratio Porcentaje de información relevante cubierta.
25. PROTOCOLO OPERATIVO DEL SKILL
Fase Procedimiento Acción
01 Recepción de solicitud Identificar fondo, mercado, activo o estrategia solicitada.
02 Clasificación del análisis Determinar si se requiere análisis individual o agregado.
03 Identificación institucional Identificar fondo y entidad gestora.
04 Identificación de jurisdicción Determinar jurisdicción y marco de divulgación.
05 Selección de fuentes Identificar fuentes adecuadas.
06 Recopilación de datos Obtener posiciones y reportes disponibles.
07 Validación de identidad Confirmar correspondencia entre fondo y declarante.
08 Validación temporal Verificar periodo y fecha de publicación.
09 Validación de integridad Detectar campos faltantes o inconsistentes.
10 Clasificación de instrumentos Identificar activos y productos financieros.
11 Clasificación de posiciones Separar exposiciones largas, cortas y sintéticas.
12 Extracción de valores Recopilar valores, unidades y cantidades.
13 Normalización Unificar monedas y unidades cuando proceda.
14 Identificación de posiciones nuevas Comparar periodos.
15 Identificación de posiciones cerradas Detectar posiciones ausentes.
16 Detección de incrementos Identificar variaciones positivas.
17 Detección de reducciones Identificar variaciones negativas.
18 Cálculo de exposición neta Calcular exposición cuando existan datos suficientes.
19 Cálculo de exposición bruta Calcular exposición agregada.
20 Análisis de concentración Identificar posiciones dominantes.
21 Análisis sectorial Clasificar posiciones por industria.
22 Análisis geográfico Clasificar posiciones por mercado.
23 Análisis de estrategias Identificar posibles estrategias operativas.
24 Análisis macroeconómico Relacionar posiciones con variables macro.
25 Análisis de derivados Identificar exposiciones sintéticas.
26 Análisis de apalancamiento Evaluar información disponible sobre financiación.
27 Detección de crowded trades Buscar concentraciones y desequilibrios.
28 Análisis de riesgo Identificar vulnerabilidades.
29 Comparación con el mercado Contrastar posiciones y comportamiento de precios.
30 Detección de divergencias Identificar diferencias entre precio y posicionamiento.
31 Validación cruzada Contrastar datos con fuentes independientes.
32 Clasificación de evidencia Distinguir observación, cálculo e inferencia.
33 Evaluación de confianza Determinar confiabilidad del resultado.
34 Generación de hallazgos Construir conclusiones respaldadas.
35 Generación de reporte Organizar los resultados.
36 Registro de trazabilidad Conservar fuentes y metodología.
37 Integración con DR-STRANGE Entregar resultados al orquestador.
38 Distribución de resultados Enviar información a Skills relacionados.
39 Actualización de seguimiento Identificar datos que requieren nueva revisión.
40 Finalización del análisis Entregar reporte con limitaciones y conclusiones.
26. REGLAS OPERATIVAS Y DE INTELIGENCIA
ID Regla
HFP-001 Identificar correctamente al hedge fund y su entidad declarante.
HFP-002 No confundir fondos, administradores y sociedades vinculadas.
HFP-003 Verificar la fecha de referencia de cada posición.
HFP-004 Diferenciar fecha de publicación y fecha de observación.
HFP-005 No presentar datos históricos como posicionamiento actual.
HFP-006 Identificar la fuente de cada posición.
HFP-007 No inventar posiciones no reportadas.
HFP-008 Diferenciar posiciones largas y cortas.
HFP-009 No inferir exposición neta sin información suficiente.
HFP-010 Diferenciar exposición bruta y exposición neta.
HFP-011 No confundir valor de mercado con valor nocional.
HFP-012 No interpretar variaciones de valoración como operaciones confirmadas.
HFP-013 Identificar nuevas posiciones con referencia temporal.
HFP-014 Identificar posiciones reducidas.
HFP-015 Identificar posiciones cerradas únicamente cuando exista evidencia suficiente.
HFP-016 No interpretar posiciones ausentes como ventas confirmadas sin validar cambios de reporte.
HFP-017 Identificar concentraciones por activo.
HFP-018 Identificar concentraciones sectoriales.
HFP-019 Identificar concentraciones geográficas.
HFP-020 Calcular indicadores de concentración con denominadores adecuados.
HFP-021 Reconocer las limitaciones de los formularios 13F.
HFP-022 No atribuir posiciones agregadas CFTC a un fondo individual.
HFP-023 Distinguir Managed Money de hedge funds individuales.
HFP-024 Validar la metodología de cada informe COT.
HFP-025 Distinguir posiciones reportadas y estimaciones.
HFP-026 No asumir que una posición larga implica una perspectiva alcista pura.
HFP-027 No asumir que una posición corta implica una estrategia especulativa bajista.
HFP-028 Identificar posibles operaciones de cobertura.
HFP-029 Identificar exposiciones sintéticas cuando existan datos.
HFP-030 No estimar apalancamiento real sin información suficiente.
HFP-031 Diferenciar contratos, unidades y valores monetarios.
HFP-032 Identificar el riesgo de operaciones congestionadas.
HFP-033 Evaluar el contexto de liquidez antes de interpretar movimientos.
HFP-034 Relacionar posicionamiento con volatilidad y comportamiento del mercado.
HFP-035 No establecer causalidad entre posiciones y movimientos de precios sin evidencia.
HFP-036 Identificar divergencias entre precio y posicionamiento.
HFP-037 Considerar el contexto macroeconómico.
HFP-038 Contrastar información con fuentes independientes cuando sea posible.
HFP-039 Registrar fecha, fuente y metodología de cada indicador.
HFP-040 Separar hechos observados de interpretaciones.
HFP-041 Asignar niveles de confianza basados en calidad y cobertura de datos.
HFP-042 Informar explícitamente los datos no disponibles.
HFP-043 No presentar inferencias como información confirmada.
HFP-044 No emitir recomendaciones de inversión automáticas.
HFP-045 Actualizar el análisis cuando se publiquen nuevos reportes.
HFP-046 Mantener trazabilidad de las modificaciones históricas.
HFP-047 No asumir que las posiciones reportadas representan la cartera completa.
HFP-048 No confundir exposición económica con capital invertido.
HFP-049 No considerar una operación como institucional únicamente por su volumen.
HFP-050 Entregar resultados compatibles con los demás componentes de MOOVEX LATAM.
27. MATRIZ DE CAPACIDADES DEL SKILL
N.º Capacidad Descripción Prioridad
01 Hedge Fund Identification Identificación de fondos y administradores. Crítica
02 Fund Classification Clasificación por estrategia y tipo. Alta
03 Institutional Position Tracking Seguimiento de posiciones institucionales. Crítica
04 Long Position Analysis Análisis de posiciones largas. Crítica
05 Short Position Analysis Análisis de posiciones cortas. Crítica
06 Net Exposure Calculation Cálculo de exposición neta. Crítica
07 Gross Exposure Calculation Cálculo de exposición bruta. Crítica
08 Position Change Detection Detección de cambios de posiciones. Crítica
09 New Position Detection Identificación de nuevas posiciones. Alta
10 Position Reduction Detection Identificación de reducciones. Alta
11 Position Closure Detection Detección de cierres reportados. Alta
12 Portfolio Concentration Analysis Análisis de concentración de cartera. Alta
13 Sector Positioning Analysis Análisis sectorial. Alta
14 Geographic Exposure Analysis Análisis geográfico. Alta
15 13F Filing Analysis Interpretación de formularios 13F. Crítica
16 CFTC Positioning Analysis Análisis de reportes CFTC. Crítica
17 COT Report Interpretation Interpretación de informes COT. Crítica
18 Global Macro Positioning Análisis de estrategias macro. Alta
19 Equity Position Analysis Análisis de posiciones en acciones. Alta
20 Index Position Analysis Análisis de posiciones en índices. Alta
21 Fixed Income Positioning Análisis de renta fija. Alta
22 Yield Curve Positioning Análisis de estrategias sobre curvas. Alta
23 Credit Position Analysis Análisis de exposición crediticia. Alta
24 Commodity Positioning Análisis de materias primas. Alta
25 Gold Position Analysis Análisis de posiciones en oro. Alta
26 Silver Position Analysis Análisis de posiciones en plata. Alta
27 Industrial Metals Positioning Análisis de metales industriales. Media
28 Forex Positioning Análisis de divisas. Alta
29 Crypto Position Analysis Análisis de posiciones cripto. Alta
30 ETF Position Analysis Análisis de exposición mediante ETF. Alta
31 Derivatives Position Analysis Análisis de derivados. Alta
32 Synthetic Exposure Detection Detección de exposiciones sintéticas. Alta
33 Leverage Risk Analysis Análisis de apalancamiento. Alta
34 Crowded Trades Detection Detección de operaciones congestionadas. Crítica
35 Short Squeeze Risk Detection Identificación de riesgo de short squeeze. Alta
36 Liquidity Risk Analysis Análisis de riesgo de liquidez. Alta
37 Counterparty Risk Analysis Análisis de contraparte. Media
38 Positioning Historical Analysis Comparación histórica. Crítica
39 Price-Position Divergence Detection Detección de divergencias. Alta
40 Institutional Strategy Inference Inferencia de estrategias institucionales. Alta
41 Macro Position Correlation Correlación con variables macroeconómicas. Alta
42 Cross-Asset Position Analysis Análisis de posiciones entre activos. Alta
43 Source Validation Validación de fuentes. Crítica
44 Data Quality Assessment Evaluación de calidad de datos. Crítica
45 Institutional Intelligence Reporting Generación de reportes institucionales. Crítica
28. RESULTADO ESPERADO
HEDGE FUND POSITION ANALYSIS deberá proporcionar a MOOVEX LATAM una capacidad especializada para:
1. Identificar hedge funds y sus estrategias declaradas.
2. Examinar sus posiciones conocidas y reportadas.
3. Detectar cambios relevantes en sus carteras.
4. Calcular exposición neta y bruta cuando los datos lo permitan.
5. Reconocer concentraciones de capital.
6. Identificar posibles estrategias macroeconómicas.
7. Analizar posiciones en renta fija, acciones, divisas y commodities.
8. Examinar el posicionamiento institucional en oro, plata y metales.
9. Analizar exposiciones en criptomonedas y derivados.
10. Detectar operaciones congestionadas.
11. Identificar posibles vulnerabilidades institucionales.
12. Relacionar posicionamiento con condiciones de mercado.
13. Generar inteligencia histórica y comparativa.
14. Proporcionar información verificable a DR-STRANGE y EINSTEIN.
15. Contribuir a la toma de decisiones mediante evidencia institucional.
29. DEFINICIÓN FINAL DEL SKILL
HEDGE FUND POSITION ANALYSIS es un Skill especializado de inteligencia financiera institucional diseñado para identificar, examinar, clasificar y evaluar las posiciones de los hedge funds en los mercados globales.
Su función consiste en transformar declaraciones regulatorias, reportes de posicionamiento, información de mercado y datos institucionales en análisis estructurados de exposición, concentración, estrategias, cambios de cartera y riesgos.
El Skill permitirá a MOOVEX LATAM comprender no solamente dónde se encuentra posicionado el capital de los fondos de cobertura, sino también cómo evoluciona su exposición, qué estrategias podrían estar desarrollando y cuáles son las posibles implicaciones de sus movimientos para los mercados financieros.
MISIÓN DEL SKILL:
Convertir el posicionamiento de los hedge funds en inteligencia institucional verificable, identificando movimientos de capital, estrategias, concentraciones y riesgos que permitan comprender con mayor profundidad el comportamiento de los grandes participantes de los mercados financieros globales.
Principio rector: no confundir una posición reportada con una posición actual, una exposición declarada con una cartera completa, ni una inferencia estratégica con una intención institucional confirmada.