TRADING STRATEGY SELECTOR
IDENTIFICADOR TÉCNICO: trading_strategy_selector	trading_strategy_selector
NOMBRE DEL SKILL: Trading Strategy Selector	Trading Strategy Selector
VERSIÓN: 1	1
ESTADO: Documento de diseño para implementación	Documento de diseño para implementación
TIPO: Skill especializado	Skill especializado
CATEGORÍA: Premium	Premium
ECOSISTEMA: MOOVEX LATAM
CEREBRO COORDINADOR: DR-STRANGE	DR-STRANGE
MOTOR DE RAZONAMIENTO: EINSTEIN	EINSTEIN
INFRAESTRUCTURA	newton
ESPECIALIDAD	Selección, comparación, clasificación y validación de las tres estrategias de trading más adecuadas según el contexto del mercado
FECHA DE DISEÑO	21/12/2026
1. PROPÓSITO GENERAL
trading_strategy_selector es un skill especializado en evaluar las condiciones actuales del mercado y seleccionar las tres estrategias de trading con mejor compatibilidad, calidad técnica y perfil de riesgo para el escenario identificado.
Su función consiste en analizar las estrategias disponibles, contrastarlas con los indicadores técnicos, fundamentales, macroeconómicos, cuantitativos y de microestructura, y determinar cuáles presentan las condiciones más favorables para operar.
No debe seleccionar estrategias únicamente por su rentabilidad potencial o por la cantidad de señales coincidentes. Debe comprobar que cada estrategia tenga una estructura operativa completa y que cumpla los filtros obligatorios de riesgo.
Reglas fundamentales e innegociables
1. Siempre debe verificar la existencia de un Stop Loss antes de considerar una estrategia elegible.
2. Debe comprobar una relación riesgo/beneficio mínima de 2:1.
3. En futuros perpetuos debe consultar y evaluar el Funding Rate antes de seleccionar una estrategia.
4. Debe analizar la dirección del mercado y la compatibilidad de la estrategia con el régimen vigente.
5. Debe evaluar todos los indicadores disponibles y pertinentes, evitando señales aisladas.
6. Debe comparar las estrategias candidatas y seleccionar las tres mejores, siempre que existan tres que superen los filtros obligatorios.
7. Debe descartar estrategias con riesgo excesivo, datos insuficientes o condiciones de ejecución desfavorables.
8. Debe indicar cuándo ninguna estrategia reúne condiciones suficientes para operar.
Regla de selección: nunca debe completar artificialmente un Top 3 con estrategias que no superen los controles de seguridad.
2. DIFERENCIA FUNCIONAL CON TRADING STRATEGY GENERATOR
SKILL	FUNCIÓN PRINCIPAL	RESULTADO
trading_strategy_generator	Diseña y construye estrategias nuevas	Estrategias estructuradas
trading_strategy_selector	Evalúa y selecciona las mejores estrategias según el mercado	Top 3 de estrategias elegibles
El generador crea las alternativas; el selector determina cuáles tienen mayor adecuación al contexto actual.
El selector también puede evaluar estrategias previamente diseñadas, estrategias históricas y metodologías disponibles en el ecosistema MOOVEX.
3. UNIVERSO DE ACTIVOS Y MERCADOS
CLASE DE ACTIVO	INSTRUMENTOS	VARIABLES DE SELECCIÓN
Criptomonedas	BTC, ETH y altcoins	Tendencia, volumen, funding, liquidez y volatilidad
Futuros perpetuos	Contratos USDT, USDC y coin-margined	Funding, margen, apalancamiento y liquidación
Futuros tradicionales	Índices, bonos, divisas y commodities	Vencimiento, margen, basis y rollover
Divisas	Pares mayores, menores y emergentes	Diferenciales de tasas y momentum
Índices	S&P 500, Nasdaq, DAX y otros	Tendencia, volatilidad y sesiones
Acciones	Empresas cotizadas	Volumen, fundamentales y estructura
ETF	Índices, sectores, bonos y materias primas	Tendencia, liquidez y exposición
Oro y plata	Metales preciosos	Tasas reales, dólar y demanda de refugio
Metales industriales	Cobre, aluminio y níquel	Ciclo económico y demanda
Energía	Petróleo y gas natural	Inventarios, oferta y demanda
Bonos	Soberanos y corporativos	Rendimientos, duración y spreads
El selector debe reconocer qué indicadores son aplicables a cada activo. Por ejemplo, el Funding Rate corresponde a contratos perpetuos que lo utilicen y no debe inventarse ni extrapolarse a instrumentos que no lo tengan.
4. PRINCIPIO DE SELECCIÓN: CONTEXTO ANTES QUE ESTRATEGIA
Antes de comparar estrategias, el skill debe establecer un diagnóstico del mercado.
DIMENSIÓN	ANÁLISIS REQUERIDO	RESULTADO
Tendencia	Alcista, bajista o lateral	Sesgo direccional
Estructura	Máximos, mínimos, BOS y CHoCH	Estado estructural
Momentum	Fuerza y aceleración	Impulso dominante
Volatilidad	Baja, normal, alta o extrema	Condición de riesgo
Volumen	Participación y variaciones	Confirmación
Liquidez	Profundidad y zonas relevantes	Viabilidad de entrada
Derivados	Funding, Open Interest y liquidaciones	Posicionamiento
Macro	Inflación, tasas, dólar y eventos	Contexto económico
Institucional	Flujos y posicionamiento disponible	Participación de capital
Temporalidad	Diario, 4H, 1H y marcos inferiores	Alineación temporal
Correlación	Relación con otros activos	Riesgo de concentración
Sesión	Apertura, desarrollo y cierre	Contexto operativo
El resultado debe establecer si el mercado favorece estrategias de tendencia, ruptura, retroceso, reversión, rango, momentum, cobertura o ninguna estrategia.
5. SISTEMA INTEGRAL DE INDICADORES
El selector debe evaluar todos los indicadores disponibles y pertinentes, agrupándolos por dimensión para evitar duplicar señales correlacionadas.
5.1. Indicadores de tendencia
INDICADOR	FUNCIÓN	INTERPRETACIÓN
EMA 9	Tendencia de corto plazo	Momentum inmediato
EMA 20	Tendencia operativa	Dirección de corto plazo
EMA 50	Tendencia intermedia	Confirmación de dirección
EMA 100	Tendencia estructural	Contexto intermedio
EMA 200	Tendencia de largo plazo	Sesgo principal
SMA 200	Referencia de tendencia	Posición relativa del precio
ADX	Fuerza de tendencia	Intensidad del movimiento
Ichimoku	Tendencia y equilibrio	Confirmación estructural
Parabolic SAR	Dirección dinámica	Seguimiento de tendencia
5.2. Indicadores de momentum
INDICADOR	FUNCIÓN	APLICACIÓN
RSI	Fuerza relativa	Sobrecompra, sobreventa y divergencias
MACD	Dirección y aceleración	Cruces e histogramas
Stochastic	Momentum de corto plazo	Giros potenciales
CCI	Desviación respecto de la media	Momentum extremo
ROC	Tasa de cambio	Aceleración del precio
Williams %R	Posición dentro del rango	Condiciones extremas
5.3. Indicadores de volatilidad
INDICADOR	FUNCIÓN	APLICACIÓN
ATR	Rango verdadero promedio	Stop Loss y tamaño de posición
Bollinger Bands	Dispersión del precio	Compresión y expansión
Keltner Channels	Volatilidad y tendencia	Rupturas
Historical Volatility	Volatilidad histórica	Clasificación del riesgo
Realized Volatility	Volatilidad observada	Dimensionamiento
Implied Volatility	Volatilidad implícita	Opciones, cuando corresponda
5.4. Indicadores de volumen y flujo
INDICADOR	FUNCIÓN	APLICACIÓN
Volume	Volumen negociado	Confirmación
Volume Profile	Distribución por precio	Zonas de valor
OBV	Flujo acumulado de volumen	Divergencias
VWAP	Precio medio ponderado	Referencia intradía
CVD	Volumen delta acumulado	Presión compradora/vendedora
MFI	Flujo monetario	Confirmación de momentum
Relative Volume	Volumen relativo	Actividad extraordinaria
5.5. Indicadores de estructura y liquidez
Higher Highs y Higher Lows.
Lower Highs y Lower Lows.
Break of Structure (BOS).
Change of Character (CHoCH).
Order Blocks.
Fair Value Gaps.
Liquidity Sweeps.
Equal Highs y Equal Lows.
Soportes y resistencias.
Pivots.
Zonas de oferta y demanda.
Profundidad del libro de órdenes.
Bid-Ask Spread.
Desequilibrios de órdenes.
El selector debe diferenciar estructuras confirmadas de interpretaciones subjetivas y evitar considerar cada concepto como una señal independiente.
6. ANÁLISIS ESPECIALIZADO DE FUTUROS Y DERIVADOS
Control obligatorio para futuros perpetuos
El análisis de derivados será una de las capas más importantes del selector cuando evalúe estrategias apalancadas.
6.1. Funding Rate
El Funding Rate debe consultarse antes de seleccionar una estrategia de futuros perpetuos.
VARIABLE	ANÁLISIS	IMPACTO
Funding positivo	Los largos pagan a los cortos en el esquema habitual	Mantener largos tiene un costo
Funding negativo	Los cortos pagan a los largos en el esquema habitual	Mantener cortos tiene un costo
Funding elevado positivo	Posible concentración de posiciones largas	Riesgo de costo y reversión
Funding elevado negativo	Posible concentración de posiciones cortas	Riesgo de costo y short squeeze
Funding cercano a cero	Menor costo periódico relativo	Menor influencia del funding
Cambio abrupto	Modificación del costo de mantener posiciones	Reevaluar estrategia
Funding proyectado	Estimación de próximo pago	Planificar costos, no asumir certeza
Reglas de evaluación:
Consultar el Funding Rate vigente.
Consultar el intervalo de liquidación del funding.
Identificar quién paga y quién recibe.
Evaluar el costo acumulado durante el tiempo previsto de permanencia.
Comparar el costo de funding con el beneficio potencial.
Revisar si el funding contradice o refuerza el posicionamiento.
No asumir que un funding positivo significa automáticamente que el precio bajará.
No asumir que un funding negativo significa automáticamente que el precio subirá.
6.2. Open Interest y posicionamiento
VARIABLE	INTERPRETACIÓN	USO EN SELECCIÓN
Open Interest creciente	Aumenta el interés abierto	Evaluar entrada de exposición
Open Interest decreciente	Disminuye el interés abierto	Evaluar cierre de posiciones
Precio sube + OI sube	Aumento de precio y exposición	Posible fortalecimiento de tendencia
Precio baja + OI sube	Caída y aumento de exposición	Posible presión bajista
Precio sube + OI baja	Subida con reducción de posiciones abiertas	Posibles cierres de cortos
Precio baja + OI baja	Caída con reducción de exposición	Posibles cierres de largos
Estas relaciones son interpretativas, no identifican por sí solas quién abrió cada posición ni garantizan una dirección futura.
6.3. Variables adicionales de futuros
VARIABLE	FUNCIÓN
Basis	Diferencia entre precio de futuros y spot
Mark Price	Referencia para valoración y liquidación según plataforma
Index Price	Precio de referencia del subyacente
Liquidation Price	Nivel estimado de liquidación
Initial Margin	Margen inicial requerido
Maintenance Margin	Margen mínimo de mantenimiento
Long/Short Ratio	Indicador agregado de posicionamiento
Liquidation Data	Eventos de liquidación reportados
Funding History	Evolución histórica del costo de financiación
Contract Size	Multiplicador y características contractuales
7. FILTROS OBLIGATORIOS DE ELEGIBILIDAD
Ninguna estrategia puede ingresar al Top 3 si no supera los filtros críticos.
FILTRO	REQUISITO	RESULTADO SI NO CUMPLE
Stop Loss	Debe existir y estar cuantificado	Descartar
Riesgo/beneficio	Mínimo 2:1	Descartar
Punto de entrada	Definido o zona operativa verificable	Descartar
Invalidación	Condición clara de salida	Descartar
Tamaño de posición	Calculable según riesgo	Descartar
Liquidez	Suficiente para ejecutar razonablemente	Descartar
Costos	Spread, comisiones y slippage considerados	Recalcular o descartar
Funding	Verificado en perpetuos	No seleccionar hasta verificar
Margen	Suficiente y riesgo de liquidación evaluado	Descartar
Temporalidad	Coherente con el horizonte	Descartar
Datos	Calidad y actualidad suficientes	No seleccionar
Contexto	Compatible con el régimen de mercado	Descartar
Regla especial sobre el ratio 2:1
\[ RR=\frac{|P_{objetivo}-P_{entrada}|}{|P_{entrada}-P_{stop}|} \]
Para posiciones largas y cortas se utilizarán distancias absolutas.
El ratio mínimo exigido es:
\[ RR\geq 2.0 \]
El cálculo debe considerar costos estimados de operación. Si después de comisiones, spread, slippage y funding la relación neta cae por debajo de 2:1, la estrategia no supera el filtro.
Ejemplo:
PARÁMETRO	VALOR ILUSTRATIVO
Entrada	100 USD
Stop Loss	98 USD
Take Profit	104 USD
Riesgo	2 USD
Beneficio potencial	4 USD
Ratio bruto	02:01
Si los costos reducen el beneficio neto o incrementan la pérdida potencial, debe recalcularse la relación efectiva.
8. VALIDACIÓN DEL STOP LOSS
El Stop Loss es una condición obligatoria y no negociable.
El selector debe verificar que cada estrategia tenga un stop técnicamente justificable.
MÉTODO	CRITERIO	APLICACIÓN
Estructural	Detrás de soporte o resistencia invalidante	Tendencias y rupturas
ATR	Múltiplo de volatilidad	Estrategias dinámicas
Swing High/Low	Detrás del máximo o mínimo relevante	Swing Trading
Porcentaje	Distancia porcentual predefinida	Sistemas simples
Volatilidad	Basado en desviación o rango	Mercados volátiles
Tiempo	Cierre si no se desarrolla el escenario	Estrategias temporales
Controles del Stop Loss
1. Debe estar definido antes de la entrada.
2. Debe encontrarse en un nivel coherente con la tesis.
3. Debe permitir calcular el tamaño de la posición.
4. No debe estar colocado arbitrariamente para alcanzar un ratio atractivo.
5. Debe contemplar volatilidad y liquidez.
6. Debe verificarse la distancia a liquidación en futuros.
7. Debe distinguirse entre stop de mercado y stop limitado.
8. Debe considerar que puede existir slippage o ejecución incompleta.
Regla de exclusión: una estrategia sin Stop Loss definido queda automáticamente fuera de la selección.
9. ANÁLISIS MULTITEMPORAL OBLIGATORIO
El selector debe comparar temporalidades para detectar contradicciones.
TEMPORALIDAD	FUNCIÓN	PRIORIDAD
1W	Tendencia estructural	Contexto
1D	Dirección principal	Muy alta
4H	Confirmación operativa	Muy alta
1H	Validación de entrada	Alta
15M	Afinación de entrada	Media
5M	Ejecución intradía	Según estrategia
Modelo de alineación
CONDICIÓN	INTERPRETACIÓN
1D, 4H y 1H alineados	Confluencia direccional
1D y 4H alineados, 1H contrario	Esperar confirmación
1D contrario a 4H y 1H	Conflicto de temporalidades
1D lateral y 4H tendencial	Estrategia de rango o ruptura condicionada
Temporalidades sin estructura	Evitar señales forzadas
El selector no debe exigir que todos los marcos temporales tengan la misma dirección, pero sí debe identificar y explicar cualquier contradicción relevante.
10. MOTOR DE COMPARACIÓN DE ESTRATEGIAS
El skill debe evaluar las estrategias disponibles en trading_strategy_generator y otras fuentes autorizadas.
Estrategias candidatas
Trend Following.
Pullback Trading.
Breakout Trading.
Momentum Trading.
Mean Reversion.
Range Trading.
Scalping.
Day Trading.
Swing Trading.
Position Trading.
Event Driven.
Macro Trading.
Pairs Trading.
Arbitrage.
Hedging.
Estrategias cuantitativas.
Estrategias de volatilidad.
No todas son compatibles con todos los activos o contextos.
Matriz de compatibilidad
RÉGIMEN DE MERCADO	ESTRATEGIAS CON MAYOR COMPATIBILIDAD
Tendencia alcista	Trend Following, Pullback, Momentum
Tendencia bajista	Trend Following bajista, Pullback corto, Breakout bajista
Mercado lateral	Range Trading, Mean Reversion
Compresión	Breakout condicionado
Expansión	Momentum, Trend Following
Alta volatilidad	Estrategias selectivas con riesgo reducido
Transición	Estrategias de confirmación estructural
Estrés financiero	Cobertura, reducción de exposición o espera
11. SISTEMA DE PUNTUACIÓN Y RANKING
Después de superar los filtros obligatorios, cada estrategia recibe una puntuación de 0 a 100.
CRITERIO	PONDERACIÓN	QUÉ EVALÚA
Compatibilidad con el régimen	15%	Adecuación al contexto
Confluencia técnica	15%	Indicadores y estructura
Alineación multitemporal	10%	Consistencia entre marcos
Relación riesgo/beneficio	15%	Rentabilidad potencial frente al riesgo
Expectativa estadística	10%	Evidencia histórica
Funding y derivados	10%	Costos y posicionamiento
Liquidez y ejecución	10%	Viabilidad operativa
Contexto macro e institucional	5%	Factores externos
Robustez histórica	5%	Consistencia y validación
Costos operativos	5%	Eficiencia neta
TOTAL	100%	Calidad integral
El criterio de Funding y derivados debe adaptarse al instrumento. Cuando no aplique, su ponderación se redistribuirá entre los criterios relevantes, sin penalizar activos que no utilicen ese mecanismo.
Clasificación
PUNTUACIÓN	CLASIFICACIÓN	DECISIÓN
90–100	Excelente	Candidata prioritaria
80–89	Muy buena	Candidata al Top 3
70–79	Buena	Elegible con reservas
60–69	Débil	No priorizar
Menos de 60	Deficiente	Descartar
La puntuación no reemplaza los filtros obligatorios. Una estrategia con 95 puntos y sin Stop Loss debe descartarse.
12. SELECCIÓN DEL TOP 3
Resultado principal del skill
El selector debe entregar las tres estrategias que obtengan las mejores puntuaciones entre las que hayan superado todos los filtros de elegibilidad.
Reglas de selección
1. Clasificar todas las estrategias candidatas.
2. Eliminar las que no cumplan los requisitos obligatorios.
3. Evaluar las restantes mediante el sistema de puntuación.
4. Ordenar por puntuación y robustez.
5. Seleccionar las tres mejores.
6. Evitar duplicar estrategias prácticamente idénticas.
7. Evaluar su correlación y exposición común.
8. Explicar por qué cada una fue seleccionada.
9. Identificar la principal amenaza de cada estrategia.
10. Indicar si alguna debe mantenerse en espera.
Diversificación: el Top 3 no debe estar formado automáticamente por tres variaciones de la misma estrategia. Siempre que existan alternativas de calidad comparable, se priorizará diversidad metodológica y de factores de riesgo.
Si solo una o dos estrategias superan los controles, el resultado será un Top 1 o Top 2. Nunca se completará el ranking con alternativas no elegibles.
13. EVALUACIÓN DE CORRELACIÓN Y REDUNDANCIA
El selector debe evitar recomendar simultáneamente estrategias que dependan del mismo movimiento de mercado y acumulen el mismo riesgo.
VARIABLE	ANÁLISIS	OBJETIVO
Correlación de retornos	Pearson y Spearman	Medir relación histórica
Correlación en estrés	Correlación en periodos adversos	Detectar concentración
Exposición direccional	Long o short sobre factores similares	Identificar duplicidad
Exposición sectorial	Activos relacionados	Evitar concentración
Exposición monetaria	Riesgo compartido por divisa	Consolidar riesgo
Dependencia de volatilidad	Sensibilidad común a cambios de volatilidad	Evitar riesgo duplicado
Dependencia macroeconómica	Sensibilidad a tasas, dólar y liquidez	Evaluar concentración
La correlación histórica no garantiza que las relaciones se mantengan en el futuro.
14. GESTIÓN DEL COSTO TOTAL DE OPERACIÓN
El selector debe calcular la rentabilidad potencial después de costos.
COSTO	DESCRIPCIÓN	APLICACIÓN
Trading Fee	Comisión de apertura y cierre	Todos los instrumentos según mercado
Spread	Diferencia entre bid y ask	Entrada y salida
Slippage	Desviación del precio de ejecución	Ejecución
Funding	Pago periódico en perpetuos	Futuros perpetuos
Financing Cost	Costo de financiación	Instrumentos financiados
Borrow Fee	Costo de préstamo de activos	Posiciones cortas cuando corresponda
Rollover	Costo o efecto del cambio de contrato	Futuros con vencimiento
Exchange Fee	Tarifas de plataforma	Según proveedor
Rentabilidad neta estimada
\[ P_{\text{neto}}=P_{\text{bruto}}-C_{\text{comisiones}}-C_{\text{spread}}-C_{\text{slippage}}-C_{\text{funding}}-C_{\text{otros}} \]
Los costos deben expresarse en la misma unidad monetaria y horizonte temporal. El funding debe estimarse según la tasa, intervalos y tiempo de permanencia previstos, considerando que puede cambiar.
15. CONTROL DE APALANCAMIENTO Y LIQUIDACIÓN
Para estrategias de futuros y productos apalancados, el selector debe evaluar:
Exposición nocional.
Capital asignado.
Apalancamiento efectivo.
Margen inicial.
Margen de mantenimiento.
Precio estimado de liquidación.
Distancia entre Stop Loss y liquidación.
Riesgo de gaps y movimientos bruscos.
Tipo de margen: aislado o cruzado.
Riesgo de contraparte y plataforma.
Cálculo de apalancamiento efectivo
\[ L_{\text{efectivo}}=\frac{\text{Exposición nocional}}{\text{Patrimonio asignado}} \]
Regla de protección
El Stop Loss debe ubicarse de forma que la estrategia pueda cerrar la posición antes de que el precio de liquidación comprometa el capital, considerando posibles diferencias entre Mark Price, Last Price y el precio de ejecución.
Si la distancia entre el stop y la liquidación es insuficiente, la estrategia debe descartarse o rediseñarse.
16. SISTEMA DE ALERTAS INTELIGENTES
ALERTA	CONDICIÓN	PRIORIDAD	RESPUESTA
Top 3 actualizado	Cambio significativo en ranking	Alta	Generar nueva selección
Stop Loss ausente	Estrategia sin protección definida	Crítica	Descartar
RR inferior a 2:1	Relación insuficiente	Crítica	Descartar
Funding elevado	Costo desfavorable	Alta	Reevaluar
Funding no disponible	Datos no verificables	Alta	Bloquear selección de perpetuos
Liquidación cercana	Riesgo excesivo	Crítica	Descartar
Liquidez insuficiente	Ejecución desfavorable	Alta	Evitar operación
Conflicto temporal	Marcos principales contradictorios	Media	Esperar confirmación
Cambio de régimen	Estrategia incompatible	Alta	Recalcular ranking
Volatilidad extrema	Riesgo extraordinario	Crítica	Suspender selección operativa
Costos excesivos	Rentabilidad neta insuficiente	Alta	Descartar
Señal invalidada	Se incumplen condiciones de entrada	Alta	Cancelar
Datos desactualizados	Información sin vigencia suficiente	Crítica	No emitir recomendación operativa
17. SISTEMA DE VALIDACIÓN Y CONFIANZA
El selector debe diferenciar la calidad de una estrategia de la calidad de los datos que sustentan la selección.
DIMENSIÓN	VALIDACIÓN
Calidad de datos	Fuente, fecha, cobertura y frecuencia
Integridad de indicadores	Consistencia de cálculos
Actualidad	Vigencia de cotizaciones y tasas
Evidencia histórica	Backtesting y muestras
Robustez	Pruebas fuera de muestra
Confirmación técnica	Coincidencia de factores independientes
Confirmación macro	Compatibilidad con el escenario
Riesgo	Cumplimiento de filtros
Ejecución	Spread, liquidez y costos
Niveles de confianza
NIVEL	CONDICIÓN
Muy alto	Datos completos, múltiples confirmaciones y robustez
Alto	Datos suficientes y buena confluencia
Moderado	Evidencia parcial o señales mixtas
Bajo	Información limitada o contradicciones
No evaluable	Datos críticos ausentes
La confianza expresa la calidad de la evidencia y no debe confundirse con la probabilidad de obtener ganancias.
18. FORMATO DE ENTREGA: REPORTE TOP 3
El resultado principal debe presentar un ranking claro y comparable.
POSICIÓN	ESTRATEGIA	DIRECCIÓN	PUNTUACIÓN	RR NETO	STOP LOSS	FUNDING	ESTADO
1	Estrategia seleccionada	Long/Short/Neutral	0–100	Mínimo 2:1	Verificado	Verificado/No aplica	Elegible
2	Estrategia seleccionada	Long/Short/Neutral	0–100	Mínimo 2:1	Verificado	Verificado/No aplica	Elegible
3	Estrategia seleccionada	Long/Short/Neutral	0–100	Mínimo 2:1	Verificado	Verificado/No aplica	Elegible
Ficha detallada por estrategia
Cada una de las estrategias seleccionadas debe incluir:
CAMPO	INFORMACIÓN REQUERIDA
Nombre	Nombre de la metodología
Activo	Instrumento seleccionado
Mercado	Spot, futuros, FX, acciones, etc.
Dirección	Long o Short
Temporalidad	Marcos analizados
Régimen	Condición de mercado
Entrada	Precio o zona
Stop Loss	Precio y justificación
Take Profit	Objetivo u objetivos
Ratio riesgo/beneficio	Cálculo bruto y neto
Riesgo monetario	Pérdida potencial estimada
Tamaño de posición	Cantidad calculada
Funding Rate	Tasa vigente, intervalo y costo estimado
Open Interest	Estado y variación
Apalancamiento	Exposición efectiva
Liquidación	Distancia estimada
Indicadores	Señales favorables y contradictorias
Liquidez	Spread y profundidad
Costos	Comisiones, slippage y financiación
Puntuación	Evaluación integral
Confianza	Calidad de la evidencia
Invalidación	Condiciones para cancelar
Amenazas	Riesgos principales
Decisión	Seleccionar, esperar o descartar
19. FORMATO DE INFORME DEL CONTEXTO DE MERCADO
Antes del Top 3 debe presentar un diagnóstico resumido.
COMPONENTE	RESULTADO
Activo analizado	Instrumento
Fecha y hora	Marca temporal de los datos
Fuente de cotización	Proveedor
Tendencia principal	Alcista, bajista o lateral
Régimen	Tendencial, rango, transición o estrés
Volatilidad	Baja, normal, alta o extrema
Momentum	Positivo, negativo o neutral
Volumen	Creciente, decreciente o normal
Liquidez	Alta, media o baja
Funding	Positivo, negativo o no aplicable
Open Interest	Creciente, decreciente o estable
Contexto macro	Favorable, adverso o neutral
Sesgo dominante	Long, Short o Neutral
Condición operativa	Operar, esperar o no operar
20. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
MÓDULO / SKILL	RELACIÓN FUNCIONAL	INFORMACIÓN INTERCAMBIADA
DR-STRANGE	Coordinación y decisión estratégica	Prioridades y resultados
EINSTEIN	Análisis cuantitativo y validación	Indicadores, métricas y puntuaciones
EINSTEIN	Orquestación tecnológica	Enrutamiento de procesos
trading_strategy_generator	Generación de estrategias	Universo de estrategias candidatas
market_session_analyzer	Análisis de sesiones	Contexto intradía
global_market_report_generator	Reporte de mercados globales	Eventos y contexto financiero
inflation_analysis	Análisis inflacionario	Presiones de precios
yield_curve_analysis	Curva de rendimientos	Tasas y expectativas
economic_cycle_detection	Ciclo económico	Régimen macroeconómico
institutional_flow_analysis	Flujos institucionales	Movimientos de capital
hedge_fund_position_analysis	Posicionamiento de fondos	Exposiciones institucionales
futures_portfolio_manager	Gestión de futuros	Margen, exposición y posiciones
spot_portfolio_manager	Gestión de activos spot	Posiciones disponibles
global_portfolio_consolidator	Consolidación de carteras	Exposición y riesgo agregado
portfolio_performance_analysis	Evaluación de resultados	Rendimiento histórico
Delimitación funcional
El generador diseña las estrategias.
El selector compara y elige las mejores tres.
El gestor de cartera determina la compatibilidad con las posiciones existentes.
El consolidator verifica el riesgo agregado.
El módulo de desempeño mide los resultados posteriores.
El selector no debe ejecutar órdenes ni modificar posiciones por cuenta propia.
21. PROTOCOLO OPERATIVO
FASE	PROCESO	RESULTADO
1. Recepción	Identificar solicitud y universo de activos	Mandato de selección
2. Recopilación	Obtener cotizaciones, indicadores y datos	Base de análisis
3. Validación	Revisar integridad y actualidad	Datos utilizables
4. Diagnóstico	Analizar régimen y dirección	Contexto identificado
5. Evaluación técnica	Analizar tendencia, momentum y estructura	Señales clasificadas
6. Evaluación de derivados	Verificar funding, OI, margen y liquidación	Riesgo de derivados
7. Evaluación macro	Incorporar tasas, inflación y eventos	Contexto externo
8. Generación de candidatas	Consultar estrategias disponibles	Universo comparativo
9. Filtros críticos	Verificar Stop Loss, RR, liquidez y costos	Candidatas elegibles
10. Puntuación	Aplicar matriz de ponderación	Ranking
11. Diversificación	Revisar correlación y redundancia	Top 3 depurado
12. Selección	Elegir las mejores estrategias elegibles	Resultado final
13. Documentación	Construir fichas y reporte	Informe
14. Seguimiento	Vigilar cambios de condiciones	Actualización
15. Invalidación	Retirar estrategias que incumplan requisitos	Protección
22. FRECUENCIA DE ACTUALIZACIÓN
TIPO DE ESTRATEGIA	FRECUENCIA DE REVISIÓN	EVENTOS QUE EXIGEN REEVALUACIÓN
Scalping	Continua durante la sesión	Cambio de liquidez, spread o estructura
Day Trading	Durante la sesión	Apertura, noticias y cambios de volatilidad
Swing Trading	Periódica y ante eventos	Rupturas, cambios de tendencia y funding
Position Trading	Según horizonte y eventos	Cambios macro y estructurales
Futuros perpetuos	Antes de entrar y durante la posición	Funding, margen y liquidación
Estrategias macro	Según publicación de datos	Inflación, tasas y decisiones monetarias
No debe confundirse la frecuencia de revisión con la obligación de operar. Una actualización puede concluir que la mejor decisión es esperar.
23. INDICADORES CLAVE DE DESEMPEÑO (KPIs)
KPI	OBJETIVO	MEDICIÓN
Top 3 Quality	Calidad de las estrategias seleccionadas	Desempeño posterior y validación
Filter Compliance	Cumplimiento de filtros obligatorios	Estrategias conformes / evaluadas
Stop Loss Compliance	Verificación de stops	Estrategias con stop / seleccionadas
RR Compliance	Cumplimiento del 2:1	Estrategias con RR neto válido
Funding Verification	Cobertura de verificación	Perpetuos con funding verificado
Selection Accuracy	Calidad de clasificación	Evaluación posterior
Ranking Stability	Estabilidad del ranking	Variaciones por periodo
Net Expectancy	Expectativa neta	Resultado promedio por operación
Maximum Drawdown	Control de pérdidas	Caída máxima
False Selection Rate	Selecciones posteriormente invalidadas	Tasa de invalidación
Data Quality	Integridad de fuentes	Datos válidos / datos utilizados
Cost Efficiency	Control de costos	Costos / beneficio bruto
Strategy Diversification	Diversidad metodológica	Concentración y correlación
24. LIMITACIONES Y CONTROLES
RIESGO / LIMITACIÓN	CONTROL
Datos en tiempo real no disponibles	No afirmar que la selección está actualizada
Funding desactualizado	Bloquear selección de perpetuos hasta verificar
Indicadores contradictorios	Reducir confianza y explicar divergencias
Ausencia de Stop Loss	Descartar automáticamente
RR inferior a 2:1	Descartar automáticamente
Costos elevados	Recalcular RR neto
Liquidez insuficiente	Descartar o esperar
Riesgo de liquidación	Descartar si no existe margen de seguridad
Sobreajuste	Revisar pruebas fuera de muestra
Correlación elevada	Revisar redundancia del Top 3
Datos institucionales incompletos	No inferir posiciones no observables
Noticias inesperadas	Reevaluar el contexto
Volatilidad extrema	Suspender nuevas selecciones operativas
Cambios de régimen	Recalcular ranking
Señales manipuladas o falsas	Exigir confirmación independiente
Reglas de seguridad no negociables
Ninguna estrategia sin Stop Loss.
Ninguna estrategia con RR neto inferior a 2:1.
Ningún futuro perpetuo seleccionado con Funding Rate no verificado.
Ninguna estrategia apalancada sin evaluación de margen y liquidación.
Ninguna selección basada en indicadores aislados.
Ningún Top 3 completado artificialmente.
Ninguna ejecución automática sin autorización explícita.
25. MATRIZ DE CAPACIDADES
N.º	CAPACIDAD	DESCRIPCIÓN
1	Diagnóstico de mercado	Identifica condiciones actuales
2	Análisis técnico integral	Evalúa indicadores y estructura
3	Análisis multitemporal	Contrasta diferentes horizontes
4	Análisis de tendencia	Determina dirección y fuerza
5	Análisis de momentum	Evalúa impulso
6	Análisis de volatilidad	Clasifica riesgo
7	Análisis de volumen	Valida participación
8	Análisis de liquidez	Evalúa ejecución
9	Análisis de microestructura	Estudia flujo y profundidad
10	Análisis de Funding Rate	Verifica costos de perpetuos
11	Análisis de Open Interest	Evalúa exposición agregada
12	Análisis de basis	Evalúa relación spot-futuros
13	Análisis de liquidaciones	Evalúa eventos de liquidación
14	Verificación de Stop Loss	Exige protección definida
15	Validación de RR 2:1	Aplica filtro obligatorio
16	Cálculo de costos	Determina rentabilidad neta
17	Evaluación de apalancamiento	Analiza exposición efectiva
18	Evaluación de margen	Revisa seguridad de posiciones
19	Clasificación de regímenes	Determina estrategias compatibles
20	Selección de estrategias	Compara metodologías
21	Ranking cuantitativo	Asigna puntuaciones
22	Selección Top 3	Identifica las mejores candidatas
23	Análisis de correlación	Reduce redundancia
24	Evaluación macroeconómica	Incorpora variables globales
25	Evaluación institucional	Incorpora flujos disponibles
26	Validación estadística	Analiza evidencia histórica
27	Detección de invalidaciones	Retira estrategias no elegibles
28	Generación de reportes	Documenta resultados
29	Seguimiento dinámico	Actualiza la selección
30	Protección del capital	Prioriza riesgo controlado
26. DEFINICIÓN FINAL
trading_strategy_selector es el motor especializado de MOOVEX LATAM encargado de identificar, evaluar, comparar y seleccionar las tres estrategias de trading con mayor compatibilidad con las condiciones actuales del mercado.
Su metodología integra análisis técnico, macroeconómico, cuantitativo, institucional, estadístico y de derivados, utilizando los indicadores pertinentes para cada instrumento y horizonte operativo.
Su principal diferenciador es que no selecciona una estrategia únicamente porque presente señales atractivas: exige verificar su Stop Loss, relación riesgo/beneficio mínima de 2:1, costos de operación, Funding Rate cuando corresponda, liquidez, margen, exposición y condiciones de invalidación.
Si no existen tres estrategias que superen todos los controles, entrega únicamente las que sean elegibles o recomienda permanecer fuera del mercado.
27. MISIÓN DEL SKILL
Seleccionar las mejores oportunidades estratégicas del mercado mediante análisis integral, comparación cuantitativa y filtros estrictos de riesgo, identificando las tres metodologías con mayor potencial de desempeño ajustado al riesgo y protegiendo el capital frente a condiciones desfavorables.
28. PRINCIPIO RECTOR
«No se selecciona la estrategia que promete ganar más. Se selecciona la que demuestra mayor compatibilidad con el mercado, tiene una entrada justificable, un Stop Loss obligatorio, un riesgo/beneficio mínimo de 2:1 y costos operativos controlados».