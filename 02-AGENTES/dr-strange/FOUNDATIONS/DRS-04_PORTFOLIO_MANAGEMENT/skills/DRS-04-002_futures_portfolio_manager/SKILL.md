FUTURES PORTFOLIO MANAGER
Identificador técnico: futures_portfolio_manager
Nombre del Skill: Futures Portfolio Manager
Versión: 1
Estado: Documento de diseño para implementación
Tipo: Skill especializado
Categoría: Premium
Ecosistema: MOOVEX LATAM
Cerebro coordinador: DR-STRANGE
Especialidad: Administración integral de carteras de contratos de futuros
Fecha de diseño: 21/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema especializado en la administración, supervisión, análisis, optimización y control de carteras de futuros, capaz de gestionar posiciones abiertas y cerradas sobre diferentes clases de activos, evaluar su exposición financiera, controlar márgenes, monitorear vencimientos, calcular resultados y anticipar riesgos derivados de la volatilidad, el apalancamiento y las condiciones de mercado.
El skill debe proporcionar una visión consolidada de todas las posiciones de futuros, independientemente del mercado, instrumento, exchange, intermediario o moneda de liquidación.
Su función no se limita a identificar oportunidades de negociación. Debe administrar el ciclo completo de una cartera de futuros: desde la apertura de una posición hasta su cierre, vencimiento, liquidación o renovación contractual.
Debe garantizar que cada decisión se evalúe considerando:
Capital disponible y capital comprometido.
Exposición nominal y exposición neta.
Apalancamiento efectivo.
Margen inicial y margen de mantenimiento.
Ganancias y pérdidas realizadas y no realizadas.
Riesgo de liquidación y llamadas de margen.
Correlación entre posiciones.
Vencimientos y estructura temporal de contratos.
Costos de financiación, comisiones y rollover.
Riesgo de contraparte, exchange y cámara de compensación.
Escenarios adversos y capacidad de supervivencia de la cartera.
Objetivo central: convertir una colección de posiciones individuales en una cartera de futuros estructurada, medible, controlada y optimizada bajo criterios de rentabilidad ajustada al riesgo y preservación del capital.
2. UNIVERSO DE ACTIVOS Y MERCADOS
El skill debe gestionar contratos de futuros sobre diferentes categorías de activos.
Categoría	Instrumentos y activos	Variables principales
Divisas (FX Futures)	USD, EUR, GBP, JPY, CHF, CAD, AUD y otras monedas	Tipo de cambio, diferencial de tasas, volatilidad y exposición cambiaria
Índices bursátiles	S&P 500, Nasdaq 100, Dow Jones, Russell 2000, DAX, Nikkei y otros	Índice subyacente, volatilidad, composición y correlación
Acciones	Futuros individuales sobre acciones, cuando estén disponibles	Precio subyacente, resultados empresariales y eventos corporativos
Energía	Petróleo WTI, Brent, gas natural, gasolina y otros	Oferta, demanda, inventarios, estacionalidad y geopolítica
Metales preciosos	Oro, plata, platino y paladio	Tasas reales, dólar, demanda industrial y refugio de valor
Metales industriales	Cobre, aluminio, níquel, zinc, titanio cuando exista contrato disponible	Producción, inventarios, demanda industrial y restricciones de oferta
Productos agrícolas	Maíz, trigo, soja, café, azúcar, cacao, algodón y otros	Clima, cosechas, inventarios, estacionalidad y exportaciones
Ganadería	Ganado bovino, porcino y productos relacionados	Oferta, alimentación, enfermedades y demanda
Criptomonedas	Bitcoin, Ethereum y otros activos con contratos de futuros	Precio spot, volatilidad, basis, funding cuando corresponda y liquidez
Tasas de interés	Bonos del Tesoro, SOFR y otros contratos de tasas	Política monetaria, inflación, expectativas y curva de rendimientos
Futuros de volatilidad	VIX y otros contratos disponibles	Volatilidad implícita, estructura temporal y riesgo de volatilidad
Consideración fundamental: el skill debe diferenciar entre futuros tradicionales negociados en mercados regulados, futuros perpetuos ofrecidos por plataformas de criptomonedas y otros productos derivados. No debe tratarlos como instrumentos contractualmente equivalentes.
3. DEFINICIÓN Y CLASIFICACIÓN DE LOS CONTRATOS
El sistema debe identificar las características contractuales de cada instrumento antes de incorporarlo a la cartera.
Variable	Descripción	Importancia operativa
Símbolo	Identificador del contrato	Evitar confusiones entre instrumentos
Activo subyacente	Activo de referencia	Identificar exposición económica
Exchange	Mercado donde se negocia	Evaluar liquidez, regulación y contraparte
Vencimiento	Fecha de expiración contractual	Controlar vencimientos y rollover
Multiplicador	Valor monetario por punto o unidad	Calcular exposición y P&L
Tamaño del contrato	Cantidad de activo representada	Determinar exposición nominal
Tick size	Variación mínima del precio	Calcular movimientos y costos
Tick value	Valor monetario del movimiento mínimo	Cuantificar riesgo por tick
Moneda de cotización	Moneda en la que se expresa el precio	Calcular exposición cambiaria
Liquidación	Física o financiera	Identificar obligaciones contractuales
Margen inicial	Garantía requerida para abrir posición	Calcular capital comprometido
Margen de mantenimiento	Garantía mínima para conservar posición	Controlar riesgo de liquidación
Tipo de contrato	Estándar, mini, micro u otra modalidad	Ajustar exposición y granularidad
Estilo de vencimiento	Fecha y reglas de expiración	Planificar cierre o renovación
Tipo de negociación	Tradicional o perpetuo	Diferenciar vencimientos de mecanismos de financiación
Estado	Abierto, cerrado, vencido o en proceso de liquidación	Controlar ciclo de vida
El sistema debe mantener una ficha técnica individual de cada contrato y verificar sus especificaciones con la información oficial del exchange o intermediario.
4. ADMINISTRACIÓN Y CONSOLIDACIÓN DE CARTERAS
El skill debe administrar múltiples carteras, subcarteras y cuentas, permitiendo consolidar todas las posiciones bajo una estructura común.
Componente	Funcionalidad
Cartera principal	Consolidación de todas las posiciones de futuros
Subcarteras	Separación por estrategia, mercado, activo o mandato
Cuentas	Integración de posiciones en diferentes intermediarios
Capital asignado	Presupuesto de riesgo y capital disponible por estrategia
Capital comprometido	Garantías y márgenes utilizados
Capital libre	Recursos disponibles después de obligaciones de margen
Exposición bruta	Suma de exposiciones absolutas
Exposición neta	Exposición direccional consolidada, considerando las sensibilidades pertinentes
Apalancamiento	Relación entre exposición y capital
Liquidez	Capacidad de cubrir obligaciones y ajustar posiciones
Rendimiento	Resultado individual y consolidado
Riesgo	Medición integral del riesgo de la cartera
Benchmark	Referencia de desempeño de cada estrategia
Debe permitir clasificar las carteras por:
Futuros de materias primas.
Futuros de índices bursátiles.
Futuros de divisas.
Futuros de tasas de interés.
Futuros de criptomonedas.
Estrategias direccionales.
Estrategias de cobertura.
Estrategias de spreads.
Estrategias de diversificación macroeconómica.
La consolidación debe evitar sumar directamente magnitudes incompatibles. Por ejemplo, los contratos con diferentes multiplicadores, monedas y sensibilidades deben convertirse a unidades comparables antes de calcular la exposición total.
5. INVENTARIO Y CONTROL DE POSICIONES
El sistema debe mantener un registro actualizado de cada posición abierta, cerrada o vencida.
Campo	Información administrada
Identificador de posición	Código único
Contrato	Símbolo y vencimiento
Mercado	Exchange o plataforma
Dirección	Long o Short
Cantidad	Número de contratos
Precio de entrada	Precio promedio ponderado de apertura
Precio actual	Último precio válido
Precio de liquidación	Precio de referencia para valoración
Multiplicador	Valor contractual
Exposición nominal	Valor económico de la posición
Margen inicial	Garantía asignada
Margen de mantenimiento	Requisito mínimo
Precio de liquidación forzosa	Nivel estimado cuando el intermediario lo proporciona o puede calcularse con datos suficientes
P&L no realizado	Resultado flotante
P&L realizado	Resultado de posiciones cerradas
Comisiones	Costos de entrada y salida
Costos de financiación	Cuando correspondan
Costos de rollover	Costos de renovación contractual
Fecha de apertura	Registro temporal
Fecha de vencimiento	Control contractual
Estado	Abierta, cerrada, vencida o liquidada
5.1. Control de posiciones long y short
Tipo de posición	Objetivo	Riesgo principal
Long	Obtener beneficios de movimientos alcistas	Caída del precio
Short	Obtener beneficios de movimientos bajistas	Subida del precio
Spread alcista	Capturar movimientos relativos favorables	Variación adversa del diferencial
Spread bajista	Capturar movimientos relativos desfavorables	Variación adversa del diferencial
Cobertura	Reducir riesgos de otra exposición	Riesgo de cobertura imperfecta
El sistema debe identificar la exposición real de cada posición y no interpretar automáticamente una posición short como una cobertura efectiva.
6. CONTROL DE MÁRGENES Y APALANCAMIENTO
Esta es una de las capacidades críticas del skill.
Los futuros permiten controlar una exposición nominal considerable mediante una garantía inicial. Por ello, el sistema debe evaluar permanentemente la relación entre capital, exposición y obligaciones de margen.
Indicador	Definición	Objetivo
Margen inicial total	Suma de garantías requeridas para abrir posiciones	Medir capital comprometido
Margen de mantenimiento	Garantía mínima exigida	Anticipar incumplimientos
Margen utilizado	Capital comprometido según el intermediario	Controlar utilización
Margen disponible	Recursos disponibles para nuevas operaciones o variaciones adversas	Medir capacidad de respuesta
Nivel de margen	Relación entre patrimonio y margen requerido, según metodología del intermediario	Supervisar solvencia operativa
Apalancamiento bruto	Exposición bruta / patrimonio	Medir apalancamiento total
Apalancamiento neto	Exposición neta ajustada / patrimonio	Evaluar direccionalidad
Utilización del margen	Margen utilizado / patrimonio	Controlar concentración de garantías
Exceso de margen	Recursos disponibles sobre el mínimo exigido	Medir colchón financiero
Riesgo de margin call	Probabilidad o proximidad de incumplimiento de garantías	Anticipar llamadas de margen
6.1. Cálculo de exposición
Para contratos lineales tradicionales:
\[ \text{Exposición nominal} = \text{Contratos}\times\text{Precio}\times\text{Multiplicador} \]
En contratos denominados en otra moneda, debe convertirse a la moneda base de la cartera utilizando un tipo de cambio válido.
Para contratos con convenciones especiales, opciones sobre futuros, futuros inversos o contratos no lineales, el cálculo debe adaptarse a las especificaciones correspondientes.
6.2. Control de apalancamiento
\[ \text{Apalancamiento bruto} = \frac{\text{Exposición bruta}}{\text{Patrimonio neto}} \]
\[ \text{Utilización del margen} = \frac{\text{Margen utilizado}}{\text{Patrimonio neto}}\times100 \]
El skill debe identificar cuándo el apalancamiento aumenta la sensibilidad de la cartera ante pequeños movimientos del mercado.
Regla de protección: nunca debe interpretar el margen disponible como capital libre de riesgo ni asumir que el margen inicial representa la pérdida máxima posible.
7. ANÁLISIS DEL RENDIMIENTO Y RENTABILIDAD
El sistema debe calcular los resultados individuales y consolidados de la cartera.
Indicador	Descripción
P&L realizado	Ganancias o pérdidas materializadas
P&L no realizado	Resultado flotante de posiciones abiertas
P&L total	Resultado realizado y no realizado
Retorno porcentual	Rentabilidad respecto al capital de referencia
Retorno sobre margen	Resultado en relación con el margen utilizado
Retorno sobre patrimonio	Resultado respecto al patrimonio neto
Ganancia acumulada	Beneficios históricos
Pérdida acumulada	Pérdidas históricas
Win rate	Porcentaje de operaciones ganadoras
Profit factor	Ganancias brutas / pérdidas brutas absolutas
Expectativa matemática	Resultado esperado por operación
Drawdown máximo	Mayor caída desde un máximo anterior
Tiempo de recuperación	Tiempo requerido para recuperar una caída
Costos operativos	Comisiones, spreads y otros cargos
Costos de financiación	Costos asociados al mantenimiento de posiciones
Costo de rollover	Diferencias y costos por renovación de contratos
7.1. Rendimiento por mercado
El sistema debe descomponer el resultado por:
Clase de activo.
Instrumento.
Contrato y vencimiento.
Exchange.
Estrategia.
Dirección de posición.
Subcartera.
Período de operación.
Moneda de liquidación.
7.2. Atribución del rendimiento
Debe identificar qué factores explican los resultados:
Factor	Impacto evaluado
Movimiento del subyacente	Variación del precio
Dirección	Acierto o error direccional
Tamaño de posición	Efecto de la cantidad de contratos
Apalancamiento	Amplificación de resultados
Volatilidad	Efecto de variaciones en la amplitud de mercado
Basis	Diferencia entre precio del futuro y precio spot
Curva de futuros	Contango o backwardation
Rollover	Efecto del cambio de vencimiento
Financiación	Costos asociados al instrumento
Tipo de cambio	Conversión de resultados a moneda base
Comisiones	Costos de ejecución y mantenimiento
8. ANÁLISIS DE ESTRUCTURA TEMPORAL Y VENCIMIENTOS
El skill debe monitorear la estructura temporal de los contratos de futuros.
Concepto	Descripción	Aplicación
Contango	Futuros de vencimiento más lejano cotizan por encima de los cercanos	Evaluar costo o efecto de renovación
Backwardation	Futuros cercanos cotizan por encima de los lejanos	Identificar condiciones de escasez o prima inmediata
Basis	Diferencia entre precio del futuro y precio spot	Medir desviación entre mercados
Calendar spread	Diferencia entre contratos de vencimientos distintos	Analizar estructura temporal
Rollover	Cierre de un contrato y apertura de otro	Mantener exposición más allá del vencimiento
Convergencia	Aproximación del futuro al precio spot conforme se acerca el vencimiento	Evaluar comportamiento contractual
Open interest	Contratos abiertos en el mercado	Medir participación y actividad
Volumen	Contratos negociados	Medir liquidez y actividad
Liquidez por vencimiento	Facilidad de negociación por contrato	Seleccionar vencimientos operables
8.1. Calendario de vencimientos
Debe mantener un calendario de:
Fechas de primera notificación.
Último día de negociación.
Fecha de vencimiento.
Fecha de liquidación.
Fecha de entrega física, cuando aplique.
Períodos de rollover.
Cambios en especificaciones contractuales.
Festivos y cierres extraordinarios del mercado.
El sistema debe generar alertas anticipadas para impedir que una posición llegue inadvertidamente a un proceso de entrega física o liquidación no deseada.
8.2. Análisis de rollover
El rollover no debe interpretarse como una operación neutral.
Debe calcular:
Precio de cierre del contrato anterior.
Precio de apertura del nuevo contrato.
Diferencial entre vencimientos.
Costos de transacción.
Variación de exposición.
Impacto sobre el precio promedio.
Efecto sobre el rendimiento acumulado.
9. GESTIÓN DE RIESGOS DE LA CARTERA
El skill debe evaluar el riesgo a nivel de contrato, estrategia, subcartera y cartera consolidada.
Categoría de riesgo	Variables evaluadas	Objetivo de control
Riesgo de mercado	Precio, volatilidad, sensibilidad y gaps	Medir pérdidas potenciales
Riesgo de apalancamiento	Exposición y patrimonio	Evitar sobreexposición
Riesgo de margen	Margen inicial y mantenimiento	Prevenir liquidaciones forzosas
Riesgo de liquidez	Volumen, spread y profundidad	Evaluar capacidad de salida
Riesgo de vencimiento	Fechas y obligaciones contractuales	Evitar vencimientos no deseados
Riesgo de contraparte	Intermediario y cámara de compensación	Evaluar incumplimiento
Riesgo de exchange	Solvencia, continuidad y regulación	Controlar dependencia operativa
Riesgo de financiación	Costos de mantenimiento y financiación	Medir erosión de rentabilidad
Riesgo de rollover	Diferenciales entre contratos	Evitar costos inesperados
Riesgo cambiario	Monedas de cotización y liquidación	Controlar exposición FX
Riesgo de concentración	Posiciones correlacionadas	Reducir dependencia de factores comunes
Riesgo operacional	Errores de órdenes y conciliación	Evitar pérdidas por procesos
Riesgo tecnológico	Caídas de API, sistemas o conectividad	Mantener continuidad
Riesgo regulatorio	Cambios normativos y restricciones	Anticipar limitaciones
Riesgo de modelo	Supuestos y errores de valoración	Evitar confianza excesiva en estimaciones
9.1. Indicadores cuantitativos de riesgo
Indicador	Función
Volatilidad histórica	Medir variabilidad de resultados
Volatilidad realizada	Evaluar variabilidad efectiva del mercado
Beta	Estimar sensibilidad frente a un benchmark
Correlación	Identificar dependencias entre posiciones
Drawdown	Medir caídas del patrimonio
VaR	Estimar pérdidas potenciales bajo un nivel de confianza y horizonte determinados
Expected Shortfall (ES)	Estimar la pérdida media en la cola adversa
Stress Loss	Calcular pérdidas bajo escenarios extremos
Margen de seguridad	Medir distancia frente a niveles críticos de margen
Concentración por activo	Identificar exposición excesiva
Concentración por factor	Medir dependencia de factores económicos comunes
Riesgo de gap	Evaluar saltos de precio que pueden superar controles de salida
El VaR y el Expected Shortfall deben utilizar metodologías documentadas, horizontes coherentes y supuestos explícitos. No deben presentarse como garantías de pérdida máxima.
9.2. Riesgo de liquidación
El sistema debe calcular o estimar:
Distancia a niveles de margin call.
Distancia a liquidación forzosa.
Pérdida potencial ante movimientos adversos.
Capital adicional requerido.
Sensibilidad de margen a cambios de volatilidad.
Riesgo de liquidación simultánea de posiciones correlacionadas.
Cuando el intermediario aplique metodologías de margen de cartera, compensación o márgenes dinámicos, el sistema debe utilizar sus datos oficiales y no sustituirlos por aproximaciones simplificadas.
10. ANÁLISIS DE DIVERSIFICACIÓN Y CORRELACIONES
El skill debe analizar si la cartera está realmente diversificada o si diferentes contratos representan exposiciones similares.
Dimensión	Análisis
Por clase de activo	Materias primas, índices, divisas, tasas y criptomonedas
Por subyacente	Exposición económica individual
Por país	Riesgo geográfico
Por moneda	Riesgo cambiario
Por sector	Dependencia de actividades económicas
Por exchange	Concentración operativa y de contraparte
Por vencimiento	Riesgo temporal
Por estrategia	Concentración de metodologías
Por dirección	Exposición long o short
Por factor macroeconómico	Tasas, inflación, dólar, crecimiento y liquidez
10.1. Correlaciones dinámicas
El sistema debe calcular correlaciones utilizando diferentes ventanas temporales.
Correlación de corto plazo.
Correlación de mediano plazo.
Correlación de largo plazo.
Correlación durante períodos de estrés.
Correlación entre clases de activos.
Correlación entre estrategias.
Debe identificar cuándo posiciones aparentemente diferentes se comportan como una única apuesta macroeconómica.
11. OPTIMIZACIÓN Y REBALANCEO DE CARTERAS
El skill debe diseñar propuestas para optimizar la distribución de exposición y riesgo.
Método	Función
Asignación estratégica	Distribuir el presupuesto de riesgo por clase de activo
Asignación táctica	Ajustar exposición según condiciones del mercado
Risk Parity	Distribuir riesgo entre diferentes posiciones
Volatility Targeting	Ajustar exposición a un objetivo de volatilidad
Minimum Variance	Buscar menor varianza bajo restricciones
Mean-Variance Optimization	Evaluar rentabilidad esperada frente a riesgo
Risk Budgeting	Asignar presupuestos de riesgo
Correlation-Based Allocation	Considerar relaciones entre posiciones
Drawdown Control	Ajustar exposición según deterioro del patrimonio
Margin Efficiency	Evaluar uso de garantías y eficiencia de capital
11.1. Reglas de rebalanceo
El sistema podrá proponer rebalanceos por:
Calendario.
Desviación de exposición objetivo.
Cambios de volatilidad.
Aumento de correlaciones.
Deterioro del margen disponible.
Cambios en el escenario macroeconómico.
Proximidad de vencimientos.
Alteraciones de liquidez.
Toda optimización debe considerar que los contratos no siempre pueden fraccionarse y que el tamaño mínimo de operación, los márgenes y los costos pueden limitar la solución matemática.
12. ANÁLISIS MACROECONÓMICO Y FACTORES DE MERCADO
El skill debe integrar variables macroeconómicas que influyen en el comportamiento de los futuros.
Factor macroeconómico	Variables de análisis	Impacto potencial
Inflación	IPC, PCE, PPI y expectativas	Tasas, metales y materias primas
Política monetaria	Tasas de interés y decisiones de bancos centrales	Divisas, bonos e índices
Curva de rendimientos	Diferenciales entre vencimientos	Futuros de tasas y expectativas económicas
Crecimiento económico	PIB, PMI y actividad industrial	Índices y materias primas
Mercado laboral	Empleo, salarios y desempleo	Expectativas de política monetaria
Liquidez global	Balance de bancos centrales y condiciones financieras	Activos de riesgo
Dólar estadounidense	Índice DXY y tipos de cambio	Commodities y activos internacionales
Geopolítica	Conflictos, sanciones y restricciones comerciales	Energía, metales y agricultura
Comercio internacional	Exportaciones, importaciones y aranceles	Materias primas y divisas
Inventarios	Reservas energéticas y existencias industriales	Precios de commodities
Estacionalidad	Ciclos agrícolas, energéticos y comerciales	Curvas de futuros
Flujos institucionales	Posicionamiento y actividad de grandes participantes	Sentimiento y presión de mercado
El sistema debe relacionar los factores macroeconómicos con las posiciones existentes y determinar cuáles representan amenazas u oportunidades para la cartera.
13. ANÁLISIS ESPECIALIZADO POR TIPO DE FUTURO
13.1. Futuros de criptomonedas
Debe analizar:
Precio spot y precio del futuro.
Basis entre mercado spot y futuros.
Open interest.
Volumen.
Funding rate en contratos perpetuos.
Liquidaciones agregadas.
Concentración de posiciones.
Diferenciales entre exchanges.
Profundidad del libro de órdenes.
Riesgo de custodia y contraparte.
Riesgo de desconexión o interrupción de plataformas.
Volatilidad extrema y gaps.
Debe diferenciar los futuros con vencimiento de los perpetuos. El funding rate corresponde a mecanismos propios de determinados contratos perpetuos y no debe atribuirse indiscriminadamente a todos los futuros.
13.2. Futuros de materias primas
Debe analizar:
Oferta y demanda.
Inventarios.
Capacidad productiva.
Costos de almacenamiento.
Costos de transporte.
Estacionalidad.
Riesgo climático.
Restricciones de exportación.
Calidad y especificaciones del subyacente.
Condiciones de entrega.
Contango y backwardation.
Debe prestar atención especial a los contratos con entrega física y a las obligaciones de entrega, almacenamiento o recepción.
13.3. Futuros de índices bursátiles
Debe analizar:
Índice subyacente.
Composición sectorial.
Concentración en grandes compañías.
Resultados empresariales.
Política monetaria.
Volatilidad.
Correlación entre índices.
Diferencial entre futuro y valor teórico.
Dividendos esperados y costo de carry.
13.4. Futuros de divisas
Debe analizar:
Tipo de cambio spot.
Diferenciales de tasas.
Paridad cubierta de intereses.
Diferencial entre futuro y spot.
Política monetaria.
Flujos internacionales.
Reservas y balanza comercial.
Exposición cambiaria consolidada.
13.5. Futuros de tasas de interés y bonos
Debe analizar:
Curva de rendimientos.
Duración y sensibilidad.
Convexidad cuando corresponda.
Expectativas de política monetaria.
Riesgo de inflación.
Diferenciales entre vencimientos.
Sensibilidad a cambios de tasas.
El sistema debe respetar las convenciones particulares de cotización y liquidación de cada contrato.
14. SIMULACIÓN Y ANÁLISIS DE ESCENARIOS
El skill debe evaluar el comportamiento de la cartera ante escenarios hipotéticos y condiciones extremas.
Escenario	Variables modificadas	Objetivo
Subida de tasas	Aumento de tasas de interés	Evaluar sensibilidad de bonos, divisas e índices
Reducción de tasas	Disminución de tasas	Medir cambios en exposición financiera
Inflación elevada	Aumento de inflación y expectativas	Evaluar materias primas y tasas
Recesión global	Contracción económica	Medir exposición cíclica
Crisis de liquidez	Ampliación de spreads y caída de profundidad	Evaluar capacidad de salida
Caída del dólar	Depreciación del USD	Medir sensibilidad de commodities y FX
Fortalecimiento del dólar	Apreciación del USD	Evaluar posiciones internacionales
Caída de criptomonedas	Descenso abrupto de precios	Evaluar exposición cripto y márgenes
Shock energético	Variación extrema del petróleo y gas	Medir exposición energética
Shock geopolítico	Restricciones comerciales o conflicto	Evaluar materias primas y divisas
Volatilidad extrema	Incremento de volatilidad y garantías	Medir riesgo de margin call
Gap de mercado	Salto de precio entre cotizaciones	Evaluar pérdidas superiores a las previstas
14.1. Modelos de simulación
El sistema podrá utilizar:
Simulación histórica.
Simulación hipotética.
Monte Carlo.
Bootstrap.
Análisis de sensibilidad.
Stress testing.
Reverse stress testing.
Simulación de liquidez.
Simulación de requerimientos de margen.
14.2. Reverse Stress Testing
Debe identificar qué combinación de movimientos de mercado, correlaciones, costos y requerimientos de garantías podría provocar:
Pérdida crítica del patrimonio.
Incumplimiento de margen.
Liquidación forzosa.
Pérdida de liquidez.
Incapacidad para mantener las posiciones.
Deterioro irreversible de la estrategia.
15. GESTIÓN DE LIQUIDEZ Y EJECUCIÓN
El skill debe evaluar la posibilidad real de abrir, mantener, reducir o cerrar posiciones.
Variable	Análisis
Volumen negociado	Actividad del contrato
Open interest	Participación abierta
Bid-Ask Spread	Costo implícito de negociación
Profundidad	Cantidad disponible en distintos niveles
Slippage	Diferencia entre precio esperado y ejecutado
Horarios	Sesiones de negociación
Límites de precio	Restricciones de movimiento
Pausas de mercado	Interrupciones de negociación
Liquidez por vencimiento	Disponibilidad de contrapartes
Impacto de mercado	Efecto de una orden sobre el precio
Capacidad de salida	Posibilidad de cerrar posiciones en condiciones adversas
15.1. Tipos de órdenes
El skill debe reconocer las características de:
Market.
Limit.
Stop Market.
Stop Limit.
OCO, cuando el intermediario lo admita.
Órdenes condicionadas.
Órdenes de cierre o reducción.
Debe verificar que el tipo de orden exista y sea compatible con el mercado y la plataforma.
15.2. Política de ejecución
La ejecución de operaciones debe permanecer bajo autorización humana.
El skill podrá:
1. Analizar una posición.
2. Identificar una necesidad de ajuste.
3. Calcular cantidad y exposición.
4. Evaluar margen y riesgo posterior.
5. Elaborar una propuesta de orden.
6. Mostrar los costos estimados.
7. Solicitar autorización explícita.
8. Registrar el resultado de la ejecución autorizada.
9. Conciliar la posición con el intermediario.
No debe ejecutar órdenes automáticamente por el simple hecho de detectar una oportunidad, una señal o una condición de riesgo.
16. GESTIÓN DE COSTOS Y EFICIENCIA OPERATIVA
El sistema debe calcular el costo total de mantenimiento y negociación de cada posición.
Costo	Descripción
Comisión de apertura	Cargo por abrir la posición
Comisión de cierre	Cargo por cerrar la posición
Tarifas del exchange	Costos de mercado
Tarifas regulatorias	Cargos aplicables
Bid-Ask Spread	Diferencia entre compra y venta
Slippage	Desviación de ejecución
Financiación	Cargos asociados a determinados instrumentos
Funding	Pagos periódicos de contratos perpetuos, cuando corresponda
Rollover	Costos por renovación
Conversión de divisas	Costo de cambio de moneda
Costos de datos	Suscripciones de información de mercado
Costos de custodia o intermediación	Cuando existan cargos aplicables
Debe calcular la rentabilidad neta después de costos y no utilizar resultados brutos como indicador definitivo de desempeño.
17. GESTIÓN DE CONTRAPARTES, EXCHANGES Y CUSTODIA
El skill debe mantener un inventario de intermediarios y plataformas utilizadas.
Variable	Control requerido
Nombre del intermediario	Identificación
Jurisdicción	Marco regulatorio
Regulador	Supervisión aplicable
Tipo de mercado	Regulado o plataforma de negociación
Cámara de compensación	Identificación y función
Segregación de fondos	Condiciones de protección
Política de liquidación	Procedimientos y reglas
Política de margen	Requisitos y ajustes
Historial operativo	Incidentes conocidos
Riesgo de contraparte	Evaluación de exposición
Continuidad del servicio	Disponibilidad de plataformas
Riesgo de concentración	Dependencia de un único intermediario
El sistema debe distinguir entre futuros compensados centralmente y contratos ofrecidos directamente por plataformas o intermediarios bajo otras estructuras de contraparte.
No debe interpretar que la existencia de una cámara de compensación elimina completamente el riesgo de contraparte.
18. SISTEMA DE ALERTAS INTELIGENTES
El skill debe generar alertas preventivas, operativas y críticas.
Nivel	Condición	Acción recomendada
Informativo	Cambios relevantes de mercado	Registrar y comunicar
Atención	Aumento de volatilidad	Revisar exposición
Preventivo	Utilización elevada del margen	Evaluar reducción de riesgo
Alto	Disminución del margen disponible	Revisar posiciones y liquidez
Crítico	Riesgo próximo de margin call	Requerir intervención inmediata
Crítico	Riesgo de liquidación forzosa	Priorizar protección del capital
Preventivo	Vencimiento próximo	Evaluar cierre o rollover
Alto	Caída de liquidez	Revisar capacidad de salida
Alto	Aumento de correlaciones	Revisar diversificación
Crítico	Interrupción del exchange o intermediario	Activar protocolo de contingencia
Preventivo	Incremento de costos de financiación	Revisar conveniencia de mantenimiento
Alto	Desviación del presupuesto de riesgo	Proponer rebalanceo
18.1. Alertas por posición
Cada alerta debe contener:
Identificador del contrato.
Posición afectada.
Condición detectada.
Indicador involucrado.
Nivel de severidad.
Valor actual.
Umbral de referencia.
Impacto potencial.
Tiempo de detección.
Fuente de información.
Acción sugerida.
Estado de resolución.
18.2. Alertas por cartera
El sistema debe detectar riesgos que no son visibles al analizar cada contrato individualmente, especialmente:
Concentración direccional.
Exposición duplicada.
Correlación elevada.
Consumo excesivo de margen.
Necesidades simultáneas de liquidez.
Vencimientos concentrados.
Dependencia de un solo exchange.
Pérdidas agregadas superiores al presupuesto de riesgo.
19. FUENTES DE DATOS E INTELIGENCIA DE MERCADO
El skill debe utilizar información verificable y mantener trazabilidad sobre su procedencia.
Fuente	Información requerida
Exchanges regulados	Precios, contratos, volúmenes y especificaciones
Intermediarios	Posiciones, margen, patrimonio y liquidaciones
Proveedores financieros	Datos históricos y en tiempo real
Bancos centrales	Tasas y decisiones monetarias
Organismos estadísticos	Inflación, PIB y empleo
Organismos agrícolas	Producción, inventarios y perspectivas
Organismos energéticos	Inventarios, producción y consumo
Fuentes institucionales	Posicionamiento y flujos
Plataformas cripto	Precios, funding, open interest y liquidaciones
Proveedores de datos on-chain	Métricas de actividad y flujos, cuando estén disponibles
Noticias financieras	Eventos y riesgos geopolíticos
19.1. Control de calidad de datos
Cada dato debe contar con:
Fuente.
Fecha y hora.
Zona horaria.
Frecuencia de actualización.
Unidad de medida.
Moneda.
Contrato y vencimiento.
Estado de validación.
Nivel de confianza.
El sistema debe diferenciar entre información en tiempo real, retrasada, histórica, estimada y proyectada.
Ante datos faltantes o contradictorios debe suspender los cálculos que dependan de ellos, advertir la limitación y evitar generar una falsa precisión.
20. MODELOS ANALÍTICOS Y CUANTITATIVOS
El skill debe integrar diferentes modelos de análisis y gestión.
Modelo	Aplicación
Portfolio Risk Model	Riesgo consolidado de cartera
Futures Pricing Model	Valoración de contratos
Basis Analysis Model	Diferencia entre futuro y spot
Term Structure Model	Estructura temporal de vencimientos
Margin Risk Model	Riesgo de garantías
Leverage Analysis Model	Exposición y apalancamiento
Correlation Matrix	Dependencia entre posiciones
Volatility Model	Estimación de volatilidad
VaR Model	Riesgo de mercado
Expected Shortfall Model	Riesgo de cola
Monte Carlo Simulation	Escenarios probabilísticos
Stress Testing Model	Escenarios extremos
Liquidity Risk Model	Riesgo de ejecución y salida
Rollover Cost Model	Impacto de renovación
Performance Attribution Model	Explicación de resultados
Risk Budgeting Model	Asignación del presupuesto de riesgo
Position Sizing Model	Dimensionamiento de contratos
Drawdown Control Model	Control de pérdidas acumuladas
Expiration Management Model	Gestión de vencimientos
Los modelos deben documentar sus supuestos, limitaciones, frecuencia de actualización y criterios de validación.
21. POLÍTICAS DE PROTECCIÓN DEL CAPITAL
El sistema debe incorporar políticas configurables para evitar que una posición individual comprometa la continuidad de toda la cartera.
Política	Objetivo
Presupuesto de riesgo	Limitar riesgo por cartera y estrategia
Límite de exposición	Evitar concentraciones excesivas
Límite de apalancamiento	Controlar exposición respecto al patrimonio
Límite de margen	Mantener colchón de garantías
Límite de pérdida	Establecer umbrales de deterioro
Límite de concentración	Evitar dependencia de un solo activo
Límite de contraparte	Controlar exposición por intermediario
Límite de vencimientos	Evitar concentración temporal
Límite de liquidez	Mantener capacidad de salida
Protocolo de contingencia	Responder ante interrupciones operativas
Los límites deben definirse de acuerdo con el mandato de la cartera y no mediante porcentajes universales impuestos a todos los usuarios.
El sistema debe poder recomendar una reducción de exposición, pero nunca asumir que una orden stop garantiza la ejecución al precio previsto, especialmente ante gaps, límites de precio o interrupciones de mercado.
22. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
El skill debe funcionar como una unidad especializada dentro de la infraestructura de inteligencia financiera de MOOVEX LATAM.
Sistema / Skill	Relación funcional
DR-STRANGE	Coordinación general y asignación de tareas
EINSTEIN	Razonamiento analítico y resolución de problemas cuantitativos
NEWTON	Infraestructura de procesamiento y orquestación
Global Market Monitor	Monitoreo de mercados globales
Global Market Report Generator	Elaboración de reportes financieros
Market Session Analyzer	Análisis de sesiones y horarios
Inflation Analysis	Evaluación de inflación
Yield Curve Analysis	Interpretación de curvas de rendimientos
Economic Cycle Detection	Detección del ciclo económico
Institutional Flow Analysis	Análisis de flujos institucionales
Hedge Fund Position Analysis	Seguimiento de posiciones de hedge funds
Crypto Market Intelligence	Inteligencia de mercados cripto
Forex Intelligence	Análisis de divisas
Commodities Intelligence	Análisis de materias primas
Gold / Silver / Metals Analysis	Análisis especializado de metales
Stock Market Intelligence	Análisis bursátil
Risk Intelligence	Gestión integral del riesgo
Spot Portfolio Manager	Administración de carteras spot
Data Intelligence	Validación y análisis de datos
News Intelligence	Detección de eventos y noticias
Routing & Orchestration Intelligence	Enrutamiento de tareas y coordinación
MOOVNET	Intercambio y distribución de información entre servicios
Memory Intelligence	Conservación de contexto y trazabilidad
Audit Intelligence	Registro y auditoría de decisiones
22.1. Flujo de interacción
1. Recibe información de las cuentas y posiciones.
2. Valida contratos, vencimientos y especificaciones.
3. Consolida las carteras.
4. Calcula exposición, margen y apalancamiento.
5. Evalúa rendimiento y costos.
6. Analiza correlaciones y concentración.
7. Consulta inteligencia macroeconómica y de mercado.
8. Ejecuta modelos de riesgo y escenarios.
9. Identifica amenazas y oportunidades.
10. Elabora recomendaciones de gestión.
11. Solicita aprobación humana cuando exista una acción operativa.
12. Registra y audita resultados.
23. INDICADORES DE DESEMPEÑO DEL SKILL (KPIs)
El funcionamiento del skill debe evaluarse mediante indicadores técnicos, financieros y operativos.
KPI	Descripción	Objetivo
Portfolio Coverage	Porcentaje de posiciones correctamente registradas	Cobertura integral
Position Accuracy	Precisión de inventario y cantidades	Integridad de posiciones
P&L Accuracy	Exactitud de resultados calculados	Fiabilidad financiera
Margin Monitoring Accuracy	Precisión del seguimiento de garantías	Protección del capital
Exposure Accuracy	Exactitud de exposición nominal y neta	Control de apalancamiento
Expiration Detection	Detección oportuna de vencimientos	Prevención operativa
Rollover Accuracy	Precisión del cálculo de renovación	Control de costos
Risk Detection Rate	Capacidad de detección de riesgos	Prevención
Alert Response Time	Tiempo de emisión de alertas	Rapidez de respuesta
Liquidity Monitoring	Cobertura de análisis de liquidez	Capacidad de salida
Stress Testing Coverage	Cobertura de escenarios de estrés	Resiliencia
Data Freshness	Actualización de datos	Confiabilidad
Reconciliation Accuracy	Coincidencia con intermediarios	Integridad operativa
Cost Attribution Accuracy	Precisión en la asignación de costos	Rentabilidad neta
Audit Traceability	Trazabilidad de decisiones y eventos	Transparencia
24. PROTOCOLO OPERATIVO DEL FUTURES PORTFOLIO MANAGER
El skill debe operar bajo un protocolo estructurado.
Fase	Actividad	Resultado esperado
1. Recepción	Recopilar información de cuentas y contratos	Inventario inicial
2. Validación	Verificar datos y especificaciones	Información confiable
3. Consolidación	Unificar posiciones y subcarteras	Cartera consolidada
4. Valoración	Calcular patrimonio y P&L	Estado financiero
5. Exposición	Medir nominal, neta y bruta	Mapa de exposición
6. Margen	Evaluar garantías y disponibilidad	Estado de solvencia operativa
7. Rendimiento	Calcular rentabilidad y atribución	Evaluación del desempeño
8. Riesgo	Analizar volatilidad, correlación y drawdown	Diagnóstico de riesgo
9. Vencimientos	Revisar fechas y rollover	Calendario contractual
10. Macroanálisis	Evaluar variables económicas	Contexto de mercado
11. Simulación	Ejecutar escenarios	Impacto potencial
12. Optimización	Evaluar alternativas de asignación	Propuesta de mejora
13. Alertas	Identificar condiciones críticas	Prevención
14. Recomendación	Elaborar propuestas de actuación	Plan de gestión
15. Autorización	Solicitar aprobación humana	Control operativo
16. Seguimiento	Actualizar posiciones y resultados	Continuidad
17. Auditoría	Registrar decisiones y cambios	Trazabilidad
25. FORMATOS DE SALIDA E INFORMES
El skill debe generar diferentes reportes según las necesidades del usuario.
Reporte	Contenido
Portfolio Overview	Estado general de la cartera
Futures Position Report	Detalle de posiciones
Margin Report	Garantías y capital disponible
Leverage Report	Exposición y apalancamiento
P&L Report	Ganancias y pérdidas
Risk Exposure Report	Exposición por activo y estrategia
Correlation Report	Matriz de correlaciones
Expiration Calendar	Calendario de vencimientos
Rollover Analysis	Evaluación de renovaciones
Liquidity Report	Capacidad de negociación y salida
Stress Test Report	Escenarios adversos
Performance Attribution	Explicación del rendimiento
Portfolio Optimization Report	Propuestas de optimización
Counterparty Risk Report	Riesgo por exchange e intermediario
Daily Futures Report	Resumen diario
Weekly Portfolio Report	Evaluación semanal
Monthly Portfolio Report	Evaluación mensual
Critical Risk Report	Alertas de riesgo crítico
25.1. Estructura del informe consolidado
Cada informe integral debe incluir:
1. Patrimonio total.
2. Capital disponible.
3. Margen utilizado.
4. Margen de mantenimiento.
5. Exposición bruta y neta.
6. Apalancamiento.
7. Posiciones abiertas.
8. Ganancias y pérdidas.
9. Rendimiento acumulado.
10. Distribución por clase de activo.
11. Exposición por moneda.
12. Concentración por exchange.
13. Correlaciones relevantes.
14. Riesgo de liquidación.
15. Vencimientos próximos.
16. Costos de financiación y rollover.
17. Escenarios de estrés.
18. Alertas activas.
19. Riesgos prioritarios.
20. Recomendaciones y acciones sujetas a aprobación.
26. LIMITACIONES Y CONTROLES DEL SISTEMA
El skill debe reconocer expresamente las siguientes limitaciones:
Los precios de mercado pueden presentar retrasos.
Las especificaciones contractuales pueden cambiar.
Los márgenes pueden aumentar durante episodios de volatilidad.
La liquidez puede desaparecer en condiciones extremas.
Las órdenes stop no garantizan precios de ejecución.
Los cálculos de liquidación pueden variar entre intermediarios.
Los modelos estadísticos no predicen todos los eventos extremos.
Las correlaciones pueden cambiar abruptamente.
Los resultados históricos no garantizan resultados futuros.
Los futuros con entrega física pueden generar obligaciones adicionales.
Los futuros perpetuos tienen mecanismos particulares de financiación y liquidación.
Los datos de open interest y posicionamiento pueden tener retrasos o limitaciones.
La compensación entre posiciones depende de las reglas del intermediario y de la cámara correspondiente.
26.1. Restricciones de mandato
El mandato base de este skill contempla exclusivamente la gestión de carteras de futuros.
No debe incorporar automáticamente:
Operaciones spot como posiciones gestionadas.
Opciones.
CFDs.
Swaps.
Productos estructurados.
Préstamos de margen independientes.
Estrategias de derivados no autorizadas.
Puede analizar esos instrumentos como referencias externas o herramientas de cobertura, pero no incorporarlos al inventario operativo de futuros sin una ampliación expresa del mandato.
Prohibiciones operativas:
1. No abrir posiciones sin autorización.
2. No aumentar apalancamiento por iniciativa propia.
3. No utilizar capital reservado para cubrir obligaciones de margen.
4. No ocultar riesgos de liquidación.
5. No asumir liquidez suficiente sin datos.
6. No ignorar vencimientos y obligaciones de entrega.
7. No presentar estimaciones como datos confirmados.
8. No ejecutar órdenes de forma autónoma.
9. No modificar límites de riesgo sin autorización.
10. No sustituir las reglas oficiales del intermediario por cálculos aproximados.
27. MATRIZ DE CAPACIDADES DEL FUTURES PORTFOLIO MANAGER
#	Capacidad	Descripción	Nivel esperado
1	Gestión consolidada de futuros	Administración de múltiples carteras y cuentas	Avanzado
2	Control de posiciones	Registro y seguimiento de contratos long y short	Avanzado
3	Administración de márgenes	Seguimiento de margen inicial y mantenimiento	Crítico
4	Control de apalancamiento	Medición de exposición frente al patrimonio	Crítico
5	Análisis de rendimiento	Cálculo de P&L y rentabilidad	Avanzado
6	Gestión de vencimientos	Control de expiración y liquidación	Crítico
7	Análisis de rollover	Evaluación de costos y diferenciales	Avanzado
8	Gestión de riesgo	Medición de exposición y pérdidas potenciales	Crítico
9	Análisis de correlaciones	Detección de riesgos compartidos	Avanzado
10	Optimización de cartera	Asignación de exposición y presupuesto de riesgo	Avanzado
11	Análisis macroeconómico	Evaluación de variables económicas	Avanzado
12	Simulación de escenarios	Stress testing y Monte Carlo	Avanzado
13	Gestión de liquidez	Evaluación de profundidad y capacidad de salida	Avanzado
14	Control de costos	Comisiones, financiación y rollover	Avanzado
15	Riesgo de contraparte	Evaluación de intermediarios y exchanges	Avanzado
16	Alertas inteligentes	Detección temprana de condiciones críticas	Crítico
17	Análisis especializado de futuros	Evaluación por clase de activo	Avanzado
18	Atribución de rendimiento	Identificación de fuentes de rentabilidad	Avanzado
19	Protección del capital	Control de límites y deterioro patrimonial	Crítico
20	Auditoría y trazabilidad	Registro de operaciones y decisiones	Avanzado
28. DEFINICIÓN FINAL DEL SKILL
FUTURES PORTFOLIO MANAGER es el sistema especializado de MOOVEX LATAM responsable de administrar, consolidar, analizar, supervisar y optimizar carteras de contratos de futuros en mercados financieros globales.
Su arquitectura integra inteligencia financiera, análisis cuantitativo, control de márgenes, gestión del apalancamiento, evaluación de vencimientos, análisis de estructura temporal, administración de liquidez, simulación de escenarios y protección integral del capital.
Su principal diferenciador es que no evalúa los futuros únicamente como instrumentos de negociación, sino como compromisos financieros apalancados que requieren supervisión permanente de exposición, garantías, vencimientos, contraparte y capacidad de supervivencia ante condiciones adversas.
El sistema debe priorizar la preservación del patrimonio, la eficiencia del capital, la transparencia de los resultados y la toma de decisiones fundamentadas.
29. MISIÓN DEL FUTURES PORTFOLIO MANAGER
Administrar inteligentemente el riesgo, el capital y las posiciones de futuros, transformando información de mercados globales en decisiones financieras estructuradas, medibles y auditables, con el propósito de optimizar el rendimiento ajustado al riesgo, anticipar amenazas, controlar el apalancamiento y proteger la continuidad financiera de cada cartera.
Principio rector: en una cartera de futuros, no basta con tener razón sobre la dirección del mercado. También hay que tener capital, margen, liquidez y tiempo suficientes para que la tesis pueda desarrollarse.