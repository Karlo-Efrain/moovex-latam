TRADING STRATEGY GENERATOR
IDENTIFICADOR TÉCNICO	trading_strategy_generator
NOMBRE DEL SKILL	Trading Strategy Generator
VERSIÓN	1
ESTADO	Documento de diseño para implementación
TIPO	Skill especializado
CATEGORÍA	Premium
ECOSISTEMA	MOOVEX LATAM
CEREBRO COORDINADOR	DR-STRANGE
MOTOR DE RAZONAMIENTO	EINSTEIN
INFRAESTRUCTURA	newton
ESPECIALIDAD	Diseño, construcción, evaluación y optimización de estrategias de trading
FECHA DE DISEÑO	21/12/2026
1. PROPÓSITO GENERAL
trading_strategy_generator es un skill especializado en el diseño y generación de estrategias de trading sistemáticas, discrecionales asistidas y cuantitativas, adaptadas a diferentes condiciones de mercado, instrumentos financieros, horizontes temporales y perfiles de riesgo.
Su función es transformar información de mercado, indicadores técnicos, variables macroeconómicas, estructura de precios, liquidez, volatilidad y comportamiento institucional en estrategias de trading estructuradas, con reglas explícitas de entrada, salida, gestión de posiciones, control de riesgo y evaluación de resultados.
No se limita a identificar señales de compra o venta. Construye metodologías operativas completas que determinan:
Qué activo operar.
En qué condiciones operar.
Qué metodología utilizar.
Cuándo abrir una posición.
Dónde establecer invalidaciones.
Cómo calcular el tamaño de la posición.
Dónde tomar beneficios.
Cómo proteger el capital.
Cuándo evitar operar.
Cómo evaluar y mejorar la estrategia.
Objetivo central: generar estrategias de trading coherentes, medibles, reproducibles y adaptables a diferentes regímenes de mercado, priorizando la preservación del capital y la relación entre rentabilidad esperada y riesgo asumido.
2. UNIVERSO DE ACTIVOS Y MERCADOS
El skill debe generar estrategias para diferentes clases de activos, considerando las particularidades de cada instrumento.
CLASE DE ACTIVO	INSTRUMENTOS	APLICACIÓN ESTRATÉGICA
Criptomonedas	BTC, ETH y altcoins	Spot, swing, momentum, reversión y futuros
Divisas (FX)	EUR/USD, GBP/USD, USD/JPY y pares emergentes	Tendencias, diferenciales macroeconómicos y volatilidad
Índices bursátiles	S&P 500, Nasdaq 100, Dow Jones, DAX	Momentum, rotación sectorial y estrategias direccionales
Acciones	Empresas cotizadas globales	Swing trading, crecimiento, valor y momentum
ETF	ETF de índices, sectores, bonos y materias primas	Estrategias de asignación táctica y seguimiento de tendencias
Materias primas	Petróleo, gas natural, productos agrícolas	Estrategias basadas en oferta, demanda y ciclos
Metales preciosos	Oro y plata	Cobertura, tendencias macroeconómicas y refugio de valor
Metales industriales	Cobre, aluminio, níquel y otros	Ciclos industriales y demanda global
Bonos	Bonos soberanos y corporativos	Estrategias de tasas, duración y diferenciales
Futuros	Futuros financieros y de materias primas	Estrategias direccionales, spreads y cobertura
Opciones	Calls, puts y estrategias combinadas	Volatilidad, cobertura y estructuras de riesgo definido
Control: cada estrategia debe respetar las características contractuales, horarios, liquidez, costos, apalancamiento y riesgos propios del instrumento.
3. TIPOS DE ESTRATEGIAS QUE PUEDE GENERAR
TIPO DE ESTRATEGIA	DESCRIPCIÓN	HORIZONTE HABITUAL
Scalping	Captura movimientos pequeños y frecuentes	Segundos a minutos
Day Trading	Operaciones abiertas y cerradas dentro de una sesión	Minutos a horas
Swing Trading	Aprovecha movimientos intermedios del mercado	Días a semanas
Position Trading	Busca tendencias de mayor duración	Semanas a meses
Trend Following	Sigue tendencias confirmadas	Variable
Momentum Trading	Opera aceleraciones del precio y fortaleza relativa	Corto y mediano plazo
Mean Reversion	Busca retornos hacia una media estadística	Corto y mediano plazo
Breakout Trading	Opera rupturas de niveles y estructuras relevantes	Corto y mediano plazo
Pullback Trading	Busca entradas durante retrocesos de tendencias	Variable
Range Trading	Opera límites de rangos laterales	Corto y mediano plazo
Arbitrage Strategy	Identifica discrepancias de precios entre mercados o instrumentos	Variable
Pairs Trading	Opera divergencias y convergencias entre activos relacionados	Mediano plazo
Event Driven	Aprovecha cambios derivados de eventos económicos o corporativos	Variable
Macro Trading	Construye posiciones a partir de escenarios macroeconómicos	Mediano y largo plazo
Quantitative Trading	Utiliza modelos matemáticos y estadísticos	Variable
Systematic Trading	Aplica reglas predefinidas y reproducibles	Variable
Hedging Strategy	Reduce o compensa exposiciones existentes	Según cobertura
Multi-Strategy	Combina metodologías bajo reglas de asignación y riesgo	Variable
4. ARQUITECTURA DE GENERACIÓN ESTRATÉGICA
El skill debe seguir una arquitectura de análisis que evite generar estrategias basadas en indicadores aislados o señales sin contexto.
CAPA	FUNCIÓN	RESULTADO
1. Contexto de mercado	Identificar condiciones macroeconómicas y financieras	Contexto operativo
2. Clasificación del régimen	Determinar tendencia, lateralidad, volatilidad o transición	Régimen identificado
3. Selección de activos	Identificar instrumentos con condiciones favorables	Universo de oportunidades
4. Selección metodológica	Elegir el tipo de estrategia apropiado	Metodología seleccionada
5. Construcción técnica	Definir entradas, salidas y condiciones de confirmación	Reglas operativas
6. Gestión del riesgo	Calcular exposición, tamaño y pérdidas potenciales	Parámetros de protección
7. Evaluación cuantitativa	Medir rentabilidad potencial y riesgo	Perfil estadístico
8. Validación	Realizar backtesting y pruebas de robustez	Estrategia evaluada
9. Optimización	Ajustar parámetros sin sobreajustar	Configuración optimizada
10. Generación final	Documentar y entregar la estrategia	Plan operativo completo
5. ANÁLISIS DEL RÉGIMEN DE MERCADO
Antes de generar una estrategia, el skill debe identificar el entorno dominante.
RÉGIMEN	CARACTERÍSTICAS	ESTRATEGIAS COMPATIBLES	RIESGO PRINCIPAL
Tendencia alcista	Máximos y mínimos crecientes	Trend Following, Pullback, Momentum	Entrar demasiado tarde
Tendencia bajista	Máximos y mínimos decrecientes	Trend Following bajista, Breakout	Rebotes violentos
Lateral	Precio contenido en un rango	Mean Reversion, Range Trading	Rupturas falsas
Alta volatilidad	Movimientos amplios e irregulares	Breakout selectivo, Event Driven	Slippage y pérdidas aceleradas
Baja volatilidad	Compresión de rangos y movimientos limitados	Range Trading, estrategias de compresión	Falsas señales
Transición	Cambio de tendencia o estructura	Breakout, estrategias de confirmación	Cambio de régimen no confirmado
Crisis o estrés	Dislocaciones, iliquidez y correlaciones inestables	Cobertura, reducción de exposición	Pérdidas extraordinarias
El skill debe identificar cuándo una estrategia no es apropiada para el régimen actual y recomendar no operar cuando no existan condiciones suficientes.
6. VARIABLES DE ANÁLISIS PARA GENERAR ESTRATEGIAS
6.1. Variables técnicas
VARIABLE	INDICADORES / HERRAMIENTAS	APLICACIÓN
Tendencia	SMA, EMA, ADX	Identificar dirección y fortaleza
Momentum	RSI, MACD, ROC	Medir aceleración y desaceleración
Volatilidad	ATR, Bollinger Bands, desviación estándar	Dimensionar stops y objetivos
Estructura de mercado	HH, HL, LH, LL, BOS, CHoCH	Identificar cambios estructurales
Soportes y resistencias	Pivots, zonas de reacción, niveles históricos	Definir áreas de decisión
Volumen	Volumen relativo, OBV, VWAP	Confirmar participación
Liquidez	Pools de liquidez, barridos, profundidad	Identificar zonas de concentración de órdenes
Tendencia intradía	VWAP, EMA, apertura y cierre de sesión	Determinar sesgo operativo
Oscilación	Estocástico, CCI	Identificar condiciones extremas
Niveles de Fibonacci	Retrocesos y extensiones	Evaluar zonas potenciales de reacción
6.2. Variables macroeconómicas y fundamentales
VARIABLE	FUENTE DE INFORMACIÓN	IMPACTO EN LA ESTRATEGIA
Inflación	CPI, PCE, IPP	Expectativas de tasas y poder adquisitivo
Tasas de interés	Bancos centrales, bonos soberanos	Costo de capital y valoración
Política monetaria	Fed, BCE, BoE y otros bancos centrales	Dirección de liquidez
Crecimiento económico	PIB, PMI, producción industrial	Ciclo económico
Empleo	Nóminas, desempleo, salarios	Fortaleza económica
Liquidez global	Balances de bancos centrales y condiciones financieras	Disponibilidad de capital
Geopolítica	Conflictos, sanciones y tensiones comerciales	Riesgo de eventos
Resultados corporativos	Estados financieros y guidance	Valoración de acciones
Flujos institucionales	ETF, fondos y reportes disponibles	Participación de grandes capitales
Correlaciones	DXY, bonos, oro, índices y criptoactivos	Confirmación o divergencia macro
6.3. Variables de mercado y ejecución
Spread bid-ask.
Profundidad del libro de órdenes.
Volumen negociado.
Liquidez disponible.
Slippage estimado.
Comisiones y tarifas.
Funding rate en futuros perpetuos.
Basis entre spot y futuros.
Costos de financiación.
Horarios y sesiones.
Riesgo de gaps.
Restricciones de negociación.
Disponibilidad de instrumentos.
7. GENERACIÓN DE SEÑALES Y CONDICIONES DE ENTRADA
El skill debe construir reglas verificables para identificar oportunidades.
COMPONENTE	CONDICIÓN	FINALIDAD
Sesgo direccional	Dirección principal identificada	Evitar operar contra el contexto sin justificación
Zona de interés	Precio próximo a nivel técnico relevante	Ubicar la oportunidad
Confirmación estructural	Ruptura o recuperación de estructura	Validar el movimiento
Confirmación de momentum	Indicadores y comportamiento del precio compatibles	Medir impulso
Confirmación de volumen	Participación suficiente	Validar actividad
Condición de volatilidad	Volatilidad compatible con el sistema	Evitar entradas inadecuadas
Confirmación temporal	Señal válida en el marco temporal definido	Reducir ruido
Filtro de eventos	Ausencia de eventos incompatibles con la estrategia	Controlar riesgo extraordinario
Reglas de entrada
Cada estrategia debe definir:
1. Condiciones obligatorias.
2. Condiciones complementarias.
3. Señales de confirmación.
4. Señales de invalidación.
5. Precio o zona de entrada.
6. Vigencia temporal de la señal.
7. Condiciones para cancelar una orden pendiente.
No debe generar entradas únicamente por cruces de indicadores sin validar el contexto de mercado.
8. DISEÑO MULTITEMPORAL
El skill debe analizar diferentes marcos temporales para evitar contradicciones entre la tendencia principal y la señal de entrada.
MARCO TEMPORAL	FUNCIÓN	VARIABLES PRINCIPALES
Mensual (1M)	Contexto macroestructural	Ciclos, tendencias de largo plazo
Semanal (1W)	Tendencia principal	Estructura y zonas relevantes
Diario (1D)	Sesgo direccional	Momentum y niveles técnicos
4 horas (4H)	Estructura operativa	Tendencias intermedias
1 hora (1H)	Confirmación de oportunidad	Estructura y volumen
15 minutos (15M)	Refinamiento de entrada	Momentum y volatilidad
5 minutos (5M)	Ejecución intradía	Microestructura
1 minuto (1M)	Ejecución de alta frecuencia manual	Ruido, spread y liquidez
El skill debe adaptar la selección de temporalidades al horizonte operativo y evitar exigir confirmación de marcos que no sean relevantes para la estrategia.
9. DISEÑO DE ENTRADAS, SALIDAS Y OBJETIVOS
ELEMENTO	MÉTODO DE DEFINICIÓN	RESULTADO ESPERADO
Entrada	Ruptura, retroceso, confirmación o zona de valor	Precio de apertura
Stop Loss	ATR, estructura o invalidación técnica	Límite de pérdida planificado
Take Profit 1	Primer nivel de resistencia o soporte	Primera toma de beneficios
Take Profit 2	Objetivo estructural o extensión	Segundo objetivo
Take Profit 3	Objetivo extendido o trailing stop	Captura de tendencia
Trailing Stop	ATR, estructura o porcentaje	Protección dinámica
Salida por tiempo	Límite máximo de permanencia	Evitar capital inmovilizado
Salida por invalidación	Cambio de condiciones originales	Cierre por pérdida de tesis
Reglas obligatorias
El stop debe responder a una invalidación técnica o a un límite de riesgo definido.
El objetivo debe considerar resistencias, soportes, volatilidad y liquidez.
Las salidas parciales deben especificar porcentajes de posición.
La estrategia debe indicar qué ocurre si el precio alcanza un objetivo sin ejecutar completamente la orden.
No debe asumir que una orden stop garantiza el precio de salida durante gaps o mercados ilíquidos.
10. GESTIÓN DEL RIESGO Y DIMENSIONAMIENTO DE POSICIONES
La estrategia debe incorporar el riesgo desde su diseño, no como un elemento añadido después de identificar la entrada.
10.1. Cálculo de riesgo por operación
\[ R=\text{Capital}\times\text{Porcentaje de riesgo} \]
Donde:
\(R\): importe monetario máximo planificado para arriesgar.
Capital: patrimonio asignado a la estrategia.
Porcentaje de riesgo: fracción de capital autorizada para la operación.
10.2. Tamaño de posición
\[ Q=\frac{R}{|P_e-P_s|} \]
Donde:
\(Q\): cantidad del activo.
\(P_e\): precio de entrada.
\(P_s\): precio del stop loss.
Para instrumentos con multiplicadores, contratos, comisiones, divisas de liquidación o estructuras complejas, el cálculo debe incorporar el valor monetario por punto, el multiplicador contractual, el tipo de cambio y los costos estimados.
10.3. Matriz de control de riesgo
VARIABLE	CONTROL	OBJETIVO
Riesgo por operación	Límite configurable	Evitar pérdidas individuales excesivas
Riesgo agregado	Exposición total de posiciones	Controlar pérdidas simultáneas
Riesgo correlacionado	Correlación y exposición común	Evitar concentración oculta
Apalancamiento	Exposición nocional / patrimonio	Controlar amplificación del riesgo
Drawdown	Pérdida desde máximo patrimonial	Activar reducción de riesgo
Riesgo de liquidez	Spread y profundidad	Evitar ejecuciones desfavorables
Riesgo de contraparte	Solvencia y custodia	Reducir exposición operativa
Riesgo de evento	Calendario económico y corporativo	Evitar volatilidad no contemplada
Riesgo de liquidación	Margen y distancia a liquidación	Proteger posiciones apalancadas
Principio: el tamaño de la posición debe calcularse según la pérdida potencial y no según la rentabilidad deseada.
11. RELACIÓN RIESGO/BENEFICIO Y EXPECTATIVA MATEMÁTICA
El skill debe evaluar si una estrategia tiene una expectativa estadística favorable.
11.1. Relación riesgo/beneficio
\[ RR=\frac{\text{Beneficio potencial}}{\text{Pérdida potencial}} \]
Ejemplo: si una operación arriesga 100 USD y busca ganar 200 USD, su relación riesgo/beneficio es 1:2.
11.2. Expectativa matemática
\[ E=(P_w\times G)-(P_l\times L) \]
Donde:
\(E\): expectativa monetaria por operación.
\(P_w\): probabilidad histórica de operaciones ganadoras.
\(G\): beneficio promedio de operaciones ganadoras.
\(P_l\): probabilidad histórica de operaciones perdedoras.
\(L\): pérdida promedio de operaciones perdedoras.
Debe calcularse preferentemente con resultados netos de costos y utilizando muestras representativas.
11.3. Indicadores complementarios
INDICADOR	FÓRMULA / MÉTODO	INTERPRETACIÓN
Win Rate	Operaciones ganadoras / operaciones totales	Porcentaje de aciertos
Profit Factor	Ganancias brutas / pérdidas brutas absolutas	Relación entre ganancias y pérdidas
Payoff Ratio	Ganancia promedio / pérdida promedio absoluta	Tamaño relativo de resultados
Expectancy	Ganancia esperada por operación	Ventaja estadística estimada
Average R	Resultado medio expresado en unidades de riesgo	Eficiencia por operación
Recovery Factor	Beneficio neto / drawdown máximo absoluto	Capacidad histórica de recuperación
Maximum Drawdown	Mayor caída desde un máximo patrimonial	Riesgo histórico de caída
Sharpe Ratio	Exceso de retorno / volatilidad	Retorno ajustado por volatilidad
Sortino Ratio	Exceso de retorno / downside deviation	Retorno ajustado por riesgo bajista
Los resultados históricos no garantizan resultados futuros.
12. ESTRATEGIAS BASADAS EN VOLATILIDAD
El skill debe ajustar sus metodologías según la intensidad y comportamiento de la volatilidad.
CONDICIÓN	ESTRATEGIA POSIBLE	VARIABLES
Compresión de volatilidad	Breakout de expansión	Bandas de Bollinger, ATR
Expansión de volatilidad	Momentum y seguimiento de tendencia	ATR, volumen
Volatilidad extrema	Reducción de exposición o espera	ATR, spread, profundidad
Volatilidad decreciente	Range Trading selectivo	Desviación estándar, bandas
Volatilidad irregular	Estrategias con filtros de confirmación	ATR relativo, gaps
Indicadores
ATR absoluto y relativo.
Volatilidad histórica.
Volatilidad realizada.
Volatilidad implícita, cuando exista.
Percentiles de volatilidad.
Bandas de Bollinger.
Rango verdadero promedio.
Volatilidad intradía.
El skill debe evitar utilizar stops fijos que no correspondan al comportamiento del activo.
13. ESTRATEGIAS DE LIQUIDEZ Y MICROESTRUCTURA
VARIABLE	ANÁLISIS	APLICACIÓN
Order Book	Profundidad de compra y venta	Evaluar liquidez visible
Bid-Ask Spread	Diferencia entre mejor compra y venta	Estimar costo de entrada
Order Flow	Flujo de órdenes ejecutadas	Evaluar presión compradora o vendedora
Volume Profile	Distribución del volumen por precio	Identificar zonas de aceptación
VWAP	Precio promedio ponderado por volumen	Referencia de valor intradía
Liquidity Sweep	Barrido de niveles de liquidez	Detectar posibles trampas o rupturas
Imbalance	Desequilibrio entre órdenes	Identificar presión direccional
Slippage	Diferencia entre precio esperado y ejecutado	Ajustar rentabilidad real
Las señales basadas en microestructura deben considerar que el libro de órdenes visible puede ser incompleto, cambiar rápidamente o contener órdenes que no se ejecuten.
14. ESTRATEGIAS MACROECONÓMICAS Y FUNDAMENTALES
El skill debe generar estrategias a partir de relaciones entre variables económicas, políticas monetarias y comportamiento de activos.
ESCENARIO MACROECONÓMICO	VARIABLES	ESTRATEGIA POTENCIAL
Inflación persistente	CPI, PCE, tasas reales	Estrategias en bonos, divisas y metales
Desinflación	Inflación descendente, expectativas de tasas	Estrategias de duración y activos sensibles a tasas
Restricción monetaria	Tasas elevadas y liquidez limitada	Posicionamiento defensivo y selectividad
Relajación monetaria	Reducción de tasas y condiciones financieras	Estrategias en activos sensibles a liquidez
Recesión	PIB, empleo, PMI y consumo	Cobertura y estrategias defensivas
Expansión económica	Crecimiento, empleo y producción	Estrategias cíclicas
Crisis geopolítica	Riesgo energético y comercial	Cobertura y activos refugio
Fortalecimiento del dólar	DXY, diferenciales de tasas	Estrategias en FX y activos denominados en USD
Debilitamiento del dólar	Tasas reales y flujos internacionales	Estrategias en metales y divisas
No debe asumir relaciones macroeconómicas permanentes. Cada hipótesis debe validarse con datos, horizonte temporal y condiciones del régimen vigente.
15. CONSTRUCCIÓN DE ESTRATEGIAS CUANTITATIVAS
El skill debe ser capaz de formular estrategias basadas en reglas matemáticas, estadísticas y modelos cuantitativos.
MODELO	APLICACIÓN	RESULTADO
Regresión lineal	Identificar relaciones entre variables	Señales cuantitativas
Regresión logística	Estimar probabilidades de clasificación	Probabilidad de escenario
Series temporales	Analizar patrones históricos	Pronóstico condicionado
ARIMA	Modelar componentes temporales	Estimación de evolución
GARCH	Modelar volatilidad condicional	Estimación de riesgo
Cointegración	Identificar relaciones de largo plazo	Pairs Trading
Z-Score	Medir desviaciones respecto de una referencia	Señales de reversión
Monte Carlo	Simular resultados posibles	Distribución de escenarios
Clustering	Agrupar comportamientos de mercado	Clasificación de regímenes
Machine Learning	Identificar patrones no lineales	Modelos predictivos
Optimización matemática	Distribuir parámetros y exposiciones	Configuración eficiente
El uso de modelos complejos debe justificarse frente a alternativas simples. El skill debe priorizar robustez, interpretabilidad y capacidad de generalización.
16. BACKTESTING Y VALIDACIÓN HISTÓRICA
Toda estrategia que pueda someterse a pruebas históricas debe evaluarse antes de recomendarse para operación real.
PRUEBA	OBJETIVO	CONTROL
Backtesting histórico	Evaluar resultados pasados	Calidad de datos
Out-of-Sample	Evaluar datos no utilizados en desarrollo	Generalización
Walk-Forward Analysis	Evaluar adaptación temporal	Estabilidad de parámetros
Monte Carlo	Analizar variabilidad de resultados	Riesgo de secuencia
Stress Testing	Simular escenarios extremos	Resistencia
Sensitivity Analysis	Medir impacto de cambios paramétricos	Dependencia de parámetros
Cross-Asset Testing	Evaluar otros activos comparables	Robustez
Cross-Timeframe Testing	Evaluar diferentes temporalidades	Consistencia
Paper Trading	Validar funcionamiento sin capital real	Comportamiento operativo
Controles obligatorios de backtesting
Evitar look-ahead bias.
Evitar survivorship bias.
Incorporar comisiones.
Incorporar spreads y slippage.
Considerar funding y costos de financiación cuando correspondan.
Respetar vencimientos y rollovers.
Incorporar restricciones de liquidez.
Evitar optimización excesiva.
Utilizar datos históricos correctamente ajustados.
Separar datos de entrenamiento, validación y prueba.
17. OPTIMIZACIÓN DE ESTRATEGIAS
El skill debe optimizar parámetros sin sacrificar robustez estadística.
PARÁMETRO	VARIABLES OPTIMIZABLES	OBJETIVO
Entrada	Umbrales de indicadores y confirmaciones	Mejorar calidad de señales
Salida	Objetivos y condiciones de cierre	Mejorar gestión de operaciones
Stop Loss	ATR, estructura y distancia	Controlar pérdidas
Temporalidad	Marcos de análisis y ejecución	Adaptar horizonte
Filtros	Volumen, volatilidad y tendencia	Reducir señales deficientes
Tamaño de posición	Riesgo y exposición	Optimizar distribución del capital
Frecuencia	Número de operaciones	Controlar costos y actividad
Diversificación	Activos y estrategias	Reducir concentración
Criterios de optimización
1. Estabilidad de resultados.
2. Robustez fuera de muestra.
3. Control de drawdown.
4. Expectativa neta positiva.
5. Sensibilidad a costos.
6. Consistencia entre periodos.
7. Baja dependencia de parámetros específicos.
8. Compatibilidad con el perfil de riesgo.
No se debe seleccionar una configuración únicamente porque presente la mayor rentabilidad histórica.
18. ADAPTACIÓN DINÁMICA A LAS CONDICIONES DE MERCADO
El skill debe detectar cambios que puedan invalidar o deteriorar una estrategia.
CAMBIO DETECTADO	RESPUESTA ESTRATÉGICA
Cambio de tendencia	Revisar el sesgo direccional
Incremento de volatilidad	Reducir tamaño o ampliar filtros
Pérdida de liquidez	Suspender nuevas entradas
Aumento de correlaciones	Revisar exposición agregada
Cambio macroeconómico	Reevaluar hipótesis
Deterioro de expectativa	Reducir asignación o suspender
Drawdown superior al límite	Activar protocolo de protección
Ruptura de parámetros históricos	Revalidar el modelo
Incremento de costos	Recalcular rentabilidad neta
La adaptación no debe convertirse en modificación arbitraria de reglas durante una operación. Los cambios deben quedar documentados y sujetos a validación.
19. GENERACIÓN DE ESTRATEGIAS MULTIACTIVO
El skill debe poder combinar estrategias sobre diferentes instrumentos, respetando sus riesgos y características.
COMBINACIÓN	OBJETIVO	CONTROL PRINCIPAL
BTC + ETH	Diversificación relativa dentro de criptoactivos	Correlación
Oro + USD	Evaluar escenarios monetarios	Riesgo de divisa
Índices + bonos	Combinar exposición a crecimiento y tasas	Correlación variable
Petróleo + divisas	Analizar relaciones entre energía y monedas	Dependencia macroeconómica
Acciones + ETF	Combinar exposición específica y sectorial	Concentración
Spot + futuros	Cobertura o exposición combinada	Basis y margen
Estrategias tendenciales + reversión	Diversificar metodologías	Riesgo de régimen
No debe asumir que mantener diferentes activos implica diversificación efectiva. La correlación puede aumentar durante episodios de estrés.
20. SISTEMA DE ALERTAS INTELIGENTES
ALERTA	CONDICIÓN	PRIORIDAD	ACCIÓN RECOMENDADA
Nueva oportunidad	Reglas de entrada cumplidas	Media	Evaluar operación
Confirmación fuerte	Coincidencia de señales independientes	Alta	Revisar ejecución
Ruptura estructural	Cambio de estructura relevante	Alta	Reevaluar estrategia
Volatilidad extrema	Superación de umbral	Crítica	Reducir exposición o suspender
Liquidez insuficiente	Spread o profundidad inadecuados	Alta	Evitar ejecución
Riesgo macroeconómico	Evento relevante próximo	Alta	Revisar exposición
Señal invalidada	Incumplimiento de condiciones	Alta	Cancelar señal
Drawdown elevado	Límite de pérdida alcanzado	Crítica	Activar protección
Deterioro estadístico	Caída de expectativa o Profit Factor	Alta	Revalidar estrategia
Cambio de régimen	Condiciones incompatibles con la metodología	Alta	Suspender o cambiar estrategia
Las alertas deben incluir activo, temporalidad, fecha, condición detectada, evidencia, nivel de confianza y acción sugerida.
21. SISTEMA DE PUNTUACIÓN DE ESTRATEGIAS
El skill debe construir un sistema de evaluación multicriterio para comparar estrategias candidatas.
CRITERIO	PONDERACIÓN INICIAL	EVALUACIÓN
Calidad de señal	15%	Claridad y consistencia de las entradas
Relación riesgo/beneficio	15%	Estructura de pérdida y beneficio
Expectativa estadística	20%	Ventaja cuantitativa
Robustez histórica	15%	Estabilidad entre periodos
Compatibilidad de régimen	10%	Adecuación al mercado
Liquidez y ejecución	10%	Viabilidad operativa
Riesgo agregado	10%	Impacto sobre cartera
Complejidad operativa	5%	Facilidad de implementación
TOTAL	100%	Evaluación integral
Clasificación orientativa
PUNTUACIÓN	CLASIFICACIÓN	INTERPRETACIÓN
90–100	Excelente	Candidata para validación avanzada
80–89	Alta	Presenta condiciones favorables
70–79	Aceptable	Requiere revisión de parámetros
60–69	Débil	Presenta limitaciones relevantes
Menos de 60	No recomendable	No supera los criterios mínimos
La puntuación es un mecanismo interno de priorización, no una probabilidad de éxito ni una garantía de rentabilidad. Los criterios críticos de riesgo y calidad de datos deben actuar como condiciones de exclusión, independientemente de la puntuación total.
22. MODELOS DE INTELIGENCIA ARTIFICIAL Y APRENDIZAJE AUTOMÁTICO
CAPACIDAD	APLICACIÓN	OBJETIVO
Reconocimiento de patrones	Identificar estructuras repetitivas	Detectar oportunidades
Clasificación de regímenes	Identificar cambios en condiciones	Adaptar estrategias
Predicción probabilística	Estimar escenarios condicionados	Apoyar decisiones
Detección de anomalías	Identificar comportamientos inusuales	Detectar riesgos
Optimización de parámetros	Evaluar configuraciones	Mejorar robustez
Análisis de correlaciones	Identificar relaciones dinámicas	Diversificar
Procesamiento de noticias	Evaluar eventos relevantes	Incorporar contexto
Aprendizaje supervisado	Entrenar modelos con resultados históricos	Clasificar oportunidades
Aprendizaje no supervisado	Agrupar patrones sin etiquetas previas	Descubrir estructuras
Aprendizaje por refuerzo	Investigar políticas de decisión en entornos simulados	Optimización experimental
Los modelos predictivos deben utilizarse como apoyo, con controles contra fuga de información, sobreajuste, cambios de distribución y degradación de desempeño.
23. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
trading_strategy_generator debe actuar como un generador especializado dentro de la arquitectura financiera de MOOVEX LATAM.
MÓDULO / SKILL	RELACIÓN FUNCIONAL	INFORMACIÓN INTERCAMBIADA
DR-STRANGE	Coordinación estratégica	Solicitudes, prioridades y resultados
EINSTEIN	Razonamiento y evaluación cuantitativa	Modelos, cálculos y validaciones
newton	Infraestructura y orquestación	Enrutamiento y ejecución de flujos
market_session_analyzer	Análisis de sesiones	Contexto de apertura, desarrollo y cierre
global_market_report_generator	Inteligencia de mercados	Condiciones globales y eventos
inflation_analysis	Análisis inflacionario	Tendencias de inflación
yield_curve_analysis	Análisis de curva de rendimientos	Expectativas de tasas
economic_cycle_detection	Detección del ciclo económico	Régimen económico
institutional_flow_analysis	Flujos institucionales	Participación y movimientos de capital
hedge_fund_position_analysis	Posicionamiento de hedge funds	Exposición institucional disponible
futures_portfolio_manager	Gestión de cartera de futuros	Restricciones y exposición
spot_portfolio_manager	Gestión de cartera spot	Posiciones y asignación
global_portfolio_consolidator	Consolidación de carteras	Riesgo y exposición agregada
portfolio_performance_analysis	Evaluación del desempeño	Resultados y métricas históricas
Responsabilidades delimitadas
trading_strategy_generator: diseña y documenta estrategias.
portfolio_performance_analysis: mide y explica resultados.
futures_portfolio_manager: gestiona la cartera de futuros.
spot_portfolio_manager: gestiona la cartera spot.
global_portfolio_consolidator: consolida exposiciones.
DR-STRANGE: coordina el proceso de decisión.
EINSTEIN: proporciona razonamiento y análisis cuantitativo.
newton.: conecta y enruta los procesos correspondientes.
Importante: la generación de una estrategia no autoriza automáticamente la ejecución de operaciones. Cualquier conexión con sistemas de ejecución debe requerir permisos, controles y aprobación humana explícita.
24. INDICADORES CLAVE DE DESEMPEÑO (KPIs)
KPI	OBJETIVO	MEDICIÓN
Estrategias generadas	Medir productividad	Cantidad por periodo
Estrategias validadas	Medir calidad del diseño	Validadas / generadas
Expectativa neta	Evaluar ventaja estadística	Beneficio esperado por operación
Profit Factor	Evaluar relación ganancias/pérdidas	Ganancia bruta / pérdida bruta
Maximum Drawdown	Medir riesgo histórico	Caída máxima
Robustez	Evaluar estabilidad	Consistencia fuera de muestra
Win Rate	Medir frecuencia de aciertos	Ganadoras / total
Payoff Ratio	Evaluar relación de resultados	Ganancia media / pérdida media
Sharpe Ratio	Evaluar rendimiento ajustado	Exceso de retorno / volatilidad
Sortino Ratio	Evaluar riesgo bajista	Exceso de retorno / downside deviation
Cost Efficiency	Medir impacto de costos	Costos / beneficio bruto
Strategy Degradation	Detectar deterioro	Diferencia entre desempeño esperado y observado
Adaptabilidad	Medir respuesta a cambios	Resultados por régimen
Señales inválidas	Medir calidad de generación	Señales invalidadas / señales emitidas
Los KPIs deben analizarse por estrategia, activo, temporalidad, régimen, periodo y versión.
25. PROTOCOLO OPERATIVO
FASE	PROCESO	RESULTADO
1. Recepción	Recibir solicitud de estrategia	Objetivo identificado
2. Definición	Establecer activo, horizonte y restricciones	Mandato operativo
3. Diagnóstico	Analizar contexto de mercado	Escenario identificado
4. Clasificación	Determinar régimen y volatilidad	Condiciones operativas
5. Selección	Elegir metodología	Tipo de estrategia
6. Construcción	Definir entradas y salidas	Reglas completas
7. Riesgo	Calcular exposición y pérdidas potenciales	Parámetros de protección
8. Cuantificación	Evaluar expectativa y métricas	Perfil estadístico
9. Validación	Ejecutar pruebas históricas y simulaciones	Evidencia de robustez
10. Optimización	Revisar parámetros y filtros	Configuración final
11. Clasificación	Asignar puntuación y nivel de validación	Estado de estrategia
12. Entrega	Generar documento operativo	Estrategia estructurada
13. Seguimiento	Comparar resultados reales con los esperados	Informe de desempeño
14. Revisión	Actualizar, suspender o retirar la estrategia	Ciclo de mejora
26. FORMATO DE SALIDA DE UNA ESTRATEGIA GENERADA
Cada estrategia debe entregarse mediante una ficha estandarizada.
CAMPO	CONTENIDO
Nombre de estrategia	Identificación descriptiva
Código	Identificador único
Activo	Instrumento seleccionado
Mercado	Spot, futuros, FX, acciones, etc.
Dirección	Long, short o neutral
Metodología	Trend, momentum, breakout, reversión, etc.
Horizonte	Scalping, intradía, swing o posición
Temporalidad principal	Marco de decisión
Temporalidad de entrada	Marco de ejecución
Régimen compatible	Condiciones de mercado
Condiciones de entrada	Reglas obligatorias
Confirmaciones	Variables complementarias
Precio de entrada	Nivel o zona
Stop Loss	Nivel de invalidación
Take Profit	Objetivos
Relación riesgo/beneficio	Ratio estimado
Riesgo por operación	Porcentaje o importe
Tamaño de posición	Cantidad calculada
Apalancamiento	Si corresponde
Costos estimados	Comisiones, spread, funding y slippage
Expectativa estadística	Resultado esperado por operación
Win Rate histórico	Si existe muestra validada
Profit Factor	Si existe muestra validada
Maximum Drawdown	Si existe muestra validada
Backtesting	Periodo, metodología y calidad de datos
Limitaciones	Riesgos y supuestos
Condiciones de invalidación	Criterios de suspensión
Estado	Diseño, simulación, validada o suspendida
27. CLASIFICACIÓN DEL ESTADO DE LAS ESTRATEGIAS
ESTADO	DEFINICIÓN	USO PERMITIDO
Diseño	Estrategia formulada sin validación	Evaluación conceptual
Pendiente de datos	Faltan datos suficientes	No validar
En backtesting	En evaluación histórica	Investigación
En optimización	Parámetros bajo revisión	Investigación
Validada históricamente	Supera pruebas definidas	Consideración para simulación
En paper trading	Evaluación en mercado sin capital real	Seguimiento
Aprobada para uso	Cumple mandato y controles humanos	Uso sujeto a autorización
En observación	Presenta deterioro o cambios de régimen	Seguimiento restringido
Suspendida	No cumple condiciones operativas	No generar nuevas operaciones
Retirada	Dejó de ser apropiada	Archivo y trazabilidad
La clasificación debe distinguir claramente entre una estrategia diseñada, una estrategia validada históricamente y una estrategia aprobada para uso real.
28. LIMITACIONES Y CONTROLES
RIESGO / LIMITACIÓN	CONTROL IMPLEMENTADO
Datos incompletos	Validación de calidad y cobertura
Datos desactualizados	Verificación de fecha y fuente
Señales falsas	Confirmaciones independientes
Sobreoptimización	Out-of-sample y walk-forward
Cambio de régimen	Detección y reevaluación
Volatilidad extraordinaria	Filtros y límites de exposición
Slippage	Estimación de costos de ejecución
Baja liquidez	Restricciones de entrada
Correlación elevada	Control de riesgo agregado
Sesgo retrospectivo	Separación de datos y prevención de look-ahead
Fallos de modelos	Validación y mecanismos de suspensión
Eventos inesperados	Alertas y protocolos de contingencia
Error de cálculo	Verificación cuantitativa
Dependencia de indicadores	Evaluación de evidencia múltiple
Riesgo de ejecución	Autorización humana y controles externos
Restricciones fundamentales
1. No garantizar rentabilidad.
2. No presentar probabilidades estimadas como certezas.
3. No inventar datos históricos ni resultados de backtesting.
4. No confundir una señal técnica con una estrategia validada.
5. No recomendar apalancamiento sin evaluar exposición y riesgo de liquidación.
6. No generar estrategias sin reglas de salida e invalidación.
7. No ocultar costos de ejecución.
8. No ejecutar operaciones sin autorización.
9. No mantener activa una estrategia cuyo comportamiento haya dejado de ser compatible con sus criterios de validación.
10. No utilizar información futura o datos contaminados en pruebas históricas.
29. MATRIZ DE CAPACIDADES DEL SKILL
N.º	CAPACIDAD	DESCRIPCIÓN
1	Generación de estrategias	Diseña metodologías operativas completas
2	Clasificación de mercados	Identifica tendencias y regímenes
3	Selección de activos	Filtra oportunidades
4	Análisis técnico	Evalúa estructura e indicadores
5	Análisis fundamental	Incorpora variables económicas y corporativas
6	Análisis macroeconómico	Integra tasas, inflación y ciclos
7	Análisis de liquidez	Evalúa profundidad y condiciones de ejecución
8	Análisis de volatilidad	Ajusta estrategias al riesgo de mercado
9	Diseño multitemporal	Combina temporalidades
10	Generación de entradas	Define condiciones verificables
11	Diseño de salidas	Establece objetivos e invalidaciones
12	Gestión de riesgo	Calcula exposición y pérdidas potenciales
13	Dimensionamiento	Calcula cantidades y tamaños de posición
14	Evaluación riesgo/beneficio	Analiza relaciones de rentabilidad y riesgo
15	Expectativa matemática	Estima ventaja estadística
16	Estrategias cuantitativas	Construye modelos estadísticos
17	Backtesting	Evalúa comportamiento histórico
18	Walk-Forward	Valida estabilidad temporal
19	Simulación Monte Carlo	Evalúa distribuciones de resultados
20	Optimización	Ajusta parámetros con controles
21	Estrategias multiactivo	Combina instrumentos
22	Adaptación de régimen	Detecta cambios de condiciones
23	Alertas inteligentes	Identifica oportunidades y amenazas
24	Evaluación de desempeño	Mide resultados y deterioro
25	Control de costos	Incorpora gastos de operación
26	Generación de informes	Documenta estrategias
27	Gestión de versiones	Mantiene trazabilidad de cambios
28	Control de invalidación	Suspende estrategias deterioradas
30. DEFINICIÓN FINAL
trading_strategy_generator es el motor especializado de MOOVEX LATAM encargado de transformar inteligencia financiera, información macroeconómica, análisis técnico, datos cuantitativos y condiciones de mercado en estrategias de trading estructuradas, medibles y evaluables.
Su función no consiste simplemente en anticipar movimientos de precios, sino en diseñar sistemas operativos que establezcan reglas claras, cuantifiquen el riesgo, evalúen la expectativa matemática y determinen bajo qué condiciones una oportunidad merece ser considerada.
Conecta el análisis de mercado con la construcción metodológica de estrategias y proporciona una base técnica para su posterior validación, seguimiento y evaluación.
31. MISIÓN DEL SKILL
Desarrollar estrategias de trading inteligentes, sistemáticas y adaptables, capaces de transformar datos dispersos en decisiones operativas estructuradas, con fundamento cuantitativo, disciplina metodológica y protección integral del capital.
32. PRINCIPIO RECTOR
«No generar operaciones por intuición. Diseñar estrategias con evidencia, reglas verificables, ventaja estadística y riesgo controlado».