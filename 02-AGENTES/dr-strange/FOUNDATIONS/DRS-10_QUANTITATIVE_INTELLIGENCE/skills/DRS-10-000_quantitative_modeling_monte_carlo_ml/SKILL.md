QUANTITATIVE MODELING, MONTE CARLO & MACHINE LEARNING
IDENTIFICACIÓN DEL SKILL
Campo	Definición
IDENTIFICADOR TÉCNICO	quantitative_modeling_monte_carlo_ml
NOMBRE	Quantitative Modeling, Monte Carlo & Machine Learning
VERSIÓN	2
ESTADO	Diseño técnico para implementación
TIPO	Skill especializado de inteligencia cuantitativa
CATEGORÍA	Premium
ECOSISTEMA	MOOVEX LATAM
CEREBRO COORDINADOR	DR-STRANGE
MOTOR DE RAZONAMIENTO	Inteligencia matemática, estadística, probabilística y computacional
INFRAESTRUCTURA	NEWTON
ESPECIALIDAD	Modelado cuantitativo, simulación Monte Carlo, estadística avanzada, Machine Learning, Deep Learning, predicción y optimización matemática
FECHA DE DISEÑO	22/12/2026
1. PROPÓSITO GENERAL
Desarrollar un sistema de inteligencia cuantitativa capaz de construir, ejecutar, evaluar, comparar y optimizar modelos matemáticos, estadísticos, probabilísticos y computacionales para resolver problemas complejos relacionados con mercados financieros, gestión de riesgos, análisis de activos, simulaciones, pronósticos y toma de decisiones.
El Skill debe transformar datos históricos, datos actuales, variables económicas y supuestos matemáticos en resultados cuantificables, distribuciones de probabilidad, escenarios, estimaciones y métricas de incertidumbre.
Su propósito no consiste únicamente en generar predicciones, sino en determinar:
Qué puede suceder.
Con qué probabilidad podría suceder.
Bajo qué condiciones podría suceder.
Cuál sería el impacto potencial.
Qué variables explican los resultados.
Qué tan confiable es el modelo.
Cómo cambia el resultado cuando cambian sus supuestos.
Cuándo deja de ser confiable el modelo.
Objetivos estratégicos
1. Desarrollar modelos matemáticos y estadísticos avanzados.
2. Implementar simulaciones Monte Carlo y procesos estocásticos.
3. Construir modelos de Machine Learning supervisado y no supervisado.
4. Analizar series temporales y comportamientos de mercado.
5. Modelar volatilidad, correlaciones, dependencia y riesgo.
6. Realizar estimaciones probabilísticas y forecasting.
7. Identificar patrones, anomalías y cambios de régimen.
8. Optimizar parámetros y estructuras matemáticas.
9. Validar modelos mediante pruebas estadísticas y backtesting.
10. Detectar sobreajuste, degradación y pérdida de capacidad predictiva.
11. Explicar los resultados y sus principales variables determinantes.
12. Proporcionar resultados reproducibles y auditables a DR-STRANGE.
2. UNIVERSO DE APLICACIÓN
El Skill podrá operar en los siguientes dominios:
Dominio	Aplicación
Mercados financieros	Modelado de activos y comportamiento de precios
Criptomonedas	Volatilidad, retornos, correlaciones y escenarios
Acciones	Predicción, valoración y análisis cuantitativo
Forex	Series temporales, volatilidad y relaciones entre divisas
Materias primas	Modelado de precios y factores económicos
Índices bursátiles	Modelado de índices y regímenes
Carteras	Riesgo, diversificación y optimización
Derivados	Valoración y simulación de opciones
Macroeconomía	Inflación, tipos de interés y variables económicas
Gestión de riesgos	VaR, Expected Shortfall y escenarios
Estrategias de trading	Evaluación estadística y optimización
Investigación cuantitativa	Pruebas de hipótesis y experimentación
Machine Learning	Clasificación, regresión y aprendizaje de patrones
Principio de aplicación
El Skill debe adaptar sus métodos a la naturaleza del problema y no utilizar un modelo complejo cuando uno más sencillo sea suficiente.
3. ARQUITECTURA GENERAL DEL MOTOR
El sistema se organiza en motores especializados e independientes.
3.1 Quantitative Modeling Engine
Responsable del modelado matemático, estadístico, probabilístico y econométrico.
3.2 Monte Carlo Simulation Engine
Responsable de generar simulaciones, distribuciones de resultados, trayectorias posibles y análisis de incertidumbre.
3.3 Machine Learning Engine
Responsable de entrenar, evaluar y aplicar modelos de aprendizaje automático.
3.4 Time Series & Stochastic Engine
Responsable de estudiar series temporales, procesos estocásticos y volatilidad.
3.5 Model Validation Engine
Responsable de validar los modelos, comprobar supuestos y medir su rendimiento.
3.6 Model Optimization Engine
Responsable de optimizar parámetros, hiperparámetros y funciones objetivo.
3.7 Model Explainability Engine
Responsable de identificar las variables que explican el comportamiento de los modelos.
3.8 Model Monitoring Engine
Responsable de detectar degradación, drift y cambios en el comportamiento de los datos.
3.9 Model Registry Engine
Responsable de almacenar versiones, parámetros, métricas, dependencias y resultados.
Flujo operativo
DATA INPUT → DATA VALIDATION → FEATURE ENGINEERING → MODEL SELECTION → MODEL EXECUTION → VALIDATION → EXPLAINABILITY → MODEL REGISTRY → REPORTING.
4. CLASIFICACIÓN DE MODELOS
El Skill debe seleccionar modelos según el objetivo y la estructura de los datos.
Familia	Modelos
Regresión	Linear, Ridge, Lasso, Elastic Net
Clasificación	Logistic Regression, SVM, Random Forest
Árboles	Decision Tree, Random Forest, Extra Trees
Boosting	XGBoost, LightGBM, CatBoost
Series temporales	ARIMA, SARIMA, VAR, VECM
Volatilidad	ARCH, GARCH, EGARCH, GJR-GARCH
Estocásticos	GBM, OU, Jump Diffusion
Probabilísticos	Bayesian Models, Bayesian Networks
Clustering	K-Means, DBSCAN, Hierarchical
Reducción dimensional	PCA, Kernel PCA
Deep Learning	LSTM, GRU, Transformers
Anomalías	Isolation Forest, One-Class SVM
Ensambles	Voting, Bagging, Boosting, Stacking
Optimización	Linear, Nonlinear, Convex Optimization
Regla de selección
El Skill debe justificar:
Por qué seleccionó el modelo.
Qué problema resuelve.
Qué supuestos necesita.
Qué datos requiere.
Qué limitaciones presenta.
Cómo será validado.
5. RECOPILACIÓN, PREPARACIÓN Y DIAGNÓSTICO DE DATOS
El Skill debe verificar que los datos sean adecuados antes de construir modelos.
Funciones
1. Recepción de datasets.
2. Identificación de columnas y tipos.
3. Detección de valores faltantes.
4. Identificación de duplicados.
5. Detección de valores extremos.
6. Verificación de consistencia temporal.
7. Detección de errores de formato.
8. Normalización y estandarización.
9. Verificación de frecuencia de muestreo.
10. Identificación de cambios estructurales.
11. Detección de datos contaminados.
12. Evaluación de suficiencia de observaciones.
Controles fundamentales
No entrenar modelos con datos sin validar.
No utilizar información futura durante el entrenamiento.
No mezclar periodos de entrenamiento y prueba incorrectamente.
No sustituir valores faltantes sin justificar el método.
Registrar todas las transformaciones aplicadas.
Data Quality Score
El Skill podrá construir una puntuación de calidad considerando:
Integridad.
Consistencia.
Completitud.
Actualidad.
Cobertura.
Ausencia de duplicados.
Calidad temporal.
El resultado debe acompañarse de los criterios y ponderaciones utilizados.
6. ANÁLISIS ESTADÍSTICO EXPLORATORIO
Debe comprender la estructura estadística de los datos antes de modelarlos.
Capacidades
Media, mediana y moda.
Varianza y desviación estándar.
Asimetría y curtosis.
Percentiles y cuantiles.
Distribuciones empíricas.
Correlación de Pearson.
Correlación de Spearman.
Correlación de Kendall.
Covarianza.
Autocorrelación.
Distribuciones condicionales.
Análisis de valores extremos.
Pruebas de normalidad.
Pruebas estadísticas
Shapiro-Wilk.
Kolmogorov-Smirnov.
Jarque-Bera.
Anderson-Darling.
Ljung-Box.
Augmented Dickey-Fuller.
KPSS.
Phillips-Perron.
Resultado esperado
Un diagnóstico estadístico que identifique:
1. Distribución de los datos.
2. Comportamiento central.
3. Dispersión.
4. Dependencias.
5. Estacionariedad.
6. Valores extremos.
7. Posibles problemas para el modelado.
7. MODELADO MATEMÁTICO Y CUANTITATIVO
Construcción de modelos para describir relaciones entre variables y estimar resultados.
Métodos
Regresión lineal simple.
Regresión lineal múltiple.
Regresión polinómica.
Regresión logística.
Regresión robusta.
Ridge Regression.
Lasso Regression.
Elastic Net.
Generalized Linear Models.
Modelos no lineales.
Optimización matemática.
Sistemas de ecuaciones.
Modelos multivariables.
Métricas de evaluación
R².
Adjusted R².
MAE.
MSE.
RMSE.
MAPE, cuando sea apropiado.
AIC.
BIC.
Error estándar.
Intervalos de confianza.
Responsabilidad
Determinar si una relación observada es estadísticamente significativa y evitar interpretar correlación como causalidad.
8. MODELADO DE SERIES TEMPORALES
Analizar la evolución de variables a través del tiempo.
Modelos
AR.
MA.
ARMA.
ARIMA.
SARIMA.
ARIMAX.
SARIMAX.
VAR.
VECM.
ETS.
Holt-Winters.
Prophet, cuando sea apropiado.
Componentes
Tendencia.
Estacionalidad.
Ciclos.
Ruido.
Autocorrelación.
Rupturas estructurales.
Cambios de volatilidad.
Herramientas estadísticas
ACF.
PACF.
Descomposición STL.
Pruebas de estacionariedad.
Detección de cambios estructurales.
Función avanzada
Determinar cuándo una serie necesita diferenciación, transformación, modelado estacional o un enfoque multivariable.
9. PROCESOS ESTOCÁSTICOS
Modelar variables cuyo comportamiento incluye componentes aleatorios.
Procesos compatibles
Proceso	Aplicación
Brownian Motion	Movimiento aleatorio continuo
Geometric Brownian Motion	Modelado de precios
Ornstein-Uhlenbeck	Reversión a la media
Mean Reversion	Variables que tienden a un nivel
Jump Diffusion	Movimientos con saltos
Poisson Process	Eventos discretos
Markov Chains	Transiciones entre estados
Stochastic Volatility	Volatilidad variable
Lévy Processes	Procesos con saltos y colas
Heston Model	Volatilidad estocástica
Funciones
1. Definir el proceso.
2. Establecer parámetros.
3. Verificar supuestos.
4. Simular trayectorias.
5. Evaluar distribuciones.
6. Comparar resultados con datos observados.
7. Determinar sensibilidad a parámetros.
10. SIMULACIÓN MONTE CARLO
Motor especializado para generar miles o millones de escenarios mediante muestreo aleatorio, sujeto a disponibilidad computacional.
Métodos
Monte Carlo paramétrico.
Monte Carlo no paramétrico.
Bootstrap.
Block Bootstrap.
Monte Carlo condicional.
Importance Sampling.
Stratified Sampling.
Latin Hypercube Sampling.
Quasi-Monte Carlo.
Simulación de variables correlacionadas.
Protocolo de simulación
1. Definir el problema.
2. Identificar variables.
3. Seleccionar distribuciones.
4. Estimar parámetros.
5. Definir dependencias.
6. Generar muestras aleatorias.
7. Ejecutar simulaciones.
8. Calcular resultados.
9. Analizar distribuciones.
10. Evaluar convergencia.
11. Realizar análisis de sensibilidad.
12. Registrar resultados.
Distribuciones disponibles
Normal.
Lognormal.
Uniforme.
Exponencial.
Poisson.
Binomial.
Student-t.
Gamma.
Beta.
Weibull.
Pareto.
Distribuciones empíricas.
Métricas de salida
Media.
Mediana.
Desviación estándar.
Percentil 5.
Percentil 25.
Percentil 75.
Percentil 95.
Intervalos de resultados.
Probabilidad de pérdida.
Probabilidad de superar un objetivo.
Probabilidad de alcanzar un umbral.
Error estándar de estimación.
Control de calidad
El Skill debe comprobar:
Convergencia.
Estabilidad de resultados.
Sensibilidad al número de simulaciones.
Adecuación de distribuciones.
Dependencias entre variables.
Reproducibilidad mediante semillas aleatorias.
11. MONTE CARLO MULTIVARIABLE Y CORRELACIONADO
Permitir simulaciones en las que varias variables evolucionan conjuntamente.
Capacidades
Matrices de covarianza.
Matrices de correlación.
Descomposición de Cholesky.
Correlaciones dinámicas.
Dependencia no lineal.
Copulas.
Distribuciones multivariables.
Simulación conjunta de activos.
Modelado de dependencia en escenarios extremos.
Copulas
Gaussian Copula.
Student-t Copula.
Clayton.
Gumbel.
Frank.
Función avanzada
Identificar si la correlación histórica es suficiente para representar las dependencias o si se necesitan estructuras más sofisticadas.
No asumir que las correlaciones permanecen constantes durante crisis o cambios de régimen.
12. SIMULACIÓN DE CARTERAS Y RIESGO FINANCIERO
Evaluar el comportamiento de carteras bajo diferentes condiciones.
Capacidades
Simulación de retornos.
Simulación de volatilidad.
Simulación de drawdowns.
Riesgo de cartera.
Diversificación.
Correlaciones.
Concentración.
Exposición por activo.
Exposición sectorial.
Riesgo agregado.
Distribuciones de rendimiento.
Métricas
Expected Return.
Volatility.
Sharpe Ratio.
Sortino Ratio.
Maximum Drawdown.
Calmar Ratio.
Value at Risk.
Conditional Value at Risk.
Expected Shortfall.
Beta.
Tracking Error.
Fórmulas
Sharpe Ratio:
Sharpe = (Rp - Rf) / σp
Portfolio Variance:
σ²p = wᵀΣw
Value at Risk:
VaRα = -Qα(R)
Expected Shortfall:
ESα = -E[R | R ≤ Qα(R)]
El Skill debe declarar el horizonte, nivel de confianza, moneda y método de cálculo utilizado.
13. VALORACIÓN Y MODELADO DE OPCIONES
Incorporar métodos cuantitativos para instrumentos derivados.
Modelos
Black-Scholes-Merton.
Binomial Tree.
Trinomial Tree.
Monte Carlo Option Pricing.
Heston.
Local Volatility.
Implied Volatility Models.
Variables
Precio subyacente.
Strike.
Tiempo al vencimiento.
Tasa libre de riesgo.
Volatilidad.
Dividendos.
Condiciones de mercado.
Greeks
Delta.
Gamma.
Theta.
Vega.
Rho.
Capacidades
1. Valoración teórica.
2. Simulación de precios.
3. Cálculo de volatilidad implícita.
4. Análisis de sensibilidad.
5. Comparación de modelos.
6. Evaluación de riesgo de opciones.
14. MACHINE LEARNING SUPERVISADO
Construir modelos que aprendan de datos etiquetados.
Regresión
Linear Regression.
Ridge.
Lasso.
Elastic Net.
Random Forest Regressor.
Gradient Boosting.
XGBoost.
LightGBM.
CatBoost.
Clasificación
Logistic Regression.
Decision Tree.
Random Forest.
Support Vector Machine.
XGBoost Classifier.
LightGBM Classifier.
CatBoost Classifier.
Naive Bayes.
K-Nearest Neighbors.
Métricas
Regresión:
MAE.
MSE.
RMSE.
R².
Clasificación:
Accuracy.
Precision.
Recall.
F1 Score.
ROC-AUC.
PR-AUC.
Log Loss.
Brier Score.
Aplicaciones financieras
Clasificación de regímenes.
Probabilidad de dirección.
Identificación de condiciones de mercado.
Estimación de volatilidad.
Predicción de riesgo.
Clasificación de eventos.
El Skill no debe confundir una clasificación probabilística con una garantía de resultado futuro.
15. MACHINE LEARNING NO SUPERVISADO
Descubrir estructuras y patrones sin etiquetas previas.
Algoritmos
K-Means.
Hierarchical Clustering.
DBSCAN.
HDBSCAN.
Gaussian Mixture Models.
Spectral Clustering.
PCA.
UMAP.
t-SNE.
Aplicaciones
Agrupación de activos.
Identificación de comportamientos.
Detección de patrones.
Segmentación de mercados.
Identificación de estructuras de correlación.
Detección de grupos anómalos.
Validación
Silhouette Score.
Davies-Bouldin Index.
Calinski-Harabasz Index.
Estabilidad de clusters.
16. DEEP LEARNING Y REDES NEURONALES
Aplicar arquitecturas neuronales cuando el volumen y la complejidad de los datos lo justifiquen.
Arquitecturas
Artificial Neural Networks.
Multilayer Perceptron.
CNN.
RNN.
LSTM.
GRU.
Autoencoders.
Transformers.
Temporal Fusion Transformer.
Aplicaciones
Modelado de secuencias.
Reconocimiento de patrones.
Forecasting.
Representación de datos.
Detección de anomalías.
Modelado de relaciones complejas.
Controles
Early Stopping.
Dropout.
Regularización.
Gradient Clipping.
Learning Rate Scheduling.
Validación temporal.
Control de overfitting.
Restricción
El uso de Deep Learning debe justificarse mediante mejora medible frente a modelos de referencia más sencillos.
17. APRENDIZAJE POR REFUERZO
Investigar y modelar decisiones secuenciales mediante recompensas y estados.
Métodos
Q-Learning.
Deep Q-Network.
Policy Gradient.
Actor-Critic.
PPO.
A2C.
Componentes
Agent.
Environment.
State.
Action.
Reward.
Policy.
Value Function.
Aplicaciones potenciales
Optimización de políticas.
Asignación de recursos.
Investigación de estrategias.
Simulación de decisiones.
Gestión secuencial de riesgos.
El entrenamiento debe realizarse en entornos controlados y simulados. No se autoriza por sí mismo la ejecución de operaciones financieras reales.
18. FEATURE ENGINEERING
Transformar datos originales en variables útiles para el modelado.
Capacidades
Variables de retornos.
Medias móviles.
Volatilidad rolling.
Momentum.
Indicadores técnicos.
Variables macroeconómicas.
Variables temporales.
Variables rezagadas.
Variables de interacción.
Variables categóricas.
Transformaciones logarítmicas.
Estadísticas móviles.
Variables financieras
Returns.
Log Returns.
Rolling Volatility.
ATR.
RSI.
MACD.
EMA.
SMA.
Bollinger Bands.
Volume Features.
Drawdown Features.
Reglas
1. Evitar data leakage.
2. Utilizar solamente información disponible en el momento de predicción.
3. Documentar cada transformación.
4. Verificar redundancia.
5. Medir estabilidad de variables.
6. Conservar trazabilidad del dataset.
19. FEATURE SELECTION Y REDUCCIÓN DE DIMENSIONALIDAD
Seleccionar variables relevantes y eliminar información redundante.
Métodos
Correlation Filtering.
Variance Threshold.
Mutual Information.
Recursive Feature Elimination.
L1 Selection.
Tree-Based Feature Importance.
Permutation Importance.
PCA.
Kernel PCA.
Objetivos
Reducir complejidad.
Mejorar generalización.
Evitar redundancia.
Disminuir consumo computacional.
Mejorar interpretabilidad.
La selección de variables debe realizarse dentro del proceso de entrenamiento y no utilizar información del conjunto de prueba.
20. OPTIMIZACIÓN DE HIPERPARÁMETROS
Encontrar configuraciones adecuadas para los modelos.
Métodos
Grid Search.
Random Search.
Bayesian Optimization.
Optuna.
Hyperopt.
Successive Halving.
Hyperband.
Parámetros
Learning Rate.
Number of Estimators.
Maximum Depth.
Regularization.
Batch Size.
Number of Layers.
Hidden Units.
Window Size.
Controles
Definir límites de búsqueda.
Establecer presupuesto computacional.
Evitar optimización sobre el conjunto de prueba.
Registrar todas las configuraciones.
Comparar contra un modelo baseline.
21. ENSEMBLE MODELING
Combinar modelos para mejorar estabilidad y capacidad predictiva.
Métodos
Bagging.
Boosting.
Voting.
Stacking.
Blending.
Weighted Ensembles.
Funciones
1. Seleccionar modelos complementarios.
2. Evaluar correlación entre errores.
3. Determinar ponderaciones.
4. Entrenar meta-modelos.
5. Comparar rendimiento individual y conjunto.
6. Verificar que la combinación mejore resultados fuera de muestra.
Un ensemble no debe considerarse automáticamente superior a sus componentes.
22. MODELOS BAYESIANOS E INFERENCIA PROBABILÍSTICA
Incorporar incertidumbre explícita en la estimación de parámetros y resultados.
Métodos
Bayesian Regression.
Bayesian Inference.
Bayesian Networks.
Bayesian Optimization.
Markov Chain Monte Carlo.
Gibbs Sampling.
Metropolis-Hastings.
Variational Inference.
Componentes
Prior.
Likelihood.
Posterior.
Posterior Predictive Distribution.
Credible Interval.
Fórmula central
P(θ | D) ∝ P(D | θ) P(θ)
Funciones
Actualización de creencias.
Estimación probabilística.
Evaluación de hipótesis.
Incertidumbre de parámetros.
Comparación bayesiana de modelos.
El Skill debe distinguir intervalos de confianza frecuentistas de intervalos creíbles bayesianos.
23. DETECCIÓN DE ANOMALÍAS
Identificar observaciones que se apartan del comportamiento habitual.
Métodos
Z-Score.
Modified Z-Score.
IQR.
Isolation Forest.
One-Class SVM.
Local Outlier Factor.
Autoencoders.
Change Point Detection.
Aplicaciones
Precios atípicos.
Volatilidad extrema.
Volumen inusual.
Errores de datos.
Cambios de comportamiento.
Eventos extraordinarios.
Resultado
Cada anomalía debe incluir:
Identificador.
Fecha.
Variable.
Magnitud.
Método de detección.
Umbral utilizado.
Nivel de severidad.
Explicación y limitaciones.
No clasificar automáticamente una anomalía como fraude o manipulación.
24. DETECCIÓN DE REGÍMENES DE MERCADO
Identificar estados estadísticos diferentes en el comportamiento de los mercados.
Regímenes posibles
Alcista.
Bajista.
Lateral.
Alta volatilidad.
Baja volatilidad.
Expansión.
Contracción.
Crisis.
Transición.
Métodos
Hidden Markov Models.
Markov Switching Models.
Gaussian Mixture Models.
Clustering.
Change Point Detection.
Bayesian Regime Detection.
Variables de análisis
Retornos.
Volatilidad.
Correlaciones.
Volumen.
Liquidez.
Momentum.
Indicadores macroeconómicos.
Función avanzada
Detectar cuándo el modelo construido para un régimen pierde validez al producirse una transición hacia otro.
25. PREDICCIÓN, FORECASTING Y ESTIMACIÓN
Generar estimaciones sobre variables futuras utilizando modelos apropiados.
Tipos
Point Forecasting.
Probabilistic Forecasting.
Multi-Step Forecasting.
Rolling Forecasting.
Multi-Variable Forecasting.
Quantile Forecasting.
Horizonte
Corto plazo.
Mediano plazo.
Largo plazo.
Resultados obligatorios
Valor estimado.
Horizonte.
Intervalo de predicción.
Error histórico.
Modelo empleado.
Fecha de entrenamiento.
Calidad de validación.
Principales variables.
Incertidumbre estimada.
Principio
Un pronóstico puntual sin incertidumbre ni evaluación de errores no constituye un resultado cuantitativo completo.
26. OPTIMIZACIÓN MATEMÁTICA
Resolver problemas de optimización bajo restricciones.
Métodos
Linear Programming.
Nonlinear Programming.
Quadratic Programming.
Convex Optimization.
Integer Programming.
Mixed Integer Programming.
Gradient Descent.
Stochastic Gradient Descent.
Genetic Algorithms.
Simulated Annealing.
Aplicaciones
Optimización de carteras.
Asignación de recursos.
Minimización de riesgo.
Maximización de rendimiento esperado.
Optimización de parámetros.
Optimización de funciones objetivo.
Funciones objetivo
Maximizar rendimiento.
Minimizar volatilidad.
Minimizar pérdidas.
Optimizar relación riesgo-retorno.
Minimizar costos.
Restricciones
Presupuesto.
Exposición máxima.
Concentración.
Liquidez.
Límites operativos.
Restricciones regulatorias cuando correspondan.
27. ANÁLISIS DE SENSIBILIDAD E INCERTIDUMBRE
Medir cómo cambian los resultados cuando se modifican variables y supuestos.
Métodos
One-at-a-Time.
Tornado Analysis.
Variance-Based Sensitivity.
Sobol Indices.
Morris Method.
Global Sensitivity Analysis.
Scenario Sensitivity.
Capacidades
Identificar variables dominantes.
Medir elasticidades.
Evaluar parámetros críticos.
Detectar fragilidad.
Cuantificar incertidumbre.
Evaluar robustez.
Resultado
El Skill debe identificar cuáles variables explican la mayor proporción de la variabilidad de los resultados.
28. VALIDACIÓN Y BACKTESTING DE MODELOS
Establecer un sistema obligatorio de validación antes de aceptar un modelo.
Métodos
Train/Test Split.
K-Fold Cross Validation.
Stratified K-Fold.
Time Series Cross Validation.
Expanding Window.
Rolling Window.
Walk-Forward Validation.
Purged Cross Validation.
Combinatorial Purged Cross Validation.
Validaciones financieras
Backtesting temporal.
Out-of-Sample Testing.
Paper Trading Simulation.
Costos de transacción.
Slippage.
Latencia, cuando sea relevante.
Liquidez.
Robustez entre periodos.
Reglas
1. Separar entrenamiento, validación y prueba.
2. Evitar leakage.
3. No optimizar sobre el conjunto de prueba.
4. Incluir costos cuando se evalúen estrategias.
5. Evaluar distintos regímenes.
6. Registrar resultados negativos.
7. Conservar un baseline de comparación.
29. CONTROL DE SOBREAJUSTE Y ROBUSTEZ
Detectar modelos que funcionan bien en entrenamiento pero fallan fuera de muestra.
Métodos
Regularization.
Early Stopping.
Cross Validation.
Bootstrap Validation.
Sensitivity Analysis.
Stability Testing.
Deflated Sharpe Ratio.
Probability of Backtest Overfitting.
Multiple Testing Control.
Diagnósticos
Diferencia entre train y test.
Inestabilidad de parámetros.
Sensibilidad excesiva.
Dependencia de periodos concretos.
Rendimiento inconsistente.
Degradación en otros regímenes.
Regla
El Skill debe poder rechazar un modelo aunque presente resultados históricos atractivos si no supera las pruebas de robustez.
30. EXPLICABILIDAD E INTERPRETABILIDAD
Explicar por qué un modelo genera determinados resultados.
Métodos
SHAP.
LIME.
Permutation Importance.
Partial Dependence Plots.
Individual Conditional Expectation.
Feature Attribution.
Coefficient Analysis.
Objetivos
Identificar variables importantes.
Explicar predicciones individuales.
Analizar contribuciones.
Detectar dependencias.
Evaluar coherencia.
Identificar posibles sesgos.
Salida
Cada resultado importante debe poder acompañarse de una explicación de sus factores determinantes, cuando el método permita hacerlo.
31. COMPARACIÓN Y SELECCIÓN DE MODELOS
Seleccionar el modelo más adecuado mediante criterios cuantitativos.
Criterios
Rendimiento fuera de muestra.
Error predictivo.
Estabilidad.
Robustez.
Interpretabilidad.
Consumo computacional.
Sensibilidad.
Facilidad de mantenimiento.
Calidad de calibración.
Modelos de referencia
Cada problema debe incluir, cuando sea posible:
1. Modelo ingenuo o baseline.
2. Modelo estadístico sencillo.
3. Modelo cuantitativo avanzado.
4. Modelo de Machine Learning.
5. Modelo combinado, si se justifica.
La selección no debe basarse exclusivamente en el mayor score.
32. ALERTAS DE CALIDAD Y DEGRADACIÓN
Detectar cuándo los datos o modelos dejan de funcionar como se esperaba.
Tipos de drift
Data Drift.
Concept Drift.
Prediction Drift.
Feature Drift.
Performance Drift.
Calibration Drift.
Indicadores
Cambio de distribución.
Aumento de errores.
Disminución de precisión.
Descalibración.
Cambios de correlación.
Variaciones en variables relevantes.
Acciones
Generar alerta.
Identificar causa probable.
Recomendar investigación.
Suspender recomendaciones no confiables.
Solicitar reentrenamiento.
Comparar versiones.
El reentrenamiento y la sustitución de modelos deben seguir las autorizaciones establecidas por MOOVEX LATAM.
33. REGISTRO, VERSIONADO Y CICLO DE VIDA DE MODELOS
Implementar trazabilidad completa de cada modelo.
Información mínima
Campo	Descripción
model_id	Identificador único
model_name	Nombre
version	Versión
model_type	Familia de modelo
dataset_id	Dataset utilizado
dataset_version	Versión del dataset
features	Variables utilizadas
parameters	Parámetros
hyperparameters	Hiperparámetros
training_date	Fecha de entrenamiento
validation_metrics	Métricas de validación
test_metrics	Métricas fuera de muestra
dependencies	Librerías y versiones
random_seed	Semilla
artifact_location	Ubicación del artefacto
status	Estado
approval	Aprobación
Estados posibles
DRAFT.
TRAINING.
VALIDATING.
APPROVED.
ACTIVE.
DEGRADED.
REJECTED.
ARCHIVED.
Ciclo de vida
CREATION → TRAINING → VALIDATION → REVIEW → APPROVAL → DEPLOYMENT → MONITORING → RETRAINING OR RETIREMENT.
Ningún modelo debe considerarse aprobado solamente por haber terminado su entrenamiento.
34. KPIs DEL SKILL
Medir la calidad de los modelos y la eficiencia del sistema.
KPI	Objetivo
Model Accuracy	Medir clasificación
MAE	Medir error absoluto
RMSE	Medir error cuadrático
R²	Medir ajuste
Forecast Error	Medir calidad de pronóstico
Calibration Error	Medir calibración
Model Stability	Medir estabilidad
Drift Rate	Medir cambios
Monte Carlo Convergence	Evaluar convergencia
Simulation Reproducibility	Medir reproducibilidad
Model Robustness	Medir resistencia
Runtime	Medir tiempo de ejecución
Resource Consumption	Medir recursos
Validation Pass Rate	Medir aprobación de validación
KPI de gobernanza
Modelos sin trazabilidad.
Modelos sin validación.
Modelos con drift.
Modelos rechazados.
Modelos pendientes de aprobación.
El sistema debe diferenciar métricas de rendimiento de métricas de gobernanza.
35. MODOS DE OPERACIÓN
35.1 ANALYSIS MODE
Analiza datos y determina métodos apropiados.
35.2 MODELING MODE
Construye modelos matemáticos y estadísticos.
35.3 MONTE CARLO MODE
Ejecuta simulaciones probabilísticas.
35.4 MACHINE LEARNING MODE
Entrena y evalúa modelos de aprendizaje automático.
35.5 FORECASTING MODE
Genera estimaciones y pronósticos.
35.6 RISK MODE
Modela riesgos, pérdidas y distribuciones.
35.7 OPTIMIZATION MODE
Optimiza parámetros y funciones objetivo.
35.8 VALIDATION MODE
Valida modelos y resultados.
35.9 EXPLAINABILITY MODE
Explica las variables y factores determinantes.
35.10 MONITORING MODE
Supervisa estabilidad y degradación.
35.11 RESEARCH MODE
Investiga metodologías y compara modelos experimentales.
36. PROTOCOLO OPERATIVO
El Skill debe ejecutar un protocolo estructurado:
FASE 1 — Solicitud
Identificar el problema cuantitativo.
FASE 2 — Diagnóstico
Determinar variables, datos, restricciones y objetivos.
FASE 3 — Data Validation
Comprobar calidad, integridad y consistencia.
FASE 4 — Exploratory Analysis
Analizar distribuciones, dependencias y comportamiento.
FASE 5 — Model Selection
Seleccionar métodos apropiados.
FASE 6 — Model Construction
Construir el modelo.
FASE 7 — Execution
Ejecutar cálculos, entrenamiento o simulaciones.
FASE 8 — Validation
Validar resultados y supuestos.
FASE 9 — Robustness
Comprobar estabilidad y sensibilidad.
FASE 10 — Explainability
Explicar resultados.
FASE 11 — Registry
Registrar versión y resultados.
FASE 12 — Reporting
Entregar informe técnico a DR-STRANGE.
Estados de ejecución
RECEIVED.
DIAGNOSING.
DATA_VALIDATION.
MODEL_SELECTION.
EXECUTING.
VALIDATING.
COMPLETED.
FAILED.
REQUIRES_REVIEW.
37. FORMATOS DE SALIDA E INFORMES
El Skill debe entregar resultados estructurados.
Informe cuantitativo
1. Identificación del problema.
2. Datos utilizados.
3. Variables analizadas.
4. Metodología.
5. Modelo seleccionado.
6. Parámetros.
7. Resultados.
8. Métricas.
9. Incertidumbre.
10. Limitaciones.
11. Conclusiones.
Informe Monte Carlo
1. Objetivo.
2. Número de simulaciones.
3. Distribuciones.
4. Variables.
5. Dependencias.
6. Parámetros.
7. Resultados.
8. Percentiles.
9. Probabilidades.
10. Convergencia.
11. Sensibilidad.
12. Limitaciones.
Informe Machine Learning
1. Objetivo predictivo.
2. Dataset.
3. Feature Engineering.
4. Algoritmo.
5. Entrenamiento.
6. Hiperparámetros.
7. Validación.
8. Métricas.
9. Explicabilidad.
10. Overfitting.
11. Robustez.
12. Estado del modelo.
Formatos técnicos
JSON.
CSV.
Parquet.
SQL.
Markdown.
Gráficos.
Reportes estructurados.
38. SEGURIDAD, CONTROLES Y LIMITACIONES
El Skill debe operar bajo controles técnicos y de gobernanza.
Seguridad de datos
Validación de entradas.
Control de acceso.
Protección de datasets.
Gestión de secretos.
Control de versiones.
Trazabilidad.
Restricción de exportaciones.
Seguridad computacional
Límites de memoria.
Límites de CPU.
Timeouts.
Límites de simulaciones.
Control de procesos.
Aislamiento de ejecución.
Cancelación segura.
Registro de errores.
Controles metodológicos
No presentar estimaciones como certezas.
No ocultar resultados negativos.
No inventar datos.
No utilizar datos futuros.
No declarar causalidad sin evidencia.
No ignorar incertidumbre.
No aceptar modelos sin validación.
No declarar un modelo desplegado si solo está diseñado.
No confundir significancia estadística con relevancia económica.
Autonomía y aprobación
El Skill puede realizar análisis y experimentos dentro de los permisos establecidos.
Las siguientes operaciones requieren autorización según la política de MOOVEX LATAM:
Publicar modelos en producción.
Sustituir modelos activos.
Modificar datos de referencia.
Ejecutar operaciones financieras reales.
Cambiar configuraciones críticas.
Eliminar modelos o registros.
Consumir recursos extraordinarios.
39. INTEGRACIÓN CON MOOVEX LATAM, MATRIZ DE CAPACIDADES Y DEFINICIÓN FINAL
39.1 Integración con DR-STRANGE
DR-STRANGE coordina las solicitudes y utiliza este Skill como motor especializado de modelado cuantitativo.
El Skill devuelve resultados, métricas, supuestos, limitaciones y recomendaciones metodológicas.
39.2 Integración con EINSTEIN
EINSTEIN proporciona las capacidades de infraestructura inteligente, coordinación técnica, acceso a herramientas y servicios disponibles según sus permisos.
La integración no implica que todos los motores estén instalados.
39.3 Integración con NEWTON
NEWTON proporciona la infraestructura de ejecución, procesamiento, almacenamiento, recursos computacionales y servicios necesarios.
39.4 Integración con otros Skills
Skill	Responsabilidad compartida
black_white_swan_scenario_simulator	Define escenarios y shocks; este Skill proporciona métodos de modelado y simulación
strategy_performance_optimizer	Proporciona métricas, validación y modelado cuantitativo
economic_cycle_detection	Proporciona modelos estadísticos y de regímenes
inflation_analysis	Proporciona métodos econométricos y forecasting
institutional_flow_analysis	Proporciona análisis estadístico y modelado de variables
portfolio_performance_analysis	Proporciona simulación y métricas de riesgo
global_portfolio_consolidator	Proporciona metodologías de riesgo agregado
backtesting_engine	Proporciona validación y análisis estadístico
trading_strategy_generator	Proporciona métodos cuantitativos de evaluación
trading_strategy_selector	Proporciona métricas para comparación y selección
database_intelligence	Gestiona la persistencia y recuperación de datos
api_integration_intelligence	Gestiona conexiones con fuentes externas
La relación entre Skills debe establecer contratos de entrada y salida, evitando duplicación de responsabilidades.
39.5 MATRIZ DE CAPACIDADES
#	Capacidad	Estado de diseño
1	Mathematical Modeling	Definida
2	Statistical Modeling	Definida
3	Probability Modeling	Definida
4	Distribution Analysis	Definida
5	Hypothesis Testing	Definida
6	Regression Analysis	Definida
7	Multivariate Modeling	Definida
8	Time Series Analysis	Definida
9	Volatility Modeling	Definida
10	Stochastic Processes	Definida
11	Monte Carlo Simulation	Definida
12	Correlated Simulation	Definida
13	Bootstrap Simulation	Definida
14	Quasi-Monte Carlo	Definida
15	Portfolio Simulation	Definida
16	Risk Modeling	Definida
17	Options Pricing	Definida
18	Supervised Learning	Definida
19	Unsupervised Learning	Definida
20	Deep Learning	Definida
21	Reinforcement Learning	Definida
22	Bayesian Modeling	Definida
23	Feature Engineering	Definida
24	Feature Selection	Definida
25	Hyperparameter Optimization	Definida
26	Ensemble Modeling	Definida
27	Anomaly Detection	Definida
28	Regime Detection	Definida
29	Forecasting	Definida
30	Mathematical Optimization	Definida
31	Sensitivity Analysis	Definida
32	Uncertainty Quantification	Definida
33	Model Validation	Definida
34	Walk-Forward Validation	Definida
35	Overfitting Detection	Definida
36	Model Explainability	Definida
37	Model Comparison	Definida
38	Model Calibration	Definida
39	Model Monitoring	Definida
40	Drift Detection	Definida
41	Model Versioning	Definida
42	Experiment Tracking	Definida
43	Reproducibility	Definida
44	Computational Resource Control	Definida
45	Quantitative Reporting	Definida
46	Probabilistic Forecasting	Definida
47	Dependence Modeling	Definida
48	Model Lifecycle Governance	Definida
Importante: "Definida" significa que la capacidad está especificada en el diseño del Skill. No significa que esté instalada, probada o desplegada.
39.6 PRINCIPIOS RECTORES
1. Rigor matemático.
2. Transparencia estadística.
3. Validación obligatoria.
4. Reproducibilidad.
5. Control de incertidumbre.
6. Robustez.
7. Trazabilidad.
8. Explicabilidad.
9. Eficiencia computacional.
10. Separación entre predicción y decisión.
39.7 DEFINICIÓN FINAL
QUANTITATIVE MODELING, MONTE CARLO & MACHINE LEARNING es el Skill especializado de DR-STRANGE encargado de convertir datos, variables y problemas complejos en modelos matemáticos, estadísticos, probabilísticos y computacionales capaces de producir estimaciones, simulaciones, predicciones y evaluaciones cuantitativas.
Su arquitectura integra tres motores principales —Quantitative Modeling, Monte Carlo Simulation y Machine Learning— junto con motores transversales de validación, optimización, explicabilidad, monitoreo y gobernanza.
Su función no es garantizar resultados futuros, sino proporcionar a MOOVEX LATAM una base cuantitativa rigurosa, reproducible y verificable para comprender la incertidumbre y mejorar la calidad de las decisiones.
MISIÓN: Transformar datos e incertidumbre en conocimiento cuantitativo verificable.
PRINCIPIO RECTOR: Ningún modelo debe considerarse confiable sin validar sus datos, supuestos, resultados, estabilidad y capacidad de generalización.