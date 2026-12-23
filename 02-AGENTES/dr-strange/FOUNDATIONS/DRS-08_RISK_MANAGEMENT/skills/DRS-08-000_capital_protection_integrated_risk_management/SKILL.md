PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO
Sistema especializado de inteligencia financiera, control de exposición, prevención de pérdidas y preservación del capital en mercados globales
FICHA DE IDENTIFICACIÓN DEL SKILL
Campo	Definición
Nombre	PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO
Identificador técnico	capital_protection_integrated_risk_management
Versión	1
Estado	Documento de diseño para implementación
Tipo	Skill especializado
Categoría	Inteligencia financiera y gestión de riesgos
Especialidad	Protección del capital, control de exposición y gestión integral del riesgo
Cobertura	Mercados financieros globales y carteras multiactivo
Cerebro responsable	STRANGER
Supervisión analítica	EINSTEIN
Soporte cuantitativo	NEWTON
Herramientas especializadas	13
Motores funcionales	8
1. PROPÓSITO DEL SKILL
El Skill PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO tiene como propósito preservar el capital, controlar la exposición financiera y reducir la probabilidad de pérdidas severas mediante la evaluación continua de riesgos individuales, agregados, sistémicos, operativos y de ejecución.
Su función no consiste únicamente en calcular cuánto puede perder una posición. Debe evaluar cuánto capital está expuesto, qué factores pueden provocar pérdidas, cómo se relacionan los riesgos entre diferentes activos y posiciones, qué capacidad tiene una cartera para soportar escenarios adversos y qué medidas deben adoptarse para limitar el deterioro patrimonial.
Debe actuar como una estructura de protección transversal para las decisiones financieras, integrando análisis cuantitativo, límites de riesgo, dimensionamiento de posiciones, control de apalancamiento, gestión de pérdidas, monitoreo de drawdown y mecanismos de emergencia.
Su principio fundamental es:
La rentabilidad debe estar subordinada a la supervivencia del capital. Ninguna oportunidad justifica una exposición que comprometa la continuidad financiera del inversionista o de la cartera.
2. OBJETIVOS ESTRATÉGICOS
#	Objetivo	Descripción
1	Preservación del capital	Reducir la probabilidad de pérdidas irreversibles.
2	Evaluación integral del riesgo	Identificar y medir riesgos individuales y agregados.
3	Dimensionamiento de posiciones	Determinar exposiciones compatibles con el riesgo permitido.
4	Control de pérdidas	Establecer límites y mecanismos de protección.
5	Control de apalancamiento	Evitar exposiciones excesivas y vulnerabilidad a liquidaciones.
6	Protección de carteras	Evaluar riesgos consolidados y correlaciones.
7	Gestión de volatilidad	Adaptar la exposición a las condiciones del mercado.
8	Control de liquidez	Evaluar la capacidad de cerrar posiciones sin pérdidas adicionales desproporcionadas.
9	Gestión de contraparte	Identificar riesgos asociados con exchanges, intermediarios y custodios.
10	Control de drawdown	Vigilar el deterioro del capital desde sus máximos.
11	Gestión de escenarios extremos	Evaluar pérdidas potenciales bajo condiciones adversas.
12	Validación de límites	Impedir que las operaciones excedan los parámetros autorizados.
13	Respuesta ante emergencias	Activar protocolos de reducción de riesgo y suspensión operativa.
14	Supervisión continua	Monitorear la exposición antes, durante y después de las operaciones.
15	Disciplina financiera	Aplicar criterios consistentes de riesgo independientemente de las emociones o expectativas de mercado.
3. UNIVERSO DE RIESGOS Y MERCADOS
El Skill debe funcionar con instrumentos de diferentes clases de activos, adaptando sus metodologías a las características de cada mercado.
3.1 Criptoactivos
Bitcoin y Ethereum.
Altcoins de gran, mediana y pequeña capitalización.
Stablecoins.
Tokens DeFi.
Tokens RWA.
Memecoins.
Activos de ecosistemas Layer 1 y Layer 2.
Futuros y contratos perpetuos.
Opciones sobre criptomonedas.
Riesgos principales:
Volatilidad extrema.
Baja profundidad.
Slippage.
Apalancamiento.
Liquidaciones forzadas.
Riesgo de exchange.
Riesgo de custodia.
Riesgo de contratos inteligentes.
Riesgo de desanclaje de stablecoins.
Concentración de posiciones.
Riesgo de manipulación y anomalías de mercado.
3.2 Metales y materias primas
Oro.
Plata.
Platino.
Paladio.
Cobre.
Aluminio.
Níquel.
Petróleo WTI y Brent.
Gas natural.
Productos agrícolas.
Riesgos principales:
Volatilidad de precios.
Riesgo de inventarios y oferta.
Riesgo geopolítico.
Riesgo de vencimiento.
Contango y backwardation.
Riesgo de liquidez.
Riesgo de contratos de futuros.
Riesgo de concentración sectorial.
3.3 Mercados bursátiles
Acciones individuales.
S&P 500.
Nasdaq 100.
Dow Jones.
Russell 2000.
Índices internacionales.
ETF sectoriales.
ETF de materias primas.
ETF de renta fija.
Opciones y futuros sobre índices.
Riesgos principales:
Riesgo de mercado.
Riesgo sectorial.
Riesgo empresarial.
Riesgo de volatilidad.
Riesgo de gaps.
Riesgo de concentración.
Riesgo de liquidez.
Riesgo de correlación.
3.4 Divisas y renta fija
DXY.
EUR/USD.
GBP/USD.
USD/JPY.
USD/MXN.
USD/BRL.
Bonos soberanos.
Bonos corporativos.
Instrumentos de deuda.
Curvas de rendimiento.
Riesgos principales:
Riesgo cambiario.
Riesgo de tasas.
Riesgo de duración.
Riesgo crediticio.
Riesgo de contraparte.
Riesgo de liquidez.
Riesgo de refinanciamiento.
4. ARQUITECTURA FUNCIONAL
El Skill estará organizado en ocho motores especializados que integran las 13 herramientas proporcionadas.
PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO
Skill especializado
MOTOR 01
Evaluación integral del riesgo
MOTOR 02
Dimensionamiento de posiciones
MOTOR 03
Riesgo cuantitativo de cartera
MOTOR 04
Volatilidad, drawdown y liquidez
MOTOR 05
Contraparte y apalancamiento
MOTOR 06
Protección de operaciones
MOTOR 07
Límites y validación
MOTOR 08
Emergencias y cortacircuitos
Motor de supervisión y protección patrimonial
Consolidación de exposición, validación de riesgos y evaluación de medidas protectoras.
Resultados y controles
Diagnósticos, límites, alertas, recomendaciones de protección y protocolos de emergencia.
5. MOTOR 1 — EVALUACIÓN INTEGRAL DEL RIESGO
Objetivo: identificar, clasificar, cuantificar y supervisar los riesgos que afectan a una posición, instrumento, cartera o conjunto de inversiones.
Integra:
Identificador	Función
financial_risk_assessment	Evalúa el riesgo financiero.
5.1 financial_risk_assessment
Debe realizar una evaluación multidimensional del riesgo financiero.
Funciones principales:
Evaluar riesgo de mercado.
Evaluar riesgo de crédito.
Evaluar riesgo de liquidez.
Evaluar riesgo de volatilidad.
Evaluar riesgo de contraparte.
Evaluar riesgo cambiario.
Evaluar riesgo de tasas de interés.
Evaluar riesgo de apalancamiento.
Evaluar riesgo de concentración.
Evaluar riesgo de correlación.
Evaluar riesgo operacional.
Evaluar riesgo tecnológico.
Evaluar riesgo de ejecución.
Identificar riesgos sistémicos.
Consolidar la exposición total.
5.2 Clasificación del riesgo
Categoría	Descripción
Mercado	Pérdidas provocadas por cambios en los precios.
Volatilidad	Variaciones abruptas o elevadas de los precios.
Liquidez	Incapacidad de cerrar posiciones eficientemente.
Crédito	Incumplimiento de obligaciones financieras.
Contraparte	Fallo o insolvencia de intermediarios y plataformas.
Apalancamiento	Exposición amplificada mediante capital prestado o margen.
Concentración	Dependencia excesiva de un activo, sector o contraparte.
Correlación	Riesgos compartidos entre diferentes posiciones.
Operacional	Errores humanos, procesos o fallos de infraestructura.
Tecnológico	Fallos de sistemas, APIs, conectividad o ejecución.
Sistémico	Eventos que afectan simultáneamente múltiples mercados.
5.3 Matriz de evaluación
Cada riesgo debe evaluarse mediante:
Probabilidad.
Severidad.
Exposición.
Velocidad de materialización.
Capacidad de mitigación.
Impacto patrimonial.
Riesgo residual.
La evaluación debe diferenciar entre riesgo inherente y riesgo residual después de aplicar controles.
Resultado del motor: diagnóstico integral del perfil de riesgo y clasificación de vulnerabilidades.
6. MOTOR 2 — DIMENSIONAMIENTO Y ASIGNACIÓN DE POSICIONES
Objetivo: determinar cuánto capital puede exponerse a una operación sin superar los límites de riesgo establecidos.
Integra:
Identificador	Función
trade_position_sizing	Calcula el tamaño de una posición.
6.1 trade_position_sizing
Debe calcular el tamaño de las posiciones considerando el capital disponible, distancia al stop loss, volatilidad, liquidez y exposición agregada.
Funciones:
Calcular tamaño de posición.
Determinar capital asignado.
Calcular pérdida potencial.
Incorporar comisiones.
Considerar slippage.
Ajustar exposición por volatilidad.
Ajustar tamaño por liquidez.
Evaluar apalancamiento.
Considerar correlaciones.
Aplicar límites por activo.
Aplicar límites por sector.
Evaluar exposición simultánea.
Comparar diferentes niveles de riesgo.
6.2 Cálculo básico
\[ R_{\$}=Capital\times Riesgo_{\%} \]
\[ Tamaño_{\text{posición}}= \frac{R_{\$}}{|Precio_{\text{entrada}}-Precio_{\text{stop}}|} \]
Para una posición lineal expresada en unidades del activo, esta fórmula debe ajustarse por valor contractual, multiplicador, moneda de cotización y características del instrumento.
6.3 Ejemplo de cálculo
Simulación ilustrativa de dimensionamiento
Parámetro	Valor
Capital	$10,000
Riesgo permitido	1%
Pérdida máxima prevista	$100
Precio de entrada	$100
Stop Loss	$95
Distancia al stop	$5
Tamaño de posición	20 unidades
Exposición nominal	$2,000
$100
Pérdida prevista al alcanzar el stop, antes de costos adicionales.
6.4 Modelos de dimensionamiento
Debe soportar:
Fixed Fractional Position Sizing.
Volatility-Based Position Sizing.
ATR-Based Position Sizing.
Risk Parity.
Fractional Kelly, únicamente con estimaciones robustas.
Maximum Risk per Trade.
Maximum Exposure per Asset.
Portfolio-Based Position Sizing.
El modelo Kelly no debe utilizarse de manera automática: requiere estimaciones fiables de probabilidad y relación entre ganancias y pérdidas. En caso de incertidumbre, debe priorizar modelos conservadores.
Resultado del motor: tamaño de posición compatible con el presupuesto de riesgo.
7. MOTOR 3 — RIESGO CUANTITATIVO DE CARTERA
Objetivo: estimar las pérdidas potenciales de una cartera bajo diferentes escenarios de mercado, incluyendo condiciones normales y extremas.
Integra:
Identificador	Función
portfolio_var_analysis	Calcula el VaR de una cartera.
expected_shortfall_analysis	Calcula la pérdida esperada en la cola de distribución.
7.1 portfolio_var_analysis
Calcula el Value at Risk (VaR).
Debe estimar una pérdida potencial máxima para un horizonte temporal y nivel de confianza determinados, bajo la metodología seleccionada.
Funciones:
Calcular VaR de posiciones individuales.
Calcular VaR consolidado.
Medir riesgo por activo.
Medir riesgo por sector.
Analizar correlaciones.
Evaluar contribución marginal al riesgo.
Comparar diferentes horizontes.
Comparar niveles de confianza.
Realizar análisis histórico.
Aplicar simulación paramétrica.
Aplicar simulación Monte Carlo.
Ejemplo conceptual:
Un VaR diario de $500 al 95 % significa que, bajo el modelo y los supuestos empleados, se estima una pérdida superior a $500 en aproximadamente el 5 % de los días.
No significa que la pérdida máxima esté limitada a $500.
7.2 expected_shortfall_analysis
Calcula Expected Shortfall (ES), también conocido como Conditional VaR.
Mide la pérdida promedio esperada cuando las pérdidas superan el umbral del VaR.
Funciones:
Calcular pérdidas promedio de cola.
Evaluar escenarios extremos.
Comparar VaR y ES.
Medir riesgo de eventos poco frecuentes.
Evaluar colas asimétricas.
Analizar distribuciones no normales.
Comparar exposición de carteras.
Identificar posiciones que aumentan las pérdidas extremas.
7.3 Comparación
Métrica	Qué mide
VaR	Umbral de pérdida asociado a un nivel de confianza.
Expected Shortfall	Pérdida media condicionada a superar ese umbral.
7.4 Metodologías
VaR histórico.
VaR paramétrico.
VaR Monte Carlo.
Expected Shortfall histórico.
Expected Shortfall por simulación.
Modelos de volatilidad condicional.
Modelos de correlación dinámica.
Resultado del motor: medición cuantitativa del riesgo agregado y exposición a pérdidas extremas.
8. MOTOR 4 — VOLATILIDAD, DRAWDOWN Y RIESGO DE LIQUIDEZ
Objetivo: evaluar la vulnerabilidad de posiciones y carteras ante cambios de volatilidad, deterioro patrimonial y condiciones desfavorables de liquidez.
Integra:
Identificador	Función
drawdown_monitor	Monitorea caídas desde máximos.
volatility_risk_analyzer	Analiza el riesgo de volatilidad.
liquidity_risk_monitor	Monitorea el riesgo de liquidez.
8.1 drawdown_monitor
Monitorea la disminución del valor de una posición o cartera desde su máximo histórico o máximo del período seleccionado.
\[ Drawdown=\frac{Valor_{\text{actual}}-Máximo_{\text{histórico}}}{Máximo_{\text{histórico}}}\times100 \]
Funciones:
Medir drawdown actual.
Identificar drawdown máximo.
Calcular duración de caídas.
Medir tiempo de recuperación.
Detectar deterioro acelerado.
Comparar drawdown por activo.
Medir drawdown consolidado.
Activar alertas por umbrales.
Evaluar riesgo de ruina.
Analizar secuencias de pérdidas.
8.2 Escalamiento de drawdown
Drawdown	Estado propuesto	Respuesta
0–3 %	Normal	Supervisión ordinaria.
Más de 3–5 %	Precaución	Revisar exposición.
Más de 5–8 %	Elevado	Reducir riesgo y reevaluar posiciones.
Más de 8–12 %	Crítico	Restringir nuevas exposiciones.
Más de 12 %	Emergencia	Activar revisión extraordinaria y protocolo de protección.
Estos umbrales son configurables y deben establecerse según el mandato de la cartera, tolerancia al riesgo y estrategia. No son límites universales.
8.3 volatility_risk_analyzer
Analiza el impacto de la volatilidad en la exposición financiera.
Funciones:
Calcular volatilidad histórica.
Medir volatilidad realizada.
Analizar volatilidad implícita cuando esté disponible.
Comparar volatilidad entre activos.
Detectar cambios de régimen.
Medir volatilidad intradía.
Calcular ATR.
Evaluar gaps.
Ajustar tamaño de posiciones.
Estimar pérdidas bajo escenarios de volatilidad elevada.
Debe considerar:
Desviación estándar.
Volatilidad anualizada.
Volatilidad móvil.
ATR.
Volatilidad implícita.
VIX y otros índices aplicables.
Modelos GARCH cuando corresponda.
8.4 liquidity_risk_monitor
Evalúa la posibilidad de no poder cerrar una posición al precio esperado.
Funciones:
Medir profundidad disponible.
Monitorear spreads.
Estimar slippage.
Detectar deterioro de liquidez.
Medir volumen negociado.
Evaluar concentración de órdenes.
Estimar tiempo de liquidación de posiciones.
Comparar liquidez entre plataformas.
Detectar mercados discontinuos.
Evaluar riesgo de cierre forzado.
Resultado del motor: supervisión del deterioro patrimonial, exposición a volatilidad y capacidad real de salida.
9. MOTOR 5 — RIESGO DE CONTRAPARTE Y CONTROL DEL APALANCAMIENTO
Objetivo: evaluar la solvencia y confiabilidad de las contrapartes, y controlar el nivel de exposición generado mediante apalancamiento.
Integra:
Identificador	Función
counterparty_risk_assessment	Evalúa el riesgo de contraparte.
leverage_control	Controla el apalancamiento.
9.1 counterparty_risk_assessment
Evalúa los riesgos asociados con intermediarios, exchanges, custodios, entidades financieras y proveedores de servicios.
Funciones:
Analizar concentración de fondos.
Evaluar exposición por exchange.
Evaluar exposición por custodio.
Identificar riesgos de insolvencia.
Analizar historial de incidentes.
Examinar políticas de custodia disponibles.
Evaluar segregación de activos cuando la información exista.
Revisar límites de retiro y restricciones.
Evaluar riesgos regulatorios.
Identificar dependencias operativas.
Analizar exposición a stablecoins y emisores.
Medir concentración de contraparte.
9.2 Matriz de contraparte
Factor	Evaluación
Solvencia	Capacidad financiera de la entidad.
Custodia	Protección de activos.
Transparencia	Calidad de información disponible.
Seguridad	Controles técnicos y operativos.
Liquidez	Capacidad de atender obligaciones.
Concentración	Dependencia de una contraparte.
Regulación	Marco jurídico y supervisión.
Historial	Incidentes, interrupciones y antecedentes.
La ausencia de información pública no debe interpretarse como evidencia de seguridad.
9.3 leverage_control
Controla la exposición apalancada de las posiciones.
Funciones:
Calcular apalancamiento efectivo.
Medir exposición nominal.
Controlar margen utilizado.
Monitorear margen disponible.
Estimar distancia a liquidación.
Identificar exposición excesiva.
Limitar apalancamiento por activo.
Limitar apalancamiento por cartera.
Evaluar margen cruzado y aislado.
Simular escenarios de liquidación.
Detectar concentración de riesgo apalancado.
\[ Apalancamiento=\frac{Exposición\ nominal}{Capital\ propio} \]
El apalancamiento debe evaluarse considerando la volatilidad del activo, la liquidez, la distancia al stop y el riesgo agregado.
Regla central: un nivel de apalancamiento técnicamente permitido por una plataforma no necesariamente es financieramente aceptable.
Resultado del motor: control de riesgos asociados a terceros y exposición apalancada.
10. MOTOR 6 — PROTECCIÓN Y GESTIÓN DE OPERACIONES
Objetivo: establecer y supervisar los mecanismos de protección de cada operación desde su planificación hasta su cierre.
Integra:
Identificador	Función
stop_loss_manager	Gestiona límites de pérdida.
take_profit_manager	Gestiona la toma de ganancias.
10.1 stop_loss_manager
Administra las condiciones de pérdida máxima aceptable por operación.
Funciones:
Calcular Stop Loss.
Validar ubicación del stop.
Medir riesgo monetario.
Calcular relación riesgo-beneficio.
Evaluar stops por volatilidad.
Evaluar stops estructurales.
Considerar ATR.
Detectar stops demasiado ajustados.
Identificar niveles de invalidación.
Monitorear riesgo residual.
Evaluar cambios en las condiciones de mercado.
Tipos de Stop Loss:
Stop Loss fijo.
Stop Loss porcentual.
Stop Loss técnico.
Stop Loss basado en ATR.
Trailing Stop.
Stop Loss temporal.
Stop Loss por volatilidad.
Stop Loss por invalidación de hipótesis.
10.2 take_profit_manager
Gestiona los objetivos de realización de ganancias.
Funciones:
Definir objetivos de salida.
Calcular niveles de Take Profit.
Gestionar objetivos parciales.
Evaluar relación riesgo-beneficio.
Implementar trailing take profit cuando sea compatible.
Evaluar salidas por deterioro de estructura.
Medir ganancias realizadas y no realizadas.
Evaluar cambios en la relación riesgo-beneficio.
Supervisar el riesgo de devolver ganancias acumuladas.
10.3 Relación riesgo-beneficio
\[ R:R=\frac{Ganancia\ potencial}{Pérdida\ potencial} \]
El Skill debe validar el R:R frente a los requisitos de cada estrategia. No debe imponer una proporción única a todas las operaciones.
10.4 Protocolo de protección
Antes de aprobar una posición, debe verificar:
1. Capital disponible.
2. Riesgo máximo permitido.
3. Tamaño de posición.
4. Stop Loss.
5. Objetivo de ganancias.
6. Relación riesgo-beneficio.
7. Apalancamiento.
8. Liquidez.
9. Slippage.
10. Exposición consolidada.
11. Riesgo de contraparte.
12. Condiciones de invalidación.
Resultado del motor: estructura de protección individual para cada operación.
11. MOTOR 7 — LÍMITES, VALIDACIÓN Y GOBERNANZA DEL RIESGO
Objetivo: verificar que las operaciones, posiciones y carteras respeten los límites financieros definidos.
Integra:
Identificador	Función
risk_limit_validator	Valida límites de riesgo.
11.1 risk_limit_validator
Debe validar todas las condiciones de exposición antes de permitir una operación o modificación de posición.
Funciones:
Validar riesgo por operación.
Validar riesgo diario.
Validar riesgo semanal.
Validar riesgo mensual.
Validar exposición total.
Validar concentración por activo.
Validar exposición sectorial.
Validar apalancamiento.
Validar drawdown.
Validar riesgo de contraparte.
Validar disponibilidad de margen.
Validar pérdida potencial de cartera.
Verificar cumplimiento de políticas.
11.2 Matriz de límites
Límite	Función
Riesgo por operación	Restringe la pérdida prevista individual.
Riesgo diario	Controla pérdidas acumuladas durante una sesión.
Riesgo semanal	Limita deterioro en períodos semanales.
Riesgo mensual	Supervisa pérdidas del período.
Exposición por activo	Evita concentración excesiva.
Exposición por sector	Limita dependencia sectorial.
Apalancamiento	Restringe exposición nominal.
Drawdown	Activa controles ante deterioro patrimonial.
Contraparte	Limita concentración en intermediarios.
Liquidez	Impide exposiciones incompatibles con la capacidad de salida.
11.3 Estados de validación
Estado	Significado
APROBADO	Cumple todos los límites aplicables.
APROBADO CON RESTRICCIONES	Puede proceder únicamente con condiciones adicionales.
REQUIERE AJUSTE	Debe reducir exposición o modificar parámetros.
RECHAZADO	Incumple uno o más límites obligatorios.
BLOQUEADO	Existe un riesgo crítico o falta información esencial.
Resultado del motor: autorización analítica o rechazo de operaciones según políticas de riesgo.
12. MOTOR 8 — CORTACIRCUITOS Y RESPUESTA ANTE EMERGENCIAS
Objetivo: activar medidas de protección extraordinarias cuando se detecten condiciones que amenacen la integridad del capital, la cartera o la continuidad operativa.
Integra:
Identificador	Función
circuit_breaker_manager	Gestiona cortacircuitos de riesgo.
emergency_kill_switch	Prevé una parada de emergencia.
12.1 circuit_breaker_manager
Gestiona mecanismos automáticos o supervisados de suspensión temporal de actividad.
Funciones:
Detectar pérdidas fuera de límites.
Identificar volatilidad extrema.
Detectar anomalías de mercado.
Detectar deterioro grave de liquidez.
Identificar problemas de ejecución.
Detectar discrepancias críticas de precios.
Supervisar exposición excesiva.
Suspender nuevas operaciones.
Activar períodos de enfriamiento.
Solicitar reevaluación antes de reanudar actividad.
12.2 Tipos de cortacircuitos
Tipo	Condición
Financiero	Pérdida acumulada superior al límite.
Patrimonial	Drawdown crítico.
Volatilidad	Volatilidad extraordinaria.
Liquidez	Profundidad insuficiente o spreads anormales.
Apalancamiento	Exposición superior al máximo autorizado.
Ejecución	Fallos o deslizamientos excesivos.
Contraparte	Incidente o interrupción de una plataforma.
Datos	Fuentes desactualizadas o inconsistentes.
Operacional	Fallos en los sistemas de ejecución o supervisión.
12.3 emergency_kill_switch
Es el mecanismo de máxima protección.
Funciones:
Suspender nuevas órdenes.
Bloquear nuevas posiciones.
Detener estrategias automatizadas cuando corresponda.
Solicitar cancelación de órdenes pendientes.
Notificar incidentes críticos.
Activar protocolos de contingencia.
Solicitar revisión de posiciones abiertas.
Registrar el evento.
Exigir autorización para reanudar operaciones.
12.4 Niveles de emergencia
Nivel 0 — Normal
Operación normal
Supervisión continua sin restricciones extraordinarias.
Nivel 1 — Advertencia
Precaución
Se detectan condiciones que requieren vigilancia reforzada.
Nivel 2 — Restricción
Riesgo elevado
Se restringen nuevas exposiciones y se revisan posiciones existentes.
Nivel 3 — Suspensión
Crítico
Se suspenden las nuevas operaciones y se activa el protocolo de contingencia.
Nivel 4 — Emergencia
Kill switch
Se activa la parada de emergencia y se requiere autorización para reanudar.
Regla de seguridad: activar un kill switch no significa liquidar indiscriminadamente todas las posiciones. La cancelación de órdenes, reducción de posiciones y cierre de exposiciones deben seguir procedimientos definidos que consideren liquidez, riesgo de ejecución, permisos y condiciones de mercado.
El Skill no debe afirmar que ha ejecutado una acción externa si únicamente ha generado una instrucción o alerta. La ejecución real requiere una integración autorizada con la plataforma correspondiente.
13. MOTOR DE RIESGO MACROECONÓMICO Y SISTÉMICO
El análisis de riesgo no debe limitarse a posiciones individuales. Debe evaluar las condiciones económicas y financieras que pueden afectar simultáneamente a diferentes activos.
13.1 Variables macroeconómicas
Tasas de interés.
Inflación.
Política monetaria.
Curvas de rendimiento.
Liquidez global.
Endeudamiento.
Crédito.
Dólar estadounidense.
Riesgos geopolíticos.
Crecimiento económico.
Condiciones de financiamiento.
13.2 Riesgos intermercado
Mercado	Riesgo que debe evaluar
S&P 500	Riesgo de mercado y concentración bursátil.
Nasdaq 100	Exposición a crecimiento y tecnología.
DXY	Riesgo cambiario y presión financiera.
Oro	Volatilidad y sensibilidad a tasas reales.
Plata	Volatilidad y exposición industrial.
Petróleo	Riesgo de oferta, demanda y geopolítica.
Bonos	Riesgo de duración y tasas.
Bitcoin	Volatilidad, liquidez y apalancamiento.
Divisas emergentes	Riesgo cambiario y de liquidez.
13.3 Correlación y concentración
Debe detectar situaciones en las que una cartera aparentemente diversificada esté expuesta al mismo factor de riesgo.
Ejemplos:
BTC y acciones tecnológicas.
Oro y dólar.
Petróleo y divisas de países exportadores.
Bonos y acciones sensibles a tasas.
Altcoins y Bitcoin.
Debe evaluar:
Correlación histórica.
Correlación móvil.
Correlación en períodos de estrés.
Exposición a factores comunes.
Concentración sectorial.
Concentración geográfica.
Concentración por divisa.
Dependencia de una sola contraparte.
14. MOTOR DE STRESS TESTING Y SIMULACIÓN DE ESCENARIOS
Debe simular el impacto de eventos adversos sobre posiciones y carteras.
14.1 Escenarios
Escenario	Variables de estrés
Caída general de mercados	Descenso simultáneo de activos de riesgo.
Shock de volatilidad	Aumento extraordinario de volatilidad.
Crisis de liquidez	Reducción de profundidad y ampliación de spreads.
Shock de tasas	Cambios bruscos en rendimientos.
Fortalecimiento del dólar	Presión sobre activos sensibles al dólar.
Crisis de contraparte	Restricciones o insolvencia de intermediarios.
Liquidaciones masivas	Cascadas de liquidación en derivados.
Evento geopolítico	Disrupciones de oferta, demanda y comercio.
Desanclaje de stablecoins	Pérdida de paridad de activos estables.
Correlación extrema	Aumento simultáneo de correlaciones entre posiciones.
14.2 Simulaciones
Escenarios históricos.
Escenarios hipotéticos.
Monte Carlo.
Sensibilidad por activo.
Sensibilidad por factor.
Shock de volatilidad.
Shock de liquidez.
Shock de correlación.
Escenarios combinados.
14.3 Resultados esperados
Cada simulación debe mostrar:
Pérdida monetaria estimada.
Pérdida porcentual.
Activos más vulnerables.
Contribución individual al deterioro.
Riesgo agregado.
Liquidez disponible.
Necesidad de margen.
Riesgo de liquidación.
Tiempo estimado de recuperación, si puede modelarse.
Medidas de mitigación posibles.
15. MODELO DE PUNTUACIÓN DEL RIESGO
El Skill debe generar una evaluación consolidada entre 0 y 100, donde una puntuación más alta representa mayor riesgo.
15.1 Matriz de ponderación inicial
Factor	Peso
Riesgo de mercado	15%
Volatilidad	10%
Riesgo de liquidez	15%
Riesgo de cartera y concentración	15%
Riesgo de apalancamiento	10%
Riesgo de contraparte	10%
Drawdown y deterioro patrimonial	10%
Riesgo de ejecución	5%
Riesgo macroeconómico y sistémico	5%
Riesgo operacional y tecnológico	5%
Total	100%
15.2 Fórmula
\[ RiskScore=\sum_{i=1}^{n}(R_i\times W_i) \]
Donde:
\(R_i\): puntuación normalizada de cada categoría.
\(W_i\): peso de la categoría.
\(RiskScore\): nivel de riesgo consolidado.
15.3 Clasificación
Puntuación	Clasificación	Interpretación
0–19	Muy bajo	Exposición controlada según parámetros.
20–39	Bajo	Riesgo relativamente contenido.
40–59	Moderado	Requiere supervisión y controles.
60–74	Alto	Requiere medidas correctivas.
75–89	Muy alto	Exposición potencialmente peligrosa.
90–100	Crítico	Activación de protocolos extraordinarios.
La puntuación consolidada no debe sustituir los límites obligatorios. Un riesgo crítico de contraparte o una infracción de apalancamiento puede bloquear una operación aunque la puntuación general sea moderada.
16. PROTOCOLO DE EVALUACIÓN ANTES DE UNA OPERACIÓN
Toda operación deberá someterse a un proceso de evaluación previa.
Paso	Validación
1	Identificación del activo y mercado.
2	Evaluación del contexto y volatilidad.
3	Evaluación de liquidez y ejecución.
4	Determinación del capital disponible.
5	Definición del presupuesto de riesgo.
6	Cálculo del tamaño de posición.
7	Definición del Stop Loss.
8	Definición del Take Profit.
9	Validación del R:R.
10	Evaluación del apalancamiento.
11	Evaluación de contraparte.
12	Consolidación del riesgo de cartera.
13	Validación de límites.
14	Aprobación, restricción o rechazo.
Ninguna operación debe considerarse aprobada si no existe un presupuesto de riesgo definido y una condición de invalidación identificable.
17. PROTOCOLO DE MONITOREO DURANTE LA OPERACIÓN
Una vez abierta una posición, el Skill debe supervisar continuamente las variables relevantes.
Pérdida y ganancia no realizadas.
Distancia al Stop Loss.
Distancia al Take Profit.
Variación de volatilidad.
Cambios de liquidez.
Slippage potencial.
Cambios de apalancamiento.
Margen disponible.
Riesgo de liquidación.
Drawdown de cartera.
Cambios de correlación.
Riesgo de contraparte.
Cambios en las condiciones de mercado.
Debe identificar cuándo la tesis original de la operación deja de ser válida, aunque el Stop Loss todavía no haya sido alcanzado.
18. PROTOCOLO DE PROTECCIÓN DE CARTERA
El Skill debe evaluar las posiciones individuales y su efecto conjunto.
18.1 Dimensiones de evaluación
Capital total.
Capital disponible.
Capital comprometido.
Exposición nominal.
Riesgo por posición.
Riesgo agregado.
VaR.
Expected Shortfall.
Drawdown.
Correlación.
Concentración.
Liquidez.
Apalancamiento.
Contraparte.
18.2 Reglas de cartera
1. Evitar concentraciones excesivas.
2. Limitar la exposición a activos altamente correlacionados.
3. Considerar el riesgo conjunto de posiciones abiertas.
4. Evaluar la pérdida potencial en escenarios extremos.
5. Controlar la exposición por exchange y custodio.
6. Mantener una reserva de liquidez acorde con el mandato.
7. Ajustar exposición a las condiciones del mercado.
8. Evitar aumentar posiciones perdedoras sin un análisis de riesgo actualizado.
9. No aumentar el apalancamiento para recuperar pérdidas.
10. Revisar los límites después de cambios importantes en el capital.
19. INTEGRACIÓN CON LA ARQUITECTURA DE MOOVEX LATAM
El Skill debe operar como una capacidad especializada de protección financiera, integrada con la arquitectura de cerebros existente.
19.1 Responsabilidades de los cerebros
Cerebro	Responsabilidades
STRANGER	Coordina el sistema de protección, integra evaluaciones y formula conclusiones estratégicas.
EINSTEIN	Supervisa consistencia, valida hipótesis, examina riesgos y contrasta resultados.
NEWTON	Realiza cálculos cuantitativos, VaR, ES, simulaciones, dimensionamiento y modelos estadísticos.
19.2 Relación con otros Skills especializados
El Skill debe intercambiar información con otras especialidades financieras cuando estén disponibles.
Especialidad relacionada	Información relevante
Análisis de liquidez, flujos de capital y estructura de mercado	Profundidad, liquidez, flujos, spreads y condiciones de ejecución.
Inteligencia financiera global	Contexto financiero y condiciones de mercado.
Análisis macroeconómico	Tasas, inflación, liquidez y riesgos sistémicos.
Análisis de carteras	Exposición, correlaciones y distribución de activos.
Estrategias de trading	Entradas, salidas, stops y objetivos.
Backtesting	Desempeño histórico y comportamiento del riesgo.
Optimización de estrategias	Ajuste de parámetros y control de exposición.
La disponibilidad de estas integraciones dependerá de la implementación y de las interfaces existentes.
19.3 Jerarquía de protección
El control de riesgo debe tener prioridad sobre la generación de oportunidades y la ejecución de estrategias.
Una estrategia que genere una señal favorable no debe superar una restricción obligatoria de riesgo.
20. ENTRADAS Y SALIDAS ESTRUCTURADAS
20.1 Entradas
Campo	Descripción
portfolio_id	Identificador de cartera.
asset	Activo evaluado.
asset_class	Clase de activo.
market	Mercado.
capital_total	Capital total disponible.
capital_available	Capital libre.
current_exposure	Exposición actual.
entry_price	Precio de entrada.
current_price	Precio actual.
stop_loss	Nivel de pérdida máxima previsto.
take_profit	Objetivo de ganancias.
leverage	Nivel de apalancamiento.
margin_used	Margen utilizado.
volatility_data	Información de volatilidad.
liquidity_data	Información de liquidez.
correlation_data	Datos de correlación.
counterparty_data	Información de contraparte.
risk_limits	Límites de riesgo autorizados.
market_scenarios	Escenarios de estrés.
20.2 Salida estructurada
{
  "skill": "capital_protection_integrated_risk_management",
  "version": "1.0",
  "portfolio": {
    "capital_total": null,
    "capital_available": null,
    "current_exposure": null,
    "drawdown": null
  },
  "risk_assessment": {
    "market_risk": null,
    "volatility_risk": null,
    "liquidity_risk": null,
    "counterparty_risk": null,
    "leverage_risk": null,
    "concentration_risk": null,
    "operational_risk": null,
    "systemic_risk": null
  },
  "position_sizing": {
    "risk_budget": null,
    "position_size": null,
    "nominal_exposure": null,
    "estimated_loss": null
  },
  "portfolio_risk": {
    "var": null,
    "expected_shortfall": null,
    "confidence_level": null,
    "time_horizon": null
  },
  "protection": {
    "stop_loss": null,
    "take_profit": null,
    "risk_reward_ratio": null,
    "leverage_status": null
  },
  "risk_controls": {
    "limits_validated": false,
    "violations": [],
    "circuit_breaker_status": "normal",
    "emergency_status": "inactive"
  },
  "assessment": {
    "risk_score": null,
    "risk_level": "unclassified",
    "decision": "requires_evaluation"
  },
  "recommendations": [],
  "invalidation_conditions": [],
  "data_quality": {
    "status": "unverified",
    "missing_fields": [],
    "limitations": []
  }
}
Los valores nulos indican que el dato debe calcularse o recibirse. El Skill nunca debe inventar datos de capital, exposición, límites o pérdidas.
21. INDICADORES DE RENDIMIENTO Y VALIDACIÓN
Indicador	Objetivo
Precisión de VaR	Medir correspondencia entre pérdidas estimadas y observadas.
Precisión de Expected Shortfall	Evaluar estimaciones de pérdidas extremas.
Error de dimensionamiento	Medir desviación entre riesgo previsto y realizado.
Control de drawdown	Evaluar capacidad de detectar deterioro patrimonial.
Detección de riesgo de liquidez	Medir identificación temprana de condiciones adversas.
Detección de exceso de apalancamiento	Evaluar prevención de exposición excesiva.
Validación de límites	Medir cumplimiento de políticas.
Falsos positivos	Identificar bloqueos innecesarios.
Falsos negativos	Detectar riesgos no identificados.
Tiempo de respuesta	Medir velocidad de detección y alerta.
Disponibilidad	Evaluar continuidad de supervisión.
Calidad de escenarios	Medir utilidad de las simulaciones de estrés.
21.1 Pruebas obligatorias
Backtesting de VaR.
Validación de Expected Shortfall.
Pruebas de cobertura.
Simulaciones Monte Carlo.
Stress testing.
Pruebas de límites.
Simulación de drawdown.
Pruebas de apalancamiento.
Simulación de baja liquidez.
Pruebas de contraparte.
Simulación de fallos de ejecución.
Pruebas del circuito de emergencia.
Pruebas de recuperación operativa.
22. MATRIZ GENERAL DE LAS 13 HERRAMIENTAS ESPECIALIZADAS
#	Identificador técnico	Función
1	financial_risk_assessment	Evalúa el riesgo financiero.
2	trade_position_sizing	Calcula el tamaño de una posición.
3	portfolio_var_analysis	Calcula el VaR de una cartera.
4	expected_shortfall_analysis	Calcula la pérdida esperada en la cola de distribución.
5	drawdown_monitor	Monitorea caídas desde máximos.
6	volatility_risk_analyzer	Analiza el riesgo de volatilidad.
7	liquidity_risk_monitor	Monitorea el riesgo de liquidez.
8	counterparty_risk_assessment	Evalúa el riesgo de contraparte.
9	leverage_control	Controla el apalancamiento.
10	stop_loss_manager	Gestiona límites de pérdida.
11	take_profit_manager	Gestiona la toma de ganancias.
12	risk_limit_validator	Valida límites de riesgo.
13	circuit_breaker_manager	Gestiona cortacircuitos de riesgo.
14	emergency_kill_switch	Prevé una parada de emergencia.
Resumen de arquitectura
13
Herramientas especializadas
8
Motores funcionales
Diseño funcional propuesto. La implementación y conexión de las herramientas requiere desarrollo y validación técnica.
23. REGLAS Y LIMITACIONES FUNDAMENTALES
1. La protección del capital tiene prioridad sobre la rentabilidad potencial.
2. Ninguna operación debe exceder el presupuesto de riesgo autorizado.
3. El tamaño de posición debe calcularse antes de abrir una operación.
4. El apalancamiento debe evaluarse sobre la exposición nominal, no únicamente sobre el margen.
5. El VaR nunca debe presentarse como pérdida máxima garantizada.
6. Expected Shortfall debe utilizarse para complementar el análisis de pérdidas extremas.
7. Las correlaciones históricas pueden cambiar durante períodos de crisis.
8. Los stops no garantizan ejecución al precio establecido durante gaps o condiciones de baja liquidez.
9. El riesgo de contraparte debe analizarse aunque una plataforma tenga elevada actividad.
10. El riesgo de liquidez debe considerar la profundidad efectiva y el impacto de mercado.
11. Los límites de riesgo deben estar definidos y ser verificables.
12. Los umbrales deben adaptarse al perfil de la cartera.
13. No se deben aumentar posiciones automáticamente para recuperar pérdidas.
14. No se debe incrementar el apalancamiento por motivos emocionales o de recuperación.
15. Los mecanismos de emergencia deben contar con procedimientos de autorización y auditoría.
16. La falta de datos críticos debe producir un estado de incertidumbre o bloqueo.
17. Las estimaciones deben diferenciarse de los valores observados.
18. Las operaciones de cierre deben considerar el riesgo de ejecución.
19. La reanudación después de una emergencia debe exigir validación.
20. Toda acción de control debe generar un registro verificable.
24. DEFINICIÓN FINAL DEL SKILL
PROTECCIÓN DEL CAPITAL Y GESTIÓN INTEGRAL DEL RIESGO es un Skill especializado de inteligencia financiera cuyo propósito es preservar el patrimonio mediante la identificación, medición, control y mitigación de los riesgos que afectan a posiciones individuales y carteras consolidadas en los mercados financieros globales.
Su arquitectura integra 13 herramientas especializadas organizadas en ocho motores funcionales, que permiten evaluar riesgos financieros, dimensionar posiciones, calcular VaR y Expected Shortfall, monitorear drawdowns, analizar volatilidad y liquidez, controlar apalancamiento, evaluar contrapartes, administrar Stop Loss y Take Profit, validar límites y activar mecanismos de protección ante emergencias.
Su función es establecer una disciplina integral de protección patrimonial que acompañe todo el ciclo de inversión: antes de asumir riesgo, durante la exposición y después de cada operación.
25. PRINCIPIO RECTOR
«El capital que se conserva permite seguir invirtiendo; el capital que se arriesga sin control puede eliminar todas las oportunidades futuras».
26. MISIÓN
Desarrollar inteligencia especializada para la protección del capital mediante modelos cuantitativos, evaluación integral de riesgos, control de exposición, gestión de pérdidas y mecanismos de respuesta ante emergencias, estableciendo una estructura de supervisión financiera que permita identificar vulnerabilidades, limitar pérdidas potenciales y preservar la continuidad patrimonial de traders, holders, inversionistas y carteras dentro del ecosistema de MOOVEX LATAM.