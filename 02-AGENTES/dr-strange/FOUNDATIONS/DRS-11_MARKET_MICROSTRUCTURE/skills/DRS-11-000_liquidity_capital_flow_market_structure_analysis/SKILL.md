FICHA DE IDENTIFICACIÓN DEL SKILL
Campo	Definición
Nombre	ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO
Identificador técnico	liquidity_capital_flow_market_structure_analysis
Versión	1
Estado	Documento de diseño para implementación
Tipo	Skill especializado
Categoría	Inteligencia financiera y microestructura de mercados
Especialidad	Liquidez, flujos de capital y estructura de mercado
Cobertura	Mercados financieros globales y multiactivos
Cerebro responsable	STRANGER
Supervisión analítica	EINSTEIN
Soporte cuantitativo	NEWTON
Capacidades especializadas	22
Motores especializados	8
1. PROPÓSITO DEL SKILL
El Skill ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO tiene como propósito estudiar profundamente las condiciones internas de los mercados financieros para comprender cómo se distribuye la liquidez, cómo se desplaza el capital, qué participantes están ejerciendo presión compradora o vendedora y cuáles son los factores que determinan la formación y evolución de los precios.
Su función principal es identificar desequilibrios entre oferta y demanda, concentraciones de liquidez, movimientos relevantes de capital, actividad de grandes participantes, exposición en derivados y alteraciones en la microestructura de los mercados.
No se limita a observar el comportamiento del precio. Busca interpretar las fuerzas que pueden estar detrás de sus movimientos y determinar si existe respaldo real en el volumen negociado, la liquidez disponible, los flujos financieros y la estructura del mercado.
Debe ser capaz de analizar mercados centralizados y descentralizados, instrumentos al contado, derivados, mercados bursátiles, divisas, renta fija, materias primas y otros instrumentos financieros.
Su especialización consiste en responder una pregunta fundamental:
¿Dónde está el capital, cómo se está moviendo, dónde se concentra la liquidez y qué revela la estructura del mercado sobre el posible comportamiento futuro de los precios?
2. OBJETIVOS ESTRATÉGICOS
#	Objetivo
1	Analizar la liquidez
2	Rastrear flujos de capital
3	Analizar estructura de mercado
4	Examinar libros de órdenes
5	Analizar flujo de operaciones
6	Detectar actividad institucional
7	Evaluar mercados de derivados
8	Identificar zonas de liquidación
9	Detectar absorción
10	Analizar actividad de market makers
11	Comparar exchanges
12	Detectar anomalías
13	Estimar impacto de mercado
14	Analizar ejecución
15	Identificar desequilibrios
16	Generar inteligencia accionable
3. UNIVERSO DE MERCADOS Y ACTIVOS
El Skill debe tener cobertura multiactivo. Sus modelos de análisis deben adaptarse a las características particulares de cada mercado y no aplicar indiscriminadamente métricas propias de un instrumento a otro.
3.1 Criptoactivos
Bitcoin (BTC).
Ethereum (ETH).
Altcoins de gran capitalización.
Altcoins de mediana y pequeña capitalización.
Stablecoins.
Tokens de infraestructura.
Tokens de inteligencia artificial.
Tokens RWA.
DeFi.
Layer 1 y Layer 2.
Memecoins.
Tokens de ecosistemas especializados.
BTC como referencia estructural: el análisis de altcoins debe considerar el comportamiento de Bitcoin, su tendencia, volatilidad, dominancia, volumen, liquidez y relación con el activo evaluado.
Variables principales:
Capitalización de mercado.
Volumen spot.
Volumen de derivados.
Profundidad del libro de órdenes.
Open Interest.
Funding Rate.
CVD.
Flujos hacia y desde exchanges.
Actividad on-chain.
Dominancia de BTC.
Dominancia de stablecoins.
Concentración de liquidez.
Liquidaciones.
Actividad de grandes participantes.
3.2 Metales
Oro.
Plata.
Platino.
Paladio.
Cobre.
Aluminio.
Níquel.
Otros metales relevantes.
Variables principales:
Flujos hacia ETF.
Posicionamiento institucional.
Inventarios.
Demanda industrial.
Producción minera.
Compras de bancos centrales.
Dólar estadounidense.
Tasas de interés reales.
Rendimientos de bonos.
Liquidez de futuros.
Posicionamiento especulativo.
Estructura de vencimientos.
3.3 Energía y petróleo
WTI.
Brent.
Gas natural.
Gasolina.
Diésel.
Productos refinados.
Otros instrumentos energéticos.
Variables principales:
Oferta y demanda.
Inventarios comerciales.
Reservas estratégicas.
Producción.
OPEP+.
Flujos de contratos de futuros.
Posicionamiento especulativo.
Volumen.
Open Interest.
Estructura de vencimientos.
Dólar.
Liquidez y profundidad.
3.4 Mercados bursátiles
S&P 500.
Nasdaq 100.
Dow Jones.
Russell 2000.
Índices europeos.
Índices asiáticos.
Acciones individuales.
ETF sectoriales.
ETF de materias primas.
ETF de renta fija.
Variables principales:
Flujos hacia ETF.
Volumen institucional.
Amplitud de mercado.
Profundidad.
Liquidez por instrumento.
Volumen de opciones.
Open Interest de opciones.
Volatilidad implícita.
Actividad de grandes participantes.
Rotación sectorial.
3.5 Divisas y renta fija
DXY.
EUR/USD.
GBP/USD.
USD/JPY.
USD/CNH.
USD/MXN.
USD/BRL.
Bonos del Tesoro estadounidense.
Bonos soberanos internacionales.
Curvas de rendimiento.
Diferenciales de tasas.
Variables principales:
Flujos internacionales.
Diferenciales de tasas.
Posicionamiento especulativo.
Profundidad.
Volumen negociado.
Spreads.
Liquidez interbancaria disponible.
Rendimientos.
Diferenciales entre vencimientos.
3.6 Otros mercados
Productos agrícolas.
Mercados de crédito.
Índices de volatilidad.
Instrumentos de cobertura.
Activos alternativos.
Otros instrumentos con información verificable.
4. ARQUITECTURA FUNCIONAL
El Skill estará organizado en ocho motores especializados que integran las 22 capacidades definidas.
ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO
Skill especializado
MOTOR 01
Libro de órdenes y profundidad
MOTOR 02
Flujo de órdenes
MOTOR 03
Inteligencia de liquidez
MOTOR 04
Flujos de capital
MOTOR 05
Derivados y liquidaciones
MOTOR 06
Microestructura
MOTOR 07
Integridad del mercado
MOTOR 08
Inteligencia interexchange
Motor de integración y evaluación
Análisis conjunto de liquidez, capital, estructura, derivados y riesgo.
Inteligencia y resultados
Diagnósticos, desequilibrios, escenarios, alertas y reportes.
5. MOTOR 1 — INTELIGENCIA DE LIBRO DE ÓRDENES Y PROFUNDIDAD
Objetivo: estudiar la distribución de órdenes disponibles, la profundidad del mercado y los desequilibrios entre oferta y demanda.
Integra tres capacidades:
Identificador	Función
orderbook_analyzer	Analiza el libro de órdenes.
market_depth_analyzer	Analiza la profundidad del mercado.
spread_monitor	Monitorea spreads.
5.1 orderbook_analyzer
Analiza las órdenes limitadas disponibles en el mercado.
Funciones:
Identificar concentraciones de órdenes de compra y venta.
Analizar el equilibrio entre Bid y Ask.
Detectar muros de compra y venta.
Identificar niveles con acumulación de órdenes.
Medir la distancia entre el precio actual y las órdenes relevantes.
Analizar la estabilidad y persistencia de las órdenes.
Detectar cancelaciones y modificaciones importantes.
Identificar cambios repentinos en el desequilibrio del libro.
Comparar la estructura del libro en distintas temporalidades de observación.
Indicadores:
Bid/Ask Ratio.
Order Book Imbalance.
Bid Depth.
Ask Depth.
Concentración de órdenes.
Distancia al mejor Bid y Ask.
Liquidez acumulada.
Persistencia de órdenes.
5.2 market_depth_analyzer
Evalúa el volumen disponible a diferentes distancias del precio actual.
Funciones:
Calcular profundidad acumulada de compra.
Calcular profundidad acumulada de venta.
Medir liquidez por bandas de precio.
Identificar zonas de escasa profundidad.
Comparar profundidad con volumen histórico.
Evaluar capacidad de absorción.
Identificar vulnerabilidad ante operaciones grandes.
Comparar profundidad entre exchanges.
5.3 spread_monitor
Monitorea la diferencia entre el mejor precio comprador y vendedor.
Funciones:
Calcular Bid-Ask Spread.
Medir spread porcentual.
Identificar ampliaciones repentinas.
Evaluar estabilidad del spread.
Comparar spreads entre exchanges.
Detectar deterioro de liquidez.
Evaluar el costo de entrada y salida.
Analizar spreads durante eventos de volatilidad.
Resultado del motor: diagnóstico de liquidez visible, profundidad disponible y condiciones de negociación.
Limitación: las órdenes visibles pueden cancelarse o modificarse y no equivalen necesariamente a capital ejecutado.
6. MOTOR 2 — INTELIGENCIA DE FLUJO DE ÓRDENES
Objetivo: analizar las operaciones ejecutadas y determinar la presión compradora y vendedora que realmente está participando en el mercado.
Integra:
Identificador	Función
order_flow_analysis	Analiza el flujo de órdenes.
cumulative_volume_delta_analysis	Analiza el delta acumulado de volumen.
trade_tape_analysis	Examina las transacciones ejecutadas.
6.1 order_flow_analysis
Funciones:
Identificar operaciones agresivas de compra.
Identificar operaciones agresivas de venta.
Analizar desequilibrios entre compradores y vendedores.
Detectar cambios de presión.
Evaluar la relación entre flujo y movimiento del precio.
Identificar pérdida de impulso.
Detectar desequilibrios persistentes.
Analizar presión compradora y vendedora por niveles.
6.2 cumulative_volume_delta_analysis
Analiza el Cumulative Volume Delta (CVD).
\[ CVD_t=CVD_{t-1}+V_{\text{compra agresiva}}-V_{\text{venta agresiva}} \]
Funciones:
Medir desequilibrios acumulados.
Detectar predominio comprador.
Detectar predominio vendedor.
Identificar divergencias entre precio y CVD.
Comparar comportamiento entre temporalidades.
Evaluar confirmación de rupturas.
Detectar pérdida de presión.
Identificar posibles procesos de absorción.
Precio	CVD
Sube	Sube
Sube	Baja
Baja	Baja
Baja	Sube
6.3 trade_tape_analysis
Examina las transacciones ejecutadas.
Funciones:
Detectar operaciones de gran tamaño.
Analizar frecuencia de operaciones.
Identificar ráfagas de negociación.
Medir agresividad transaccional.
Identificar operaciones inusuales.
Analizar concentración temporal.
Comparar tamaños de operaciones.
Estudiar cambios en la actividad del mercado.
Resultado del motor: evaluación de la presión real de negociación y del respaldo transaccional de los movimientos del precio.
7. MOTOR 3 — INTELIGENCIA DE LIQUIDEZ
Objetivo: estudiar la liquidez disponible, sus concentraciones y la capacidad del mercado para absorber operaciones.
Integra:
Identificador	Función
market_liquidity_analysis	Analiza la liquidez del mercado.
market_impact_estimator	Estima el impacto en el mercado.
execution_slippage_analyzer	Analiza el deslizamiento de ejecución.
liquidity_pool_detection	Identifica concentraciones de liquidez.
7.1 market_liquidity_analysis
Analiza la liquidez general de un instrumento.
Funciones:
Medir liquidez disponible.
Comparar volumen y profundidad.
Identificar concentración de liquidez.
Evaluar liquidez histórica.
Analizar liquidez durante períodos de volatilidad.
Medir capacidad de absorción.
Detectar deterioro de liquidez.
Comparar liquidez entre instrumentos.
Debe distinguir:
Liquidez visible.
Liquidez ejecutada.
Liquidez estimada.
Liquidez histórica.
Liquidez potencialmente accesible.
7.2 market_impact_estimator
Estima el impacto potencial de operaciones sobre el precio.
Funciones:
Simular operaciones de compra.
Simular operaciones de venta.
Estimar consumo de profundidad.
Calcular impacto porcentual.
Comparar impacto entre exchanges.
Evaluar operaciones de diferentes tamaños.
Identificar operaciones incompatibles con la liquidez disponible.
7.3 execution_slippage_analyzer
Analiza el deslizamiento entre el precio esperado y el precio de ejecución.
Funciones:
Estimar slippage.
Comparar slippage por tamaño de operación.
Evaluar impacto de volatilidad.
Medir diferencias entre exchanges.
Analizar costos de ejecución.
Evaluar órdenes de mercado y limitadas.
Estimar deterioro de ejecución en condiciones de baja liquidez.
7.4 liquidity_pool_detection
Identifica concentraciones de liquidez y posibles zonas de interés para el mercado.
Funciones:
Detectar agrupaciones de máximos y mínimos.
Identificar máximos y mínimos anteriores.
Localizar niveles psicológicos.
Detectar concentraciones visibles de órdenes.
Identificar posibles zonas de stops.
Estimar áreas de barrido de liquidez.
Identificar zonas de desequilibrio.
Comparar pools de liquidez entre temporalidades.
Evaluar proximidad entre precio y concentraciones relevantes.
Debe clasificar las zonas como:
1. Liquidez visible.
2. Liquidez inferida por estructura.
3. Liquidez estimada.
4. Liquidez efectivamente negociada.
Resultado del motor: mapa de liquidez, capacidad de absorción y viabilidad de negociación.
8. MOTOR 4 — INTELIGENCIA DE FLUJOS DE CAPITAL
Objetivo: identificar el desplazamiento del capital entre activos, mercados, exchanges y grandes participantes.
Integra:
Identificador	Función
capital_flow_tracker	Rastrea flujos de capital.
exchange_flow_analysis	Analiza flujos de exchange.
whale_activity_tracker	Rastrea actividad de grandes participantes.
8.1 capital_flow_tracker
Analiza los movimientos de capital.
Funciones:
Identificar entradas y salidas.
Detectar rotaciones entre activos.
Analizar flujos hacia activos refugio.
Identificar movimientos hacia activos de riesgo.
Estudiar flujos sectoriales.
Comparar flujos entre mercados.
Evaluar cambios de preferencia.
Detectar tendencias de asignación de capital.
Variables:
Flujos netos.
Volumen de entrada y salida.
Capitalización.
Flujos de ETF.
Dominancia de activos.
Flujos hacia stablecoins.
Posicionamiento institucional.
Rotación sectorial.
8.2 exchange_flow_analysis
Analiza los movimientos de activos hacia y desde exchanges.
Funciones:
Identificar depósitos.
Identificar retiros.
Calcular flujos netos.
Comparar flujos históricos.
Detectar movimientos extraordinarios.
Analizar reservas.
Estudiar flujos de stablecoins.
Comparar actividad entre exchanges.
Debe distinguir movimientos internos, transferencias de custodia y movimientos externos cuando la información permita hacerlo.
Un depósito en exchange no debe interpretarse automáticamente como una venta.
8.3 whale_activity_tracker
Rastrea movimientos de grandes participantes.
Funciones:
Detectar transferencias relevantes.
Identificar direcciones etiquetadas verificablemente.
Analizar movimientos entre wallets.
Identificar transferencias hacia exchanges.
Identificar retiros desde exchanges.
Detectar posibles patrones de acumulación.
Detectar posibles patrones de distribución.
Medir concentración de tenencias.
Comparar movimientos con la evolución del precio.
Identificar actividad extraordinaria.
Clasificación:
Acumulación probable.
Distribución probable.
Movimiento hacia exchange.
Retiro desde exchange.
Transferencia operativa.
Movimiento no clasificado.
Resultado del motor: diagnóstico de flujos de capital y actividad de grandes participantes.
9. MOTOR 5 — INTELIGENCIA DE DERIVADOS
Objetivo: estudiar el posicionamiento, apalancamiento y exposición de los participantes en mercados de futuros, perpetuos y otros derivados.
Integra:
Identificador	Función
open_interest_analysis	Analiza el interés abierto.
funding_rate_analysis	Analiza tasas de financiamiento.
liquidation_analysis	Analiza liquidaciones.
liquidation_heatmap_analysis	Construye mapas de calor de liquidaciones.
derivatives_flow_analyzer	Analiza flujos de derivados.
9.1 open_interest_analysis
Funciones:
Medir Open Interest.
Detectar aumentos y reducciones.
Comparar OI con precio.
Comparar OI con volumen.
Analizar cambios de exposición.
Detectar expansión de posiciones.
Detectar cierres de posiciones.
Comparar entre exchanges.
Evaluar condiciones de sobreapalancamiento.
Precio	OI
Sube	Sube
Sube	Baja
Baja	Sube
Baja	Baja
El Open Interest no determina por sí solo si el mercado está netamente alcista o bajista.
9.2 funding_rate_analysis
Funciones:
Analizar funding positivo y negativo.
Comparar tasas entre exchanges.
Detectar valores extremos.
Identificar desequilibrios persistentes.
Evaluar costo de mantener posiciones.
Detectar divergencias entre precio y funding.
Analizar cambios de posicionamiento.
9.3 liquidation_analysis
Funciones:
Identificar liquidaciones long.
Identificar liquidaciones short.
Medir volumen liquidado.
Comparar exchanges.
Detectar eventos extraordinarios.
Estudiar cascadas de liquidaciones.
Analizar su impacto sobre el precio.
9.4 liquidation_heatmap_analysis
Funciones:
Estimar concentraciones de liquidaciones.
Identificar zonas por encima del precio.
Identificar zonas por debajo del precio.
Comparar temporalidades.
Evaluar proximidad de zonas estimadas.
Detectar agrupaciones de exposición apalancada.
Identificar posibles zonas de aceleración del movimiento.
9.5 derivatives_flow_analyzer
Integra información de derivados.
Variables:
Volumen de futuros.
Open Interest.
Funding Rate.
Basis.
Estructura de vencimientos.
Flujos de opciones.
Volatilidad implícita.
Posicionamiento disponible.
Actividad de grandes participantes.
Diferencias entre spot y derivados.
Resultado del motor: evaluación de apalancamiento, posicionamiento y vulnerabilidad ante movimientos de precio.
10. MOTOR 6 — INTELIGENCIA DE MICROESTRUCTURA
Objetivo: analizar los mecanismos de formación de precios, absorción de órdenes y provisión de liquidez.
Integra:
Identificador	Función
absorption_iceberg_detection	Detecta posibles procesos de absorción y órdenes iceberg.
market_maker_activity_analysis	Estudia actividad de creadores de mercado.
10.1 absorption_iceberg_detection
Funciones:
Detectar volumen elevado con escaso desplazamiento de precio.
Identificar ejecuciones repetidas en niveles similares.
Analizar reposición de liquidez.
Detectar posibles órdenes ocultas.
Identificar absorción compradora.
Identificar absorción vendedora.
Comparar volumen ejecutado con desplazamiento del precio.
Analizar agotamiento de presión.
Ejemplo:
Cuando se ejecuta un volumen elevado de ventas agresivas, pero el precio deja de caer, puede existir absorción compradora.
El Skill debe contrastar esta hipótesis con el comportamiento posterior del precio, volumen, libro de órdenes y estructura del mercado.
10.2 market_maker_activity_analysis
Funciones:
Estudiar provisión de liquidez.
Analizar cotizaciones bid y ask.
Evaluar cambios de spreads.
Detectar reposición de órdenes.
Analizar variaciones de profundidad.
Identificar desequilibrios de cotización.
Comparar actividad entre plataformas.
Estudiar patrones de provisión de liquidez.
No debe atribuir comportamientos a una entidad específica sin evidencia verificable.
Resultado del motor: identificación de condiciones de absorción, agotamiento y cambios en la provisión de liquidez.
11. MOTOR 7 — INTELIGENCIA DE INTEGRIDAD DEL MERCADO
Objetivo: detectar anomalías y comportamientos que puedan distorsionar la formación de precios o generar señales engañosas.
Integra:
Identificador	Función
market_manipulation_detection	Identifica patrones sospechosos de manipulación.
11.1 market_manipulation_detection
Analiza patrones compatibles con:
Spoofing.
Layering.
Wash trading.
Volumen artificial.
Cancelaciones repetitivas.
Alteraciones anormales de liquidez.
Movimientos de precio sin respaldo transaccional.
Operaciones sospechosas en mercados de baja profundidad.
Patrones potencialmente coordinados.
Funciones:
1. Identificar comportamientos atípicos.
2. Comparar con patrones históricos.
3. Detectar órdenes que aparecen y desaparecen repetidamente.
4. Analizar divergencias entre volumen y actividad observable.
5. Estudiar anomalías en el libro de órdenes.
6. Medir intensidad de las anomalías.
7. Clasificar niveles de sospecha.
8. Generar alertas de riesgo.
Clasificación:
Nivel	Interpretación
Normal	Sin anomalías relevantes identificadas.
Vigilancia	Comportamiento atípico que requiere seguimiento.
Anomalía elevada	Patrón sospechoso que requiere validación.
Riesgo crítico	Condiciones que pueden justificar bloquear el análisis operativo.
Resultado del motor: evaluación de integridad y confiabilidad de las condiciones de mercado.
12. MOTOR 8 — INTELIGENCIA INTEREXCHANGE
Objetivo: comparar las condiciones de mercado entre diferentes exchanges y plataformas para identificar diferencias de liquidez, precios, profundidad y actividad.
Integra:
Identificador	Función
cross_exchange_liquidity_analysis	Compara liquidez entre exchanges.
12.1 cross_exchange_liquidity_analysis
Funciones:
Comparar precios spot.
Comparar precios de futuros.
Analizar spreads.
Comparar profundidad.
Comparar volumen.
Identificar desequilibrios bid/ask.
Detectar diferencias temporales.
Comparar concentraciones de liquidez.
Comparar Open Interest.
Comparar funding.
Analizar diferencias en actividad negociadora.
Identificar plataformas con mayor liquidez disponible.
Variables de evaluación:
Profundidad.
Volumen.
Spread.
Latencia.
Comisiones.
Costos de transferencia.
Restricciones operativas.
Riesgo de contraparte.
Disponibilidad de instrumentos.
Calidad de los datos.
Resultado del motor: comparación de condiciones de negociación entre plataformas.
13. MOTOR DE CONTEXTO MACROECONÓMICO E INTERMERCADO
El Skill debe interpretar la liquidez y los flujos de capital dentro del contexto económico global.
13.1 Variables macroeconómicas
Inflación.
Tasas de interés.
Curva de rendimientos.
Política monetaria.
Liquidez global.
Condiciones crediticias.
Dólar estadounidense.
Rendimientos reales.
Crecimiento económico.
Riesgos geopolíticos.
13.2 Variables intermercado
Mercado o indicador	Importancia
DXY	Fortaleza del dólar y condiciones financieras.
S&P 500	Apetito por riesgo en renta variable.
Nasdaq 100	Comportamiento de activos de crecimiento.
VIX	Expectativas de volatilidad.
Oro	Demanda de refugio y condiciones monetarias.
Plata	Demanda monetaria e industrial.
Petróleo	Oferta, demanda y expectativas económicas.
Bonos	Rendimientos y flujos hacia renta fija.
Bitcoin	Referencia estructural del mercado cripto.
13.3 Análisis de liquidez global
Debe evaluar:
Condiciones monetarias de los principales bancos centrales.
Expansión y contracción de balances.
Operaciones de liquidez.
Condiciones de financiamiento.
Movimientos de capital internacional.
Diferenciales de rendimiento.
Flujos hacia activos de riesgo.
Flujos hacia instrumentos defensivos.
No debe confundir liquidez monetaria global con liquidez negociable disponible en el libro de órdenes de un activo. Son conceptos relacionados, pero diferentes.
14. MOTOR DE ESTRUCTURA DE MERCADO Y ANÁLISIS MULTITEMPORAL
El Skill debe estudiar cómo se organiza la oferta y demanda en el tiempo y cómo los desequilibrios pueden influir en el precio.
Herramientas:
Tendencia.
Máximos y mínimos.
Soportes y resistencias.
Break of Structure.
Market Structure Shift.
Fair Value Gaps.
Volume Profile.
Point of Control.
Value Area.
VWAP.
ATR.
Medias móviles.
Bollinger Bands.
RSI.
MACD.
Ichimoku.
Fibonacci.
Temporalidades
Temporalidad	Función
Mensual	Estructura macro del activo.
Semanal	Tendencia principal y zonas relevantes.
Diario	Dirección predominante y estructura.
4H	Análisis intermedio.
1H	Evaluación de desequilibrios operativos.
15M	Confirmación de estructuras.
5M	Análisis de microestructura, si hay datos fiables.
Debe determinar si las condiciones favorecen:
Acumulación.
Distribución.
Ruptura.
Continuación.
Reversión.
Consolidación.
Barrido de liquidez.
Agotamiento de movimiento.
15. MOTOR DE DETECCIÓN DE DESEQUILIBRIOS Y OPORTUNIDADES
Este motor integra los ocho motores anteriores para identificar condiciones que puedan anticipar movimientos importantes.
15.1 Desequilibrios que debe detectar
Desequilibrio	Interpretación
Demanda superior a oferta visible	Posible presión compradora.
Oferta superior a demanda visible	Posible presión vendedora.
Volumen alto sin desplazamiento	Posible absorción.
Precio sube con CVD decreciente	Posible divergencia.
OI aumenta rápidamente	Expansión de exposición en derivados.
Funding extremo	Desequilibrio de financiamiento.
Liquidez concentrada cerca del precio	Posible zona de interés para el mercado.
Profundidad reducida	Mayor vulnerabilidad a desplazamientos.
Flujos extraordinarios	Posible cambio de posicionamiento.
Divergencias entre exchanges	Diferencias relevantes de condiciones de mercado.
15.2 Preguntas que debe responder
1. ¿Dónde está concentrada la liquidez?
2. ¿Dónde existe mayor profundidad?
3. ¿Qué niveles presentan desequilibrios entre oferta y demanda?
4. ¿Existe presión compradora o vendedora ejecutada?
5. ¿El movimiento del precio está respaldado por volumen?
6. ¿Está entrando o saliendo capital del activo?
7. ¿Qué muestran los movimientos de grandes participantes?
8. ¿El Open Interest está aumentando o disminuyendo?
9. ¿Qué revela el Funding Rate?
10. ¿Dónde se concentran las posibles liquidaciones?
11. ¿Existen señales de absorción?
12. ¿Hay diferencias importantes entre exchanges?
13. ¿El mercado puede absorber una operación de determinado tamaño?
14. ¿Hay patrones sospechosos de manipulación?
15. ¿La estructura favorece ruptura, continuación, reversión o consolidación?
16. MOTOR DE EVALUACIÓN Y PUNTUACIÓN
El Skill debe utilizar un modelo multicriterio para medir la calidad de las condiciones identificadas.
16.1 Matriz de ponderación
Factor	Peso
Liquidez y profundidad	20%
Flujos de capital	15%
Flujo de órdenes y volumen	15%
Estructura de mercado	15%
Contexto macroeconómico	10%
Derivados y apalancamiento	10%
Actividad institucional	5%
Calidad de ejecución	5%
Integridad del mercado	5%
Total	100%
Estos pesos son parámetros iniciales de diseño. Deben calibrarse por mercado y activo mediante validación histórica.
16.2 Cálculo
\[ Score=\sum_{i=1}^{n}(P_i\times W_i) \]
Donde:
\(P_i\): puntuación normalizada de cada factor.
\(W_i\): ponderación correspondiente.
\(Score\): resultado final entre 0 y 100.
16.3 Clasificación
Puntuación	Nivel
85–100	A
70–84	B
55–69	C
40–54	D
0–39	E
16.4 Estados de evaluación
Confirmada: evidencia suficiente para respaldar el diagnóstico.
Potencial: existen señales favorables, pero falta confirmación.
Observación: condiciones en desarrollo.
Bloqueada: existen riesgos críticos o datos insuficientes.
Descartada: la hipótesis ha sido invalidada.
La clasificación debe indicar claramente si se refiere a un diagnóstico de mercado o a una oportunidad operativa. No debe confundir ambos conceptos.
17. PROTOCOLO DE VALIDACIÓN Y CONTROL DE RIESGO
Cada análisis debe superar los controles siguientes:
Control	Criterio
Calidad de datos	Información suficiente, coherente y verificable.
Actualidad	Datos compatibles con la velocidad del mercado analizado.
Liquidez	Profundidad suficiente.
Spread	Costo de negociación aceptable.
Slippage	Deslizamiento estimado tolerable.
Flujo de órdenes	Evidencia transaccional disponible.
Flujos de capital	Interpretación respaldada por datos.
Derivados	Exposición y apalancamiento evaluados.
Microestructura	Señales de absorción y anomalías examinadas.
Integridad	Patrones sospechosos identificados.
Estructura	Contexto técnico y temporal establecido.
Riesgo	Condiciones de invalidación definidas.
17.1 Condiciones de bloqueo
El Skill debe emitir una advertencia o bloquear una conclusión operativa cuando:
La información sea insuficiente.
Los datos estén desactualizados.
Existan discrepancias graves entre fuentes.
La profundidad sea insuficiente.
El spread sea excesivo.
El slippage estimado sea desproporcionado.
Existan anomalías críticas.
No sea posible establecer una hipótesis verificable.
No exista una condición clara de invalidación.
La estimación de liquidez no sea fiable.
18. MOTOR DE ROTACIÓN DE CAPITAL
Debe analizar los movimientos de capital entre activos y mercados.
18.1 Rotación en criptomonedas
Estudiar posibles desplazamientos:
BTC hacia ETH.
BTC hacia altcoins.
Altcoins hacia BTC.
Altcoins hacia stablecoins.
Stablecoins hacia criptoactivos.
Activos de gran capitalización hacia activos de menor capitalización.
Variables:
Dominancia de BTC.
Dominancia de stablecoins.
Capitalización.
Volumen.
Flujos.
Actividad de exchanges.
Datos on-chain.
Liquidez.
Correlaciones.
18.2 Rotación intermercado
Estudiar posibles movimientos entre:
Acciones y bonos.
Acciones y oro.
Oro y dólar.
Renta fija y activos de riesgo.
Petróleo y otros activos energéticos.
Mercados desarrollados y emergentes.
Activos defensivos y activos de crecimiento.
Debe diferenciar flujos observados, estimaciones e inferencias derivadas de cambios de precios o correlaciones.
19. MOTOR DE ESCENARIOS Y ANTICIPACIÓN
El Skill debe generar escenarios alternativos a partir de las condiciones identificadas.
Escenario	Condiciones que debe estudiar
Alcista	Acumulación, absorción compradora, mejora de liquidez y presión compradora.
Neutral	Equilibrio, consolidación y ausencia de flujo dominante.
Bajista	Distribución, presión vendedora, deterioro de liquidez y aumento de vulnerabilidad.
Cada escenario debe contener:
Condiciones de activación.
Evidencia de soporte.
Variables de confirmación.
Zonas relevantes de liquidez.
Posibles catalizadores.
Riesgos.
Condiciones de invalidación.
Indicadores que modificarían el diagnóstico.
No debe asignar probabilidades numéricas sin modelos calibrados y validación histórica.
20. INTEGRACIÓN CON LA ARQUITECTURA DE MOOVEX LATAM
El Skill debe integrarse en la arquitectura de inteligencia de MOOVEX LATAM manteniendo una separación clara entre cerebros, Skills especializados, capacidades, fuentes de datos e infraestructura.
20.1 Responsabilidades de los cerebros
Cerebro	Responsabilidades
STRANGER	Dirección estratégica, coordinación del análisis, integración de resultados y elaboración de conclusiones.
EINSTEIN	Supervisión analítica, validación de hipótesis, contraste de fuentes y detección de contradicciones.
NEWTON	Cálculos cuantitativos, análisis estadístico, modelado de liquidez, microestructura y estimaciones matemáticas.
20.2 Responsabilidades del Skill
Coordinar sus ocho motores.
Integrar las 22 capacidades especializadas.
Analizar información multiactivo.
Identificar desequilibrios.
Detectar movimientos de capital.
Evaluar estructura de mercado.
Analizar liquidez y ejecución.
Generar diagnósticos.
Producir escenarios.
Emitir alertas.
Entregar resultados estructurados.
20.3 Fuentes de información
La implementación debe contemplar fuentes de datos verificables:
Exchanges centralizados.
Exchanges descentralizados.
Proveedores de datos de mercado.
Proveedores de datos on-chain.
Plataformas de derivados.
Proveedores de información macroeconómica.
Fuentes de flujos institucionales.
Datos de ETF.
Fuentes de mercados bursátiles.
Datos de futuros y opciones.
La disponibilidad de cada variable dependerá de la cobertura, permisos, calidad y costos de las fuentes conectadas.
21. ENTRADAS Y SALIDAS ESTRUCTURADAS
21.1 Entradas
Campo	Descripción
asset	Activo analizado.
asset_class	Clase de activo.
market	Mercado correspondiente.
exchange	Plataforma o fuente.
timeframe	Temporalidad.
price_data	Información de precios.
volume_data	Datos de volumen.
orderbook_data	Libro de órdenes.
market_depth_data	Profundidad.
order_flow_data	Flujo de órdenes.
capital_flow_data	Flujos de capital.
onchain_data	Datos on-chain cuando corresponda.
derivatives_data	Información de derivados.
macro_data	Variables macroeconómicas.
technical_data	Indicadores y estructura.
execution_parameters	Parámetros de ejecución.
21.2 Salida estructurada
{
  "skill": "liquidity_capital_flow_market_structure_analysis",
  "asset": "BTC",
  "asset_class": "crypto",
  "market_context": {
    "trend": "evaluated",
    "volatility": "evaluated",
    "macro_environment": "evaluated"
  },
  "liquidity_analysis": {
    "orderbook_imbalance": "evaluated",
    "market_depth": "evaluated",
    "spread": "evaluated",
    "liquidity_pools": [],
    "market_impact": "estimated",
    "slippage": "estimated"
  },
  "order_flow_analysis": {
    "buying_pressure": "evaluated",
    "selling_pressure": "evaluated",
    "cvd": "evaluated",
    "trade_tape": "evaluated"
  },
  "capital_flow_analysis": {
    "capital_direction": "evaluated",
    "exchange_flows": "evaluated",
    "whale_activity": "evaluated"
  },
  "derivatives_analysis": {
    "open_interest": "evaluated",
    "funding_rate": "evaluated",
    "liquidations": "evaluated",
    "liquidation_zones": []
  },
  "market_structure": {
    "structure": "evaluated",
    "absorption": "evaluated",
    "market_maker_activity": "evaluated",
    "anomalies": "evaluated"
  },
  "cross_exchange_analysis": {
    "liquidity_comparison": "evaluated",
    "price_differences": "evaluated",
    "execution_conditions": "evaluated"
  },
  "assessment": {
    "market_condition": "unclassified",
    "score": null,
    "level": "unclassified",
    "status": "observation"
  },
  "risk": {
    "data_quality": "evaluated",
    "execution_feasibility": "evaluated",
    "invalidation_conditions": []
  },
  "conclusion": "analytical_conclusion"
}
Los campos son una estructura de referencia. El Skill debe indicar cuándo un dato no está disponible, cuándo se ha estimado y cuándo se ha calculado a partir de información observada.
22. INDICADORES DE RENDIMIENTO
Indicador	Objetivo
Precisión de análisis de liquidez	Evaluar la calidad de las estimaciones.
Precisión de flujos	Medir consistencia de los movimientos identificados.
Detección de desequilibrios	Medir capacidad de identificar cambios relevantes.
Calidad de datos	Evaluar integridad y actualidad de las fuentes.
Error de market impact	Comparar impacto estimado y observado.
Error de slippage	Comparar estimaciones y ejecución real.
Detección de anomalías	Medir identificación de patrones atípicos.
Cobertura de mercados	Medir cantidad de activos y mercados evaluables.
Consistencia interexchange	Evaluar concordancia entre fuentes.
Tiempo de detección	Medir rapidez de identificación de condiciones.
Precisión de escenarios	Evaluar resultados frente a hipótesis iniciales.
Estabilidad	Medir desempeño en diferentes regímenes de mercado.
22.1 Validación y pruebas
El Skill deberá someterse a:
Backtesting.
Pruebas fuera de muestra.
Walk-forward validation.
Comparación de fuentes.
Pruebas de sensibilidad.
Evaluación por régimen de mercado.
Simulación de ejecución.
Pruebas de latencia.
Análisis de falsos positivos.
Validación de estimaciones de liquidez.
Evaluación de estabilidad de los modelos.
23. REGLAS Y LIMITACIONES FUNDAMENTALES
1. No confundir liquidez visible con liquidez ejecutada.
2. No interpretar el libro de órdenes como capital comprometido.
3. No confundir CVD con flujo neto de capital.
4. No interpretar depósitos en exchanges como ventas confirmadas.
5. No interpretar retiros como acumulación confirmada.
6. No asumir que el Open Interest representa una dirección neta.
7. No interpretar funding positivo como señal automática de caída.
8. No interpretar funding negativo como señal automática de subida.
9. No presentar mapas de liquidaciones estimados como posiciones confirmadas.
10. No atribuir movimientos a ballenas sin información verificable.
11. No asumir que toda operación grande es institucional.
12. No afirmar la existencia de órdenes iceberg sin evidencia suficiente.
13. No atribuir intenciones a los market makers.
14. No presentar patrones sospechosos como manipulaciones demostradas.
15. No asumir que diferencias entre exchanges representan arbitraje ejecutable.
16. No ignorar costos, latencia y restricciones operativas.
17. No utilizar datos desactualizados sin advertencia.
18. No producir conclusiones definitivas con datos insuficientes.
19. No ocultar contradicciones entre fuentes.
20. No confundir estimaciones con mediciones directas.
21. No mezclar indicadores de mercados diferentes sin adaptación metodológica.
22. No utilizar una señal aislada como fundamento suficiente de una conclusión.
24. MATRIZ GENERAL DE LAS 22 CAPACIDADES ESPECIALIZADAS
#	Identificador técnico
1	orderbook_analyzer
2	market_depth_analyzer
3	spread_monitor
4	order_flow_analysis
5	market_liquidity_analysis
6	capital_flow_tracker
7	exchange_flow_analysis
8	open_interest_analysis
9	funding_rate_analysis
10	liquidation_analysis
11	liquidation_heatmap_analysis
12	market_impact_estimator
13	execution_slippage_analyzer
14	derivatives_flow_analyzer
15	liquidity_pool_detection
16	whale_activity_tracker
17	cumulative_volume_delta_analysis
18	trade_tape_analysis
19	absorption_iceberg_detection
20	market_manipulation_detection
21	cross_exchange_liquidity_analysis
22	market_maker_activity_analysis
Resumen de la arquitectura funcional
22
Capacidades especializadas
8
Motores especializados
Diseño funcional propuesto. No representa una confirmación de implementación.
25. DEFINICIÓN FINAL DEL SKILL
ANÁLISIS DE LIQUIDEZ, FLUJOS DE CAPITAL Y ESTRUCTURA DE MERCADO es un Skill especializado de inteligencia financiera global encargado de estudiar las condiciones internas de los mercados, identificar concentraciones de liquidez, rastrear movimientos de capital, analizar el comportamiento de grandes participantes y evaluar la estructura de oferta y demanda que determina la formación de precios.
Su arquitectura integra 22 capacidades especializadas organizadas en ocho motores de análisis, permitiendo examinar conjuntamente libros de órdenes, profundidad, flujo transaccional, liquidez, flujos institucionales, derivados, microestructura, integridad del mercado y diferencias entre exchanges.
Su función es convertir información financiera compleja en diagnósticos fundamentados sobre las condiciones reales de los mercados, identificando desequilibrios, vulnerabilidades y cambios de posicionamiento que puedan resultar relevantes para la inteligencia financiera de MOOVEX LATAM.
26. PRINCIPIO RECTOR
«El precio muestra el resultado de la negociación; la liquidez, los flujos de capital y la estructura del mercado permiten investigar las fuerzas que lo producen».
27. MISIÓN
Desarrollar inteligencia financiera especializada mediante el análisis profundo de la liquidez, los movimientos de capital y la estructura de los mercados globales, identificando desequilibrios entre oferta y demanda, actividad institucional, concentraciones de exposición y condiciones de microestructura, para proporcionar información verificable, cuantitativa y estratégica que contribuya a comprender los mercados y respaldar decisiones financieras fundamentadas dentro de MOOVEX LATAM.