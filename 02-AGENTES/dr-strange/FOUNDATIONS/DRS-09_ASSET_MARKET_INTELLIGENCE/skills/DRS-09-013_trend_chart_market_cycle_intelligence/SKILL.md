TREND, CHART & MARKET CYCLE INTELLIGENCE ENGINE
Este nuevo Skill debe ampliar el anterior: no será únicamente un motor de indicadores de tendencia y operativa spot, sino un motor integral de análisis, interpretación y comprensión de gráficos financieros y datos de mercado, capaz de conectar información técnica, estadística, on-chain, histórica y cíclica.
La pieza central será la taxonomía del activo: cada moneda, acción, índice, materia prima o instrumento deberá clasificarse por naturaleza, mercado, estructura, antigüedad, comportamiento histórico, ciclos propios y fuentes de información disponibles. Así, el sistema no aplicará los mismos indicadores ni las mismas conclusiones a un Bitcoin, una acción tecnológica, el oro o una materia prima.
Campo	Definición
Identificador	trend_chart_market_cycle_intelligence
Nombre	TREND, CHART & MARKET CYCLE INTELLIGENCE ENGINE
Nombre en español	Motor de Inteligencia de Tendencias, Gráficos y Ciclos de Mercado
Versión	1
Estado	Documento de diseño para implementación
Tipo	Skill especializado
Categoría	Inteligencia gráfica, técnica, estadística, on-chain y cíclica
Ecosistema	MOOVEX LATAM
Responsable de orquestación	STRANGER
Supervisión de investigación	EINSTEIN
Soporte cuantitativo	NEWTON
1. PROPÓSITO ESTRATÉGICO
Desarrollar un motor especializado capaz de analizar, interpretar, comparar y correlacionar gráficos financieros, indicadores técnicos, métricas on-chain, estadísticas históricas, comportamiento de mercado y ciclos de vida de los activos.
Su propósito es transformar grandes volúmenes de información gráfica y cuantitativa en diagnósticos estructurados que permitan comprender:
Qué está sucediendo actualmente con un activo.
En qué fase de tendencia o ciclo se encuentra.
Cómo se ha comportado históricamente bajo condiciones similares.
Qué patrones estadísticos se repiten y cuáles han dejado de funcionar.
Dónde se concentran el volumen, la liquidez y la actividad de los participantes.
Qué relación existe entre el comportamiento del precio, los fundamentos del activo y sus métricas internas.
Qué estrategias son compatibles con el contexto actual.
Qué escenarios podrían desarrollarse y cuáles son sus condiciones de invalidación.
El motor deberá analizar el activo desde su nacimiento o desde el primer registro histórico confiable disponible, construyendo una memoria estadística de su evolución.
Principio fundamental: no interpretar un gráfico de forma aislada. Cada gráfico deberá analizarse dentro de su contexto histórico, estadístico, estructural, económico, tecnológico y cíclico.
2. OBJETIVO CENTRAL
Construir un sistema de inteligencia que integre cinco dimensiones:
1. Inteligencia gráfica: interpretación de gráficos, estructuras de precios, indicadores, volumen y patrones.
2. Inteligencia estadística: identificación de distribuciones, recurrencias, anomalías, probabilidades condicionadas y comportamientos históricos.
3. Inteligencia de ciclos: análisis de ciclos de mercado, ciclos propios del activo, halving y fases de expansión y contracción.
4. Inteligencia de datos: integración de fuentes técnicas, financieras, institucionales, macroeconómicas y on-chain.
5. Inteligencia taxonómica: clasificación de los activos para seleccionar metodologías, indicadores, métricas y modelos adecuados a su naturaleza.
El resultado será una interpretación contextualizada, no una colección de indicadores ni una señal automática de compra o venta.
3. TAXONOMÍA MAESTRA DE ACTIVOS
La taxonomía será una capacidad transversal y obligatoria. Antes de analizar un instrumento, el motor deberá identificar qué tipo de activo está evaluando y qué características determinan su comportamiento.
3.1 Clasificación por naturaleza
Familia	Subcategorías	Variables relevantes
Criptoactivos	Bitcoin, altcoins, tokens, stablecoins, memecoins	Oferta, emisión, adopción, liquidez, on-chain
Acciones	Growth, value, dividendos, tecnológicas, financieras	Resultados, valoración, beneficios, flujos
Índices	Accionarios, sectoriales, volatilidad	Composición, ponderación, amplitud, correlación
Divisas	Pares mayores, menores y exóticos	Tipos de interés, política monetaria, diferencial
Materias primas	Energía, agricultura, metales industriales	Oferta, demanda, inventarios, estacionalidad
Metales preciosos	Oro, plata, platino	Reservas, demanda industrial, refugio, tipos reales
Renta fija	Bonos soberanos y corporativos	Rendimientos, duración, riesgo crediticio
Fondos	ETF, fondos indexados y sectoriales	Flujos, composición, liquidez, tracking
Derivados	Futuros, opciones, perpetuos	Funding, open interest, vencimientos, volatilidad
Activos alternativos	REIT, commodities alternativos y otros	Valoración, liquidez, regulación, ciclo propio
3.2 Clasificación específica de criptoactivos
Clasificación	Variables de análisis
Layer 1	Seguridad, validadores, actividad, emisión, adopción
Layer 2	Actividad, TVL, usuarios, fees, dependencia de L1
DeFi	TVL, volumen, ingresos, usuarios, riesgo de protocolos
Stablecoins	Reservas, paridad, emisión, redenciones y liquidez
Exchange tokens	Volumen del exchange, utilidad, distribución, regulación
Infraestructura	Uso de redes, desarrolladores, integraciones
Memecoins	Concentración de tenencia, liquidez, especulación y distribución
Tokens RWA	Activos respaldados, custodia, redención y transparencia
Gaming y metaverso	Usuarios activos, economía interna, retención
AI y DePIN	Utilización real, ingresos, infraestructura y adopción
3.3 Taxonomía temporal y de madurez
Cada activo tendrá una clasificación por antigüedad y disponibilidad de datos:
Nacimiento: fecha de creación, lanzamiento o primera cotización verificable.
Descubrimiento: primeras etapas de formación de precio y liquidez.
Expansión: crecimiento de usuarios, capitalización, volumen o adopción.
Madurez: mayor profundidad de mercado y comportamiento más establecido.
Contracción: pérdida de actividad, liquidez o demanda.
Reestructuración: cambios tecnológicos, económicos o de mercado.
Obsolescencia o desaparición: pérdida de actividad, funcionalidad o mercado.
Estas fases no serán consideradas una secuencia obligatoria. Un activo puede permanecer estancado, recuperarse, transformarse o desaparecer.
3.4 Ficha taxonómica obligatoria
Antes de ejecutar un análisis completo, el motor generará una ficha con:
Campo	Descripción
Identidad	Nombre, símbolo, identificador y mercado
Familia	Tipo y subtipo de activo
Fecha de nacimiento	Creación o lanzamiento verificable
Primer registro de precio	Primera cotización histórica confiable
Antigüedad	Tiempo transcurrido desde su origen
Mercado principal	Exchange, bolsa o mercado de referencia
Oferta	Circulante, total y máxima, cuando aplique
Liquidez	Profundidad, volumen y dispersión entre mercados
Madurez	Etapa estimada del ciclo de vida
Ciclos propios	Ciclos históricos identificables
Eventos estructurales	Halving, emisión, divisiones, cambios de protocolo, etc.
Fuentes	Plataformas y conjuntos de datos disponibles
Confiabilidad	Calidad, cobertura y continuidad de los datos
Regla taxonómica: no se utilizará un modelo diseñado para Bitcoin como si fuera directamente aplicable a una acción, un bono, una stablecoin o una materia prima.
4. PILARES DE INTELIGENCIA
Pilar	Especialidad	Resultado
Análisis gráfico	Interpretación visual y cuantitativa de gráficos	Diagnóstico de estructura
Análisis técnico	Indicadores, patrones y herramientas	Señales técnicas contextualizadas
Análisis de volumen	VPVR, POC, VAH, VAL, volumen relativo	Identificación de zonas de valor
Análisis de liquidez	Pools, vacíos, barridos y profundidad	Mapa de liquidez
Análisis estadístico	Distribuciones, recurrencias y series temporales	Evidencia cuantitativa
Análisis de ciclos	Halving, ciclos históricos y ciclos propios	Fase cíclica estimada
Análisis on-chain	Flujos, tenedores, actividad y oferta	Diagnóstico de comportamiento de red
Análisis de mercado	Participantes, derivados y posicionamiento	Contexto de mercado
Análisis multitemporal	Correlación entre temporalidades	Confirmación estructural
Análisis taxonómico	Clasificación y selección de modelos	Metodología adecuada al activo
Análisis de estrategias	Comparación y evaluación de sistemas	Estrategias compatibles
Inteligencia de fuentes	Integración y validación de plataformas	Datos contrastados
5. UNIVERSO DE PLATAFORMAS Y FUENTES DE INFORMACIÓN
El motor deberá ser agnóstico respecto al proveedor: utilizará fuentes conectadas, APIs, exportaciones, archivos, datos históricos y otras integraciones autorizadas.
No asumirá que puede acceder directamente a todas las plataformas. Cuando una fuente no esté conectada, deberá solicitar los datos, utilizar una fuente alternativa o indicar la limitación.
5.1 Plataformas de gráficos y análisis técnico
Jual Tradingview Premium 1 Bulan | Shopee Indonesia
TradingView
Gráficos multitemporales, indicadores, alertas, perfiles de volumen, herramientas de dibujo, scripts y comparación de activos.
Uso: fuente principal de análisis gráfico cuando esté integrada.
Sitio oficial
‎GoCharting App - App Store
GoCharting
Herramientas de volumen, order flow, footprint, perfiles y análisis de estructura intradía.
Sitio oficial
TrendSpider Logo & Brand Assets (SVG, PNG and vector) - Brandfetch
TrendSpider
Reconocimiento de patrones, tendencias, líneas automáticas y análisis técnico sistemático.
Sitio oficial
5.2 Plataformas de inteligencia on-chain
Glassnode - Glassnode Insights - On-Chain Market Intelligence
Glassnode
Métricas de oferta, tenedores, actividad, rentabilidad, flujos, comportamiento de inversores y ciclos de Bitcoin y otros activos compatibles.
Sitio oficial
CryptoQuant Becomes First On-Chain Data Provider for CME Group - The Daily Hodl
CryptoQuant
Reservas de exchanges, entradas y salidas, flujos de mineros, stablecoins, actividad y comportamiento de mercado.
Sitio oficial
Into the Block Details | Learn About Into the Block at CoinTopper
IntoTheBlock
Distribución de tenedores, concentración, indicadores de comportamiento, correlaciones y señales de actividad.
Sitio oficial
Santiment Official Blog | Publish0x
Santiment
Actividad de redes, desarrollo, comportamiento de tenedores, sentimiento y tendencias sociales.
Sitio oficial
Dune Analytics - DeFi tools - Alchemy | Alchemy
Dune
Consultas SQL, dashboards, métricas personalizadas y análisis de actividad de protocolos.
Sitio oficial
Download DeFiLlama Logo and Symbol - Free PNG and SVG Download
DefiLlama
TVL, protocolos, stablecoins, fees, ingresos, rendimientos y actividad DeFi.
Sitio oficial
5.3 Plataformas de derivados, liquidez y sentimiento
Plataforma	Especialidad	Variables
CoinGlass	Derivados	Funding, open interest, liquidaciones, ratios
Laevitas	Opciones y derivados	Volatilidad implícita, skew, vencimientos
Velo Data	Mercado y derivados	Flujos, futuros, métricas de mercado
Kaiko	Datos de mercado	Order books, liquidez, precios y volumen
CoinMarketCap	Mercado	Capitalización, oferta, volumen y rankings
CoinGecko	Mercado	Precios, volumen, oferta y mercados
5.4 Fuentes para acciones, divisas, materias primas y macroeconomía
Plataforma	Uso
Yahoo Finance	Precios, históricos, indicadores y datos empresariales
Koyfin	Mercados, fundamentales, comparaciones y macro
FRED	Series económicas, tasas, inflación y liquidez
Investing.com	Calendario, precios, indicadores y eventos
CME Group	Futuros, posiciones y datos de mercados
CFTC	Commitments of Traders y posiciones reportadas
5.5 Regla de integración de fuentes
El motor mantendrá un registro de cada fuente:
Proveedor y servicio.
Activo y mercado cubierto.
Métrica disponible.
Periodicidad y fecha de actualización.
Tipo de dato: real, estimado, agregado o derivado.
Cobertura histórica.
Limitaciones y metodología conocida.
Condiciones de acceso y licencia.
Estado de conexión.
Nivel de confiabilidad.
Importante: TradingView, Glassnode, CryptoQuant y las demás plataformas son fuentes complementarias, no equivalentes. Una métrica de exchange no debe confundirse con una métrica on-chain, y un indicador calculado sobre un gráfico no debe presentarse como dato fundamental.
6. ARQUITECTURA FUNCIONAL: 14 MOTORES ESPECIALIZADOS
El Skill estará compuesto por 14 motores coordinados, con 132 capacidades funcionales.
#	Motor especializado	Capacidades
1	Chart Interpretation & Visualization Engine	10
2	Asset Taxonomy & Lifecycle Engine	10
3	Trend Detection & EMA Structure Engine	10
4	Volume Profile & POC Intelligence Engine	9
5	Liquidity Pools & Void Detection Engine	9
6	ADX Pullback & Trend Continuation Engine	8
7	Trading Range & Breakout Intelligence Engine	9
8	Regression Channel & Statistical Trend Engine	8
9	Divergence & Momentum Confirmation Engine	10
10	On-Chain & Market Data Intelligence Engine	10
11	Halving & Asset Cycle Analytics Engine	10
12	Historical Statistics & Pattern Recurrence Engine	9
13	Multi-Strategy Loop & Regime Selection Engine	10
14	Integrated Market Diagnosis & Report Engine	10
	TOTAL	132
6.1 Chart Interpretation & Visualization Engine
Interpreta gráficos procedentes de plataformas conectadas, capturas, series OHLCV y datos exportados.
Capacidades:
1. Reconocimiento de estructura gráfica.
2. Interpretación de velas japonesas.
3. Detección de tendencias y consolidaciones.
4. Identificación de soportes y resistencias.
5. Lectura de patrones gráficos.
6. Comparación de temporalidades.
7. Interpretación de indicadores superpuestos.
8. Detección de cambios de estructura.
9. Identificación de rupturas y falsas rupturas.
10. Generación de diagnóstico gráfico estructurado.
6.2 Asset Taxonomy & Lifecycle Engine
1. Clasificación por familia y subcategoría.
2. Identificación de la naturaleza económica del activo.
3. Determinación de fecha de nacimiento y primera cotización.
4. Medición de antigüedad y cobertura histórica.
5. Clasificación de madurez y ciclo de vida.
6. Identificación de eventos estructurales.
7. Selección de indicadores apropiados.
8. Selección de fuentes compatibles.
9. Identificación de datos no comparables.
10. Generación de ficha taxonómica.
6.3 Trend Detection & EMA Structure Engine
1. Cálculo e interpretación de EMA 56.
2. Cálculo e interpretación de EMA 100.
3. Análisis de EMA 20, 21, 50 y 200 como referencias complementarias.
4. Pendiente y aceleración de medias.
5. Cruces y separación entre medias.
6. Soportes y resistencias dinámicas.
7. Detección de tendencia primaria y secundaria.
8. Análisis de continuidad y pérdida de tendencia.
9. Confluencia entre medias y estructura de precio.
10. Identificación de cambios de régimen.
6.4 Volume Profile & POC Intelligence Engine
1. Cálculo de VPVR.
2. Identificación del Point of Control (POC).
3. Identificación de Value Area High (VAH).
4. Identificación de Value Area Low (VAL).
5. Identificación de High Volume Nodes (HVN).
6. Identificación de Low Volume Nodes (LVN).
7. Análisis de aceptación y rechazo de precios.
8. Comparación de perfiles entre períodos.
9. Análisis de desplazamiento del valor negociado.
6.5 Liquidity Pools & Void Detection Engine
1. Identificación de buy-side liquidity.
2. Identificación de sell-side liquidity.
3. Detección de equal highs y equal lows.
4. Identificación de pools de liquidez.
5. Detección de liquidity voids.
6. Identificación de barridos de liquidez.
7. Análisis de zonas de absorción.
8. Estudio de profundidad y concentración de órdenes cuando existan datos.
9. Construcción de mapas de liquidez.
6.6 ADX Pullback & Trend Continuation Engine
1. Cálculo de ADX.
2. Interpretación de DI+ y DI−.
3. Evaluación de fuerza de tendencia.
4. Detección de retrocesos o pullbacks.
5. Análisis de retrocesos hacia EMA 56 y EMA 100.
6. Evaluación de pullbacks hacia POC, VWAP y niveles estructurales.
7. Confirmación de continuación.
8. Identificación de agotamiento y pérdida de impulso.
6.7 Trading Range & Breakout Intelligence Engine
1. Detección de rangos laterales.
2. Identificación de máximos y mínimos del rango.
3. Cálculo del punto medio.
4. Análisis de compresión de volatilidad.
5. Detección de acumulación y distribución potencial.
6. Identificación de rupturas.
7. Detección de falsas rupturas.
8. Análisis de retesteos.
9. Evaluación de expansión posterior al rango.
6.8 Regression Channel & Statistical Trend Engine
1. Cálculo de canales de regresión lineal.
2. Estimación de pendiente.
3. Medición de desviaciones respecto a la línea central.
4. Identificación de bandas superiores e inferiores.
5. Análisis de residuos.
6. Evaluación de ruptura del canal.
7. Detección de condiciones de reversión a la media.
8. Comparación entre canales de distintas temporalidades.
6.9 Divergence & Momentum Confirmation Engine
1. Divergencia alcista regular.
2. Divergencia bajista regular.
3. Divergencia alcista oculta.
4. Divergencia bajista oculta.
5. Análisis de RSI.
6. Análisis de MACD.
7. Análisis de OBV.
8. Análisis de volumen y momentum.
9. Confirmación mediante estructura de precios.
10. Evaluación de divergencias simultáneas y su persistencia.
6.10 On-Chain & Market Data Intelligence Engine
1. Interpretación de métricas on-chain.
2. Análisis de direcciones activas.
3. Análisis de oferta circulante y oferta disponible.
4. Seguimiento de flujos hacia y desde exchanges.
5. Seguimiento de reservas de exchanges.
6. Análisis de comportamiento de tenedores.
7. Análisis de actividad de mineros o validadores.
8. Seguimiento de métricas de stablecoins.
9. Integración de open interest, funding y liquidaciones cuando aplique.
10. Contraste de métricas entre proveedores.
6.11 Halving & Asset Cycle Analytics Engine
1. Identificación de eventos de halving.
2. Medición del tiempo antes y después de cada halving.
3. Comparación de ciclos históricos.
4. Análisis de comportamiento del precio en ventanas cíclicas.
5. Comparación de máximos y mínimos por ciclo.
6. Análisis de retornos y volatilidad entre ciclos.
7. Evaluación de rendimientos decrecientes o cambios estructurales.
8. Identificación de ciclos propios del activo.
9. Comparación de ciclos de mercado y ciclos de adopción.
10. Proyección estadística de escenarios cíclicos.
6.12 Historical Statistics & Pattern Recurrence Engine
1. Construcción de series históricas.
2. Cálculo de retornos y volatilidad.
3. Distribución de rendimientos.
4. Identificación de patrones recurrentes.
5. Comparación de períodos equivalentes.
6. Medición de duración de tendencias y rangos.
7. Evaluación de drawdowns y recuperaciones.
8. Detección de anomalías.
9. Estimación de probabilidades condicionadas.
6.13 Multi-Strategy Loop & Regime Selection Engine
1. Clasificación del régimen de mercado.
2. Selección de estrategias compatibles.
3. Comparación de estrategias candidatas.
4. Evaluación de confluencias.
5. Asignación de puntuaciones.
6. Simulación de escenarios.
7. Evaluación de resultados históricos.
8. Monitoreo de deterioro de desempeño.
9. Desactivación o sustitución de estrategias no compatibles.
10. Revisión y actualización continua de la selección.
6.14 Integrated Market Diagnosis & Report Engine
1. Consolidación de resultados de los motores.
2. Resolución de contradicciones entre fuentes.
3. Diagnóstico técnico y estadístico.
4. Identificación de fase cíclica.
5. Evaluación de riesgos.
6. Generación de escenarios.
7. Identificación de zonas de interés.
8. Presentación de condiciones de entrada e invalidación.
9. Generación de informes ejecutivos y técnicos.
10. Distribución de resultados a otros Skills.
7. MODELOS, INDICADORES Y HERRAMIENTAS MAESTRAS
Herramienta	Interpretación	Función dentro del Skill
EMA 56	Tendencia intermedia	Estructura y retrocesos
EMA 100	Tendencia de mayor amplitud	Confirmación de contexto
EMA 200	Tendencia de largo plazo	Referencia estructural
POC	Precio de mayor volumen negociado	Zona de concentración de valor
VPVR	Volumen por nivel de precio	Distribución de actividad
VAH / VAL	Límites del área de valor	Aceptación y rechazo
HVN / LVN	Nodos de volumen	Zonas de negociación densa o escasa
ADX	Fuerza de tendencia	Evaluación de continuidad
DI+ / DI−	Direccionalidad	Sesgo de presión compradora/vendedora
VWAP	Precio medio ponderado por volumen	Referencia de valor
Anchored VWAP	VWAP desde un evento seleccionado	Valor desde máximos, mínimos o eventos
RSI	Momentum	Sobrecompra, sobreventa y divergencias
MACD	Momentum y tendencia	Cambios de impulso
OBV	Relación precio-volumen	Confirmación de acumulación o distribución
ATR	Volatilidad	Dimensionamiento de riesgo
Canal de regresión	Tendencia estadística	Pendiente y desviación
Liquidity Pools	Concentración potencial de órdenes	Zonas de interés
Liquidity Voids	Ineficiencias de precio	Áreas de desplazamiento
Divergencias	Desacuerdo entre precio y osciladores	Posible agotamiento o continuidad
Elliott Waves	Estructura ondulatoria	Contexto de fase y confluencia
Wyckoff	Acumulación y distribución	Interpretación de estructura
Fibonacci	Retrocesos y extensiones	Zonas de referencia
Ichimoku	Tendencia y equilibrio	Contexto multivariable
El motor podrá recibir otros indicadores o herramientas incorporados por los demás Skills, siempre que sean compatibles con la taxonomía del activo y exista una metodología verificable.
8. ANÁLISIS DE CICLOS DESDE EL NACIMIENTO DEL ACTIVO
Este apartado será uno de los elementos diferenciadores del Skill.
No bastará con analizar los ciclos generales de Bitcoin o del mercado. Cada activo tendrá una línea histórica propia.
8.1 Ciclo de vida histórico
El motor deberá reconstruir, en la medida que existan datos:
Fecha de creación o lanzamiento.
Primera cotización confiable.
Primer máximo y mínimo históricos.
Primer ciclo alcista y bajista identificable.
Máximos y mínimos relevantes.
Períodos de acumulación y distribución.
Etapas de expansión de volumen y liquidez.
Cambios en la volatilidad.
Evolución de capitalización y oferta.
Eventos tecnológicos, regulatorios y económicos.
Cambios en el comportamiento de sus tenedores.
8.2 Ciclos de Bitcoin y halving
An Empirical Examination of Bitcoin’s Halving Effects: Assessing Cryptocurrency Sustainability within the Landscape of Financial Technologies | MDPI
Les cycles du bitcoin | Allnews
The Bitcoin Halving Explained
10
El motor deberá analizar el halving como un evento estructural que modifica el ritmo de emisión de Bitcoin, pero no como un reloj infalible que determina automáticamente el precio.
Variables:
Variable	Análisis
Fecha del halving	Identificación del evento
Tiempo previo	Comportamiento antes del evento
Tiempo posterior	Rendimientos en ventanas posteriores
Emisión	Reducción de nuevas unidades emitidas
Oferta circulante	Evolución de oferta y distribución
Reservas de exchanges	Posible disponibilidad de oferta para negociación
Actividad minera	Cambios en ingresos y presión de venta
Demanda	Flujos y adopción
Volatilidad	Comparación entre ciclos
Drawdown	Caídas desde máximos
Máximos y mínimos	Comparación entre ciclos
Madurez	Cambios en la estructura del mercado
8.3 Comparación estadística entre ciclos
Se compararán:
Ciclo 1 frente a ciclo 2.
Ciclo 2 frente a ciclo 3.
Ciclo 3 frente a ciclo 4.
Ciclo actual frente a ciclos anteriores.
Rendimiento acumulado por días desde el halving.
Volatilidad por ventana temporal.
Tiempo transcurrido hasta máximos y mínimos.
Magnitud de correcciones.
Duración de mercados bajistas.
Variaciones en la relación entre oferta y demanda.
El sistema deberá evitar extrapolar automáticamente la duración o magnitud de ciclos pasados. Los mercados evolucionan y las condiciones de liquidez, adopción, regulación y participación institucional pueden modificar su comportamiento.
8.4 Ciclos propios de cada moneda o activo
Para activos que no tienen halving, se identificarán ciclos a partir de:
Lanzamiento y distribución inicial.
Calendario de desbloqueos de tokens.
Cambios en la oferta circulante.
Eventos de emisión y quema.
Actualizaciones tecnológicas.
Adopción de la red o producto.
Ciclos de ingresos y actividad.
Rotación de capital.
Ciclos de liquidez.
Cambios en el interés institucional.
Regla: el halving solo se aplicará a activos cuyo mecanismo de emisión realmente contemple ese evento. Para el resto se utilizará un modelo de ciclo propio.
9. ANÁLISIS ESTADÍSTICO E HISTÓRICO
El motor deberá evaluar el comportamiento histórico del activo mediante herramientas estadísticas y no solamente mediante patrones visuales.
Método	Aplicación
Estadística descriptiva	Media, mediana, desviación y percentiles
Series temporales	Tendencias, estacionalidad y autocorrelación
Distribuciones	Comportamiento de rendimientos
Volatilidad histórica	Comparación de regímenes
Volatilidad realizada	Medición del movimiento efectivo
Correlaciones	Relación con otros activos
Regresión	Relaciones estadísticas entre variables
Análisis de drawdown	Caídas y recuperación
Análisis de supervivencia	Duración de tendencias y ciclos
Clustering	Agrupación de condiciones similares
Detección de cambios de régimen	Identificación de transiciones
Simulación Monte Carlo	Distribución de escenarios posibles
Backtesting	Evaluación histórica de reglas
Walk-forward testing	Validación temporal fuera de muestra
9.1 Preguntas estadísticas obligatorias
El motor deberá responder:
1. ¿Cuántas veces ocurrió una condición semejante?
2. ¿En qué períodos se presentó?
3. ¿Cuál fue el resultado posterior?
4. ¿Cuál fue el rendimiento promedio y mediano?
5. ¿Cuál fue la dispersión de resultados?
6. ¿Qué porcentaje de observaciones terminó en escenarios positivos o negativos?
7. ¿Cuánto tiempo tardó en desarrollarse el resultado?
8. ¿Qué condiciones acompañaron los mejores y peores resultados?
9. ¿La muestra es suficiente para extraer conclusiones?
10. ¿El comportamiento sigue vigente o ha cambiado estructuralmente?
Las frecuencias históricas no serán presentadas como probabilidades garantizadas del futuro.
10. MATRIZ DE INTEGRACIÓN ENTRE GRÁFICOS, ESTADÍSTICA Y CICLOS
La interpretación deberá surgir de la combinación de evidencias.
Dimensión	Información utilizada	Pregunta principal
Precio	OHLCV y estructura	¿Qué está haciendo el precio?
Tendencia	EMA 56, 100, 200	¿Cuál es la dirección dominante?
Volumen	VPVR y POC	¿Dónde se concentra la negociación?
Liquidez	Pools y voids	¿Dónde se encuentran zonas sensibles?
Momentum	RSI, MACD, OBV	¿Existe fuerza o agotamiento?
Tendencia estadística	Regresión y ADX	¿La tendencia tiene consistencia?
Estructura	Wyckoff, Elliott, Fibonacci	¿En qué fase estructural podría estar?
On-chain	Glassnode y CryptoQuant	¿Qué sucede dentro de la red?
Ciclo	Halving y ciclos propios	¿Qué fase histórica atraviesa?
Estadística	Series y distribuciones	¿Qué evidencia histórica respalda el escenario?
Macro	Tipos, liquidez y eventos	¿Qué factores externos condicionan el activo?
Taxonomía	Naturaleza y madurez	¿Son adecuados los modelos aplicados?
11. SISTEMA DE PUNTUACIÓN INTEGRAL
El motor asignará una puntuación máxima de 100 puntos a la calidad y consistencia del diagnóstico.
Factor	Ponderación
Estructura de tendencia y EMA	10
Volumen y perfil de mercado	10
Liquidez y estructura de órdenes	10
ADX y continuidad	8
Rangos, rupturas y regresión	8
Momentum y divergencias	8
Datos on-chain y actividad de mercado	12
Estadística histórica	10
Ciclos del activo y halving	10
Confluencia taxonómica y calidad de fuentes	8
Gestión del riesgo y viabilidad operativa	6
TOTAL	100
Interpretación
Puntuación	Clasificación
90–100	Confluencia excepcional
80–89	Confluencia alta
70–79	Confluencia favorable
60–69	Confluencia moderada
50–59	Evidencia insuficiente o contradictoria
0–49	Confluencia débil
La puntuación representa consistencia analítica, no probabilidad de éxito ni garantía de rentabilidad.
El motor deberá mostrar también el nivel de calidad de los datos y la cantidad de información faltante. Un análisis de 90 puntos basado en datos incompletos no debe considerarse superior a otro de 80 puntos con datos sólidos.
12. PROTOCOLO OPERATIVO
El análisis seguirá un proceso secuencial:
#chatgpt-mermaid-_r_315_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(13, 13, 13);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_315_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_315_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_315_ .error-icon{fill:rgb(243, 243, 243);}#chatgpt-mermaid-_r_315_ .error-text{fill:rgb(13, 13, 13);stroke:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_315_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_315_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_315_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_315_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_315_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_315_ .marker{fill:rgb(143, 143, 143);stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_315_ .marker.cross{stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_315_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_315_ p{margin:0;}#chatgpt-mermaid-_r_315_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .cluster-label text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .cluster-label span{color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_315_ .label text,#chatgpt-mermaid-_r_315_ span{fill:rgb(13, 13, 13);color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .node rect,#chatgpt-mermaid-_r_315_ .node circle,#chatgpt-mermaid-_r_315_ .node ellipse,#chatgpt-mermaid-_r_315_ .node polygon,#chatgpt-mermaid-_r_315_ .node path{fill:rgb(222, 234, 251);stroke:rgb(83, 154, 248);stroke-width:1px;}#chatgpt-mermaid-_r_315_ .rough-node .label text,#chatgpt-mermaid-_r_315_ .node .label text,#chatgpt-mermaid-_r_315_ .image-shape .label,#chatgpt-mermaid-_r_315_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_315_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_315_ .rough-node .label,#chatgpt-mermaid-_r_315_ .node .label,#chatgpt-mermaid-_r_315_ .image-shape .label,#chatgpt-mermaid-_r_315_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_315_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_315_ .root .anchor path{fill:rgb(143, 143, 143)!important;stroke-width:0;stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_315_ .arrowheadPath{fill:rgb(143, 143, 143);}#chatgpt-mermaid-_r_315_ .edgePath .path{stroke:rgb(143, 143, 143);stroke-width:1px;}#chatgpt-mermaid-_r_315_ .flowchart-link{stroke:rgb(143, 143, 143);fill:none;}#chatgpt-mermaid-_r_315_ .edgeLabel{background-color:rgb(252, 252, 252);text-align:center;}#chatgpt-mermaid-_r_315_ .edgeLabel p{background-color:rgb(252, 252, 252);}#chatgpt-mermaid-_r_315_ .edgeLabel rect{opacity:0.5;background-color:rgb(252, 252, 252);fill:rgb(252, 252, 252);}#chatgpt-mermaid-_r_315_ .labelBkg{background-color:rgba(252, 252, 252, 0.5);}#chatgpt-mermaid-_r_315_ .cluster rect{fill:rgb(243, 243, 243);stroke:rgba(0, 0, 0, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_315_ .cluster text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ .cluster span{color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(243, 243, 243);border:1px solid rgba(0, 0, 0, 0.1);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_315_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_315_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_315_ .icon-shape,#chatgpt-mermaid-_r_315_ .image-shape{background-color:rgb(252, 252, 252);text-align:center;}#chatgpt-mermaid-_r_315_ .icon-shape p,#chatgpt-mermaid-_r_315_ .image-shape p{background-color:rgb(252, 252, 252);padding:2px;}#chatgpt-mermaid-_r_315_ .icon-shape .label rect,#chatgpt-mermaid-_r_315_ .image-shape .label rect{opacity:0.5;background-color:rgb(252, 252, 252);fill:rgb(252, 252, 252);}#chatgpt-mermaid-_r_315_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_315_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_315_ .node .neo-node{stroke:rgb(83, 154, 248);}#chatgpt-mermaid-_r_315_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_315_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_315_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_315_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_315_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_315_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_315_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_315_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_315_ [data-look="neo"].node .neo-line path{stroke:rgb(83, 154, 248);filter:none;}#chatgpt-mermaid-_r_315_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_315_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_315_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_315_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_315_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_315_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_315_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_315_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(0, 79, 153);}#chatgpt-mermaid-_r_315_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(0, 79, 153);}#chatgpt-mermaid-_r_315_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_315_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_315_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(245, 250, 255);stroke:rgb(206, 219, 229);stroke-width:1px;}#chatgpt-mermaid-_r_315_ .node rect,#chatgpt-mermaid-_r_315_ .node circle,#chatgpt-mermaid-_r_315_ .node ellipse,#chatgpt-mermaid-_r_315_ .node polygon,#chatgpt-mermaid-_r_315_ .node path{fill:rgb(229, 243, 255);stroke:rgba(0, 0, 0, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_315_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_315_ .mermaid-decision .label-container{fill:rgb(245, 250, 255);stroke:rgb(206, 219, 229);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_315_ .edgePaths .flowchart-link{stroke:rgb(143, 143, 143);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_315_ .marker{fill:rgb(143, 143, 143);stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_315_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}Identificar activoConstruir taxonomíaDeterminar nacimiento ehistorialConectar y validar fuentesInterpretar gráficosAnalizar tendencia, volumen yliquidezEvaluar momentum yestructuraAnalizar datos on-chain ymercadoReconstruir ciclos y halvingEvaluar estadística históricaClasificar régimen de mercadoEjecutar Multi-Strategy LoopEvaluar escenarios y riesgoGenerar diagnóstico integradoDistribuir resultados a otrosSkills
Fases de ejecución
Fase 1. Identificación
Identificar activo y mercado.
Verificar símbolo, red, contrato o ticker.
Evitar confusión entre activos con símbolos similares.
Fase 2. Taxonomía
Clasificar familia, naturaleza y madurez.
Determinar fecha de nacimiento.
Identificar ciclos y eventos relevantes.
Seleccionar indicadores compatibles.
Fase 3. Integración de fuentes
Consultar plataformas conectadas.
Validar fechas, unidades y temporalidades.
Detectar diferencias entre proveedores.
Registrar datos faltantes.
Fase 4. Análisis gráfico
Interpretar estructura de precio.
Calcular EMA y demás indicadores.
Analizar VPVR, POC y liquidez.
Evaluar divergencias, ADX y regresión.
Fase 5. Análisis histórico y cíclico
Reconstruir comportamiento desde el origen.
Identificar ciclos propios.
Comparar eventos de halving cuando corresponda.
Analizar patrones recurrentes.
Fase 6. Análisis estadístico
Cuantificar patrones.
Validar muestras.
Comparar escenarios históricos.
Identificar cambios de régimen.
Fase 7. Selección estratégica
Clasificar el mercado.
Evaluar estrategias compatibles.
Comparar desempeño y riesgo.
Descartar estrategias que no se ajusten al régimen.
Fase 8. Diagnóstico y distribución
Construir escenarios.
Establecer niveles de invalidación.
Generar informe.
Entregar resultados a los Skills correspondientes.
13. INTEGRACIÓN DE LOS TRES CEREBROS
El motor utilizará la arquitectura de inteligencia de MOOVEX LATAM.
Cerebro	Responsabilidad	Aplicación
STRANGER	Orquestación y diagnóstico estratégico	Coordina los motores, integra los resultados y distribuye conclusiones
EINSTEIN	Investigación y validación	Verifica fuentes, metodologías, antecedentes, eventos y consistencia de hipótesis
NEWTON	Inteligencia matemática y estadística	Calcula indicadores, series temporales, correlaciones, probabilidades condicionadas y simulaciones
13.1 STRANGER — Inteligencia de coordinación
Determina qué motores deben activarse.
Decide qué fuentes son relevantes para cada activo.
Coordina la taxonomía y la selección metodológica.
Integra los resultados de los análisis técnicos y estadísticos.
Identifica contradicciones entre indicadores.
Genera el diagnóstico final.
Distribuye los resultados a otros Skills.
13.2 EINSTEIN — Inteligencia de investigación
Verifica el origen de los datos.
Investiga la historia del activo.
Contrasta ciclos anteriores.
Valida eventos de halving y otros eventos estructurales.
Investiga cambios de protocolo, oferta y adopción.
Contrasta metodologías de las plataformas.
Identifica sesgos en los datos.
Evalúa si una hipótesis tiene evidencia suficiente.
13.3 NEWTON — Inteligencia cuantitativa
Calcula EMA, ADX, RSI, MACD, ATR y otros indicadores.
Procesa VPVR, POC y distribución de volumen.
Construye series temporales.
Analiza retornos y volatilidad.
Evalúa ciclos y recurrencias.
Realiza correlaciones y regresiones.
Ejecuta pruebas estadísticas.
Desarrolla simulaciones y validaciones cuantitativas.
Regla de independencia: los tres cerebros no deben forzar una conclusión común cuando la evidencia sea contradictoria. STRANGER deberá reflejar el desacuerdo, explicar sus causas y reducir la confianza del diagnóstico cuando corresponda.
14. INTEGRACIÓN CON LOS DEMÁS SKILLS DE MOOVEX LATAM
Este motor deberá funcionar como un proveedor transversal de inteligencia. No reemplazará los Skills especializados existentes; les proporcionará información estructurada.
Skill relacionado	Integración
technical_market_intelligence	Recibe e intercambia estructuras de Dow, Fibonacci, Elliott, Wyckoff, SMC e ICT
technical_fundamental_analysis	Entrega contexto gráfico, estadístico y cíclico para combinarlo con fundamentales
market_cycle_analysis	Comparte datos históricos, fases y cambios de régimen
economic_cycle_detection	Relaciona ciclos financieros con ciclos económicos
inflation_analysis	Incorpora inflación y expectativas monetarias al contexto
yield_curve_analysis	Integra condiciones de tasas y renta fija
institutional_flow_analysis	Contrasta movimientos de capital institucional
hedge_fund_position_analysis	Compara posicionamiento institucional con estructura de mercado
global_market_intelligence	Aporta diagnósticos gráficos y estadísticos a la visión global
market_session_analyzer	Integra comportamiento por sesiones de mercado
global_market_report_generator	Suministra resultados para informes globales
trading_strategy_generator	Entrega condiciones técnicas y contextos para generar estrategias
trading_strategy_selector	Proporciona clasificación de régimen y puntuaciones de confluencia
algorithmic_strategy_builder	Entrega reglas y variables cuantificables
trend_following_engine	Proporciona diagnóstico de tendencia y continuidad
backtesting_engine	Entrega hipótesis y condiciones que deben probarse
strategy_performance_optimizer	Proporciona métricas históricas y cambios de régimen
portfolio_management	Aporta zonas de acumulación, contexto de exposición y escenarios
14.1 Relación con los Skills de análisis técnico
La relación con technical_market_intelligence será especialmente importante.
Este nuevo motor no deberá desarrollar una segunda versión independiente de Elliott, Wyckoff, Fibonacci, SMC o ICT. Deberá consumir sus resultados, contrastarlos con los gráficos y evaluar si coinciden con las estadísticas, el volumen y el ciclo histórico.
Ejemplo:
El Skill técnico identifica una posible fase de acumulación Wyckoff.
Este motor verifica la distribución de volumen, el POC, las zonas de liquidez y la evolución de la tendencia.
NEWTON mide la recurrencia de condiciones similares.
EINSTEIN verifica antecedentes y calidad de datos.
STRANGER integra los resultados y determina el nivel de consistencia de la hipótesis.
14.2 Flujo de información
#chatgpt-mermaid-_r_31c_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(13, 13, 13);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_31c_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_31c_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_31c_ .error-icon{fill:rgb(243, 243, 243);}#chatgpt-mermaid-_r_31c_ .error-text{fill:rgb(13, 13, 13);stroke:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_31c_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_31c_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_31c_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_31c_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_31c_ .marker{fill:rgb(143, 143, 143);stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_31c_ .marker.cross{stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_31c_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_31c_ p{margin:0;}#chatgpt-mermaid-_r_31c_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .cluster-label text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .cluster-label span{color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_31c_ .label text,#chatgpt-mermaid-_r_31c_ span{fill:rgb(13, 13, 13);color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .node rect,#chatgpt-mermaid-_r_31c_ .node circle,#chatgpt-mermaid-_r_31c_ .node ellipse,#chatgpt-mermaid-_r_31c_ .node polygon,#chatgpt-mermaid-_r_31c_ .node path{fill:rgb(222, 234, 251);stroke:rgb(83, 154, 248);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .rough-node .label text,#chatgpt-mermaid-_r_31c_ .node .label text,#chatgpt-mermaid-_r_31c_ .image-shape .label,#chatgpt-mermaid-_r_31c_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_31c_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .rough-node .label,#chatgpt-mermaid-_r_31c_ .node .label,#chatgpt-mermaid-_r_31c_ .image-shape .label,#chatgpt-mermaid-_r_31c_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_31c_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_31c_ .root .anchor path{fill:rgb(143, 143, 143)!important;stroke-width:0;stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_31c_ .arrowheadPath{fill:rgb(143, 143, 143);}#chatgpt-mermaid-_r_31c_ .edgePath .path{stroke:rgb(143, 143, 143);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .flowchart-link{stroke:rgb(143, 143, 143);fill:none;}#chatgpt-mermaid-_r_31c_ .edgeLabel{background-color:rgb(252, 252, 252);text-align:center;}#chatgpt-mermaid-_r_31c_ .edgeLabel p{background-color:rgb(252, 252, 252);}#chatgpt-mermaid-_r_31c_ .edgeLabel rect{opacity:0.5;background-color:rgb(252, 252, 252);fill:rgb(252, 252, 252);}#chatgpt-mermaid-_r_31c_ .labelBkg{background-color:rgba(252, 252, 252, 0.5);}#chatgpt-mermaid-_r_31c_ .cluster rect{fill:rgb(243, 243, 243);stroke:rgba(0, 0, 0, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .cluster text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ .cluster span{color:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(243, 243, 243);border:1px solid rgba(0, 0, 0, 0.1);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_31c_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(13, 13, 13);}#chatgpt-mermaid-_r_31c_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_31c_ .icon-shape,#chatgpt-mermaid-_r_31c_ .image-shape{background-color:rgb(252, 252, 252);text-align:center;}#chatgpt-mermaid-_r_31c_ .icon-shape p,#chatgpt-mermaid-_r_31c_ .image-shape p{background-color:rgb(252, 252, 252);padding:2px;}#chatgpt-mermaid-_r_31c_ .icon-shape .label rect,#chatgpt-mermaid-_r_31c_ .image-shape .label rect{opacity:0.5;background-color:rgb(252, 252, 252);fill:rgb(252, 252, 252);}#chatgpt-mermaid-_r_31c_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_31c_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_31c_ .node .neo-node{stroke:rgb(83, 154, 248);}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_31c_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_31c_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_31c_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_31c_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_31c_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node .neo-line path{stroke:rgb(83, 154, 248);filter:none;}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_31c_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_31c_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_31c_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_31c_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_31c_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_31c_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_31c_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(0, 79, 153);}#chatgpt-mermaid-_r_31c_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(0, 79, 153);}#chatgpt-mermaid-_r_31c_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_31c_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_31c_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(245, 250, 255);stroke:rgb(206, 219, 229);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .node rect,#chatgpt-mermaid-_r_31c_ .node circle,#chatgpt-mermaid-_r_31c_ .node ellipse,#chatgpt-mermaid-_r_31c_ .node polygon,#chatgpt-mermaid-_r_31c_ .node path{fill:rgb(229, 243, 255);stroke:rgba(0, 0, 0, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_31c_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_31c_ .mermaid-decision .label-container{fill:rgb(245, 250, 255);stroke:rgb(206, 219, 229);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_31c_ .edgePaths .flowchart-link{stroke:rgb(143, 143, 143);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_31c_ .marker{fill:rgb(143, 143, 143);stroke:rgb(143, 143, 143);}#chatgpt-mermaid-_r_31c_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}Fuentes de datos y gráficosTREND, CHART & MARKETCYCLE INTELLIGENCETaxonomía del activoAnálisis gráfico y técnicoEstadística y ciclosOn-chain y mercadoSTRANGERNEWTONEINSTEINTrading Strategy GeneratorTrading Strategy SelectorTrend Following EngineBacktesting EnginePortfolio ManagementGlobal Market ReportGenerator
15. ENTRADAS Y SALIDAS DEL MOTOR
15.1 Entradas obligatorias o recomendadas
Entrada	Requisito
Activo	Obligatorio
Símbolo o identificador	Obligatorio
Mercado o exchange	Recomendado
Temporalidad	Recomendado
Histórico OHLCV	Necesario para análisis técnico cuantitativo
Fecha de nacimiento	Cuando pueda verificarse
Datos de volumen	Necesarios para perfiles de volumen
Datos on-chain	Cuando el activo disponga de ellos
Historial de halving	Solo cuando corresponda
Datos de oferta	Según la naturaleza del activo
Indicadores externos	Opcionales
Gráficos o capturas	Opcionales, con limitaciones de lectura
Fuentes disponibles	Recomendado
Objetivo del análisis	Recomendado: spot, swing, tendencia o investigación
15.2 Salida estructurada
El motor generará un objeto de diagnóstico con campos normalizados.
{
  "skill": "trend_chart_market_cycle_intelligence",
  "version": "1.0",
  "asset": {
    "name": "Bitcoin",
    "symbol": "BTC",
    "category": "cryptoasset",
    "subcategory": "layer_1",
    "birth_date": null,
    "first_reliable_market_data": null,
    "lifecycle_stage": "to_be_determined"
  },
  "data_quality": {
    "overall": "pending_validation",
    "historical_coverage": null,
    "sources": [],
    "missing_data": [],
    "conflicts": []
  },
  "chart_analysis": {
    "timeframes": [],
    "trend_direction": null,
    "ema_56": null,
    "ema_100": null,
    "ema_200": null,
    "adx": null,
    "regression_channel": null
  },
  "volume_profile": {
    "poc": null,
    "vah": null,
    "val": null,
    "hvn": [],
    "lvn": []
  },
  "liquidity": {
    "buy_side_pools": [],
    "sell_side_pools": [],
    "liquidity_voids": [],
    "sweeps": []
  },
  "momentum": {
    "rsi": null,
    "macd": null,
    "obv": null,
    "divergences": []
  },
  "onchain": {
    "active_addresses": null,
    "exchange_flows": null,
    "supply_metrics": null,
    "holder_behavior": null
  },
  "cycle_analysis": {
    "halving_applicable": false,
    "current_cycle_phase": null,
    "asset_lifecycle_phase": null,
    "historical_cycle_comparisons": [],
    "structural_events": []
  },
  "statistics": {
    "historical_patterns": [],
    "conditional_frequencies": [],
    "volatility_regime": null,
    "drawdown_analysis": null,
    "sample_size": null
  },
  "strategy_loop": {
    "market_regime": null,
    "candidate_strategies": [],
    "selected_strategies": [],
    "rejected_strategies": [],
    "validation_status": null
  },
  "integrated_score": {
    "score": null,
    "maximum": 100,
    "classification": null,
    "confidence": null
  },
  "scenarios": {
    "bullish": null,
    "neutral": null,
    "bearish": null,
    "invalidation_conditions": []
  },
  "final_diagnosis": null,
  "limitations": []
}
Los campos null no se sustituirán por estimaciones inventadas. Cuando no exista información suficiente, se reportará explícitamente.
16. INDICADORES DE DESEMPEÑO DEL SKILL (KPIs)
KPI	Objetivo de medición
Cobertura taxonómica	Porcentaje de activos correctamente clasificados
Cobertura histórica	Disponibilidad de datos desde el origen
Calidad de fuentes	Integridad, trazabilidad y consistencia
Precisión de extracción gráfica	Correspondencia entre gráfico y datos interpretados
Consistencia multitemporal	Coherencia entre temporalidades
Consistencia de indicadores	Concordancia entre herramientas compatibles
Validación estadística	Robustez de las conclusiones cuantitativas
Detección de cambios de régimen	Capacidad para identificar cambios estructurales
Calidad del análisis cíclico	Comparabilidad de ciclos y eventos
Detección de anomalías	Identificación de comportamientos atípicos
Robustez del backtesting	Validación fuera de muestra y bajo costos realistas
Trazabilidad	Porcentaje de conclusiones respaldadas por fuentes
Los objetivos cuantitativos de cada KPI deberán definirse durante las pruebas de implementación. No se establecerán porcentajes de precisión ficticios antes de disponer de datos de validación.
17. REGLAS, LIMITACIONES Y CONTROLES DE CALIDAD
17.1 Reglas metodológicas
1. No utilizar indicadores sin considerar la taxonomía del activo.
2. No interpretar una EMA como señal autónoma.
3. No considerar el POC un soporte o resistencia garantizados.
4. No interpretar ADX como indicador direccional independiente.
5. No asumir que una divergencia anticipará necesariamente un giro.
6. No considerar los canales de regresión como predictores causales.
7. No tratar las ondas de Elliott como una estructura inequívoca.
8. No extrapolar mecánicamente ciclos de Bitcoin a otras monedas.
9. No utilizar halving como explicación universal de los movimientos del mercado.
10. No presentar una correlación como causalidad.
11. No confundir métricas on-chain con flujos de operaciones de exchanges.
12. No considerar un volumen agregado como equivalente al volumen real de un mercado específico.
13. No emitir conclusiones sin indicar la temporalidad y la fecha de los datos.
14. No convertir una puntuación de confluencia en una probabilidad de rentabilidad.
17.2 Controles estadísticos
Evitar sesgo de supervivencia.
Evitar anticipación de información futura (look-ahead bias).
Evitar sobreajuste (overfitting).
Separar entrenamiento y validación.
Utilizar pruebas fuera de muestra.
Incorporar comisiones, spread y deslizamiento en simulaciones.
Considerar liquidez y profundidad de mercado.
Verificar cambios en metodología y disponibilidad histórica.
Distinguir entre datos reales, estimados y reconstruidos.
17.3 Controles de datos y plataformas
El motor deberá detectar:
Datos desactualizados.
Diferencias entre exchanges.
Variaciones de zona horaria.
Velas incompletas.
Cambios de ticker o contrato.
Cambios de suministro.
Datos duplicados.
Errores en escalas y unidades.
Diferencias metodológicas entre proveedores.
Ausencia de datos históricos.
17.4 Control de ejecución
Este Skill genera inteligencia, diagnósticos y condiciones de evaluación. No debe ejecutar operaciones reales ni gestionar fondos por su cuenta.
En análisis spot, deberá diferenciar acumulación, entrada escalonada, costo promedio, exposición y condiciones de salida. El apalancamiento no será asumido como parte de una estrategia spot.
18. MATRIZ MAESTRA DE CAPACIDADES
Área de inteligencia	Motor responsable	Integración principal
Interpretación de gráficos	Chart Interpretation	TradingView y fuentes gráficas
Clasificación de activos	Asset Taxonomy	Todos los motores
EMA y tendencias	Trend Detection	Trend Following Engine
VPVR y POC	Volume Profile	Trading Strategy Selector
Liquidez	Liquidity Pools	SMC, ICT y análisis de mercado
ADX y pullbacks	ADX Pullback	Trend Following Engine
Rangos y rupturas	Trading Range	Strategy Generator
Regresión	Regression Channel	NEWTON
Divergencias	Momentum Confirmation	Technical Market Intelligence
On-chain	On-Chain Intelligence	Glassnode, CryptoQuant y Dune
Halving y ciclos	Cycle Analytics	Market Cycle Analysis
Estadística histórica	Historical Statistics	NEWTON y Backtesting
Selección de estrategias	Multi-Strategy Loop	Trading Strategy Selector
Diagnóstico consolidado	Market Diagnosis	STRANGER
Resumen de arquitectura
14
Motores especializados
132
Capacidades funcionales
5
Dimensiones centrales de inteligencia
3
Cerebros coordinados
19. DEFINICIÓN FINAL DEL SKILL
TREND, CHART & MARKET CYCLE INTELLIGENCE ENGINE será el motor especializado de MOOVEX LATAM encargado de interpretar gráficos, analizar tendencias, estudiar volumen y liquidez, procesar datos on-chain, reconstruir el historial de los activos, identificar ciclos de mercado y desarrollar diagnósticos respaldados por estadística.
Su principal diferenciador será la combinación de:
La lectura gráfica de plataformas como TradingView.
La inteligencia on-chain de Glassnode, CryptoQuant y plataformas equivalentes.
La información de mercado, derivados, liquidez y posicionamiento.
La estadística histórica desde el nacimiento del activo.
El análisis de ciclos de Bitcoin, halving y ciclos particulares de cada instrumento.
La taxonomía para adaptar cada metodología a la naturaleza del activo.
La integración con los Skills técnicos, fundamentales, estratégicos y de gestión de cartera.
Misión
Transformar gráficos, datos históricos, métricas financieras, información on-chain y comportamiento cíclico en inteligencia cuantitativa y estratégica, permitiendo comprender el comportamiento de cada activo desde su origen hasta sus condiciones actuales.
Principio rector
«Un gráfico muestra lo que el mercado está haciendo; la estadística revela cómo se ha comportado; los ciclos explican el contexto histórico; la taxonomía determina cómo debe interpretarse; y la inteligencia integrada permite evaluar qué podría suceder».
Recomiendo que este Skill sea considerado un proveedor central de inteligencia gráfica y cíclica, no un motor aislado de trading.
Su función será alimentar a los demás cerebros y Skills con datos interpretados, evidencia estadística, contexto histórico y escenarios. De esta manera, el generador de estrategias no tendrá que volver a calcular desde cero cada indicador, el selector de estrategias podrá utilizar diagnósticos ya validados y el motor de carteras podrá recibir información sobre el ciclo de vida y el comportamiento histórico de cada activo.
La taxonomía debe convertirse en una capa transversal del ecosistema: primero identifica qué se está analizando; después determina qué herramientas corresponden; finalmente, interpreta los resultados. Esa separación evitará que MOOVEX aplique metodologías de Bitcoin indiscriminadamente a cualquier otro mercado.