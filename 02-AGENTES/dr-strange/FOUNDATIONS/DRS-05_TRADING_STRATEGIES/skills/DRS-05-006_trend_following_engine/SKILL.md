TREND FOLLOWING ENGINE
Motor inteligente de diseño, evaluación y estructuración de estrategias de seguimiento de tendencia
IDENTIFICADOR TÉCNICO: trend_following_engine
NOMBRE DEL SKILL: Trend Following Engine
VERSIÓN: 1
ESTADO: Documento de diseño para implementación
TIPO: Skill especializado
CATEGORÍA: Premium
ECOSISTEMA: MOOVEX LATAM
CEREBRO COORDINADOR: DR-STRANGE
MOTOR DE RAZONAMIENTO: EINSTEIN
ESPECIALIDAD: Diseño, evaluación, optimización y estructuración de estrategias de seguimiento de tendencia
FECHA DE DISEÑO: 22/12/2026
1. PROPÓSITO GENERAL
trend_following_engine es un motor especializado en diseñar estrategias de trading basadas en la identificación, confirmación y seguimiento de tendencias de mercado.
Su función consiste en detectar movimientos direccionales sostenidos, determinar su fortaleza, evaluar su continuidad probable y desarrollar metodologías sistemáticas para aprovecharlos mediante reglas objetivas de entrada, salida, protección del capital y gestión de posiciones.
El motor deberá diseñar estrategias capaces de operar en diferentes condiciones:
Tendencias alcistas.
Tendencias bajistas.
Tendencias laterales con rupturas potenciales.
Tendencias aceleradas.
Tendencias debilitadas.
Cambios de régimen.
Reversiones y falsas rupturas.
Movimientos tendenciales de corto, mediano y largo plazo.
Su objetivo no será predecir cada movimiento del mercado, sino identificar condiciones donde exista evidencia suficiente de una tendencia y establecer reglas para participar disciplinadamente en ella.
Principio fundamental: dejar correr las posiciones ganadoras mientras la tendencia conserve sus condiciones de validez y limitar las pérdidas cuando la tendencia se invalide.
2. UNIVERSO DE ACTIVOS Y MERCADOS
El motor tendrá cobertura multiactivo y podrá diseñar metodologías adaptadas a las características de cada mercado.
Clase de activo	Instrumentos	Aplicación
Criptomonedas	BTC, ETH, altcoins y tokens	Tendencias direccionales, rupturas y momentum
FIAT	Instrumentos monetarios	Tendencias macroeconómicas y diferenciales de tasas
Divisas	Forex y pares principales/secundarios	Tendencias cambiarias y diferenciales monetarios
Acciones	Empresas nacionales e internacionales	Tendencias sectoriales e individuales
Índices	S&P 500, Nasdaq, Dow Jones y otros	Tendencias de mercado y sectores
ETF	ETF de índices, sectores y materias primas	Seguimiento de tendencias diversificadas
Commodities	Petróleo, gas, productos agrícolas	Tendencias de oferta y demanda
Metales	Oro, plata, cobre, platino	Tendencias industriales y refugio
Bonos	Soberanos y corporativos	Tendencias de precios y rendimientos
Futuros	Futuros financieros y de materias primas	Estrategias direccionales y sistemáticas
El motor deberá diferenciar entre mercados spot, contado, instrumentos cotizados y derivados. Las reglas de ejecución, financiación, vencimiento y riesgo deberán adaptarse al instrumento utilizado.
3. ARQUITECTURA GENERAL DEL MOTOR
El sistema estará organizado en módulos especializados que permitan construir una estrategia completa y verificable.
Módulo	Función principal
Trend Detection Engine	Identifica la dirección de la tendencia
Trend Strength Analyzer	Mide la fortaleza del movimiento
Market Structure Analyzer	Examina máximos, mínimos y estructura
Momentum Confirmation Engine	Confirma la aceleración o desaceleración
Multi-Timeframe Analyzer	Compara tendencias en diferentes temporalidades
Breakout Detection Engine	Detecta rupturas de estructuras y rangos
Pullback Analyzer	Identifica retrocesos dentro de tendencias
Volume Confirmation Engine	Evalúa la participación del mercado
Volatility Regime Analyzer	Clasifica el entorno de volatilidad
Entry Optimization Engine	Diseña condiciones de entrada
Stop Loss Engine	Calcula niveles de invalidación y protección
Trailing Stop Engine	Ajusta dinámicamente el stop
Position Sizing Engine	Calcula el tamaño de posición
Exit Strategy Engine	Define condiciones de salida
Risk Management Engine	Controla el riesgo por operación y cartera
Strategy Validation Engine	Evalúa la robustez de la estrategia
4. CLASIFICACIÓN DE ESTRATEGIAS DE SEGUIMIENTO DE TENDENCIA
El motor deberá identificar qué metodología resulta apropiada según el comportamiento del mercado.
Tipo de estrategia	Descripción	Aplicación
Moving Average Trend Following	Utiliza medias móviles para identificar dirección y cambios de tendencia	Tendencias sostenidas
EMA Crossover	Cruce de medias exponenciales rápidas y lentas	Cambios de dirección
SMA Long-Term Following	Utiliza medias simples de largo plazo	Tendencias estructurales
Donchian Channel Breakout	Detecta rupturas de máximos y mínimos de períodos anteriores	Rupturas tendenciales
Price Action Trend Following	Analiza máximos y mínimos crecientes o decrecientes	Estructura del precio
ADX Trend Following	Filtra movimientos según fortaleza direccional	Mercados tendenciales
MACD Trend Following	Evalúa dirección y momentum	Confirmación de tendencia
Ichimoku Trend Following	Combina dirección, equilibrio y estructura	Tendencias multitemporales
Supertrend Following	Utiliza volatilidad para identificar dirección y trailing stop	Seguimiento dinámico
Parabolic SAR Following	Sigue movimientos direccionales mediante puntos de reversión	Gestión de tendencia
Breakout and Retest	Espera una ruptura y posterior validación del nivel	Rupturas confirmadas
Pullback Trend Following	Busca incorporarse durante retrocesos	Tendencias establecidas
Momentum Trend Following	Prioriza activos con impulso relativo elevado	Selección de oportunidades
Volatility Breakout	Detecta expansiones de volatilidad con dirección	Inicio de movimientos
Multi-Timeframe Trend Following	Combina tendencias de temporalidades superiores e inferiores	Confirmación estructural
Systematic Trend Following	Ejecuta reglas cuantitativas predefinidas	Carteras sistemáticas
5. SISTEMA DE IDENTIFICACIÓN DE TENDENCIAS
El motor deberá identificar la dirección del mercado mediante una combinación de estructura de precios, medias móviles, indicadores de tendencia y comportamiento del volumen.
5.1 Tendencia alcista
Condiciones características:
Máximos crecientes.
Mínimos crecientes.
Precio por encima de medias móviles relevantes.
Media rápida por encima de media lenta.
Momentum positivo.
Ausencia de invalidación estructural.
5.2 Tendencia bajista
Condiciones características:
Máximos decrecientes.
Mínimos decrecientes.
Precio por debajo de medias móviles relevantes.
Media rápida por debajo de media lenta.
Momentum negativo.
Ausencia de invalidación estructural.
5.3 Mercado lateral
Condiciones características:
Ausencia de máximos y mínimos direccionales consistentes.
Cruces frecuentes de medias móviles.
ADX reducido.
Precio oscilando dentro de un rango.
Falta de continuidad después de las rupturas.
El motor deberá reducir la prioridad de estrategias tendenciales cuando el mercado permanezca lateral y evitar interpretar cada movimiento de precio como una nueva tendencia.
6. INDICADORES TÉCNICOS Y VARIABLES DE ANÁLISIS
El sistema utilizará indicadores complementarios. Ninguno deberá considerarse una señal infalible de entrada.
Indicador	Función	Aplicación
EMA 9	Dirección inmediata	Tendencia de corto plazo
EMA 20	Tendencia de corto plazo	Retrocesos y continuidad
EMA 50	Tendencia intermedia	Confirmación estructural
EMA 100	Tendencia intermedia/larga	Filtro direccional
EMA 200	Tendencia de largo plazo	Régimen estructural
SMA 50	Dirección intermedia	Confirmación
SMA 200	Dirección de largo plazo	Tendencia primaria
ADX	Fortaleza de tendencia	Filtrado de mercados laterales
DI+ / DI-	Dirección del movimiento	Confirmación alcista o bajista
MACD	Dirección y momentum	Confirmación
RSI	Fuerza relativa	Momentum y divergencias
ATR	Volatilidad	Stop Loss y trailing stop
Bollinger Bands	Volatilidad y expansión	Rupturas y contracción
Donchian Channels	Máximos y mínimos del período	Rupturas
Ichimoku	Equilibrio y estructura	Tendencias multitemporales
Supertrend	Dirección dinámica	Seguimiento
Parabolic SAR	Posibles cambios de dirección	Gestión de salida
OBV	Presión acumulada de volumen	Confirmación
VWAP	Precio medio ponderado por volumen	Referencia intradía
Volume Profile	Distribución del volumen	Zonas de aceptación y rechazo
Funding Rate	Costo o ingreso de financiación	Futuros perpetuos
Open Interest	Contratos abiertos	Participación y posicionamiento
7. ANÁLISIS DE ESTRUCTURA DEL MERCADO
El motor analizará la estructura del precio para determinar si el comportamiento observado representa una tendencia real o un movimiento aislado.
7.1 Estructura alcista
Higher High (HH): máximo superior al máximo anterior.
Higher Low (HL): mínimo superior al mínimo anterior.
Break of Structure (BOS): ruptura de una estructura previa.
Continuidad: mantenimiento de mínimos crecientes.
7.2 Estructura bajista
Lower High (LH): máximo inferior al máximo anterior.
Lower Low (LL): mínimo inferior al mínimo anterior.
Break of Structure (BOS): ruptura de una estructura previa.
Continuidad: mantenimiento de máximos decrecientes.
7.3 Detección de cambios estructurales
El motor deberá identificar:
Cambio de carácter (CHoCH).
Ruptura estructural.
Falsa ruptura.
Pérdida de mínimos o máximos relevantes.
Compresión de precios.
Reacumulación y redistribución, cuando exista evidencia suficiente.
Debilitamiento progresivo de la tendencia.
No deberá asumir que una ruptura aislada representa automáticamente un cambio de tendencia. Se requerirá confirmación mediante cierre, estructura, volumen o persistencia.
8. ANÁLISIS MULTITEMPORAL
El motor deberá combinar diferentes temporalidades para evitar operar contra la tendencia predominante.
Temporalidad	Función
1W	Identificación de tendencia macro
1D	Tendencia principal
4H	Confirmación intermedia
1H	Identificación de oportunidades
30M	Optimización de entradas
15M	Confirmación operativa
5M	Ejecución táctica, cuando corresponda
Modelo de jerarquía temporal
1. Identificar dirección de tendencia en temporalidad superior.
2. Confirmar estructura en temporalidad intermedia.
3. Identificar retrocesos o rupturas en temporalidad operativa.
4. Validar la entrada mediante indicadores y comportamiento del volumen.
5. Establecer Stop Loss y objetivo antes de autorizar la operación.
Regla: una señal de entrada de temporalidad inferior no deberá invalidar automáticamente una tendencia superior.
El sistema deberá registrar los conflictos entre temporalidades y reducir la confianza de la estrategia cuando exista contradicción significativa.
9. DETECCIÓN DE RUPTURAS (BREAKOUT DETECTION)
El motor deberá identificar rupturas de estructuras relevantes, rangos, resistencias, soportes y canales de precios.
Variables de validación
Cierre por encima o debajo del nivel.
Volumen relativo.
Expansión de volatilidad.
Momentum.
ADX y direccionalidad.
Confirmación en temporalidad superior.
Persistencia después de la ruptura.
Retesteo del nivel, cuando la metodología lo requiera.
Clasificación
Tipo	Característica	Evaluación
Ruptura confirmada	Cierre y continuidad	Potencial entrada
Ruptura con volumen	Participación superior a la referencia	Confirmación adicional
Ruptura sin volumen	Movimiento con participación débil	Precaución
Falsa ruptura	Precio recupera el rango	Invalidación
Ruptura explosiva	Expansión rápida de precio y volatilidad	Riesgo de entrada tardía
Ruptura con retesteo	Nivel roto se valida como soporte o resistencia	Entrada estructurada
El motor deberá evitar perseguir movimientos cuando la distancia al nivel de invalidación genere una relación riesgo/beneficio insuficiente.
10. ANÁLISIS DE RETROCESOS (PULLBACK ANALYZER)
Identificará oportunidades de incorporación a tendencias existentes mediante retrocesos controlados.
Variables de análisis
Profundidad del retroceso.
Duración del retroceso.
Relación con EMA 20, EMA 50 y EMA 200.
Retroceso respecto a Fibonacci.
Reducción o aumento del volumen.
Recuperación del momentum.
Conservación de la estructura.
Confirmación de rechazo o continuación.
Clasificación de retrocesos
Tipo	Característica	Interpretación
Retroceso superficial	Corrección limitada	Tendencia con impulso elevado
Retroceso moderado	Corrección controlada	Posible incorporación
Retroceso profundo	Corrección significativa	Riesgo de cambio estructural
Pullback fallido	No recupera el nivel de referencia	Debilitamiento
Pullback con confirmación	Recuperación del impulso	Potencial continuación
El motor no deberá confundir un retroceso saludable con una reversión estructural.
11. MODELO DE FORTALEZA DE TENDENCIA
El sistema calculará un índice compuesto de fortaleza para clasificar la calidad de la tendencia.
Componentes propuestos
Variable	Peso
Estructura de máximos y mínimos	25%
Dirección y alineación de medias móviles	20%
ADX y fuerza direccional	15%
Momentum	15%
Confirmación de volumen	15%
Alineación multitemporal	10%
Total	100%
Fórmula:
\[ TSI=\sum_{i=1}^{n} w_i S_i \]
Donde:
\(TSI\): Trend Strength Index.
\(w_i\): peso asignado a cada componente.
\(S_i\): puntuación normalizada de cada componente, entre 0 y 100.
Clasificación de fortaleza
Puntuación	Clasificación	Interpretación
0–19	Muy débil	Sin evidencia suficiente
20–39	Débil	Tendencia poco consistente
40–59	Moderada	Tendencia en desarrollo
60–79	Fuerte	Tendencia validada
80–100	Muy fuerte	Tendencia con alta consistencia
Los pesos y umbrales serán parámetros configurables que deberán validarse por activo y temporalidad. Una puntuación elevada no equivale a una probabilidad matemática de éxito.
12. SISTEMA DE GENERACIÓN DE ENTRADAS
El motor diseñará entradas diferenciadas según la metodología seleccionada.
12.1 Entrada por cruce de medias
Condiciones:
Cruce de EMA rápida sobre EMA lenta para posiciones alcistas.
Cruce de EMA rápida debajo de EMA lenta para posiciones bajistas.
Confirmación de estructura.
Filtro de volatilidad.
Stop Loss definido.
12.2 Entrada por ruptura
Condiciones:
Identificación de nivel relevante.
Cierre confirmado fuera de la estructura.
Validación de volumen y momentum.
Distancia al Stop Loss compatible con el riesgo permitido.
12.3 Entrada por retroceso
Condiciones:
Tendencia principal previamente identificada.
Retroceso hacia una zona de referencia.
Conservación de estructura.
Confirmación de continuación.
Relación riesgo/beneficio adecuada.
12.4 Entrada por momentum
Condiciones:
Momentum alineado con la dirección.
Tendencia confirmada.
Volatilidad compatible con la metodología.
Ausencia de señales relevantes de agotamiento.
El sistema deberá generar una ficha de entrada con precio de referencia, nivel de invalidación, objetivo, tamaño estimado, costos y justificación técnica.
13. SISTEMA DE STOP LOSS
La protección del capital será obligatoria para toda estrategia direccional especulativa.
El motor podrá seleccionar distintos métodos de Stop Loss.
Método	Descripción
Structure Stop	Ubicado detrás de una estructura de precio relevante
ATR Stop	Calculado según volatilidad
Moving Average Stop	Basado en pérdida de una media de referencia
Swing Stop	Detrás del último máximo o mínimo significativo
Donchian Stop	Basado en extremos de una ventana temporal
Chandelier Exit	Stop dinámico basado en extremos y ATR
Volatility Stop	Adaptado al régimen de volatilidad
Time Stop	Cierre por falta de progreso dentro del horizonte definido
Fórmula ATR Stop
Para una posición larga:
\[ SL=E-(ATR \times k) \]
Para una posición corta:
\[ SL=E+(ATR \times k) \]
Donde:
\(SL\): Stop Loss.
\(E\): precio de entrada.
\(ATR\): Average True Range.
\(k\): multiplicador de volatilidad.
El multiplicador deberá adaptarse al activo, temporalidad y estructura. El Stop Loss no deberá ampliarse para ocultar una operación deteriorada.
14. SISTEMA DE TRAILING STOP
El motor deberá permitir que las operaciones ganadoras permanezcan abiertas mientras la tendencia continúe válida.
Métodos disponibles
1. Trailing Stop basado en ATR.
2. Trailing Stop basado en estructura.
3. Trailing Stop por medias móviles.
4. Trailing Stop Chandelier Exit.
5. Trailing Stop por mínimos y máximos progresivos.
6. Trailing Stop por Supertrend.
7. Trailing Stop por Parabolic SAR.
Fórmula Chandelier Exit
Para posiciones largas:
\[ CE_{long}=HH_n-(ATR\times k) \]
Para posiciones cortas:
\[ CE_{short}=LL_n+(ATR\times k) \]
Donde:
\(HH_n\): máximo alcanzado durante la ventana de análisis.
\(LL_n\): mínimo alcanzado durante la ventana de análisis.
\(ATR\): volatilidad promedio.
\(k\): multiplicador configurable.
El trailing stop deberá moverse únicamente en la dirección que reduzca el riesgo. No deberá alejarse del precio para incrementar la pérdida potencial.
15. SISTEMA DE TAKE PROFIT Y SALIDAS
El motor podrá diseñar estrategias con objetivos fijos, parciales o salidas dinámicas.
Método	Aplicación
Fixed Take Profit	Objetivo predefinido
Risk/Reward Target	Objetivo basado en riesgo inicial
Partial Profit Taking	Cierres parciales
Trailing Exit	Salida mediante stop dinámico
Moving Average Exit	Salida por pérdida de tendencia
Structure Exit	Salida por invalidación estructural
Momentum Exit	Salida por debilitamiento del impulso
Time-Based Exit	Salida por vencimiento del horizonte
Volatility Exit	Salida ante cambios extremos de volatilidad
El motor deberá diferenciar entre una salida por objetivo, una salida por invalidación y una salida por gestión del riesgo.
En las estrategias tendenciales de largo recorrido, no deberá imponer objetivos demasiado próximos que eliminen prematuramente el potencial de continuidad.
16. RELACIÓN RIESGO/BENEFICIO
Toda estrategia direccional especulativa deberá evaluar la relación riesgo/beneficio antes de proponer una entrada.
\[ RR=\frac{\text{Beneficio potencial}}{\text{Riesgo potencial}} \]
El estándar MOOVEX será:
RR mínimo objetivo 2:1
Esto significa que el beneficio potencial deberá ser al menos dos veces el riesgo inicial estimado.
El cálculo deberá considerar:
Precio de entrada.
Stop Loss.
Objetivo de salida.
Comisiones.
Spread.
Slippage.
Funding Rate, cuando aplique.
Otros costos de ejecución relevantes.
El motor deberá calcular el RR neto estimado, no solamente el RR teórico bruto.
Si la operación no cumple el umbral, deberá descartarla, rediseñarla o marcarla como excepción metodológica justificada. No deberá alterar artificialmente el Stop Loss para aparentar una mejor relación.
17. GESTIÓN DEL TAMAÑO DE POSICIÓN
El motor calculará el tamaño de cada posición de acuerdo con el capital asignado, riesgo máximo y distancia al Stop Loss.
\[ Q=\frac{C\times r}{|E-SL|} \]
Donde:
\(Q\): cantidad de unidades.
\(C\): capital asignado a la estrategia.
\(r\): porcentaje de riesgo permitido.
\(E\): precio de entrada.
\(SL\): precio del Stop Loss.
La fórmula deberá ajustarse para contratos, multiplicadores, monedas de cotización y costos propios de cada instrumento.
El sistema deberá verificar:
Riesgo monetario por operación.
Exposición nocional.
Concentración por activo.
Correlación entre posiciones.
Exposición sectorial.
Apalancamiento.
Margen inicial y de mantenimiento.
Riesgo agregado de cartera.
El motor no deberá confundir tamaño de posición con capital comprometido ni con exposición nocional.
18. ANÁLISIS DE VOLATILIDAD Y REGÍMENES DE MERCADO
El sistema identificará el régimen de volatilidad antes de seleccionar una metodología tendencial.
Régimen	Características	Estrategia recomendada
Baja volatilidad	Movimientos contenidos	Rupturas tras compresión
Volatilidad moderada	Movimientos ordenados	Seguimiento de tendencia
Alta volatilidad	Movimientos amplios	Stops adaptativos
Volatilidad extrema	Movimientos desordenados	Reducir exposición o no operar
Compresión	Contracción de rangos	Preparación para expansión
Expansión	Incremento del rango	Confirmación de ruptura
El motor deberá ajustar parámetros de ATR, trailing stop, tamaño de posición y filtros de entrada según el régimen detectado.
19. ANÁLISIS DE VOLUMEN Y PARTICIPACIÓN DEL MERCADO
El volumen será utilizado como variable de confirmación y no como señal independiente de dirección.
El sistema evaluará:
Volumen relativo.
Volumen promedio.
Volumen durante rupturas.
Volumen durante retrocesos.
OBV.
VWAP.
Volume Profile.
Divergencias entre precio y volumen.
Participación institucional observable, cuando existan datos verificables.
En mercados con información de volumen fragmentada o incompleta, deberá identificar la limitación y evitar conclusiones sobre el volumen global.
20. ADAPTACIÓN A FUTUROS Y CRIPTOMONEDAS
Para instrumentos derivados, el motor deberá incorporar controles adicionales.
Variables específicas
Variable	Función
Funding Rate	Evalúa costo o ingreso periódico de financiación
Open Interest	Examina evolución de contratos abiertos
Mark Price	Referencia de valoración y liquidación
Index Price	Precio de referencia del índice
Basis	Diferencia entre precio del futuro y subyacente
Liquidation Price	Estima nivel de liquidación
Initial Margin	Margen inicial requerido
Maintenance Margin	Margen mínimo de mantenimiento
Leverage	Nivel de apalancamiento
Slippage	Desviación entre precio esperado y ejecutado
El Funding Rate no deberá utilizarse automáticamente como señal alcista o bajista. El sistema deberá evaluar su impacto económico durante el horizonte previsto de la posición.
En futuros con vencimiento deberá considerar rollover, vencimiento, contango y backwardation.
21. DETECCIÓN DE AGOTAMIENTO Y REVERSIÓN DE TENDENCIA
El motor deberá identificar señales de debilitamiento para evitar mantener posiciones cuando la estructura haya perdido validez.
Señales de agotamiento
Divergencias RSI.
Divergencias MACD.
Pérdida de momentum.
Reducción de ADX.
Ruptura de estructura.
Pérdida de medias móviles relevantes.
Aumento de volumen contrario.
Rechazo de niveles importantes.
Cambio de régimen de volatilidad.
Desalineación multitemporal.
Clasificación de señales
Nivel	Condición	Acción
1	Debilitamiento inicial	Aumentar vigilancia
2	Pérdida de momentum	Revisar trailing stop
3	Ruptura estructural	Evaluar reducción o salida
4	Confirmación de reversión	Invalidar estrategia anterior
Una divergencia aislada no deberá activar automáticamente una salida total. La decisión dependerá de la metodología, la estructura y el mandato de riesgo.
22. MODELO DE SELECCIÓN DE ESTRATEGIAS
El motor deberá seleccionar la metodología de seguimiento de tendencia más adecuada según las condiciones del mercado.
Condición del mercado	Estrategia prioritaria
Tendencia fuerte y ordenada	Moving Average Trend Following
Ruptura de rango	Donchian Channel Breakout
Tendencia estable con retrocesos	Pullback Trend Following
Momentum elevado	Momentum Trend Following
Tendencia multitemporal alineada	Multi-Timeframe Trend Following
Expansión después de compresión	Volatility Breakout
Tendencia con alta volatilidad	ATR / Chandelier Trailing
Tendencia débil	Esperar confirmación
Mercado lateral	Evitar estrategias tendenciales direccionales
Reversión estructural	Invalidar la estrategia anterior
La selección deberá tener en cuenta el costo operativo, liquidez, horizonte, volatilidad y riesgo agregado.
23. SISTEMA DE PUNTUACIÓN Y PRIORIZACIÓN
El motor asignará una puntuación de calidad a cada estrategia candidata.
Factor	Peso
Dirección y estructura de tendencia	20%
Fortaleza de tendencia	15%
Confirmación multitemporal	15%
Momentum	10%
Volumen	10%
Calidad de entrada	10%
Relación riesgo/beneficio neta	10%
Condiciones de volatilidad y liquidez	10%
Total	100%
Clasificación
Puntuación	Resultado
90–100	Candidato prioritario
80–89	Candidato sólido
70–79	Candidato condicionado
60–69	Requiere mayor confirmación
Menos de 60	Descartar
La puntuación será una clasificación relativa de calidad, no una probabilidad de rentabilidad.
Reglas de exclusión obligatoria:
Ausencia de Stop Loss definido.
RR neto inferior al estándar 2:1, salvo excepción autorizada y justificada.
Datos insuficientes o inválidos.
Liquidez incompatible con la operación.
Riesgo de cartera superior al límite.
Condiciones de ejecución no verificadas.
Riesgo de liquidación inaceptable.
24. BACKTESTING Y VALIDACIÓN DE ESTRATEGIAS
El motor deberá evaluar las estrategias antes de recomendar su utilización operativa.
Pruebas requeridas
1. Backtesting histórico.
2. Walk-Forward Analysis.
3. Out-of-Sample Testing.
4. Pruebas en diferentes regímenes.
5. Sensibilidad de parámetros.
6. Monte Carlo Simulation.
7. Stress Testing.
8. Evaluación de costos de ejecución.
9. Análisis de estabilidad temporal.
10. Evaluación de riesgo de sobreajuste.
Indicadores de evaluación
Indicador	Función
Net Profit	Beneficio neto
CAGR	Crecimiento anual compuesto
Win Rate	Porcentaje de operaciones ganadoras
Profit Factor	Ganancia bruta / pérdida bruta
Maximum Drawdown	Caída máxima desde un máximo
Sharpe Ratio	Rendimiento excedente ajustado por volatilidad
Sortino Ratio	Rendimiento excedente ajustado por riesgo bajista
Calmar Ratio	Rendimiento anualizado respecto al drawdown
Average Trade	Resultado promedio por operación
Expectancy	Valor esperado por operación
Exposure Time	Tiempo de exposición al mercado
Turnover	Rotación de capital
Trading Costs	Costos de negociación
El backtesting deberá incorporar comisiones, spread, slippage, funding y otros costos aplicables. También deberá evitar el look-ahead bias, survivorship bias y data snooping.
Los resultados históricos no garantizan resultados futuros.
25. OPTIMIZACIÓN Y CALIBRACIÓN DE PARÁMETROS
El motor podrá optimizar parámetros de las estrategias, siempre que preserve su robustez.
Parámetros configurables
Períodos de medias móviles.
Umbrales ADX.
Multiplicadores ATR.
Ventanas Donchian.
Parámetros MACD.
Períodos RSI.
Umbrales de volumen.
Filtros multitemporales.
Distancias de trailing stop.
Condiciones de entrada y salida.
Métodos de optimización
Grid Search.
Random Search.
Bayesian Optimization.
Walk-Forward Optimization.
Sensitivity Analysis.
Robustness Testing.
El motor deberá priorizar estabilidad y consistencia frente a la maximización aislada del beneficio histórico.
26. GENERACIÓN AUTOMATIZADA DE ESTRATEGIAS
El sistema podrá convertir las metodologías seleccionadas en especificaciones programables.
Cada estrategia deberá contener:
Elemento	Descripción
Strategy ID	Identificador único
Market	Mercado objetivo
Asset	Activo
Timeframe	Temporalidad
Trend Direction	Dirección permitida
Entry Rules	Reglas de entrada
Confirmation Rules	Reglas de validación
Stop Loss	Nivel de invalidación
Take Profit	Objetivos de salida
Trailing Stop	Reglas de seguimiento
Position Sizing	Tamaño de posición
Risk Parameters	Límites de riesgo
Exit Rules	Condiciones de cierre
Trading Costs	Costos considerados
Validation Status	Estado de validación
Execution Mode	Modo operativo
La generación de una especificación no significa que exista código desplegado ni que la estrategia esté autorizada para operar.
27. MODOS DE OPERACIÓN
Modo	Función	Autorización
Research	Investigación de tendencias	Automática
Analysis	Evaluación de oportunidades	Automática
Strategy Design	Diseño de estrategias	Automática
Backtesting	Validación histórica	Según permisos
Paper Trading	Simulación operativa	Según configuración
Assisted Trading	Recomendaciones con supervisión humana	Aprobación humana
Live Trading	Operación con capital real	Autorización explícita
El modo predeterminado será paper.
La transición a live requerirá pruebas satisfactorias, controles de riesgo, autorización expresa y conexión con un sistema de ejecución autorizado.
28. SISTEMA DE ALERTAS INTELIGENTES
El motor generará alertas ante eventos relevantes.
Alerta	Condición
New Trend Detected	Identificación de una nueva tendencia
Trend Confirmed	Confirmación estructural
Trend Strength Increased	Fortalecimiento
Trend Weakening	Debilitamiento
Breakout Detected	Ruptura de estructura
False Breakout	Ruptura invalidada
Pullback Opportunity	Retroceso potencialmente aprovechable
Multi-Timeframe Alignment	Alineación temporal
Momentum Acceleration	Aceleración
Momentum Exhaustion	Agotamiento
Stop Loss Triggered	Activación de protección
Trailing Stop Updated	Actualización del stop
Risk Limit Breached	Exceso de riesgo
Strategy Invalidated	Estrategia invalidada
Volatility Regime Change	Cambio de volatilidad
Funding Cost Warning	Costo de financiación elevado
Cada alerta deberá incluir activo, temporalidad, dirección, fecha, condición detectada, evidencia, nivel de confianza analítica y acción sugerida.
29. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
El motor tendrá una relación funcional con los componentes del ecosistema financiero.
Sistema / Skill	Integración funcional
DR-STRANGE	Coordinación general y distribución de tareas
EINSTEIN	Razonamiento cuantitativo y evaluación analítica
NEWTON	Enrutamiento, procesamiento y comunicación
market_session_analyzer	Contexto de sesiones de mercado
global_market_report_generator	Contexto global y condiciones macroeconómicas
economic_cycle_detection	Identificación del ciclo económico
inflation_analysis	Evaluación de inflación y presiones macroeconómicas
yield_curve_analysis	Análisis de curva de rendimientos
institutional_flow_analysis	Evaluación de flujos institucionales
hedge_fund_position_analysis	Seguimiento de posicionamiento de hedge funds
trading_strategy_generator	Generación de metodologías de trading
trading_strategy_selector	Selección de estrategias apropiadas
algorithmic_strategy_builder	Conversión de metodologías en algoritmos programables
futures_portfolio_manager	Evaluación de exposición en futuros
spot_portfolio_manager	Evaluación de exposición spot
global_portfolio_consolidator	Contexto de exposición consolidada
portfolio_performance_analysis	Medición de resultados y atribución
Separación de responsabilidades:
trend_following_engine diseña y evalúa metodologías de seguimiento de tendencia.
trading_strategy_generator desarrolla estrategias de trading de distintas familias.
trading_strategy_selector selecciona las estrategias más apropiadas para el contexto.
algorithmic_strategy_builder convierte estrategias en especificaciones algorítmicas.
Los gestores de cartera administran las posiciones dentro de sus respectivos mandatos.
La integración descrita corresponde al diseño funcional. Su disponibilidad efectiva dependerá de las conexiones, permisos y capacidades implementadas en NEWTON
30. INDICADORES CLAVE DE DESEMPEÑO (KPIs)
El motor deberá medir tanto la calidad de sus diseños como el comportamiento posterior de las estrategias.
KPI	Objetivo
Trend Detection Accuracy	Evaluar consistencia de detección
False Trend Rate	Medir tendencias identificadas incorrectamente
Breakout Success Rate	Medir continuidad posterior a rupturas
Pullback Success Rate	Evaluar entradas durante retrocesos
Average Trend Duration	Medir duración media de tendencias
Trend Capture Ratio	Medir cuánto del movimiento tendencial se captura
Profit Factor	Medir relación de ganancias y pérdidas
Net Expectancy	Medir expectativa neta por operación
Maximum Drawdown	Controlar deterioro máximo
Risk/Reward Compliance	Verificar cumplimiento del RR
Stop Loss Compliance	Verificar protección obligatoria
Slippage Deviation	Evaluar calidad de ejecución
Parameter Stability	Medir estabilidad de parámetros
Out-of-Sample Performance	Medir desempeño fuera de muestra
Regime Adaptability	Evaluar adaptación a distintos mercados
31. PROTOCOLO OPERATIVO DEL MOTOR
El funcionamiento se organizará en las siguientes fases:
FASE 1. RECOPILACIÓN DE INFORMACIÓN
Obtener precios históricos y actuales.
Obtener volumen y volatilidad.
Identificar activo y mercado.
Verificar integridad y frecuencia de los datos.
Registrar temporalidades disponibles.
FASE 2. DIAGNÓSTICO DEL MERCADO
Identificar régimen de mercado.
Determinar dirección.
Examinar estructura.
Calcular fortaleza de tendencia.
Identificar rupturas y retrocesos.
FASE 3. CONFIRMACIÓN MULTITEMPORAL
Examinar tendencia superior.
Validar temporalidad intermedia.
Identificar condiciones operativas.
Detectar conflictos temporales.
FASE 4. DISEÑO DE ESTRATEGIA
Seleccionar metodología.
Establecer entradas.
Definir confirmaciones.
Calcular Stop Loss.
Establecer Take Profit o salida dinámica.
Determinar trailing stop.
FASE 5. EVALUACIÓN DEL RIESGO
Calcular tamaño de posición.
Verificar RR neto.
Evaluar liquidez y costos.
Revisar exposición agregada.
Verificar funding y margen en derivados.
FASE 6. VALIDACIÓN
Ejecutar backtesting.
Realizar pruebas fuera de muestra.
Aplicar análisis de sensibilidad.
Examinar robustez.
Documentar limitaciones.
FASE 7. CLASIFICACIÓN
Calcular puntuación.
Clasificar calidad.
Comparar estrategias alternativas.
Descartar metodologías que incumplan controles obligatorios.
FASE 8. ENTREGA DE RESULTADOS
Generar ficha técnica.
Presentar condiciones de entrada y salida.
Exponer riesgos.
Indicar estado de validación.
Recomendar simulación o supervisión según corresponda.
FASE 9. MONITOREO Y RETROALIMENTACIÓN
Evaluar continuidad.
Detectar debilitamiento.
Actualizar trailing stop.
Registrar resultados.
Identificar desviaciones.
Revisar parámetros sin sobreoptimizar.
32. FORMATO DE SALIDA DEL MOTOR
Toda estrategia diseñada deberá presentar una ficha estructurada.
Campo	Información
Strategy ID	Identificador
Activo	Instrumento analizado
Mercado	Spot, acciones, Forex, futuros, etc.
Dirección	Alcista, bajista o neutral
Temporalidad principal	Horizonte de análisis
Régimen	Tendencial, lateral, transición
Fortaleza	Puntuación TSI
Metodología	Tipo de estrategia
Entrada	Precio o condición de activación
Stop Loss	Nivel de invalidación
Take Profit	Objetivos previstos
Trailing Stop	Método de seguimiento
RR bruto	Relación antes de costos
RR neto	Relación estimada después de costos
Tamaño de posición	Cantidad calculada
Riesgo monetario	Pérdida estimada al SL
Funding	Costo o ingreso aplicable
Confirmaciones	Indicadores y estructura
Riesgos	Condiciones adversas
Validación	Estado de pruebas
Modo	Research, paper o live
Decisión	Aprobar, condicionar o descartar
33. SEGURIDAD, CONTROLES Y LIMITACIONES
El motor deberá incorporar controles para evitar recomendaciones técnicamente inconsistentes.
Controles obligatorios
1. No generar entradas sin Stop Loss.
2. No presentar señales técnicas como certezas.
3. No utilizar información futura en pruebas históricas.
4. No ocultar costos de ejecución.
5. No ampliar stops para justificar operaciones perdedoras.
6. No confundir una ruptura con una tendencia confirmada.
7. No operar automáticamente contra restricciones de cartera.
8. No asumir que todos los mercados tienen liquidez suficiente.
9. No utilizar parámetros optimizados sin pruebas de robustez.
10. No habilitar operaciones reales sin autorización explícita.
Limitaciones
Los indicadores pueden presentar retraso.
Las tendencias pueden terminar abruptamente.
Los mercados laterales pueden generar señales falsas.
Los datos de volumen pueden ser incompletos.
Las rupturas pueden sufrir deslizamiento.
Los eventos macroeconómicos pueden alterar las condiciones.
Los resultados históricos no garantizan resultados futuros.
La correlación entre activos puede aumentar durante episodios de estrés.
34. MATRIZ DE CAPACIDADES DEL SKILL
#	Capacidad	Descripción
1	Trend Identification	Identificación de tendencias
2	Bullish Trend Analysis	Análisis de tendencias alcistas
3	Bearish Trend Analysis	Análisis de tendencias bajistas
4	Sideways Market Detection	Detección de mercados laterales
5	Trend Strength Measurement	Medición de fortaleza
6	Market Structure Analysis	Análisis estructural
7	Moving Average Analysis	Análisis de medias móviles
8	ADX Trend Filtering	Filtrado mediante ADX
9	Momentum Confirmation	Confirmación de momentum
10	Multi-Timeframe Analysis	Análisis multitemporal
11	Breakout Detection	Detección de rupturas
12	False Breakout Detection	Detección de falsas rupturas
13	Pullback Detection	Identificación de retrocesos
14	Volume Confirmation	Confirmación por volumen
15	Volatility Regime Detection	Clasificación de volatilidad
16	Trend Entry Design	Diseño de entradas
17	Stop Loss Optimization	Diseño de Stop Loss
18	Trailing Stop Management	Gestión de trailing stop
19	Take Profit Optimization	Optimización de salidas
20	Risk/Reward Calculation	Cálculo de riesgo/beneficio
21	Position Sizing	Dimensionamiento de posiciones
22	Futures Trend Analysis	Análisis tendencial de futuros
23	Funding Rate Evaluation	Evaluación de financiación
24	Open Interest Analysis	Análisis de interés abierto
25	Trend Exhaustion Detection	Detección de agotamiento
26	Trend Reversal Detection	Identificación de reversiones
27	Strategy Selection	Selección metodológica
28	Strategy Scoring	Clasificación cuantitativa
29	Backtesting	Pruebas históricas
30	Walk-Forward Validation	Validación progresiva
31	Parameter Optimization	Optimización de parámetros
32	Robustness Testing	Evaluación de robustez
33	Algorithmic Specification	Especificación algorítmica
34	Intelligent Alerts	Alertas inteligentes
35	Performance Monitoring	Seguimiento de desempeño
36	Risk Control	Control integral del riesgo
35. DEFINICIÓN FINAL DEL SKILL
trend_following_engine será el motor especializado de MOOVEX LATAM responsable de diseñar estrategias sistemáticas de seguimiento de tendencias en mercados financieros globales y multiactivo.
Su arquitectura permitirá identificar movimientos direccionales, medir su fortaleza, validar su continuidad, detectar rupturas y retrocesos, construir reglas de entrada y salida, optimizar trailing stops y establecer controles cuantitativos de riesgo.
Su enfoque estará basado en evidencia técnica, análisis multitemporal, validación estadística, adaptación a regímenes de mercado y protección del capital.
No se limitará a identificar si un activo está subiendo o bajando: deberá determinar si existe una tendencia suficientemente estructurada, cómo incorporarse a ella, cómo gestionar la posición y bajo qué condiciones abandonar la estrategia.
36. MISIÓN
Desarrollar estrategias inteligentes, sistemáticas y adaptativas de seguimiento de tendencia que permitan a MOOVEX LATAM identificar, evaluar y aprovechar movimientos direccionales de los mercados financieros globales, mediante análisis cuantitativo, confirmación multitemporal, gestión dinámica de posiciones y protección disciplinada del capital.
37. PRINCIPIO RECTOR
«No perseguir el precio. Identificar la tendencia, validar su fortaleza, participar con disciplina y permanecer mientras la estructura conserve su validez.»