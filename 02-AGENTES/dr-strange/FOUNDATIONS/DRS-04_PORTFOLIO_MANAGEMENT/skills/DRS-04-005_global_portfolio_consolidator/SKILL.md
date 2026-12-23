GLOBAL PORTFOLIO CONSOLIDATOR
Identificador técnico: global_portfolio_consolidator
Nombre del Skill: Global Portfolio Consolidator
Versión: 1
Estado: Documento de diseño para implementación
Tipo: Skill especializado
Categoría: Premium
Ecosistema: MOOVEX LATAM
Cerebro coordinador: DR-STRANGE
Especialidad: Consolidación, supervisión y análisis integral de carteras globales
Fecha de diseño: 21/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema especializado en la consolidación, integración, valoración, supervisión y análisis de múltiples carteras financieras distribuidas entre diferentes instituciones, intermediarios, custodios, exchanges, mercados, países y monedas.
El skill debe proporcionar una visión financiera unificada del patrimonio global, independientemente de dónde se encuentren los activos, cómo estén custodiados, qué instrumentos financieros representen o qué estrategia de inversión los administre.
Su función principal es transformar información financiera dispersa en una estructura patrimonial consolidada, verificable y analíticamente coherente.
Debe integrar:
Carteras de inversión spot.
Carteras de futuros.
Acciones y ETFs.
Bonos e instrumentos de renta fija.
Divisas y efectivo.
Oro, plata y otros metales.
Materias primas e instrumentos representativos.
Criptomonedas y stablecoins.
Activos digitales tokenizados.
Fondos de inversión.
Inversiones alternativas.
Posiciones en diferentes intermediarios y custodios.
Pasivos y obligaciones financieras relacionados con las inversiones.
Objetivo central: proporcionar una visión global del patrimonio, identificar concentraciones y riesgos ocultos, medir el rendimiento consolidado y facilitar decisiones estratégicas de asignación de capital entre diferentes mercados y clases de activos.
2. UNIVERSO DE ACTIVOS Y CARTERAS
El sistema debe ser capaz de consolidar carteras que contengan instrumentos financieros tradicionales, digitales y alternativos.
Categoría	Activos e instrumentos	Información principal
Efectivo y FIAT	USD, EUR, GBP, JPY, CHF y otras monedas	Saldos, disponibilidad y exposición cambiaria
Acciones	Empresas cotizadas en mercados internacionales	Cantidad, precio, valoración y dividendos
ETFs	Fondos cotizados de renta variable, renta fija y materias primas	Participaciones, composición y valor liquidativo
Bonos	Bonos soberanos, corporativos y municipales	Valor nominal, cupón, vencimiento y rendimiento
Fondos	Fondos mutuos, indexados y de inversión colectiva	Participaciones, NAV y comisiones
Oro	Lingotes, monedas, ETFs y otros instrumentos	Cantidad, pureza, custodia y valoración
Plata	Metal físico e instrumentos financieros	Cantidad, pureza y exposición
Metales industriales	Cobre, aluminio, níquel, zinc, titanio y otros	Precio de referencia, inventario y exposición
Materias primas	Petróleo, gas, productos agrícolas y otros	Instrumento, mercado y exposición
Criptomonedas	BTC, ETH y otros criptoactivos	Cantidad, precio, red y custodia
Stablecoins	USDT, USDC y otros activos vinculados a monedas	Emisor, paridad, liquidez y riesgo de reserva
Futuros	Contratos sobre índices, divisas, metales, energía y criptoactivos	Posición, vencimiento, margen y exposición
Activos tokenizados	Tokens que representan derechos o referencias sobre activos	Emisor, respaldo, derechos y liquidez
Inversiones alternativas	Capital privado, fondos privados y otros vehículos	Valoración, compromisos y liquidez
Bienes inmobiliarios	Propiedades e instrumentos inmobiliarios	Valor estimado, ingresos y obligaciones
Pasivos financieros	Deudas, préstamos y obligaciones relacionadas	Saldo, vencimiento, costo y moneda
Regla de clasificación: el sistema no debe asumir que dos instrumentos representan el mismo activo económico. Debe distinguir entre propiedad directa, participación en fondos, exposición derivada, derecho contractual y representación tokenizada.
Por ejemplo, poseer oro físico, un ETF respaldado por oro y un futuro sobre oro no representa la misma estructura jurídica, operativa ni de riesgo.
3. ARQUITECTURA DE CONSOLIDACIÓN GLOBAL
El sistema debe construir una estructura centralizada de información a partir de múltiples fuentes y carteras independientes.
Nivel	Componente	Función
Nivel 1	Fuentes financieras	Recopilar información de bancos, brokers, custodios y exchanges
Nivel 2	Conectores de datos	Integrar archivos, APIs y fuentes autorizadas
Nivel 3	Normalización	Unificar formatos, monedas, unidades y nomenclaturas
Nivel 4	Identificación	Reconocer activos, instrumentos y posiciones equivalentes
Nivel 5	Consolidación	Unificar carteras y cuentas
Nivel 6	Valoración	Calcular valores en una moneda base
Nivel 7	Conciliación	Comparar registros internos con fuentes originales
Nivel 8	Análisis	Evaluar rendimiento, exposición y riesgo
Nivel 9	Inteligencia	Detectar oportunidades, anomalías y concentraciones
Nivel 10	Reportería	Generar informes globales y segmentados
3.1. Modelo jerárquico
La arquitectura debe permitir organizar el patrimonio en diferentes niveles:
1. Patrimonio global.
2. Grupos patrimoniales.
3. Carteras principales.
4. Subcarteras.
5. Instituciones financieras.
6. Cuentas de inversión.
7. Instrumentos financieros.
8. Posiciones individuales.
Esta estructura permitirá visualizar el patrimonio de forma consolidada y, al mismo tiempo, conservar el detalle de cada cuenta y posición original.
4. ADMINISTRACIÓN DE MÚLTIPLES CARTERAS
El skill debe permitir incorporar diferentes carteras sin importar si utilizan estrategias, monedas, custodios o mercados distintos.
Tipo de cartera	Descripción	Tratamiento
Cartera spot	Activos adquiridos al contado	Consolidar cantidades y valoración
Cartera de futuros	Contratos derivados con vencimientos	Consolidar exposición, P&L y margen
Cartera de renta variable	Acciones y ETFs	Consolidar participaciones y dividendos
Cartera de renta fija	Bonos y otros instrumentos de deuda	Consolidar valor, cupones y vencimientos
Cartera de divisas	Saldos y exposiciones FX	Consolidar por moneda
Cartera de metales	Oro, plata y metales industriales	Consolidar por metal y modalidad de tenencia
Cartera cripto	Criptomonedas y stablecoins	Consolidar por activo, red y custodia
Cartera institucional	Activos gestionados por terceros	Integrar reportes y posiciones
Cartera alternativa	Inversiones privadas y activos no tradicionales	Consolidar valoración y compromisos
Cartera patrimonial	Activos y obligaciones de largo plazo	Integrar visión patrimonial
El sistema debe identificar si una cartera representa:
Propiedad directa del usuario.
Activos bajo administración de terceros.
Activos compartidos.
Participaciones indirectas.
Exposiciones sintéticas.
Posiciones de cobertura.
Compromisos de inversión aún no desembolsados.
Debe evitar contabilizar dos veces el mismo activo cuando una cartera principal y una subcartera muestran simultáneamente la misma posición.
5. IDENTIFICACIÓN Y NORMALIZACIÓN DE ACTIVOS
Uno de los principales desafíos de la consolidación global es reconocer que un mismo instrumento puede aparecer con diferentes identificadores, símbolos, monedas o descripciones.
El skill debe construir un sistema de identificación normalizada.
Variable	Descripción	Objetivo
Nombre del activo	Nombre comercial o financiero	Identificación legible
Símbolo	Ticker o código	Identificación de mercado
ISIN	Identificador internacional de valores	Reconocimiento de instrumentos
CUSIP	Identificador utilizado en determinados mercados	Identificación de valores
FIGI	Identificador financiero global	Vinculación de instrumentos
Exchange	Mercado de negociación	Identificación de origen
Emisor	Entidad responsable	Riesgo de emisor
Subyacente	Activo económico de referencia	Reconocimiento de exposición
Moneda de cotización	Moneda del precio	Conversión
Moneda de liquidación	Moneda en la que se liquida	Exposición cambiaria
Tipo de instrumento	Acción, ETF, bono, futuro, token, etc.	Clasificación
Custodio	Entidad que mantiene los activos	Control patrimonial
Identificador interno	Código único MOOVEX	Trazabilidad
5.1. Resolución de duplicados
El sistema debe identificar:
Activos repetidos en distintas cuentas.
Instrumentos con diferentes símbolos.
Posiciones reflejadas en reportes consolidados e individuales.
Participaciones indirectas que duplican exposiciones directas.
Diferencias de nomenclatura entre proveedores.
Activos representados en diferentes redes blockchain.
La coincidencia de nombres o símbolos no será suficiente para declarar que dos posiciones son equivalentes. Deben verificarse sus identificadores, derechos económicos y características contractuales.
6. CONSOLIDACIÓN MONETARIA Y CONVERSIÓN CAMBIARIA
El skill debe convertir todas las posiciones a una moneda base para construir una valoración global coherente.
Debe admitir:
USD.
EUR.
GBP.
JPY.
CHF.
CAD.
AUD.
CNY.
Otras monedas disponibles.
6.1. Moneda base
Cada patrimonio consolidado debe contar con una moneda de referencia configurable.
La moneda base se utilizará para:
Valoración total.
Medición de rendimiento.
Comparación entre carteras.
Análisis de riesgo.
Consolidación de ingresos y gastos.
Informes financieros.
6.2. Conversión de divisas
\[ \text{Valor en moneda base} = \text{Valor en moneda original} \times \text{Tipo de cambio aplicable} \]
El sistema debe registrar:
Variable	Función
Moneda original	Moneda del activo
Moneda base	Moneda de consolidación
Tipo de cambio	Factor de conversión
Fuente FX	Origen del tipo de cambio
Fecha y hora	Momento de valoración
Tipo de cotización	Directa o indirecta
Costo de conversión	Spread y comisiones
Exposición cambiaria	Sensibilidad al movimiento de la moneda
Debe diferenciar entre:
Tipo de cambio de mercado.
Tipo de cambio de valoración.
Tipo de cambio efectivamente ejecutado.
Tipo de cambio utilizado para liquidación.
Tipo de cambio histórico para medir rendimiento.
No debe mezclar tasas de diferentes momentos de valoración sin advertirlo.
7. VALORACIÓN DEL PATRIMONIO GLOBAL
El skill debe calcular el valor consolidado de todos los activos y pasivos incluidos en el mandato.
\[ \text{Patrimonio Neto Global} = \text{Activos Totales} - \text{Pasivos Totales} \]
7.1. Componentes de valoración
Componente	Método de valoración
Efectivo	Saldo disponible
Acciones	Cantidad × precio de mercado
ETFs	Participaciones × precio de mercado
Bonos	Valor de mercado, considerando la convención de precio aplicable
Fondos	Participaciones × NAV disponible
Oro físico	Cantidad × precio de referencia, ajustado por pureza y unidad
Plata física	Cantidad × precio de referencia, ajustado por pureza y unidad
Metales industriales	Precio de referencia × cantidad
Criptomonedas	Cantidad × precio de mercado
Stablecoins	Precio de mercado, considerando riesgo de desvinculación
Futuros	Valoración contractual y P&L, con tratamiento específico de garantías
Inversiones privadas	Valoración reportada o modelo documentado
Inmuebles	Valor estimado con fecha y metodología
Pasivos	Saldo pendiente y obligaciones correspondientes
7.2. Clasificación de la calidad de valoración
Nivel	Tipo de valoración	Confiabilidad
Nivel 1	Precio cotizado en mercado activo para instrumento idéntico	Alta
Nivel 2	Datos observables y modelos basados en referencias de mercado	Media-alta
Nivel 3	Modelos con variables no observables o estimaciones internas	Variable y dependiente de supuestos
El sistema debe indicar la fecha de valoración y la calidad de cada dato.
No debe presentar una inversión privada, un inmueble o un activo sin mercado líquido como si tuviera un precio ejecutable en tiempo real.
8. CONSOLIDACIÓN DE EXPOSICIONES FINANCIERAS
El patrimonio debe analizarse no solamente por valor contable, sino también por exposición económica.
Dimensión	Análisis requerido
Clase de activo	Renta variable, renta fija, efectivo, metales, cripto y otros
País	Exposición geográfica
Región	Distribución regional
Moneda	Exposición cambiaria
Sector	Exposición económica
Emisor	Concentración por entidad
Custodio	Concentración operativa
Exchange	Dependencia de plataformas
Instrumento	Distribución por tipo de producto
Subyacente	Exposición económica común
Estrategia	Distribución por metodología
Horizonte	Corto, mediano y largo plazo
Liquidez	Facilidad de conversión en efectivo
Riesgo	Distribución por nivel de riesgo
8.1. Exposición directa e indirecta
El sistema debe identificar exposiciones indirectas a través de:
ETFs.
Fondos.
Fondos de fondos.
Instrumentos estructurados.
Empresas holding.
Derivados.
Tokens respaldados por activos.
Vehículos de inversión privados.
Por ejemplo, una cartera puede tener acciones tecnológicas directamente y, simultáneamente, ETFs con participación en las mismas compañías.
El sistema debe reconocer esa exposición duplicada y calcular la concentración económica real cuando disponga de la composición de los instrumentos.
9. DIVERSIFICACIÓN Y CONCENTRACIÓN GLOBAL
El skill debe evaluar si el patrimonio está adecuadamente diversificado entre diferentes mercados, sectores, activos y factores de riesgo.
Indicador	Descripción
Concentración por activo	Dependencia de un activo individual
Concentración por emisor	Exposición a una entidad
Concentración sectorial	Dependencia de una industria
Concentración geográfica	Exposición por país y región
Concentración monetaria	Dependencia de una moneda
Concentración por custodio	Dependencia de instituciones
Concentración por exchange	Dependencia de plataformas
Concentración por estrategia	Dependencia de una metodología
Concentración por factor	Exposición a tasas, inflación, crecimiento o liquidez
Índice Herfindahl-Hirschman	Medición de concentración
Correlación consolidada	Dependencia entre posiciones
Diversificación efectiva	Evaluación de la reducción real del riesgo
9.1. Matriz de correlaciones
El sistema debe analizar:
Correlación entre clases de activos.
Correlación entre carteras.
Correlación entre instrumentos.
Correlación entre estrategias.
Correlación durante períodos normales.
Correlación durante crisis.
Correlación con factores macroeconómicos.
Debe detectar cuando varias posiciones aparentemente independientes dependen del mismo factor económico.
9.2. Diversificación efectiva
No debe considerar que tener muchos instrumentos equivale automáticamente a tener una cartera diversificada.
Debe medir la concentración económica y el riesgo conjunto, considerando exposiciones directas, indirectas y derivadas.
10. CONSOLIDACIÓN DE RENDIMIENTO Y RENTABILIDAD
El skill debe calcular el rendimiento de cada cartera y del patrimonio global.
Indicador	Descripción
Rentabilidad total	Variación económica total del patrimonio
P&L realizado	Resultados materializados
P&L no realizado	Resultados de posiciones abiertas
TWR	Rentabilidad ponderada por tiempo
MWR / IRR	Rentabilidad ponderada por dinero
Retorno nominal	Rendimiento sin ajustar por inflación
Retorno real	Rendimiento ajustado por inflación
Retorno en moneda base	Resultado convertido a la moneda de referencia
Retorno por cartera	Rendimiento individual
Retorno por activo	Rendimiento por instrumento
Dividendos	Ingresos por participación accionaria
Cupones	Ingresos por renta fija
Intereses	Rendimientos de efectivo y otros instrumentos
Distribuciones	Pagos de fondos y vehículos de inversión
Costos	Comisiones, administración y operación
Impuestos	Cargos fiscales registrados, cuando estén disponibles
10.1. TWR y MWR
El sistema debe distinguir correctamente ambos métodos.
Time-Weighted Return (TWR): permite evaluar el rendimiento de la gestión eliminando el efecto de los flujos externos de capital mediante la segmentación y vinculación de los rendimientos de cada período.
Money-Weighted Return (MWR): considera el importe y momento de los flujos de entrada y salida, reflejando la experiencia de rentabilidad del capital invertido.
Ambos indicadores deben presentarse con sus respectivas metodologías.
10.2. Atribución del rendimiento global
El sistema debe identificar qué factores explican los resultados:
Factor	Impacto
Selección de activos	Efecto de los instrumentos elegidos
Asignación de capital	Efecto de la distribución entre clases
Mercado	Variación de precios
Tipo de cambio	Efecto de conversión monetaria
Dividendos y cupones	Ingresos recibidos
Intereses	Rendimiento de liquidez
Costos	Comisiones y gastos
Inflación	Pérdida o ganancia de poder adquisitivo
Apalancamiento	Amplificación de resultados
Derivados	P&L y exposición contractual
Rollover	Impacto de renovación de contratos
11. CONSOLIDACIÓN DE RIESGOS GLOBALES
El sistema debe evaluar los riesgos individuales y agregados del patrimonio.
Categoría de riesgo	Variables evaluadas	Objetivo
Riesgo de mercado	Precios, volatilidad y sensibilidad	Medir pérdidas potenciales
Riesgo cambiario	Exposición por moneda	Controlar fluctuaciones FX
Riesgo de crédito	Emisores y contrapartes	Evaluar incumplimiento
Riesgo de liquidez	Profundidad y facilidad de salida	Medir disponibilidad
Riesgo de concentración	Activos y factores comunes	Evitar dependencia
Riesgo de apalancamiento	Exposición y obligaciones	Controlar endeudamiento
Riesgo de margen	Garantías de derivados	Prevenir liquidaciones
Riesgo de custodia	Bancos, brokers y exchanges	Proteger activos
Riesgo regulatorio	Jurisdicciones y cambios normativos	Identificar restricciones
Riesgo operacional	Procesos y conciliación	Reducir errores
Riesgo tecnológico	Sistemas y plataformas	Mantener continuidad
Riesgo de contraparte	Intermediarios y emisores	Controlar exposición
Riesgo de inflación	Pérdida de poder adquisitivo	Medir rendimiento real
Riesgo geopolítico	Conflictos y restricciones	Anticipar impactos
Riesgo de valoración	Datos insuficientes o estimados	Evitar errores patrimoniales
Riesgo de modelo	Supuestos de cálculo	Controlar incertidumbre
11.1. Métricas de riesgo consolidado
Indicador	Función
Volatilidad consolidada	Medir variabilidad del patrimonio
Drawdown máximo	Identificar caída máxima
VaR	Estimar pérdidas bajo un horizonte y confianza definidos
Expected Shortfall	Medir pérdidas promedio en la cola adversa
Beta consolidada	Sensibilidad frente a un benchmark
Correlación global	Dependencia entre activos
Riesgo de concentración	Medir exposición excesiva
Riesgo cambiario neto	Medir sensibilidad monetaria
Liquidez consolidada	Evaluar capacidad de conversión
Exposición bruta	Medir suma de exposiciones absolutas
Exposición neta	Medir exposición direccional ajustada
Stress Loss	Estimar impacto de escenarios extremos
El sistema debe evitar sumar directamente métricas de riesgo de instrumentos heterogéneos. La consolidación requiere metodologías coherentes, conversiones y tratamiento de correlaciones.
12. CONTROL DE LIQUIDEZ Y DISPONIBILIDAD DEL PATRIMONIO
El skill debe distinguir entre patrimonio total y recursos efectivamente disponibles.
Clasificación	Descripción
Liquidez inmediata	Efectivo disponible
Liquidez alta	Activos negociables con mercados profundos
Liquidez media	Activos negociables con restricciones o spreads mayores
Liquidez baja	Activos con poca actividad o tiempos de salida prolongados
Activos ilíquidos	Inversiones privadas o activos sin mercado continuo
Capital comprometido	Recursos sujetos a obligaciones
Garantías	Capital asignado a derivados
Saldos restringidos	Recursos bloqueados o no disponibles
Capital pendiente de liquidación	Operaciones aún no liquidadas
12.1. Análisis de liquidez global
Debe evaluar:
Disponibilidad por institución.
Disponibilidad por moneda.
Plazos de liquidación.
Restricciones de retiro.
Horarios de negociación.
Días festivos.
Límites de transferencia.
Costos de conversión.
Necesidades de margen.
Compromisos de inversión.
El sistema debe calcular cuánto patrimonio puede convertirse en efectivo en diferentes horizontes temporales, considerando las condiciones reales de cada instrumento.
13. CONSOLIDACIÓN DE DERIVADOS Y EXPOSICIONES SINTÉTICAS
El skill debe integrar derivados dentro de la visión global sin confundir su valor contable con la exposición económica que representan.
Instrumento	Tratamiento
Futuros	Registrar valor contractual, P&L, margen y exposición
Opciones	Registrar prima, valor razonable y sensibilidades
Swaps	Registrar valor razonable y obligaciones contractuales
CFDs	Registrar exposición, margen y contraparte
Perpetuos cripto	Registrar exposición, margen y funding
Productos estructurados	Identificar subyacentes y condiciones de pago
13.1. Exposición económica frente a valor contable
El sistema debe diferenciar:
Valor de mercado del instrumento.
Valor nominal contractual.
Exposición económica.
Margen comprometido.
Pérdida o ganancia no realizada.
Obligaciones contingentes.
Por ejemplo, un futuro puede representar una exposición nominal elevada, aunque su valor contable o margen inicial sea considerablemente menor.
Por tanto, el sistema debe evitar que el patrimonio consolidado se infle por sumar valores nominales de derivados como si fueran activos líquidos adicionales.
14. ANÁLISIS MACROECONÓMICO DEL PATRIMONIO GLOBAL
El skill debe relacionar la composición del patrimonio con el contexto macroeconómico internacional.
Factor	Variables	Impacto potencial
Inflación	IPC, PCE, PPI	Rendimiento real y tasas
Tasas de interés	Bancos centrales y tipos de referencia	Bonos, divisas y renta variable
Curva de rendimientos	Diferenciales entre vencimientos	Renta fija y expectativas económicas
Crecimiento	PIB, PMI y actividad industrial	Acciones y materias primas
Empleo	Salarios y desempleo	Consumo y política monetaria
Liquidez global	Condiciones financieras	Activos de riesgo
Dólar	DXY y tipos de cambio	Commodities y carteras internacionales
Deuda soberana	Emisión y sostenibilidad fiscal	Riesgo de bonos
Geopolítica	Conflictos y sanciones	Energía, metales y mercados
Comercio internacional	Aranceles y flujos comerciales	Empresas y materias primas
Política fiscal	Impuestos y gasto público	Crecimiento y deuda
Innovación tecnológica	IA, semiconductores y automatización	Sectores y empresas
El sistema debe evaluar cómo un cambio macroeconómico puede afectar simultáneamente varias carteras.
15. SIMULACIÓN Y STRESS TESTING GLOBAL
El skill debe realizar pruebas de resistencia sobre el patrimonio consolidado.
Escenario	Variables modificadas	Objetivo
Recesión mundial	Contracción económica	Evaluar exposición cíclica
Inflación elevada	Aumento persistente de precios	Medir pérdida de poder adquisitivo
Subida de tasas	Aumento de tasas de referencia	Evaluar sensibilidad de bonos y acciones
Crisis bancaria	Deterioro de entidades financieras	Evaluar custodia y contraparte
Crisis de liquidez	Caída de profundidad y ampliación de spreads	Medir capacidad de salida
Fortalecimiento del dólar	Apreciación del USD	Evaluar activos internacionales
Debilitamiento del dólar	Depreciación del USD	Medir exposición cambiaria
Caída bursátil	Descenso de índices	Evaluar renta variable
Crisis inmobiliaria	Caída de precios inmobiliarios	Medir exposición inmobiliaria
Crisis cripto	Caída de criptoactivos y fallos de plataformas	Evaluar activos digitales
Shock energético	Variaciones extremas de energía	Evaluar exposición sectorial
Crisis geopolítica	Restricciones comerciales y conflictos	Medir riesgos globales
Desvinculación de stablecoin	Pérdida de paridad	Evaluar riesgo de liquidez y emisor
Incumplimiento de custodio	Congelamiento o pérdida de acceso	Medir concentración operativa
Caída de varios mercados	Correlaciones elevadas y pérdidas simultáneas	Evaluar resiliencia
15.1. Modelos de simulación
Simulación histórica.
Simulación hipotética.
Monte Carlo.
Stress testing.
Reverse stress testing.
Sensibilidad cambiaria.
Sensibilidad a tasas.
Simulación de liquidez.
Simulación de concentración.
Análisis de correlaciones bajo estrés.
El sistema debe producir resultados en términos monetarios y porcentuales, indicando los supuestos utilizados y el grado de incertidumbre.
16. REBALANCEO Y OPTIMIZACIÓN DEL PATRIMONIO GLOBAL
El skill debe evaluar cómo se distribuye el capital entre las diferentes carteras y proponer ajustes estratégicos.
Modelo	Función
Strategic Asset Allocation	Distribución estructural del patrimonio
Tactical Asset Allocation	Ajustes según condiciones de mercado
Risk Parity	Distribución equilibrada del riesgo
Minimum Variance	Reducción de volatilidad bajo restricciones
Mean-Variance Optimization	Evaluación de retorno y riesgo
Risk Budgeting	Asignación de presupuestos de riesgo
Liquidity-Based Allocation	Distribución según necesidades de liquidez
Currency Allocation	Gestión de exposición monetaria
Geographic Allocation	Distribución por países y regiones
Inflation Protection	Evaluación de activos sensibles a inflación
Drawdown Control	Ajustes según pérdidas acumuladas
Portfolio Diversification	Optimización de diversificación
16.1. Reglas de rebalanceo
El sistema podrá proponer ajustes por:
Desviación respecto a la asignación objetivo.
Cambios en las condiciones macroeconómicas.
Concentración excesiva.
Aumento de correlaciones.
Deterioro del rendimiento.
Variación de exposición cambiaria.
Cambios en necesidades de liquidez.
Vencimientos de instrumentos.
Cambios en el perfil de riesgo.
Toda propuesta debe considerar costos de transacción, impuestos aplicables, restricciones de liquidez y consecuencias operativas.
La ejecución debe requerir autorización humana explícita.
17. CONCILIACIÓN Y AUDITORÍA PATRIMONIAL
El sistema debe garantizar que los datos consolidados coincidan con los registros de las instituciones de origen.
Proceso	Función
Conciliación de saldos	Verificar efectivo
Conciliación de posiciones	Verificar cantidades
Conciliación de precios	Comparar valoraciones
Conciliación de operaciones	Verificar compras y ventas
Conciliación de ingresos	Validar dividendos, cupones e intereses
Conciliación de comisiones	Revisar cargos
Conciliación de derivados	Validar posiciones y márgenes
Conciliación de wallets	Verificar activos digitales
Conciliación de pasivos	Verificar obligaciones
Control de duplicados	Evitar doble contabilización
17.1. Registro de auditoría
Cada movimiento o modificación debe conservar:
Fuente de información.
Cuenta de origen.
Identificador de la posición.
Valor anterior.
Valor actualizado.
Fecha y hora.
Responsable o sistema que originó el cambio.
Método de valoración.
Estado de conciliación.
Observaciones.
Evidencia documental cuando esté disponible.
El sistema debe conservar la trazabilidad de los cambios y no sobrescribir información histórica de manera que se pierda la capacidad de reconstruir el patrimonio en una fecha anterior.
18. FUENTES DE DATOS E INTEGRACIONES
El skill debe admitir diferentes mecanismos de adquisición de información.
Fuente	Información integrada
Bancos	Saldos, movimientos y obligaciones
Brokers	Acciones, bonos, ETFs y posiciones
Exchanges	Criptomonedas y derivados
Custodios	Inventario y valoración de activos
Wallets	Saldos y movimientos on-chain
Proveedores financieros	Precios y datos históricos
Administradores de fondos	NAV, participaciones y distribuciones
Plataformas inmobiliarias	Valoraciones y rentas
Gestores patrimoniales	Informes consolidados
APIs financieras	Datos estructurados
Archivos CSV y Excel	Importación de posiciones
Estados de cuenta PDF	Extracción y validación documental
Sistemas contables	Ingresos, gastos y pasivos
18.1. Validación de fuentes
Cada fuente debe contar con:
Identificador.
Institución.
Tipo de conexión.
Fecha de última actualización.
Estado de conexión.
Calidad de datos.
Moneda.
Alcance de información.
Permisos de acceso.
Nivel de confianza.
Las credenciales y permisos deben administrarse de forma segura. El skill no debe solicitar ni almacenar contraseñas bancarias, claves privadas o frases semilla.
19. SISTEMA DE ALERTAS INTELIGENTES
El skill debe detectar anomalías, riesgos y cambios relevantes en el patrimonio global.
Nivel	Condición	Acción recomendada
Informativo	Actualización de saldos	Registrar
Atención	Variación significativa del patrimonio	Analizar origen
Preventivo	Concentración creciente	Evaluar diversificación
Preventivo	Exposición cambiaria elevada	Revisar distribución monetaria
Alto	Deterioro de liquidez	Evaluar disponibilidad
Alto	Aumento de riesgo de contraparte	Revisar intermediarios
Alto	Diferencias de conciliación	Investigar discrepancias
Alto	Exposición indirecta duplicada	Revisar concentración real
Crítico	Riesgo de liquidación de derivados	Priorizar protección de margen
Crítico	Pérdida de acceso a custodio	Activar contingencia
Crítico	Desvinculación de stablecoin	Evaluar exposición y liquidez
Crítico	Pérdida patrimonial extraordinaria	Activar revisión integral
19.1. Alertas patrimoniales
Cada alerta debe incluir:
Cartera afectada.
Activo o instrumento.
Institución de origen.
Indicador detectado.
Valor actual.
Umbral de referencia.
Impacto económico estimado.
Severidad.
Fecha y hora.
Fuente.
Recomendación.
Estado de resolución.
20. MODELOS ANALÍTICOS Y CUANTITATIVOS
El skill debe integrar modelos de análisis que permitan construir una visión patrimonial completa.
Modelo	Aplicación
Global Portfolio Aggregation	Consolidación de posiciones
Asset Identification Model	Identificación y normalización
Duplicate Detection Model	Detección de posiciones repetidas
Currency Conversion Model	Conversión a moneda base
Portfolio Valuation Model	Valoración patrimonial
Look-Through Exposure Model	Análisis de exposiciones indirectas
Global Asset Allocation Model	Distribución de activos
Performance Attribution Model	Descomposición del rendimiento
TWR / MWR Model	Cálculo de rentabilidad
Correlation Matrix Model	Dependencia entre activos
Portfolio Risk Model	Riesgo consolidado
Liquidity Analysis Model	Evaluación de liquidez
Counterparty Risk Model	Riesgo institucional
Currency Risk Model	Exposición cambiaria
Stress Testing Model	Escenarios extremos
Monte Carlo Model	Simulación probabilística
Portfolio Optimization Model	Optimización de asignación
Reconciliation Model	Conciliación de registros
Valuation Confidence Model	Calidad de valoración
Audit Trail Model	Trazabilidad histórica
21. PROTECCIÓN DEL PATRIMONIO Y CONTROLES
El sistema debe establecer controles para evitar errores de consolidación, exposición y gestión.
Control	Objetivo
Control de doble contabilización	Evitar inflar el patrimonio
Control de valoración	Identificar precios obsoletos
Control de moneda	Evitar conversiones incorrectas
Control de liquidez	Diferenciar patrimonio y efectivo disponible
Control de derivados	Separar valor contable y exposición nominal
Control de pasivos	Evitar omitir obligaciones
Control de custodia	Identificar concentración institucional
Control de duplicidad económica	Detectar exposiciones indirectas repetidas
Control de permisos	Limitar acceso a información sensible
Control de auditoría	Mantener trazabilidad
Control de calidad	Validar integridad de datos
Control de ejecución	Evitar movimientos sin autorización
21.1. Principios de protección
1. Ningún activo debe incorporarse sin identificación suficiente.
2. Ninguna posición debe contabilizarse dos veces.
3. Ningún precio estimado debe presentarse como precio ejecutable.
4. Ningún derivado debe sumarse por su valor nominal como si fuera efectivo.
5. Ningún saldo restringido debe clasificarse como liquidez inmediata.
6. Ningún activo ilíquido debe tratarse como efectivo disponible.
7. Ninguna exposición indirecta debe ignorarse cuando exista información de composición.
8. Ninguna modificación patrimonial debe eliminar su historial.
9. Ninguna operación debe ejecutarse sin autorización.
10. Ningún informe debe ocultar incertidumbres o datos faltantes.
22. INTEGRACIÓN CON EL ECOSISTEMA MOOVEX LATAM
El GLOBAL PORTFOLIO CONSOLIDATOR debe funcionar como el centro de consolidación patrimonial del ecosistema de inteligencia financiera.
Sistema / Skill	Relación funcional
DR-STRANGE	Coordinación general y distribución de tareas
EINSTEIN	Razonamiento analítico y cálculos cuantitativos
NEWTON	Infraestructura de procesamiento y orquestación
Spot Portfolio Manager	Integración de carteras spot
Futures Portfolio Manager	Integración de carteras de futuros
Global Market Monitor	Contexto de mercados internacionales
Global Market Report Generator	Informes de mercados
Market Session Analyzer	Análisis de sesiones
Inflation Analysis	Ajuste y análisis de rendimiento real
Yield Curve Analysis	Sensibilidad a tasas y renta fija
Economic Cycle Detection	Análisis del ciclo económico
Institutional Flow Analysis	Seguimiento de flujos institucionales
Hedge Fund Position Analysis	Posicionamiento de grandes fondos
Forex Intelligence	Exposición y riesgo cambiario
Crypto Market Intelligence	Activos digitales y mercados cripto
Gold / Silver / Metals Analysis	Análisis de metales
Stock Market Intelligence	Análisis de renta variable
Risk Intelligence	Riesgo consolidado
Data Intelligence	Calidad y normalización de datos
News Intelligence	Eventos que afectan al patrimonio
Routing & Orchestration Intelligence	Distribución de tareas
MOOVNET	Comunicación e intercambio entre servicios
Memory Intelligence	Contexto histórico y memoria
Audit Intelligence	Registro y trazabilidad
22.1. Jerarquía funcional
El sistema debe establecer una relación clara entre los gestores individuales y el consolidador global:
Nivel	Sistema	Responsabilidad
1	Spot Portfolio Manager	Gestiona posiciones spot
2	Futures Portfolio Manager	Gestiona posiciones de futuros
3	Otros Portfolio Managers	Gestionan sus respectivas clases de activos
4	Global Portfolio Consolidator	Consolida la información de todas las carteras
5	DR-STRANGE	Coordina la inteligencia financiera global
El consolidador no debe reemplazar las funciones operativas de los gestores individuales. Su responsabilidad es integrar, verificar, comparar y analizar los resultados.
23. INDICADORES DE DESEMPEÑO DEL SKILL (KPIs)
KPI	Descripción	Objetivo
Portfolio Coverage	Porcentaje de carteras integradas	Cobertura global
Asset Identification Accuracy	Precisión de identificación	Evitar errores
Consolidation Accuracy	Exactitud de consolidación	Integridad patrimonial
Duplicate Detection Rate	Detección de duplicados	Evitar doble contabilización
Valuation Accuracy	Precisión de valoraciones	Fiabilidad financiera
FX Conversion Accuracy	Exactitud cambiaria	Conversión coherente
Data Freshness	Actualización de información	Vigencia
Reconciliation Accuracy	Coincidencia con fuentes	Integridad
Exposure Accuracy	Precisión de exposiciones	Control económico
Look-Through Coverage	Cobertura de exposiciones indirectas	Visión real
Performance Accuracy	Precisión de rentabilidad	Evaluación
Risk Coverage	Cobertura de riesgos	Protección
Liquidity Classification Accuracy	Precisión de clasificación de liquidez	Disponibilidad
Counterparty Coverage	Cobertura de custodios e intermediarios	Control institucional
Report Generation Time	Tiempo de elaboración	Eficiencia
Audit Traceability	Trazabilidad de modificaciones	Transparencia
Portfolio Data Completeness	Integridad de registros	Calidad
Consolidated Reporting Coverage	Cobertura de informes	Visión global
24. PROTOCOLO OPERATIVO DEL GLOBAL PORTFOLIO CONSOLIDATOR
Fase	Actividad	Resultado esperado
1. Recepción	Recopilar carteras y fuentes	Información inicial
2. Identificación	Reconocer instrumentos y cuentas	Inventario normalizado
3. Clasificación	Agrupar activos y pasivos	Estructura patrimonial
4. Validación	Verificar integridad y consistencia	Datos confiables
5. Eliminación de duplicados	Detectar registros repetidos	Inventario depurado
6. Conversión	Homogeneizar monedas y unidades	Datos comparables
7. Valoración	Calcular valores patrimoniales	Patrimonio global
8. Conciliación	Comparar con fuentes originales	Integridad
9. Consolidación	Unificar carteras y subcarteras	Vista global
10. Exposición	Analizar distribución económica	Mapa de exposición
11. Rendimiento	Calcular TWR, MWR y P&L	Rentabilidad
12. Riesgo	Evaluar riesgos individuales y agregados	Diagnóstico
13. Liquidez	Clasificar disponibilidad	Capacidad financiera
14. Macroanálisis	Incorporar contexto económico	Interpretación
15. Simulación	Evaluar escenarios	Resiliencia
16. Optimización	Proponer ajustes	Mejora estratégica
17. Alertas	Detectar anomalías	Prevención
18. Reportería	Generar informes	Información ejecutiva
19. Auditoría	Registrar resultados y modificaciones	Trazabilidad
25. FORMATOS DE SALIDA E INFORMES
El sistema debe generar reportes ejecutivos, financieros, operativos y analíticos.
Reporte	Contenido
Global Wealth Overview	Visión general del patrimonio
Global Portfolio Report	Consolidación de todas las carteras
Net Worth Report	Activos, pasivos y patrimonio neto
Asset Allocation Report	Distribución por clase de activo
Geographic Exposure Report	Exposición por país y región
Currency Exposure Report	Distribución monetaria
Sector Exposure Report	Concentración sectorial
Counterparty Report	Exposición por institución
Custody Report	Distribución de activos por custodio
Liquidity Report	Disponibilidad y plazos de salida
Performance Report	Rendimiento consolidado
TWR / MWR Report	Rentabilidad ponderada
Risk Exposure Report	Riesgo consolidado
Correlation Report	Relaciones entre activos
Look-Through Report	Exposición indirecta
FX Impact Report	Efecto de variaciones cambiarias
Real Return Report	Rendimiento ajustado por inflación
Stress Testing Report	Escenarios de riesgo
Reconciliation Report	Diferencias entre registros
Valuation Quality Report	Calidad de valoraciones
Global Portfolio Optimization	Propuestas de optimización
Executive Wealth Dashboard	Resumen para dirección
25.1. Estructura del informe global consolidado
Todo informe principal debe incluir:
1. Patrimonio bruto.
2. Pasivos totales.
3. Patrimonio neto.
4. Moneda base.
5. Valoración por cartera.
6. Distribución por clase de activo.
7. Exposición geográfica.
8. Exposición cambiaria.
9. Exposición sectorial.
10. Concentración por emisor.
11. Concentración por custodio.
12. Exposición directa e indirecta.
13. Liquidez disponible.
14. Capital comprometido.
15. Rendimiento acumulado.
16. Rendimiento real.
17. P&L realizado y no realizado.
18. Riesgo consolidado.
19. Correlaciones.
20. Escenarios de estrés.
21. Diferencias de conciliación.
22. Calidad de los datos.
23. Alertas prioritarias.
24. Recomendaciones estratégicas.
26. LIMITACIONES Y CONTROLES DEL SISTEMA
El skill debe reconocer expresamente que la consolidación global depende de la disponibilidad, integridad y calidad de los datos.
Entre sus limitaciones se encuentran:
Diferencias de horarios entre mercados.
Cotizaciones retrasadas.
Fuentes de valoración incompatibles.
Restricciones de acceso a intermediarios.
Reportes con formatos diferentes.
Activos sin mercado líquido.
Inversiones privadas con valoraciones periódicas.
Dificultad para identificar exposiciones indirectas.
Diferencias entre fechas de operación y liquidación.
Tipos de cambio de diferentes momentos.
Restricciones de retiro y transferencia.
Activos bloqueados o comprometidos.
Información incompleta sobre beneficiarios y derechos económicos.
Riesgos jurídicos y regulatorios según jurisdicción.
26.1. Política de integridad
El sistema debe mostrar separadamente:
Datos confirmados.
Datos estimados.
Datos históricos.
Datos retrasados.
Datos no disponibles.
Datos en conflicto.
Datos pendientes de conciliación.
Nunca debe presentar una cifra consolidada como definitiva cuando existan diferencias materiales sin resolver.
27. MATRIZ DE CAPACIDADES DEL GLOBAL PORTFOLIO CONSOLIDATOR
#	Capacidad	Descripción	Nivel esperado
1	Consolidación global	Integración de múltiples carteras	Avanzado
2	Identificación de activos	Normalización de instrumentos	Avanzado
3	Detección de duplicados	Eliminación de doble contabilización	Crítico
4	Conversión monetaria	Homogeneización de divisas	Crítico
5	Valoración patrimonial	Cálculo de patrimonio global	Crítico
6	Consolidación de exposiciones	Análisis de exposición económica	Avanzado
7	Look-Through Analysis	Identificación de exposiciones indirectas	Avanzado
8	Análisis de diversificación	Evaluación de concentración	Avanzado
9	Consolidación de rendimiento	TWR, MWR y P&L	Avanzado
10	Atribución del rendimiento	Explicación de resultados	Avanzado
11	Gestión de riesgo global	Evaluación integral del patrimonio	Crítico
12	Análisis de liquidez	Evaluación de disponibilidad	Crítico
13	Control de contraparte	Supervisión de intermediarios	Avanzado
14	Análisis macroeconómico	Relación entre economía y patrimonio	Avanzado
15	Simulación de escenarios	Stress testing y Monte Carlo	Avanzado
16	Optimización global	Distribución estratégica de capital	Avanzado
17	Conciliación patrimonial	Verificación de registros	Crítico
18	Control de calidad de datos	Detección de inconsistencias	Crítico
19	Reportería ejecutiva	Informes consolidados	Avanzado
20	Auditoría y trazabilidad	Registro histórico de información	Crítico
28. DEFINICIÓN FINAL DEL SKILL
GLOBAL PORTFOLIO CONSOLIDATOR es el sistema especializado de MOOVEX LATAM responsable de integrar, normalizar, valorar, conciliar y analizar múltiples carteras financieras distribuidas entre diferentes mercados, instituciones, custodios, intermediarios, países y monedas.
Su arquitectura permite construir una visión consolidada del patrimonio global, identificar exposiciones directas e indirectas, evaluar concentraciones, calcular rendimiento, medir riesgos, supervisar liquidez y analizar la distribución estratégica del capital.
Su principal diferenciador es la capacidad de reconocer el patrimonio como un sistema financiero interconectado, evitando que las decisiones se tomen con información fragmentada o evaluaciones aisladas de cada cartera.
No sustituye a los gestores especializados: los coordina desde una perspectiva patrimonial superior, convirtiendo sus datos y resultados en una visión única, coherente y auditable.
29. MISIÓN DEL GLOBAL PORTFOLIO CONSOLIDATOR
Transformar múltiples carteras, cuentas, activos y exposiciones financieras dispersas en una visión patrimonial global, consolidada, verificable e inteligente, proporcionando información estratégica para comprender dónde está el capital, cómo está distribuido, cuánto produce, qué riesgos enfrenta y cómo puede protegerse y optimizarse a través de los mercados financieros internacionales.
Principio rector: el patrimonio no debe analizarse por cuentas aisladas, sino como un sistema financiero integral. Una cartera puede parecer diversificada individualmente y, sin embargo, concentrar riesgos cuando se observa junto con las demás. El verdadero control comienza cuando todo el capital puede verse, medirse y comprenderse desde una sola perspectiva.