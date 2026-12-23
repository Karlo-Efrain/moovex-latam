PORTFOLIO PERFORMANCE ANALYSIS
Identificador técnico: portfolio_performance_analysis
Nombre del Skill: Portfolio Performance Analysis
Versión: 1
Estado: Documento de diseño para implementación
Tipo: Skill especializado
Categoría:; Premium
Ecosistema: MOOVEX LATAM
Cerebro coordinador: DR-STRANGE
Especialidad: Evaluación integral del rendimiento y desempeño de carteras financieras
Fecha de diseño: 21/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema especializado en el análisis, medición, evaluación, atribución y diagnóstico del desempeño de carteras financieras, capaz de determinar cuánto ha ganado o perdido una cartera, cómo ha generado sus resultados, qué factores explican su comportamiento y si el rendimiento obtenido compensa los riesgos asumidos.
El skill debe evaluar carteras individuales, subcarteras y patrimonios consolidados, independientemente de los activos, instrumentos, estrategias, mercados, monedas o intermediarios involucrados.
Su análisis debe integrar:
Rendimiento absoluto y relativo.
Rentabilidad nominal y real.
Rendimiento ponderado por tiempo y por dinero.
Ganancias y pérdidas realizadas y no realizadas.
Dividendos, intereses, cupones y distribuciones.
Impacto de costos, comisiones e impuestos registrados.
Atribución del rendimiento por activo y estrategia.
Comparación contra benchmarks.
Rendimiento ajustado al riesgo.
Volatilidad y drawdown.
Eficiencia de asignación de capital.
Consistencia y sostenibilidad del desempeño.
Evaluación de gestores y estrategias.
Detección de deterioro o mejora en los resultados.
Objetivo central: transformar los movimientos y resultados financieros de una cartera en inteligencia de desempeño, identificando qué funciona, qué no funciona, por qué ocurre y qué ajustes podrían mejorar la rentabilidad ajustada al riesgo.
2. UNIVERSO DE CARTERAS Y ACTIVOS ANALIZADOS
El skill debe evaluar el desempeño de cualquier cartera financiera que disponga de información suficiente sobre posiciones, flujos de capital, valoraciones y costos.
Categoría	Activos e instrumentos	Variables de desempeño
Efectivo y FIAT	USD, EUR, GBP y otras monedas	Intereses, costos y efecto cambiario
Acciones	Empresas cotizadas	Variación de precio, dividendos y retorno total
ETFs	Fondos cotizados	Precio, distribuciones y rendimiento
Bonos	Soberanos y corporativos	Cupones, variación de precio y rendimiento
Fondos	Fondos mutuos e indexados	NAV, distribuciones y comisiones
Oro	Oro físico y financiero	Variación de precio y costos de custodia
Plata	Plata física y financiera	Variación de precio y rendimiento
Metales industriales	Cobre, aluminio, níquel, titanio y otros	Variación de precios y exposición industrial
Materias primas	Petróleo, gas y productos agrícolas	Rendimiento de instrumentos y estructura temporal
Criptomonedas	BTC, ETH y otros criptoactivos	Variación de precio, costos y resultados realizados
Stablecoins	USDT, USDC y otras	Rendimiento, paridad y riesgo de desvinculación
Futuros	Contratos sobre activos financieros y reales	P&L, margen, apalancamiento y rollover
Opciones	Calls, puts y estrategias combinadas	Prima, valor temporal y sensibilidades
Divisas	Posiciones y operaciones FX	Diferencial cambiario y costos
Inversiones alternativas	Capital privado y otros vehículos	Valoración, distribuciones y compromisos
Bienes inmobiliarios	Propiedades e instrumentos inmobiliarios	Apreciación, rentas y gastos
El sistema debe adaptar la metodología de medición a cada instrumento. No debe utilizar la misma fórmula de rentabilidad para una acción, un bono, un futuro, una opción o una inversión privada sin considerar sus características particulares.
3. MARCO DE EVALUACIÓN DEL DESEMPEÑO
El skill debe evaluar el desempeño desde diferentes perspectivas para evitar que una única métrica distorsione la interpretación de los resultados.
Dimensión	Pregunta que responde	Resultado esperado
Rentabilidad absoluta	¿Cuánto ganó o perdió la cartera?	Resultado monetario
Rentabilidad relativa	¿Superó su benchmark?	Comparación de desempeño
Rentabilidad real	¿Superó la inflación?	Ganancia de poder adquisitivo
Rendimiento ajustado al riesgo	¿Cuánto riesgo asumió para obtener el retorno?	Eficiencia financiera
Consistencia	¿Mantiene resultados a través del tiempo?	Estabilidad
Atribución	¿Qué activos generaron los resultados?	Identificación de contribuciones
Eficiencia	¿Los costos están reduciendo la rentabilidad?	Optimización
Sostenibilidad	¿El rendimiento puede mantenerse bajo distintos escenarios?	Evaluación prospectiva
Ejecución	¿Las operaciones se realizaron en condiciones adecuadas?	Calidad operativa
Gestión	¿La estrategia cumple sus objetivos?	Evaluación estratégica
4. RECOPILACIÓN Y VALIDACIÓN DE DATOS
El sistema debe recopilar los datos necesarios para reconstruir la evolución histórica de la cartera.
Dato	Descripción	Utilidad
Valor inicial	Patrimonio al comienzo del período	Base de comparación
Valor final	Patrimonio al cierre	Medición del cambio
Flujos de entrada	Aportaciones de capital	Ajustar rentabilidad
Flujos de salida	Retiros de capital	Ajustar rentabilidad
Compras	Adquisiciones de activos	Reconstrucción de operaciones
Ventas	Disposiciones de activos	Cálculo de resultados
Posiciones abiertas	Activos mantenidos	Valoración no realizada
Precios históricos	Cotizaciones anteriores	Evolución de mercado
Dividendos	Ingresos accionarios	Retorno total
Cupones	Ingresos de renta fija	Rendimiento financiero
Intereses	Ingresos de efectivo	Rentabilidad
Distribuciones	Pagos de fondos	Retorno recibido
Comisiones	Costos de intermediación	Rentabilidad neta
Costos de custodia	Gastos de mantenimiento	Eficiencia
Costos de financiación	Intereses y cargos	Costo de capital
Costos de rollover	Renovación de futuros	Resultado neto
Impuestos registrados	Cargas fiscales disponibles	Rentabilidad después de impuestos
Tipo de cambio	Conversión de monedas	Resultado en moneda base
Benchmark	Índice o referencia	Comparación
Patrimonio histórico	Valoración por fecha	Evolución temporal
4.1. Control de calidad de datos
Debe detectar:
Precios faltantes.
Cotizaciones desactualizadas.
Operaciones duplicadas.
Flujos de capital no registrados.
Dividendos omitidos.
Comisiones no incorporadas.
Diferencias entre fecha de operación y liquidación.
Cambios de moneda no conciliados.
Valoraciones estimadas.
Errores en cantidades.
Distribuciones que no se han reinvertido correctamente.
Si la información es insuficiente, el sistema debe indicar qué indicadores no pueden calcularse de forma confiable.
5. CÁLCULO DE RENTABILIDAD ABSOLUTA
El sistema debe calcular las ganancias y pérdidas de la cartera en términos monetarios y porcentuales.
5.1. Resultado monetario
\[ P\&L = V_f - V_i - F_n \]
Donde:
\(V_f\): valor final de la cartera.
\(V_i\): valor inicial de la cartera.
\(F_n\): flujos netos externos, definidos como aportaciones menos retiros.
Esta expresión es una aproximación para períodos con flujos externos. Para períodos con múltiples aportaciones y retiros debe utilizarse una metodología que considere sus fechas y efectos.
5.2. Rentabilidad simple ajustada por flujos
\[ R = \frac{V_f-V_i-F_n}{V_i} \times 100 \]
Debe utilizarse únicamente cuando la estructura de flujos permita una aproximación razonable.
5.3. Clasificación del resultado
Indicador	Descripción
Ganancia bruta	Resultado antes de costos
Ganancia neta	Resultado después de costos registrados
Pérdida bruta	Pérdida antes de costos
Pérdida neta	Pérdida después de costos
P&L realizado	Resultado de posiciones cerradas
P&L no realizado	Resultado de posiciones abiertas
P&L total	Resultado realizado y no realizado
Retorno acumulado	Rentabilidad desde la fecha inicial
Retorno periódico	Rentabilidad diaria, semanal, mensual o anual
Retorno anualizado	Rendimiento expresado en términos anuales
El sistema debe evitar confundir ganancias generadas por aportaciones externas con rendimientos obtenidos por las inversiones.
6. RENTABILIDAD PONDERADA POR TIEMPO (TWR)
El Time-Weighted Return permite medir el rendimiento de la gestión eliminando el efecto de las aportaciones y retiros externos.
Es especialmente útil para comparar gestores, estrategias y carteras con diferentes calendarios de flujos.
6.1. Metodología
El sistema debe dividir el período de evaluación en subperíodos delimitados por los flujos externos de capital.
Para cada subperíodo:
\[ r_i = \frac{V_{i,f}}{V_{i,i}}-1 \]
Donde:
\(V_{i,f}\): valor al final del subperíodo.
\(V_{i,i}\): valor al inicio del subperíodo.
El rendimiento acumulado se obtiene mediante:
\[ TWR = \left[\prod_{i=1}^{n}(1+r_i)-1\right]\times100 \]
6.2. Aplicaciones
Evaluar la calidad de la gestión.
Comparar diferentes gestores.
Comparar carteras con aportaciones distintas.
Medir el rendimiento de estrategias.
Evaluar resultados independientes de los flujos externos.
Cuando no existan valoraciones en cada fecha de flujo, el sistema podrá utilizar aproximaciones documentadas, como Modified Dietz, indicando su limitación.
7. RENTABILIDAD PONDERADA POR DINERO (MWR / IRR)
El Money-Weighted Return evalúa el rendimiento considerando la cantidad y el momento de los flujos de capital.
Es especialmente útil para medir la experiencia real del inversionista.
7.1. Variables analizadas
Variable	Descripción
Capital inicial	Inversión inicial
Aportaciones	Capital adicional
Retiros	Capital retirado
Distribuciones	Ingresos recibidos
Valor final	Patrimonio al cierre
Fecha de flujos	Momento de cada movimiento
Duración	Tiempo de permanencia del capital
7.2. Metodología
El sistema debe calcular la tasa que hace que el valor presente neto de todos los flujos sea igual a cero:
\[ 0=\sum_{t=0}^{n}\frac{CF_t}{(1+r)^{\tau_t}} \]
Donde:
\(CF_t\): flujo de capital.
\(r\): tasa de rendimiento.
\(\tau_t\): tiempo transcurrido desde la fecha de referencia, expresado según la convención utilizada.
Cuando existan múltiples soluciones o no exista una solución económicamente válida, el sistema debe advertirlo y evaluar métodos alternativos, como XIRR o análisis de flujos.
8. RENTABILIDAD NOMINAL Y REAL
El skill debe diferenciar el rendimiento financiero de la variación efectiva del poder adquisitivo.
Indicador	Descripción
Retorno nominal	Rentabilidad sin ajuste por inflación
Inflación acumulada	Variación del nivel general de precios
Retorno real	Rentabilidad después del ajuste inflacionario
Retorno real anualizado	Rendimiento real expresado anualmente
Poder adquisitivo	Capacidad de compra del patrimonio
Retorno real por activo	Rendimiento individual ajustado por inflación
8.1. Cálculo del rendimiento real
\[ R_{real} = \left(\frac{1+R_{nominal}}{1+\pi}-1\right)\times100 \]
Donde:
\(R_{nominal}\): rendimiento nominal del período.
\(\pi\): inflación acumulada del mismo período.
El sistema debe utilizar índices de inflación compatibles con la moneda y el horizonte temporal evaluados.
Para carteras internacionales puede ofrecer diferentes referencias inflacionarias, por ejemplo, inflación de Estados Unidos, zona euro o país de referencia patrimonial.
No debe utilizar un índice de inflación de un país para representar automáticamente el poder adquisitivo de una cartera con exposición internacional.
9. ANÁLISIS DE RENDIMIENTO POR CLASE DE ACTIVO
El sistema debe descomponer los resultados según los instrumentos que integran la cartera.
Clase de activo	Indicadores específicos
Efectivo	Intereses, rendimiento monetario y efecto cambiario
Acciones	Variación de precio, dividendos y retorno total
ETFs	Variación de NAV, distribuciones y costos
Bonos	Cupones, rendimiento a vencimiento y variación de precio
Fondos	NAV, distribuciones y comisiones
Oro	Rendimiento por variación de precio y costos
Plata	Rendimiento por variación de precio y costos
Metales industriales	Rendimiento y exposición cíclica
Materias primas	Rendimiento, contango, backwardation y rollover
Criptomonedas	Variación de precio, P&L y costos
Stablecoins	Intereses, paridad y riesgo de desvinculación
Futuros	P&L, margen, apalancamiento y costos
Opciones	P&L, prima y sensibilidades
Divisas	Ganancia o pérdida por conversión
Inversiones privadas	Variación de valoración y distribuciones
Inmuebles	Apreciación, rentas y gastos
El sistema debe distinguir entre rendimiento generado por apreciación del activo, ingresos recibidos y cambios cambiarios.
10. ATRIBUCIÓN DEL RENDIMIENTO (PERFORMANCE ATTRIBUTION)
El skill debe identificar exactamente qué elementos contribuyeron positiva o negativamente al desempeño.
Factor	Descripción	Resultado esperado
Selección de activos	Impacto de los instrumentos seleccionados	Calidad de selección
Asignación de capital	Efecto de la distribución entre activos	Eficiencia de asignación
Timing	Impacto del momento de entrada y salida	Calidad temporal
Mercado	Variación general de los precios	Efecto de mercado
Dividendos	Ingresos accionarios	Contribución de ingresos
Cupones	Rendimiento de renta fija	Contribución financiera
Intereses	Rendimiento de liquidez	Eficiencia del efectivo
Divisas	Variaciones cambiarias	Impacto FX
Costos	Comisiones y gastos	Erosión de rentabilidad
Apalancamiento	Amplificación de exposición	Efecto financiero
Volatilidad	Impacto de variaciones de mercado	Riesgo y oportunidad
Rollover	Diferenciales entre vencimientos	Efecto de renovación
Coberturas	Reducción de pérdidas y costo de protección	Eficiencia de cobertura
Flujos de capital	Momento y tamaño de aportaciones y retiros	Impacto sobre MWR
10.1. Atribución por cartera
El sistema debe identificar:
Cartera con mayor contribución positiva.
Cartera con mayor contribución negativa.
Activos que generan mayor rendimiento.
Activos que destruyen valor.
Estrategias con mejor desempeño.
Estrategias con peor desempeño.
Instrumentos con mayor impacto sobre el riesgo.
Costos que más reducen el retorno.
10.2. Atribución por período
Debe permitir analizar contribuciones:
Diarias.
Semanales.
Mensuales.
Trimestrales.
Semestrales.
Anuales.
Históricas acumuladas.
Cuando se utilicen modelos de atribución como Brinson-Fachler u otros, debe verificar que la estructura de la cartera y el benchmark permitan aplicar correctamente la metodología.
11. COMPARACIÓN CONTRA BENCHMARKS
El sistema debe evaluar si la cartera supera o queda por debajo de referencias adecuadas.
Tipo de cartera	Benchmarks posibles
Acciones estadounidenses	S&P 500, Nasdaq 100, Russell 2000
Acciones globales	MSCI World, MSCI ACWI
Acciones europeas	STOXX Europe 600
Acciones emergentes	MSCI Emerging Markets
Renta fija estadounidense	Bloomberg US Aggregate Bond Index
Renta fija global	Bloomberg Global Aggregate
Bonos de corto plazo	Índices de bonos de corta duración
Oro	Precio de referencia LBMA Gold Price
Plata	Precio de referencia LBMA Silver Price
Criptomonedas	BTC, ETH o índices cripto comparables
Materias primas	Bloomberg Commodity Index, S&P GSCI
Fondos mixtos	Benchmark combinado según asignación
Cartera multiactivos	Benchmark compuesto ponderado
11.1. Indicadores relativos
Indicador	Función
Excess Return	Diferencia entre rendimiento de cartera y benchmark
Active Return	Rendimiento activo respecto a referencia
Tracking Error	Volatilidad del rendimiento activo
Information Ratio	Rendimiento activo por unidad de riesgo activo
Active Share	Diferencia de composición frente al benchmark, cuando sea aplicable
Benchmark Contribution	Contribución de la referencia
Relative Drawdown	Caída respecto al benchmark
Upside Capture	Participación en los períodos positivos del benchmark
Downside Capture	Participación en los períodos negativos del benchmark
El sistema debe verificar que el benchmark sea compatible con la clase de activo, moneda, horizonte, política de dividendos y perfil de riesgo.
No debe comparar directamente una cartera global diversificada con un índice bursátil concentrado sin explicar las diferencias de composición.
12. RENDIMIENTO AJUSTADO AL RIESGO
El skill debe determinar si la rentabilidad obtenida compensa el riesgo asumido.
Indicador	Descripción	Interpretación
Sharpe Ratio	Exceso de rendimiento frente a tasa libre de riesgo / volatilidad	Rentabilidad por unidad de volatilidad
Sortino Ratio	Exceso de rendimiento / desviación negativa	Rentabilidad frente al riesgo bajista
Treynor Ratio	Exceso de rendimiento / beta	Rentabilidad por riesgo sistemático
Calmar Ratio	Rendimiento anualizado / drawdown máximo	Rentabilidad frente a caída máxima
Information Ratio	Rendimiento activo / tracking error	Eficiencia de gestión activa
Omega Ratio	Relación entre ganancias y pérdidas respecto a un umbral	Distribución de resultados
Sterling Ratio	Rendimiento respecto a drawdowns	Eficiencia frente a caídas
Ulcer Index	Magnitud y duración de caídas	Dolor financiero acumulado
Gain-to-Pain Ratio	Rendimiento acumulado frente a períodos negativos	Consistencia del desempeño
12.1. Sharpe Ratio
\[ Sharpe = \frac{R_p-R_f}{\sigma_p} \]
Donde:
\(R_p\): rendimiento de la cartera.
\(R_f\): tasa libre de riesgo correspondiente.
\(\sigma_p\): desviación estándar del rendimiento.
12.2. Sortino Ratio
\[ Sortino = \frac{R_p-R_f}{DD} \]
Donde \(DD\) representa la desviación estándar de los rendimientos por debajo del umbral definido, calculada mediante una metodología consistente.
12.3. Calmar Ratio
\[ Calmar = \frac{R_{anualizado}}{MDD} \]
Donde \(MDD\) es el drawdown máximo expresado como proporción.
El sistema debe utilizar períodos, frecuencias y tasas de referencia compatibles. No debe presentar indicadores aislados sin explicar sus supuestos.
13. ANÁLISIS DE VOLATILIDAD Y CONSISTENCIA
El skill debe medir la estabilidad del rendimiento a través del tiempo.
Indicador	Descripción
Volatilidad histórica	Variabilidad de los retornos
Volatilidad anualizada	Volatilidad expresada anualmente
Volatilidad realizada	Variabilidad efectiva del período
Desviación estándar	Dispersión de resultados
Downside Deviation	Variabilidad de retornos negativos
Frecuencia de pérdidas	Porcentaje de períodos negativos
Frecuencia de ganancias	Porcentaje de períodos positivos
Máxima racha ganadora	Períodos positivos consecutivos
Máxima racha perdedora	Períodos negativos consecutivos
Estabilidad mensual	Variación de resultados mensuales
Estabilidad trimestral	Consistencia trimestral
Asimetría	Distribución de retornos
Curtosis	Presencia de colas extremas
13.1. Evaluación de consistencia
El sistema debe determinar si el rendimiento:
Se mantiene en diferentes períodos.
Depende de pocos resultados extraordinarios.
Está concentrado en determinados activos.
Se produce bajo condiciones específicas de mercado.
Se deteriora durante episodios de volatilidad.
Depende excesivamente de apalancamiento.
Mantiene una relación razonable entre ganancias y pérdidas.
14. ANÁLISIS DE DRAWDOWN Y RECUPERACIÓN
El skill debe medir las caídas del patrimonio desde máximos históricos.
Indicador	Descripción
Current Drawdown	Caída desde el último máximo
Maximum Drawdown	Mayor caída histórica
Average Drawdown	Caída promedio
Drawdown Duration	Duración de la caída
Recovery Time	Tiempo necesario para recuperar el máximo
Recovery Factor	Relación entre beneficio neto y drawdown
Ulcer Index	Profundidad y persistencia de las caídas
Drawdown Frequency	Frecuencia de episodios de pérdida
14.1. Cálculo del drawdown
\[ DD_t = \frac{V_t-HWM_t}{HWM_t}\times100 \]
Donde:
\(V_t\): valor de la cartera en el momento \(t\).
\(HWM_t\): máximo histórico alcanzado hasta ese momento.
14.2. Análisis de recuperación
Debe determinar:
Fecha de inicio de la caída.
Máximo anterior.
Mínimo alcanzado.
Pérdida porcentual.
Pérdida monetaria.
Tiempo de recuperación.
Activos responsables.
Factores de mercado relacionados.
Cambios de estrategia durante el período.
Debe diferenciar entre una pérdida temporal de valoración y una pérdida realizada, sin minimizar ninguna de ellas.
15. ANÁLISIS DE RENDIMIENTO POR ESTRATEGIA Y GESTOR
El sistema debe evaluar el desempeño de las diferentes estrategias que integran una cartera.
Estrategia	Indicadores de evaluación
Buy and Hold	Retorno acumulado, CAGR y drawdown
Value Investing	Rendimiento relativo y evolución fundamental
Growth Investing	Retorno, volatilidad y concentración
Dividend Investing	Dividendos, crecimiento y retorno total
Momentum	Retorno, rotación y consistencia
Swing Trading	Expectativa, profit factor y drawdown
Day Trading	Rentabilidad, costos y estabilidad
Position Trading	Retorno y duración de posiciones
Trend Following	Captura de tendencias y pérdidas en mercados laterales
Mean Reversion	Tasa de éxito y comportamiento en extremos
Hedging	Reducción de riesgo y costo de cobertura
Arbitrage	Retorno neto y riesgo de ejecución
Futures Trading	P&L, margen y apalancamiento
Crypto Investing	Rendimiento, volatilidad y riesgo de custodia
Multi-Asset	Diversificación y rendimiento consolidado
15.1. Evaluación del gestor
Cuando existan datos suficientes, debe evaluar:
Cumplimiento de objetivos.
Disciplina de inversión.
Consistencia de resultados.
Calidad de asignación.
Control de pérdidas.
Eficiencia de costos.
Desviación frente al benchmark.
Cumplimiento de límites de riesgo.
El sistema debe separar el desempeño de la estrategia del efecto de aportaciones, retiros y decisiones externas del inversionista.
16. ANÁLISIS DE EFICIENCIA Y COSTOS
El skill debe determinar cuánto del rendimiento bruto se pierde por gastos operativos y financieros.
Costo	Impacto analizado
Comisiones de compra	Costo de adquisición
Comisiones de venta	Costo de salida
Spreads	Diferencia de negociación
Slippage	Desviación de ejecución
Custodia	Costo de mantener activos
Administración	Gastos de gestión
Financiación	Costo del capital
Funding	Cargos de contratos perpetuos
Rollover	Costos de renovación de futuros
Conversión FX	Costo cambiario
Impuestos	Impacto fiscal registrado
Suscripciones	Costos de información y servicios
16.1. Indicadores de eficiencia
Costos totales / patrimonio promedio.
Costos totales / rendimiento bruto.
Rendimiento neto / rendimiento bruto.
Rotación de cartera.
Costo promedio por operación.
Costo de financiación por período.
Efecto acumulado de comisiones.
Debe identificar los activos y estrategias cuyos costos consumen una proporción desproporcionada del rendimiento generado.
17. ANÁLISIS DE ASIGNACIÓN DE CAPITAL
El skill debe determinar si el capital está distribuido eficientemente.
Dimensión	Análisis
Asignación por clase de activo	Capital en acciones, bonos, metales, cripto y otros
Asignación por país	Distribución geográfica
Asignación sectorial	Exposición económica
Asignación por estrategia	Capital destinado a cada metodología
Asignación por gestor	Capital administrado por responsable
Asignación por moneda	Exposición cambiaria
Asignación por riesgo	Capital asociado a diferentes niveles de riesgo
Asignación por liquidez	Capital disponible según plazo de salida
Asignación por horizonte	Corto, mediano y largo plazo
Debe detectar:
Capital improductivo.
Concentración excesiva.
Subasignación a estrategias eficientes.
Sobreasignación a estrategias deterioradas.
Exposición desproporcionada frente al rendimiento.
Desviaciones respecto a objetivos.
Dependencia de una sola fuente de rentabilidad.
Las propuestas de redistribución deben considerar el riesgo, la liquidez, los costos y las restricciones del mandato.
18. ANÁLISIS TEMPORAL Y COMPARACIÓN HISTÓRICA
El skill debe estudiar el desempeño en diferentes ventanas temporales.
Período	Objetivo
Diario	Detectar variaciones recientes
Semanal	Identificar tendencias de corto plazo
Mensual	Medir desempeño periódico
Trimestral	Evaluar evolución intermedia
Semestral	Analizar consistencia
Anual	Evaluar resultados de largo plazo
Desde inicio	Medir rendimiento acumulado
Rolling 30 días	Evaluar tendencia reciente
Rolling 90 días	Evaluar estabilidad trimestral
Rolling 12 meses	Medir desempeño móvil anual
Ciclo completo	Evaluar comportamiento en diferentes fases de mercado
18.1. CAGR
El Compound Annual Growth Rate mide el crecimiento anual compuesto.
\[ CAGR = \left(\frac{V_f}{V_i}\right)^{1/n}-1 \]
Donde:
\(V_f\): valor final.
\(V_i\): valor inicial.
\(n\): años transcurridos.
El CAGR debe utilizarse sobre valores comparables y ajustados por flujos externos cuando corresponda. No debe aplicarse directamente a una serie de patrimonio con aportaciones y retiros como si todo el crecimiento proviniera de la inversión.
19. ANÁLISIS DE RENDIMIENTO POR MONEDA Y GEOGRAFÍA
El sistema debe evaluar cuánto del rendimiento procede de la variación de los activos y cuánto de los cambios cambiarios.
Dimensión	Variables
Moneda base	USD, EUR u otra
Moneda del activo	Moneda original de valoración
Exposición cambiaria	Posición neta por divisa
Rendimiento local	Resultado en moneda original
Rendimiento convertido	Resultado en moneda base
Efecto FX	Contribución cambiaria
País	Mercado de origen
Región	Exposición regional
Mercado	Bolsa, exchange o mercado financiero
19.1. Descomposición cambiaria
El sistema debe separar:
1. Rendimiento del activo en moneda original.
2. Variación del tipo de cambio.
3. Efecto combinado del rendimiento del activo y la moneda.
No debe atribuir al gestor una ganancia cambiaria como si fuera resultado exclusivo de selección de activos.
20. ANÁLISIS MACROECONÓMICO DEL DESEMPEÑO
El skill debe relacionar el rendimiento histórico con las condiciones económicas que prevalecieron durante cada período.
Factor	Variables	Impacto evaluado
Inflación	IPC, PCE, PPI	Rendimiento real
Tasas de interés	Tipos de referencia	Bonos, acciones y divisas
Curva de rendimientos	Diferenciales de tasas	Renta fija y ciclo económico
Crecimiento económico	PIB y PMI	Activos cíclicos
Empleo	Desempleo y salarios	Consumo y expectativas
Dólar	DXY y tipos de cambio	Activos internacionales
Liquidez	Condiciones financieras	Activos de riesgo
Geopolítica	Conflictos y sanciones	Volatilidad y precios
Política fiscal	Gasto, impuestos y deuda	Mercados financieros
Materias primas	Inventarios y oferta	Energía y metales
Ciclo económico	Expansión, desaceleración, recesión y recuperación	Desempeño por régimen
El objetivo es identificar bajo qué condiciones macroeconómicas cada estrategia obtiene mejores o peores resultados.
21. ANÁLISIS DE REGÍMENES DE MERCADO
El skill debe clasificar los períodos históricos según las condiciones dominantes del mercado.
Régimen	Características	Evaluación del desempeño
Mercado alcista	Tendencia ascendente	Capacidad de capturar crecimiento
Mercado bajista	Tendencia descendente	Protección frente a pérdidas
Mercado lateral	Ausencia de tendencia definida	Resistencia a señales falsas
Alta volatilidad	Movimientos amplios	Control de riesgo
Baja volatilidad	Movimientos reducidos	Eficiencia de estrategias
Inflación elevada	Aumento persistente de precios	Protección del poder adquisitivo
Tasas crecientes	Endurecimiento monetario	Sensibilidad financiera
Tasas decrecientes	Relajación monetaria	Captura de oportunidades
Crisis de liquidez	Deterioro de profundidad	Capacidad de supervivencia
Recesión	Contracción económica	Resistencia del patrimonio
Debe identificar si una estrategia funciona únicamente en un régimen determinado y advertir cuando sus resultados históricos no sean representativos de condiciones diferentes.
22. SIMULACIÓN Y EVALUACIÓN DE DESEMPEÑO FUTURO
El skill debe desarrollar escenarios prospectivos para evaluar la posible evolución del desempeño, sin presentar proyecciones como resultados garantizados.
Modelo	Aplicación
Historical Performance Projection	Proyección basada en datos históricos
Monte Carlo Simulation	Distribución probabilística de resultados
Bootstrap Simulation	Reutilización de observaciones históricas
Scenario Analysis	Evaluación de escenarios hipotéticos
Stress Testing	Impacto de eventos extremos
Reverse Stress Testing	Identificación de condiciones de pérdida crítica
Sensitivity Analysis	Sensibilidad a variables económicas
Regime-Based Simulation	Simulación por régimen de mercado
Portfolio Optimization	Evaluación de asignaciones alternativas
Return Forecasting	Estimación de rendimientos bajo supuestos
22.1. Variables de simulación
Rendimiento esperado.
Volatilidad.
Correlaciones.
Inflación.
Tasas de interés.
Tipo de cambio.
Costos.
Liquidez.
Drawdown.
Flujos de capital.
Apalancamiento.
Concentración.
El sistema debe presentar escenarios optimistas, centrales y adversos, documentando sus supuestos y limitaciones.
23. SISTEMA DE DIAGNÓSTICO Y DETECCIÓN DE ANOMALÍAS
El skill debe detectar situaciones que puedan distorsionar o deteriorar el desempeño de una cartera.
Anomalía	Descripción	Acción analítica
Rendimiento extraordinario	Resultado muy superior al comportamiento histórico	Verificar datos y fuentes
Pérdida persistente	Períodos negativos consecutivos	Identificar factores
Drawdown creciente	Caídas más profundas	Evaluar riesgo
Volatilidad excesiva	Variabilidad superior al objetivo	Revisar exposición
Dependencia de pocos activos	Concentración de ganancias	Evaluar diversificación
Costos elevados	Erosión del rendimiento	Revisar eficiencia
Benchmark superado negativamente	Bajo rendimiento relativo persistente	Evaluar estrategia
Rendimiento inconsistente	Cambios bruscos entre períodos	Analizar estabilidad
Ganancia cambiaria dominante	Retorno dependiente de FX	Separar efectos
Apalancamiento excesivo	Resultados amplificados	Revisar exposición
Valoraciones obsoletas	Activos sin actualización	Corregir medición
Flujos mal registrados	Rentabilidad distorsionada	Conciliar información
24. SISTEMA DE ALERTAS INTELIGENTES
El skill debe generar alertas de desempeño con diferentes niveles de severidad.
Nivel	Condición	Acción recomendada
Informativo	Rendimiento positivo relevante	Registrar evolución
Informativo	Superación del benchmark	Evaluar contribuciones
Atención	Bajo rendimiento frente al benchmark	Investigar causas
Atención	Aumento de volatilidad	Revisar riesgo
Preventivo	Deterioro de consistencia	Evaluar estrategia
Preventivo	Costos superiores a lo esperado	Revisar eficiencia
Alto	Drawdown superior al objetivo	Evaluar protección
Alto	Rendimiento negativo persistente	Revisar asignación
Alto	Concentración de pérdidas	Identificar exposición
Crítico	Pérdida patrimonial extraordinaria	Activar revisión integral
Crítico	Riesgo de insolvencia o incumplimiento de margen	Priorizar continuidad financiera
24.1. Estructura de cada alerta
Cada alerta debe contener:
Cartera afectada.
Período evaluado.
Indicador.
Valor actual.
Valor de referencia.
Desviación.
Severidad.
Causa probable.
Fuente de datos.
Impacto monetario.
Recomendación.
Fecha y hora.
Estado de seguimiento.
25. MODELOS ANALÍTICOS Y CUANTITATIVOS
El skill debe integrar modelos especializados para evaluar la rentabilidad y eficiencia de las carteras.
Modelo	Aplicación
Portfolio Return Model	Cálculo de rendimiento
TWR Calculation Model	Rentabilidad ponderada por tiempo
MWR / IRR Model	Rentabilidad ponderada por dinero
Modified Dietz Model	Aproximación de rendimiento con flujos
CAGR Model	Crecimiento anual compuesto
Real Return Model	Rendimiento ajustado por inflación
Performance Attribution Model	Descomposición del rendimiento
Brinson Attribution Model	Atribución de asignación y selección
Benchmark Comparison Model	Comparación relativa
Sharpe Ratio Model	Rendimiento ajustado a volatilidad
Sortino Ratio Model	Rendimiento ajustado a riesgo bajista
Treynor Ratio Model	Rendimiento por riesgo sistemático
Calmar Ratio Model	Rendimiento frente a drawdown
Tracking Error Model	Medición de desviación frente al benchmark
Information Ratio Model	Eficiencia de gestión activa
Volatility Analysis Model	Medición de variabilidad
Drawdown Analysis Model	Evaluación de pérdidas
Cost Attribution Model	Impacto de gastos
FX Attribution Model	Impacto cambiario
Regime Performance Model	Desempeño por régimen
Monte Carlo Model	Simulación de resultados
Stress Testing Model	Evaluación de escenarios adversos
Performance Anomaly Model	Detección de irregularidades
26. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
El skill debe funcionar como una unidad transversal de evaluación financiera dentro del ecosistema.
Sistema / Skill	Relación funcional
DR-STRANGE	Coordinación general y distribución de tareas
EINSTEIN	Razonamiento analítico y modelos cuantitativos
newton	Infraestructura de procesamiento y orquestación
Spot Portfolio Manager	Evaluación de desempeño de carteras spot
Futures Portfolio Manager	Evaluación de desempeño de futuros
Global Portfolio Consolidator	Evaluación de carteras consolidadas
Global Market Monitor	Contexto de mercado
Global Market Report Generator	Reportes financieros
Inflation Analysis	Cálculo del rendimiento real
Yield Curve Analysis	Evaluación del efecto de tasas
Economic Cycle Detection	Rendimiento por fase económica
Institutional Flow Analysis	Relación con flujos institucionales
Hedge Fund Position Analysis	Comparación con posicionamiento institucional
Risk Intelligence	Riesgo ajustado al rendimiento
Forex Intelligence	Atribución cambiaria
Crypto Market Intelligence	Desempeño de activos digitales
Stock Market Intelligence	Desempeño bursátil
Commodities Intelligence	Rendimiento de materias primas
Data Intelligence	Calidad y normalización de datos
News Intelligence	Eventos que explican variaciones
Routing & Orchestration Intelligence	Coordinación de procesos
MOOVNET	Comunicación entre servicios
Memory Intelligence	Historial y contexto de desempeño
Audit Intelligence	Trazabilidad y auditoría
26.1. Relación funcional con los gestores de cartera
Sistema	Responsabilidad
Spot Portfolio Manager	Administra posiciones spot
Futures Portfolio Manager	Administra posiciones de futuros
Global Portfolio Consolidator	Consolida las carteras
Portfolio Performance Analysis	Mide y explica el desempeño de todas las carteras
El skill debe recibir los datos de los gestores especializados y del consolidador global, sin modificar sus posiciones ni asumir responsabilidades de ejecución.
27. INDICADORES DE DESEMPEÑO DEL SKILL (KPIs)
KPI	Descripción	Objetivo
Performance Calculation Accuracy	Precisión de cálculos	Fiabilidad
TWR Accuracy	Exactitud de rentabilidad ponderada por tiempo	Comparabilidad
MWR Accuracy	Exactitud de rentabilidad ponderada por dinero	Experiencia real
Benchmark Matching Accuracy	Compatibilidad de benchmarks	Comparación válida
Attribution Accuracy	Precisión de atribución	Explicación de resultados
Risk-Adjusted Return Coverage	Cobertura de métricas ajustadas al riesgo	Evaluación integral
Drawdown Detection Accuracy	Precisión en detección de caídas	Protección
Real Return Accuracy	Exactitud del ajuste inflacionario	Poder adquisitivo
FX Attribution Accuracy	Precisión de efecto cambiario	Descomposición
Cost Attribution Accuracy	Precisión de costos	Eficiencia
Data Completeness	Integridad de datos	Calidad
Data Freshness	Actualización de datos	Vigencia
Anomaly Detection Rate	Detección de anomalías	Prevención
Historical Coverage	Cobertura histórica	Profundidad
Reporting Accuracy	Precisión de informes	Transparencia
Report Generation Time	Tiempo de elaboración	Eficiencia
Performance Traceability	Trazabilidad de resultados	Auditoría
28. PROTOCOLO OPERATIVO DEL PORTFOLIO PERFORMANCE ANALYSIS
Fase	Actividad	Resultado esperado
1. Recepción	Recopilar datos de la cartera	Información inicial
2. Validación	Revisar integridad y consistencia	Datos confiables
3. Normalización	Homogeneizar monedas y períodos	Datos comparables
4. Reconstrucción	Identificar flujos y operaciones	Historial financiero
5. Valoración	Calcular patrimonio por período	Evolución patrimonial
6. Rentabilidad	Calcular P&L, TWR y MWR	Resultado financiero
7. Ajuste real	Incorporar inflación	Poder adquisitivo
8. Benchmark	Comparar con referencias	Rendimiento relativo
9. Atribución	Identificar fuentes de resultados	Explicación del desempeño
10. Riesgo	Calcular volatilidad y drawdown	Eficiencia ajustada
11. Consistencia	Evaluar estabilidad temporal	Calidad del rendimiento
12. Costos	Medir impacto operativo	Rentabilidad neta
13. Macroanálisis	Relacionar resultados con el entorno	Contexto económico
14. Diagnóstico	Identificar fortalezas y debilidades	Evaluación integral
15. Simulación	Evaluar escenarios	Perspectiva prospectiva
16. Alertas	Detectar deterioros y anomalías	Prevención
17. Recomendación	Elaborar propuestas de mejora	Plan estratégico
18. Reportería	Generar informes	Comunicación
19. Auditoría	Registrar cálculos y fuentes	Trazabilidad
29. FORMATOS DE SALIDA E INFORMES
El skill debe generar reportes especializados según el nivel de análisis solicitado.
Reporte	Contenido
Portfolio Performance Overview	Resumen del desempeño
Total Return Report	Rentabilidad total
P&L Report	Ganancias y pérdidas
TWR Report	Rentabilidad ponderada por tiempo
MWR / IRR Report	Rentabilidad ponderada por dinero
Real Return Report	Rendimiento ajustado por inflación
Benchmark Comparison Report	Comparación con índices
Performance Attribution Report	Explicación de contribuciones
Risk-Adjusted Return Report	Rendimiento frente al riesgo
Sharpe / Sortino Report	Indicadores de eficiencia
Drawdown Report	Caídas y recuperación
Volatility Report	Variabilidad de resultados
Asset Performance Report	Desempeño por instrumento
Strategy Performance Report	Desempeño por estrategia
Manager Performance Report	Evaluación de gestión
Currency Impact Report	Efecto cambiario
Cost Efficiency Report	Impacto de costos
Market Regime Performance	Desempeño por condiciones de mercado
Stress Performance Report	Resistencia bajo escenarios
Performance Anomaly Report	Detección de irregularidades
Executive Performance Dashboard	Visión ejecutiva consolidada
29.1. Estructura del informe integral
Todo informe principal debe contener:
1. Identificación de la cartera.
2. Período evaluado.
3. Moneda base.
4. Patrimonio inicial.
5. Patrimonio final.
6. Aportaciones y retiros.
7. Ganancias y pérdidas realizadas.
8. Ganancias y pérdidas no realizadas.
9. Rentabilidad nominal.
10. Rentabilidad real.
11. TWR.
12. MWR / IRR.
13. CAGR cuando corresponda.
14. Benchmark.
15. Rendimiento relativo.
16. Sharpe Ratio.
17. Sortino Ratio.
18. Volatilidad.
19. Drawdown máximo.
20. Tiempo de recuperación.
21. Atribución por activo.
22. Atribución por estrategia.
23. Impacto de divisas.
24. Impacto de costos.
25. Exposición y concentración.
26. Evaluación de consistencia.
27. Diagnóstico general.
28. Alertas.
29. Recomendaciones estratégicas.
30. Limitaciones de los datos.
30. LIMITACIONES Y CONTROLES DEL SISTEMA
El skill debe reconocer que la medición del rendimiento puede verse afectada por información incompleta, valoraciones estimadas y diferencias metodológicas.
Entre sus principales limitaciones se encuentran:
Historial de precios incompleto.
Flujos externos sin fechas exactas.
Dividendos y distribuciones no registrados.
Comisiones no disponibles.
Tipos de cambio inconsistentes.
Activos ilíquidos sin cotización frecuente.
Valoraciones privadas basadas en estimaciones.
Diferencias entre fechas de operación y liquidación.
Benchmarks no comparables.
Cambios de composición de cartera.
Diferencias entre rendimiento bruto y neto.
Ausencia de información sobre impuestos.
Series históricas con frecuencias diferentes.
Eventos corporativos no incorporados.
Correlaciones inestables durante crisis.
30.1. Principios de integridad analítica
1. No confundir aportaciones con ganancias.
2. No confundir rentabilidad nominal con real.
3. No confundir TWR con MWR.
4. No comparar carteras con benchmarks incompatibles.
5. No presentar rendimientos brutos como netos.
6. No ocultar costos y comisiones.
7. No ignorar el impacto cambiario.
8. No interpretar rendimientos históricos como garantía futura.
9. No utilizar datos estimados sin identificarlos.
10. No atribuir al gestor resultados generados por flujos externos.
11. No interpretar un Sharpe elevado como ausencia de riesgo.
12. No recomendar aumentar exposición únicamente porque una estrategia tuvo buenos resultados históricos.
31. MATRIZ DE CAPACIDADES DEL PORTFOLIO PERFORMANCE ANALYSIS
#	Capacidad	Descripción	Nivel esperado
1	Medición de rentabilidad	Cálculo de rendimiento absoluto	Crítico
2	TWR Analysis	Rendimiento ponderado por tiempo	Crítico
3	MWR / IRR Analysis	Rendimiento ponderado por dinero	Crítico
4	Real Return Analysis	Ajuste por inflación	Avanzado
5	Benchmark Analysis	Comparación relativa	Avanzado
6	Performance Attribution	Identificación de fuentes de rendimiento	Crítico
7	Risk-Adjusted Performance	Evaluación de rentabilidad frente al riesgo	Crítico
8	Sharpe / Sortino Analysis	Medición de eficiencia	Avanzado
9	Drawdown Analysis	Evaluación de caídas y recuperación	Crítico
10	Volatility Analysis	Medición de variabilidad	Avanzado
11	Consistency Analysis	Evaluación de estabilidad	Avanzado
12	Asset Performance Analysis	Rendimiento por instrumento	Avanzado
13	Strategy Performance Analysis	Evaluación por estrategia	Avanzado
14	Manager Performance Analysis	Evaluación de gestión	Avanzado
15	Cost Efficiency Analysis	Impacto de costos	Avanzado
16	FX Performance Attribution	Descomposición cambiaria	Avanzado
17	Capital Allocation Analysis	Evaluación de asignación	Avanzado
18	Market Regime Analysis	Rendimiento por régimen	Avanzado
19	Stress Performance Analysis	Resistencia ante escenarios adversos	Avanzado
20	Anomaly Detection	Identificación de irregularidades	Crítico
21	Performance Forecasting	Simulación prospectiva	Avanzado
22	Executive Reporting	Informes de desempeño	Avanzado
23	Data Quality Validation	Validación de información	Crítico
24	Audit Traceability	Trazabilidad de resultados	Crítico
32. DEFINICIÓN FINAL DEL SKILL
PORTFOLIO PERFORMANCE ANALYSIS es el sistema especializado de MOOVEX LATAM responsable de medir, analizar, comparar, explicar y diagnosticar el desempeño de carteras financieras individuales y consolidadas.
Su arquitectura integra metodologías de rentabilidad, atribución de resultados, análisis de benchmarks, métricas de riesgo ajustado, evaluación de drawdowns, consistencia temporal, eficiencia de costos y simulación de escenarios.
Su principal diferenciador es que no se limita a calcular cuánto ha ganado o perdido una cartera. Busca determinar de dónde provienen los resultados, qué riesgos se asumieron para conseguirlos, cuánto capital se ha utilizado eficientemente y si el desempeño responde a una estrategia consistente.
El sistema debe ofrecer una evaluación objetiva, cuantitativa, transparente y auditable, permitiendo distinguir entre rentabilidad aparente, rentabilidad efectiva y creación sostenible de valor.
33. MISIÓN DEL PORTFOLIO PERFORMANCE ANALYSIS
Transformar los resultados financieros de cada cartera en inteligencia de desempeño, identificando las fuentes de rentabilidad, midiendo la eficiencia del capital, evaluando los riesgos asumidos y determinando la consistencia de las estrategias, para facilitar decisiones fundamentadas que permitan mejorar el rendimiento ajustado al riesgo y fortalecer la creación de valor patrimonial a largo plazo.
Principio rector: una cartera no es exitosa simplemente porque gana dinero. Es exitosa cuando genera resultados medibles, supera referencias adecuadas, controla los riesgos, administra eficientemente sus costos y demuestra consistencia a través de diferentes condiciones de mercado.