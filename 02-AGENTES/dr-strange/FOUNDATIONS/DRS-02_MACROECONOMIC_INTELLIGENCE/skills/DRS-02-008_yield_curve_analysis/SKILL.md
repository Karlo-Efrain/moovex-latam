YIELD CURVE ANALYSIS
Identificador técnico: yield_curve_analysis
Versión: 1
Estado: Documento de diseño para implementación
Tipo: Skill especializado
Categoría: Premium — Inteligencia financiera y análisis de renta fija
Ecosistema: MOOVEX LATAM
Cerebro: DR-STRANGE
Fecha: 21-12-2026
1. PROPÓSITO DEL SKILL
YIELD CURVE ANALYSIS tiene como propósito analizar, interpretar y monitorear la estructura temporal de las tasas de rendimiento de los instrumentos de deuda, identificando las señales que transmite la relación entre los vencimientos de corto, mediano y largo plazo.
Su función principal es transformar los movimientos de las curvas de rendimiento en inteligencia financiera y macroeconómica accionable, permitiendo identificar expectativas de crecimiento, inflación, política monetaria, liquidez, riesgo crediticio y posibles cambios en los ciclos económicos.
El Skill no debe limitarse a observar si una curva sube, baja o se invierte. Debe identificar las causas potenciales de sus movimientos, distinguir entre cambios en las expectativas de tasas y primas por plazo, evaluar la evolución de los mercados de deuda y analizar sus posibles efectos sobre diferentes clases de activos.
Su alcance incluye el análisis de las curvas soberanas y financieras de las principales economías, así como la transmisión de sus señales hacia:
1. FIAT: monedas fiduciarias, liquidez, tasas de interés y condiciones monetarias.
2. COMMODITIES: petróleo, gas natural, productos agrícolas y materias primas.
3. ORO: valoración, demanda de refugio, tasas reales y expectativas monetarias.
4. PLATA: metales preciosos, demanda industrial y condiciones financieras.
5. METALES: cobre, aluminio, hierro, níquel, zinc y otros metales industriales.
6. DIVISAS: pares principales, secundarios y emergentes.
7. CRIPTOMONEDAS: Bitcoin, Ethereum y mercado de activos digitales.
Responsabilidades principales:
1. Identificar y analizar curvas de rendimiento de diferentes países y mercados.
2. Interpretar la pendiente, forma, curvatura y desplazamiento de las curvas.
3. Detectar inversiones, empinamientos, aplanamientos y cambios estructurales.
4. Analizar las expectativas implícitas de política monetaria.
5. Separar los efectos de tasas reales, inflación esperada y primas por plazo.
6. Identificar señales de desaceleración, recesión, recuperación y expansión económica.
7. Analizar los diferenciales entre vencimientos y economías.
8. Evaluar la relación entre curvas soberanas, corporativas y condiciones de crédito.
9. Estudiar la transmisión de las tasas hacia divisas, materias primas y activos digitales.
10. Identificar cambios en las condiciones globales de liquidez.
11. Detectar divergencias entre las señales de la curva y otros indicadores económicos.
12. Generar escenarios y alertas sobre cambios relevantes en la estructura de rendimientos.
13. Proporcionar información estructurada a DR-STRANGE y EINSTEIN.
2. DOMINIOS DE CONOCIMIENTO
Dominio Capacidad
Yield Curve Analysis Análisis integral de curvas de rendimiento.
Yield Curve Construction Construcción y estructuración de curvas.
Yield Curve Interpretation Interpretación económica y financiera de la curva.
Yield Curve Slope Analysis Análisis de pendiente.
Yield Curve Shape Analysis Análisis de forma y curvatura.
Yield Curve Inversion Detection Detección de inversiones.
Yield Curve Steepening Análisis de empinamiento.
Yield Curve Flattening Análisis de aplanamiento.
Yield Curve Shift Analysis Identificación de desplazamientos paralelos y no paralelos.
Treasury Yield Analysis Análisis de rendimientos de bonos del Tesoro.
Sovereign Bond Analysis Análisis de deuda soberana.
Government Bond Analysis Análisis de bonos gubernamentales.
Corporate Bond Analysis Análisis de deuda corporativa.
Credit Spread Analysis Análisis de diferenciales de crédito.
Term Premium Analysis Análisis de primas por plazo.
Real Yield Analysis Análisis de rendimientos reales.
Nominal Yield Analysis Análisis de rendimientos nominales.
Inflation Expectations Analysis Análisis de expectativas de inflación.
Forward Rate Analysis Análisis de tasas forward.
Interest Rate Expectations Interpretación de expectativas de tasas.
Central Bank Policy Analysis Análisis de decisiones y expectativas de bancos centrales.
Monetary Policy Transmission Transmisión de política monetaria.
Duration Analysis Análisis de duración.
Convexity Analysis Análisis de convexidad.
Bond Market Liquidity Análisis de liquidez del mercado de bonos.
Global Yield Differential Analysis Comparación de diferenciales internacionales.
Yield Curve Regime Detection Identificación de regímenes de curvas.
Recession Signal Analysis Análisis de señales de recesión.
Economic Cycle Analysis Relación entre curvas y ciclos económicos.
FIAT Market Transmission Transmisión hacia monedas fiduciarias.
Commodity Market Transmission Transmisión hacia materias primas.
Gold Yield Relationship Relación entre oro y rendimientos.
Silver Yield Relationship Relación entre plata y rendimientos.
Industrial Metals Analysis Relación entre rendimientos y metales industriales.
Forex Yield Differential Analysis Relación entre tasas y divisas.
Cryptocurrency Liquidity Analysis Relación entre tasas, liquidez y criptomonedas.
Global Liquidity Analysis Análisis de condiciones de liquidez mundial.
Cross-Market Correlation Correlaciones entre mercados.
Scenario Analysis Construcción de escenarios financieros.
Early Warning Detection Detección temprana de riesgos.
Historical Yield Curve Analysis Comparación histórica de curvas.
Statistical Modeling Análisis estadístico y cuantitativo.
3. IDENTIFICACIÓN Y CLASIFICACIÓN DE CURVAS DE RENDIMIENTO
3.1. Yield Curve Identification
El Skill debe identificar cada curva mediante sus características fundamentales:
1. País o jurisdicción.
2. Emisor de los instrumentos.
3. Tipo de instrumento financiero.
4. Moneda de denominación.
5. Vencimientos disponibles.
6. Rendimiento correspondiente a cada vencimiento.
7. Fecha de observación.
8. Fecha de publicación.
9. Fuente de información.
10. Frecuencia de actualización.
11. Convención de cálculo.
12. Tipo de rendimiento: nominal, real o indexado.
13. Calidad y liquidez de los instrumentos.
14. Metodología de construcción de la curva.
3.2. Yield Curve Classification
Clasificación Descripción
Normal Yield Curve Curva ascendente; los rendimientos de largo plazo superan generalmente a los de corto plazo.
Flat Yield Curve Curva relativamente plana; los rendimientos presentan diferencias reducidas entre vencimientos.
Inverted Yield Curve Curva descendente; los rendimientos de corto plazo superan a los de largo plazo.
Steep Yield Curve Curva con pendiente pronunciada.
Humped Yield Curve Curva con elevación en vencimientos intermedios.
Inverted Humped Curve Curva invertida con una elevación relativa en determinados vencimientos.
Segmented Yield Curve Curva con comportamientos diferenciados por tramos.
Real Yield Curve Curva construida a partir de rendimientos reales.
Nominal Yield Curve Curva basada en rendimientos nominales.
Sovereign Yield Curve Curva de deuda emitida por gobiernos.
Corporate Yield Curve Curva de rendimientos de deuda corporativa.
Risk-Free Yield Curve Curva de referencia de bajo riesgo crediticio, según mercado y moneda.
OIS Curve Curva basada en tasas overnight indexadas.
Swap Curve Curva de rendimientos implícita en contratos de swaps de tasas.
3.3. Maturity Classification
Tramo Vencimientos de referencia Interpretación
Ultra Short-Term Overnight a 3 meses Liquidez inmediata y condiciones monetarias de muy corto plazo.
Short-Term 3 meses a 2 años Expectativas de tasas y política monetaria.
Medium-Term 2 a 5 años Expectativas de crecimiento, inflación y trayectoria monetaria.
Long-Term 5 a 10 años Expectativas económicas y prima por plazo.
Very Long-Term 10 a 30 años o más Expectativas estructurales y riesgos de largo plazo.
Los vencimientos de referencia pueden variar según el mercado y la disponibilidad de instrumentos.
3.4. Yield Curve Frequency
El Skill debe reconocer las siguientes frecuencias:
1. Intradía.
2. Diaria.
3. Semanal.
4. Mensual.
5. Trimestral.
6. Anual.
7. Histórica por períodos seleccionados.
Debe evitar comparar observaciones de diferentes fechas como si fueran simultáneas.
3.5. Yield Curve Data Structure
Cada observación debe conservar:
Campo Descripción
Country País o jurisdicción.
Currency Moneda de denominación.
Issuer Emisor.
Instrument Type de instrumento.
Maturity Fecha o plazo de vencimiento.
Yield Rendimiento observado.
Observation Date Fecha de observación.
Publication Date Fecha de publicación.
Source Fuente de información.
Yield Type Nominal o real.
Frequency Frecuencia.
Methodology Metodología de cálculo.
Data Status Preliminar, definitivo, estimado o revisado.
Liquidity Status Condición de liquidez.
Data Quality Calidad de la observación.
4. ANÁLISIS DE LA ESTRUCTURA DE LA CURVA
4.1. Yield Curve Slope Analysis
Analiza la diferencia entre los rendimientos de diferentes vencimientos.
Diferencial Fórmula Interpretación
2Y–10Y Yield 10Y − Yield 2Y Relación entre expectativas de corto y largo plazo.
3M–10Y Yield 10Y − Yield 3M Relación entre condiciones monetarias inmediatas y expectativas de largo plazo.
5Y–30Y Yield 30Y − Yield 5Y Relación entre expectativas de mediano y muy largo plazo.
2Y–5Y Yield 5Y − Yield 2Y Comportamiento del tramo intermedio.
3M–2Y Yield 2Y − Yield 3M Relación entre condiciones inmediatas y expectativas de corto plazo.
El resultado debe expresarse en puntos básicos (bps).
4.2. Normal Yield Curve Analysis
Identifica una curva ascendente y analiza:
1. Expectativas de crecimiento económico.
2. Expectativas de inflación.
3. Prima por plazo.
4. Riesgo de duración.
5. Oferta y demanda de bonos.
6. Expectativas de política monetaria.
7. Condiciones de liquidez.
8. Riesgos fiscales y soberanos.
Una curva normal no garantiza crecimiento económico ni descarta una desaceleración.
4.3. Inverted Yield Curve Analysis
Identifica cuándo los rendimientos de corto plazo superan a los de largo plazo.
Analiza:
1. Expectativas de reducción futura de tasas.
2. Posible desaceleración económica.
3. Restricción monetaria.
4. Cambios en expectativas de inflación.
5. Demanda de activos de largo plazo.
6. Comportamiento de la prima por plazo.
7. Condiciones de crédito.
8. Señales históricas de recesión.
La inversión de una curva constituye una señal de riesgo, no una confirmación automática de recesión.
4.4. Yield Curve Steepening
Identifica cuándo aumenta la pendiente de la curva.
Tipo Descripción Posibles causas
Bull Steepening Los rendimientos de corto plazo caen más que los de largo plazo. Expectativas de recortes monetarios.
Bear Steepening Los rendimientos de largo plazo suben más que los de corto plazo. Mayores expectativas de inflación, prima por plazo o riesgo fiscal.
Parallel Steepening Toda la curva sube con un incremento relativamente mayor en determinados tramos. Revaloración general de rendimientos.
Twist Steepening Los tramos cortos y largos se mueven en direcciones diferentes. Cambios en expectativas monetarias y primas por plazo.
4.5. Yield Curve Flattening
Identifica cuándo disminuye la pendiente de la curva.
Tipo Descripción Posibles causas
Bull Flattening Los rendimientos de largo plazo caen más que los de corto plazo. Mayor demanda de bonos largos o menores expectativas de crecimiento e inflación.
Bear Flattening Los rendimientos de corto plazo suben más que los de largo plazo. Endurecimiento monetario.
Parallel Flattening La curva se desplaza con cambios relativamente mayores en determinados tramos. Revaloración general de rendimientos.
Twist Flattening Los tramos se mueven en direcciones diferentes. Cambios en expectativas de tasas y primas por plazo.
4.6. Yield Curve Shift Analysis
El Skill debe identificar:
1. Desplazamientos paralelos ascendentes.
2. Desplazamientos paralelos descendentes.
3. Desplazamientos no paralelos.
4. Cambios de pendiente.
5. Cambios de curvatura.
6. Movimientos concentrados en el tramo corto.
7. Movimientos concentrados en el tramo largo.
8. Movimientos provocados por cambios de liquidez.
9. Movimientos asociados a expectativas de política monetaria.
5. EXPECTATIVAS DE TASAS Y POLÍTICA MONETARIA
5.1. Interest Rate Expectations
Analiza qué información transmite la curva sobre la trayectoria esperada de las tasas de interés.
Debe identificar:
1. Expectativas de incrementos de tasas.
2. Expectativas de reducciones de tasas.
3. Expectativas de estabilidad monetaria.
4. Expectativas de endurecimiento monetario.
5. Expectativas de flexibilización monetaria.
6. Diferencias entre tasas actuales y tasas implícitas futuras.
7. Cambios en las expectativas del mercado.
5.2. Central Bank Analysis
Bancos centrales de referencia:
1. Federal Reserve (FED).
2. European Central Bank (ECB).
3. Bank of England (BOE).
4. Bank of Japan (BOJ).
5. People's Bank of China (PBOC).
6. Swiss National Bank (SNB).
7. Bank of Canada (BOC).
8. Reserve Bank of Australia (RBA).
9. Banco Central de Brasil (BCB).
10. Banco Central de Chile.
11. Banco de México (Banxico).
12. Banco Central de Reserva del Perú.
13. Banco Central de Reserva de El Salvador, considerando su función y marco monetario.
El Skill debe distinguir entre decisiones efectivas de los bancos centrales y expectativas reflejadas en los instrumentos financieros.
5.3. Monetary Policy Transmission
Debe analizar la transmisión:
POLÍTICA MONETARIA
↓
TASAS DE INTERÉS DE REFERENCIA
↓
TASAS DE CORTO PLAZO
↓
CONDICIONES DE CRÉDITO
↓
COSTO DE FINANCIAMIENTO
↓
CONSUMO E INVERSIÓN
↓
ACTIVIDAD ECONÓMICA
↓
INFLACIÓN Y EXPECTATIVAS
5.4. Real Interest Rate Analysis
Debe distinguir:
Concepto Descripción
Nominal Yield Rendimiento nominal observado.
Expected Inflation Inflación esperada durante el horizonte correspondiente.
Real Yield Estimación del rendimiento ajustado por inflación.
Real Rate Spread Diferencia entre rendimientos reales de distintos vencimientos.
Ex-Ante Real Yield Rendimiento nominal menos inflación esperada.
Ex-Post Real Yield Rendimiento nominal ajustado por inflación efectivamente observada.
La aproximación de rendimiento real debe identificarse como estimación cuando se utiliza inflación esperada.
6. TERM PREMIUM Y EXPECTATIVAS DE INFLACIÓN
6.1. Term Premium Analysis
La prima por plazo representa la compensación adicional que los inversionistas pueden exigir por asumir el riesgo de mantener instrumentos de mayor duración.
Analiza:
1. Evolución de la prima por plazo.
2. Cambios en incertidumbre macroeconómica.
3. Riesgos de inflación.
4. Riesgos fiscales.
5. Oferta de deuda pública.
6. Demanda institucional.
7. Cambios en apetito por duración.
8. Preferencia por vencimientos cortos o largos.
6.2. Inflation Expectations
Evalúa las expectativas de inflación mediante:
1. Bonos nominales.
2. Bonos indexados a inflación.
3. Breakeven Inflation.
4. Inflation Swaps.
5. Encuestas de expectativas.
6. Indicadores de inflación.
7. Expectativas de bancos centrales.
6.3. Breakeven Inflation Analysis
Analiza la diferencia entre rendimientos nominales y reales comparables.
\[ Breakeven = Yield_{Nominal} - Yield_{Real} \]
Debe aclarar que el breakeven no equivale necesariamente a inflación esperada pura, porque puede incluir primas de riesgo inflacionario, liquidez y diferencias técnicas entre instrumentos.
7. ANÁLISIS DE BONOS Y MERCADOS DE DEUDA
7.1. Sovereign Bond Analysis
Evalúa los bonos soberanos considerando:
1. Rendimiento.
2. Vencimiento.
3. Duración.
4. Convexidad.
5. Riesgo de crédito.
6. Riesgo fiscal.
7. Liquidez.
8. Oferta y demanda.
9. Diferencial frente a referencias.
10. Riesgo de refinanciamiento.
7.2. Treasury Yield Analysis
Analiza la curva de los bonos del Tesoro estadounidense como referencia fundamental de los mercados internacionales.
Vencimientos de referencia:
1. 1 mes.
2. 3 meses.
3. 6 meses.
4. 1 año.
5. 2 años.
6. 5 años.
7. 7 años.
8. 10 años.
9. 20 años.
10. 30 años.
Debe estudiar especialmente la relación entre los bonos de 2, 10 y 30 años, así como los vencimientos cortos utilizados para evaluar expectativas monetarias.
7.3. Corporate Bond Analysis
Analiza deuda corporativa mediante:
1. Investment Grade.
2. High Yield.
3. Credit Spreads.
4. Default Risk.
5. Liquidity Premium.
6. Refinancing Risk.
7. Sector Exposure.
8. Debt Maturity Profile.
7.4. Credit Spread Analysis
Evalúa la diferencia entre el rendimiento de instrumentos corporativos y una referencia soberana o financiera comparable.
Debe detectar:
1. Expansión de diferenciales.
2. Compresión de diferenciales.
3. Deterioro de condiciones crediticias.
4. Incremento de percepción de riesgo.
5. Estrés de liquidez.
6. Cambios en apetito por riesgo.
8. ANÁLISIS GEOGRÁFICO Y COMPARATIVO GLOBAL
El Skill debe analizar las curvas de rendimiento de las principales economías y regiones.
Región / País Objetivo de análisis
Estados Unidos Referencia global de tasas, deuda soberana y expectativas monetarias.
Eurozona Fragmentación financiera, deuda soberana y política del BCE.
Alemania Referencia de deuda soberana de alta calidad dentro de la Eurozona.
Reino Unido Inflación, deuda pública y expectativas del BOE.
Japón Política monetaria, rendimientos soberanos y cambios estructurales.
China Condiciones monetarias, crecimiento y deuda soberana.
India Crecimiento, inflación y condiciones de financiamiento.
Suiza Política monetaria y comportamiento de activos refugio.
Canadá Relación entre tasas, crecimiento y materias primas.
Australia Política monetaria y exposición a materias primas.
Brasil Deuda pública, inflación y tasas de referencia.
México Política monetaria, inflación y diferenciales con Estados Unidos.
Chile Condiciones monetarias y exposición al cobre.
Perú Política monetaria, minería y estabilidad macroeconómica.
Colombia Inflación, tasas y condiciones fiscales.
El Salvador Dolarización, deuda soberana y condiciones financieras externas.
Centroamérica Comparación de riesgos soberanos y condiciones de financiamiento.
Mercados Emergentes Flujos internacionales, riesgo país y diferenciales de rendimiento.
8.1. Cross-Country Yield Comparison
Debe comparar:
1. Diferenciales entre rendimientos soberanos.
2. Pendientes de las curvas.
3. Tasas reales.
4. Expectativas de inflación.
5. Riesgo país.
6. Primas por plazo.
7. Diferenciales de crédito.
8. Política monetaria.
9. Condiciones de liquidez.
10. Riesgo cambiario.
8.2. Global Yield Differential
Debe identificar diferenciales relevantes entre economías para analizar:
1. Atractivo relativo de monedas.
2. Movimientos de capital.
3. Carry Trade.
4. Riesgo de depreciación.
5. Cambios en demanda de bonos.
6. Reasignación de carteras internacionales.
Los diferenciales de tasas no determinan por sí solos los movimientos de divisas; deben evaluarse junto con expectativas cambiarias, riesgo, liquidez y posicionamiento.
9. TRANSMISIÓN HACIA FIAT Y MERCADOS DE DIVISAS
9.1. FIAT Market Analysis
Analiza la relación entre curvas de rendimiento y monedas fiduciarias.
Variables principales:
1. Diferenciales de tasas entre países.
2. Tasas reales.
3. Expectativas de política monetaria.
4. Flujos de capital.
5. Liquidez internacional.
6. Riesgo soberano.
7. Deuda pública.
8. Inflación.
9. Balanza comercial.
10. Estabilidad financiera.
9.2. Forex Yield Differential Analysis
Debe evaluar pares de divisas considerando las curvas de ambas economías.
Pares de referencia:
1. EUR/USD.
2. USD/JPY.
3. GBP/USD.
4. USD/CHF.
5. AUD/USD.
6. NZD/USD.
7. USD/CAD.
8. USD/MXN.
9. USD/BRL.
10. USD/CNH.
9.3. Currency Transmission Model
DIFERENCIAL DE TASAS
↓
EXPECTATIVAS DE RENTABILIDAD RELATIVA
↓
MOVIMIENTOS DE CAPITAL
↓
DEMANDA Y OFERTA DE DIVISAS
↓
TIPOS DE CAMBIO
↓
IMPACTO SOBRE IMPORTACIONES, EXPORTACIONES E INFLACIÓN
9.4. Dollar Strength Analysis
Analiza la relación entre los rendimientos estadounidenses y la fortaleza del dólar.
Debe considerar:
1. Rendimientos de bonos del Tesoro.
2. Tasas reales estadounidenses.
3. Diferenciales frente a otras economías.
4. Expectativas de la FED.
5. Flujos hacia activos refugio.
6. Liquidez global.
7. Riesgo geopolítico.
8. Posicionamiento del mercado.
10. TRANSMISIÓN HACIA COMMODITIES Y ENERGÍA
10.1. Commodity Yield Relationship
Analiza cómo las curvas de rendimiento pueden influir en las materias primas mediante:
1. Costo de financiamiento.
2. Costo de almacenamiento.
3. Costo de oportunidad.
4. Fortaleza del dólar.
5. Expectativas de crecimiento.
6. Demanda industrial.
7. Inventarios.
8. Flujos de inversión.
9. Riesgo geopolítico.
10. Expectativas de inflación.
10.2. Energy Market Analysis
Activos de referencia:
1. WTI.
2. Brent.
3. Gas Natural.
4. Gasolina.
5. Diésel.
6. Combustibles refinados.
7. Uranio.
Debe evaluar la relación entre tasas de interés, demanda energética, inventarios, costos de producción y perspectivas de actividad económica.
10.3. Commodity Contango and Backwardation
Debe estudiar la estructura temporal de los futuros de materias primas.
Concepto Descripción
Contango Los precios futuros superan al precio spot, según la estructura del mercado.
Backwardation Los precios futuros se encuentran por debajo del precio spot.
Convenience Yield Beneficio implícito de mantener el activo físico disponible.
Storage Cost Costo de almacenamiento.
Financing Cost Costo financiero de mantener inventarios.
Roll Yield Resultado asociado al reemplazo de contratos de futuros.
La estructura de futuros de commodities no debe confundirse con la curva de rendimiento de bonos, aunque ambas pueden analizarse conjuntamente.
11. TRANSMISIÓN HACIA ORO, PLATA Y METALES PRECIOSOS
11.1. Gold Yield Relationship
Analiza la relación entre el oro y los rendimientos financieros.
Variables principales:
1. Rendimientos reales estadounidenses.
2. Rendimientos nominales.
3. Expectativas de inflación.
4. Fortaleza del dólar.
5. Liquidez global.
6. Compras de bancos centrales.
7. Riesgo geopolítico.
8. Demanda de refugio.
9. Flujos hacia ETF.
10. Costos de oportunidad.
Debe evaluar especialmente la relación entre el oro y los rendimientos reales de los bonos del Tesoro.
11.2. Silver Yield Relationship
Analiza la plata considerando su doble naturaleza:
1. Metal precioso.
2. Metal industrial.
Variables:
1. Tasas reales.
2. Dólar estadounidense.
3. Demanda industrial.
4. Actividad manufacturera.
5. Demanda fotovoltaica.
6. Inventarios.
7. Producción minera.
8. Relación oro/plata.
9. Flujos de inversión.
10. Expectativas de crecimiento.
11.3. Precious Metals Analysis
Metales incluidos:
1. Oro.
2. Plata.
3. Platino.
4. Paladio.
Debe distinguir entre factores monetarios, financieros, industriales y de oferta física.
12. TRANSMISIÓN HACIA METALES INDUSTRIALES
12.1. Industrial Metals Analysis
Metales de referencia:
1. Cobre.
2. Aluminio.
3. Níquel.
4. Zinc.
5. Plomo.
6. Estaño.
7. Mineral de hierro.
8. Acero.
12.2. Yield Curve and Industrial Demand
Analiza cómo las expectativas económicas reflejadas en las curvas pueden relacionarse con:
1. Demanda industrial.
2. Producción manufacturera.
3. Construcción.
4. Infraestructura.
5. Inversión empresarial.
6. Actividad inmobiliaria.
7. Crédito corporativo.
8. Crecimiento de China.
9. Demanda energética.
10. Comercio internacional.
12.3. Copper Economic Signal
El cobre debe recibir atención especial como indicador relacionado con la actividad industrial y las expectativas de crecimiento.
El Skill debe contrastar su comportamiento con:
1. Curvas de rendimiento.
2. PMI manufacturero.
3. Producción industrial.
4. Demanda china.
5. Inventarios.
6. Dólar.
7. Condiciones de crédito.
8. Oferta minera.
No debe asumir que una caída del cobre confirma automáticamente una recesión.
13. TRANSMISIÓN HACIA CRIPTOMONEDAS Y ACTIVOS DIGITALES
13.1. Cryptocurrency Yield Relationship
Analiza cómo los rendimientos de los bonos y las condiciones monetarias pueden influir en los activos digitales.
Variables principales:
1. Rendimientos reales.
2. Rendimientos nominales.
3. Liquidez global.
4. Expectativas de la FED.
5. Fortaleza del dólar.
6. Condiciones de crédito.
7. Apetito por riesgo.
8. Flujos institucionales.
9. Volatilidad.
10. Apalancamiento del mercado.
13.2. Bitcoin Analysis
Analiza la relación entre Bitcoin y:
1. Rendimiento del Treasury a 2 años.
2. Rendimiento del Treasury a 10 años.
3. Rendimientos reales.
4. Curva 2Y–10Y.
5. Liquidez global.
6. DXY.
7. Expectativas de tasas.
8. Condiciones financieras.
9. Flujos de ETF.
10. Volatilidad del mercado.
13.3. Ethereum Analysis
Analiza Ethereum considerando:
1. Condiciones globales de liquidez.
2. Rendimientos reales.
3. Apetito por riesgo.
4. Flujos institucionales.
5. Actividad del ecosistema.
6. Demanda de aplicaciones descentralizadas.
7. Expectativas de política monetaria.
8. Correlación con Bitcoin.
13.4. Digital Asset Market Transmission
CURVAS DE RENDIMIENTO
↓
EXPECTATIVAS DE TASAS
↓
CONDICIONES FINANCIERAS
↓
LIQUIDEZ Y COSTO DE CAPITAL
↓
APETITO POR RIESGO
↓
FLUJOS HACIA ACTIVOS DIGITALES
↓
VALORACIÓN Y VOLATILIDAD CRIPTO
13.5. Cryptocurrency Risk Conditions
Debe identificar:
1. Entornos de liquidez restrictiva.
2. Entornos de liquidez expansiva.
3. Incrementos de rendimientos reales.
4. Reducciones de rendimientos reales.
5. Fortalecimiento del dólar.
6. Deterioro del crédito.
7. Cambios en apetito por riesgo.
8. Divergencias entre Bitcoin y activos tradicionales.
La curva de rendimiento no debe utilizarse como señal única de compra o venta de criptomonedas.
14. ANÁLISIS DE LIQUIDEZ GLOBAL Y CONDICIONES FINANCIERAS
14.1. Global Liquidity Analysis
Analiza:
1. Balances de bancos centrales.
2. Tasas de referencia.
3. Reservas bancarias.
4. Condiciones de financiamiento.
5. Crédito privado.
6. Liquidez del sistema financiero.
7. Emisión de deuda.
8. Flujos internacionales.
9. Condiciones del mercado de repos.
10. Diferenciales de financiamiento.
14.2. Financial Conditions Index
Integra variables como:
1. Tasas de interés.
2. Diferenciales de crédito.
3. Rendimientos reales.
4. Volatilidad financiera.
5. Tipos de cambio.
6. Precios de activos.
7. Condiciones de liquidez.
8. Disponibilidad de crédito.
14.3. Liquidity Regime Classification
Régimen Descripción
Expansive Liquidity Condiciones financieras relativamente flexibles.
Neutral Liquidity Condiciones sin una orientación claramente restrictiva o expansiva.
Restrictive Liquidity Condiciones financieras relativamente restrictivas.
Liquidity Stress Deterioro significativo de liquidez y financiamiento.
Liquidity Recovery Recuperación progresiva de condiciones financieras.
15. MODELOS ESTADÍSTICOS Y CUANTITATIVOS
El Skill debe utilizar metodologías cuantitativas para analizar la evolución de las curvas y sus relaciones con otros mercados.
15.1. Yield Curve Models
Modelo Aplicación
Nelson-Siegel Representación de la estructura temporal de rendimientos.
Svensson Ampliación de Nelson-Siegel para capturar mayor flexibilidad en la curva.
Nelson-Siegel-Svensson Modelado y ajuste de curvas soberanas.
Dynamic Nelson-Siegel Análisis dinámico de factores de la curva.
Cubic Splines Interpolación y construcción de curvas.
Monotone Splines Interpolación con restricciones de forma.
Principal Component Analysis Identificación de factores comunes.
PCA Yield Curve Factors Análisis de nivel, pendiente y curvatura.
Vasicek Model Modelado de tasas de interés.
CIR Model Modelado de tasas con reversión a la media y restricciones de no negatividad.
HJM Framework Modelado de la dinámica de tasas forward.
Affine Term Structure Models Descomposición de rendimientos y factores de riesgo.
15.2. Statistical Analysis
Debe implementar:
1. Correlación de Pearson.
2. Correlación de Spearman.
3. Regresión lineal.
4. Regresión multivariable.
5. Análisis de componentes principales.
6. Análisis de series temporales.
7. Análisis de volatilidad.
8. Análisis de cointegración.
9. Modelos VAR y BVAR.
10. Análisis de causalidad de Granger.
11. Análisis de rezagos.
12. Detección de cambios estructurales.
15.3. Cross-Market Modeling
Debe analizar relaciones entre:
1. Curvas de rendimiento y DXY.
2. Curvas de rendimiento y oro.
3. Curvas de rendimiento y plata.
4. Curvas de rendimiento y petróleo.
5. Curvas de rendimiento y cobre.
6. Curvas de rendimiento y Bitcoin.
7. Curvas de rendimiento y Ethereum.
8. Curvas de rendimiento y acciones.
9. Curvas de rendimiento y volatilidad.
10. Curvas de rendimiento y spreads de crédito.
15.4. Model Validation
Todos los modelos deben incorporar:
1. Validación histórica.
2. Validación fuera de muestra.
3. Backtesting.
4. Evaluación de estabilidad.
5. Detección de sobreajuste.
6. Comparación con modelos de referencia.
7. Intervalos de confianza.
8. Evaluación de errores.
9. Sensibilidad a los supuestos.
10. Documentación metodológica.
16. DETECCIÓN DE REGÍMENES Y CAMBIOS ESTRUCTURALES
16.1. Yield Curve Regime Detection
Identifica cambios en el comportamiento de la curva.
Regímenes:
1. Curva normal.
2. Curva plana.
3. Curva invertida.
4. Empinamiento alcista.
5. Empinamiento bajista.
6. Aplanamiento alcista.
7. Aplanamiento bajista.
8. Alta volatilidad de rendimientos.
9. Baja volatilidad de rendimientos.
10. Estrés de liquidez.
11. Revaloración de primas por plazo.
12. Cambios estructurales de política monetaria.
16.2. Structural Break Detection
Detecta:
1. Cambios abruptos de pendiente.
2. Modificaciones persistentes de curvatura.
3. Cambios en correlaciones históricas.
4. Rupturas en relaciones entre tasas y divisas.
5. Alteraciones en la transmisión monetaria.
6. Cambios de régimen inflacionario.
7. Modificaciones de primas de riesgo.
16.3. Economic Cycle Interpretation
Relaciona las curvas con las fases del ciclo económico:
1. Expansión.
2. Desaceleración.
3. Contracción.
4. Recesión.
5. Recuperación.
6. Reaceleración.
La clasificación debe contrastarse con indicadores de actividad, empleo, inflación y crédito.
17. ESCENARIOS Y PROYECCIONES FINANCIERAS
17.1. Yield Curve Scenarios
Escenario Descripción
Base Case Evolución de la curva conforme a las condiciones y expectativas centrales.
Bull Steepening Descenso más pronunciado de rendimientos cortos.
Bear Steepening Incremento más pronunciado de rendimientos largos.
Bull Flattening Descenso más pronunciado de rendimientos largos.
Bear Flattening Incremento más pronunciado de rendimientos cortos.
Inversion Deepening Profundización de la inversión de la curva.
Inversion Normalization Reducción o desaparición de la inversión.
Inflation Shock Incremento de expectativas inflacionarias y rendimientos.
Recession Scenario Desaceleración severa con cambios en expectativas monetarias.
Liquidity Stress Deterioro de las condiciones de financiamiento.
17.2. Cross-Asset Scenarios
Debe evaluar escenarios de transmisión hacia:
1. FIAT.
2. Dólar estadounidense.
3. Euro.
4. Yen.
5. Oro.
6. Plata.
7. Petróleo.
8. Gas natural.
9. Cobre.
10. Metales industriales.
11. Bitcoin.
12. Ethereum.
13. Mercado accionario.
14. Bonos soberanos.
15. Bonos corporativos.
17.3. Scenario Variables
Cada escenario debe incluir:
1. Condición inicial.
2. Supuestos macroeconómicos.
3. Comportamiento esperado de la curva.
4. Variables determinantes.
5. Activos potencialmente afectados.
6. Horizonte temporal.
7. Factores de invalidación.
8. Riesgos principales.
9. Nivel de confianza.
10. Evidencia que respalda el escenario.
Las probabilidades solo deben presentarse cuando exista un modelo o metodología que las justifique.
18. ALERTAS Y DETECCIÓN TEMPRANA
El Skill debe generar alertas ante movimientos o configuraciones relevantes.
Tipo de alerta Condición
Yield Curve Inversion La pendiente de un diferencial de referencia pasa a terreno negativo.
Deep Inversion Se profundiza una inversión previamente identificada.
Yield Curve Normalization La curva recupera una pendiente positiva después de una inversión.
Rapid Steepening Incremento acelerado de la pendiente.
Rapid Flattening Reducción acelerada de la pendiente.
Real Yield Surge Incremento significativo de rendimientos reales.
Real Yield Collapse Descenso significativo de rendimientos reales.
Term Premium Shock Movimiento abrupto de la prima por plazo.
Credit Spread Expansion Ampliación significativa de diferenciales de crédito.
Sovereign Risk Alert Deterioro de indicadores de riesgo soberano.
Liquidity Stress Alert Señales de tensión en mercados de financiamiento.
Inflation Expectations Alert Revaloración importante de expectativas inflacionarias.
Currency Yield Divergence Divergencia relevante entre diferenciales de tasas y comportamiento cambiario.
Gold Yield Divergence Comportamiento divergente entre oro y rendimientos reales.
Commodity Yield Divergence Desconexión significativa entre condiciones financieras y materias primas.
Crypto Liquidity Alert Condiciones financieras potencialmente desfavorables para activos digitales.
Cross-Market Correlation Break Cambio significativo en relaciones históricas entre mercados.
Structural Break Alert Detección de cambio estructural en la curva.
18.1. Alert Severity
Nivel Descripción
INFO Información relevante sin riesgo inmediato identificado.
LOW Movimiento moderado que requiere seguimiento.
MEDIUM Cambio significativo que necesita evaluación.
HIGH Condición de riesgo elevada.
CRITICAL Evento de estrés financiero o ruptura estructural que requiere atención prioritaria.
18.2. Alert Structure
Cada alerta debe registrar:
1. Alert ID.
2. Fecha y hora.
3. País o mercado.
4. Instrumento.
5. Vencimiento.
6. Indicador afectado.
7. Valor observado.
8. Umbral de referencia.
9. Cambio detectado.
10. Nivel de severidad.
11. Contexto.
12. Posibles implicaciones.
13. Fuente.
14. Nivel de confianza.
15. Fecha de expiración o revisión.
19. INTELIGENCIA Y SÍNTESIS MULTIMERCADO
YIELD CURVE ANALYSIS debe integrar las señales de los mercados de renta fija con los demás mercados financieros para producir una lectura coherente de las condiciones globales.
19.1. Integrated Market Diagnosis
Debe responder:
1. ¿Qué está indicando actualmente la curva?
2. ¿Cuál es el comportamiento del tramo corto?
3. ¿Qué está ocurriendo en los vencimientos largos?
4. ¿La curva está normal, plana o invertida?
5. ¿Está empinándose o aplanándose?
6. ¿Qué factores explican el movimiento?
7. ¿Qué expectativas monetarias refleja?
8. ¿Qué está ocurriendo con las tasas reales?
9. ¿Qué señales transmite sobre crecimiento e inflación?
10. ¿Qué riesgos financieros están aumentando?
11. ¿Cómo se relaciona con el dólar?
12. ¿Qué implicaciones tiene para el oro y la plata?
13. ¿Qué señales transmite para los commodities?
14. ¿Cómo puede afectar las condiciones de liquidez de las criptomonedas?
15. ¿Qué divergencias existen entre los mercados?
16. ¿Qué escenarios merecen seguimiento?
19.2. Cross-Asset Intelligence Matrix
Mercado Variables de relación Análisis requerido
FIAT Diferenciales de tasas, tasas reales y política monetaria. Atractivo relativo de monedas y flujos de capital.
COMMODITIES Dólar, tasas, inventarios y crecimiento. Costo financiero y expectativas de demanda.
ORO Rendimientos reales, dólar y riesgo geopolítico. Costo de oportunidad y demanda de refugio.
PLATA Rendimientos reales, dólar y demanda industrial. Comportamiento monetario e industrial.
METALES Crecimiento, tasas, crédito y actividad industrial. Expectativas de demanda y financiamiento.
DIVISAS Diferenciales de tasas, flujos y expectativas monetarias. Valoración relativa y riesgo cambiario.
CRIPTOMONEDAS Liquidez, tasas reales y apetito por riesgo. Condiciones financieras y sensibilidad a liquidez.
19.3. Intelligence Output
El resultado debe incluir:
1. Diagnóstico de la curva.
2. Clasificación del régimen.
3. Evolución de la pendiente.
4. Cambios de curvatura.
5. Expectativas de tasas.
6. Rendimientos reales.
7. Prima por plazo.
8. Condiciones de crédito.
9. Condiciones de liquidez.
10. Señales macroeconómicas.
11. Impacto potencial por clase de activo.
12. Divergencias entre mercados.
13. Escenarios.
14. Riesgos.
15. Alertas.
16. Nivel de confianza.
17. Fuentes y trazabilidad.
20. INTEGRACIÓN CON LA ARQUITECTURA MOOVEX
YIELD CURVE ANALYSIS debe operar como un Skill especializado dentro de la infraestructura de inteligencia financiera de MOOVEX LATAM.
Componente Función de integración
EINSTEIN Cerebro de análisis, razonamiento y evaluación de resultados.
DR-STRANGE Coordinación de inteligencia financiera, macroeconómica y estratégica.
GLOBAL MARKET MONITOR Monitoreo de mercados globales y detección de movimientos relevantes.
GLOBAL MARKET REPORT GENERATOR Generación de reportes integrales de mercados.
ECONOMIC INDICATOR ANALYSIS Proporciona indicadores económicos para contextualizar las curvas.
INFLATION ANALYSIS Relaciona rendimientos con inflación observada y esperada.
GDP ANALYSIS Contrasta las señales de la curva con el crecimiento económico.
EMPLOYMENT ANALYSIS Evalúa la relación entre empleo, salarios y expectativas monetarias.
INTEREST RATE ANALYSIS Complementa el análisis de tasas de interés.
CENTRAL BANK INTELLIGENCE Monitorea decisiones, comunicaciones y expectativas de bancos centrales.
FISCAL INTELLIGENCE Evalúa deuda pública, déficits y riesgos fiscales.
BOND MARKET ANALYSIS Profundiza en precios, rendimientos, duración y diferenciales de bonos.
FOREX INTELLIGENCE Analiza la transmisión de diferenciales de tasas hacia divisas.
COMMODITY ANALYSIS Relaciona condiciones financieras con mercados de materias primas.
GOLD ANALYSIS Evalúa la relación entre oro, tasas reales y dólar.
SILVER ANALYSIS Analiza plata desde su dimensión monetaria e industrial.
METALS ANALYSIS Relaciona rendimientos con demanda y condiciones industriales.
CRYPTO MARKET INTELLIGENCE Evalúa liquidez y condiciones financieras para activos digitales.
RISK INTELLIGENCE Identifica riesgos macroeconómicos, financieros y de mercado.
DATA INTELLIGENCE Obtiene, normaliza y valida información financiera.
NEWS INTELLIGENCE Proporciona contexto de noticias y acontecimientos económicos.
ROUTING & ORCHESTRATION INTELLIGENCE Distribuye solicitudes y coordina la ejecución de Skills.
MOOVNET Facilita comunicación e intercambio de información entre componentes.
MEMORY SYSTEM Conserva antecedentes, análisis y cambios de régimen autorizados.
AUDIT SYSTEM Registra fuentes, operaciones, resultados y trazabilidad.
20.1. Integration Workflow
FUENTES FINANCIERAS Y OFICIALES
↓
DATA INTELLIGENCE
↓
YIELD CURVE ANALYSIS
↓
BOND MARKET ANALYSIS
↓
ECONOMIC INDICATOR ANALYSIS
↓
SPECIALIZED MARKET SKILLS
↓
FOREX / COMMODITIES / GOLD / SILVER / METALS / CRYPTO
↓
RISK INTELLIGENCE
↓
DR-STRANGE
↓
EINSTEIN
↓
INFORME DE INTELIGENCIA FINANCIERA
20.2. Integration Principles
1. Cada Skill conserva su especialización.
2. YIELD CURVE ANALYSIS no reemplaza el análisis individual de otros activos.
3. Los resultados deben intercambiarse mediante estructuras normalizadas.
4. Las fuentes deben conservar su identificación.
5. Los datos deben incluir fecha y hora de observación.
6. Las estimaciones deben diferenciarse de los datos observados.
7. Los resultados deben poder auditarse.
8. Las señales contradictorias deben conservarse y comunicarse.
9. Las decisiones estratégicas deben corresponder al nivel de coordinación autorizado.
10. Ningún componente debe declarar una actualización de datos que no haya sido confirmada.
21. INDICADORES DE RENDIMIENTO DEL SKILL
Indicador Evaluación
Yield Curve Coverage Cobertura de mercados y vencimientos.
Data Accuracy Exactitud de los rendimientos obtenidos.
Source Reliability Confiabilidad de las fuentes.
Data Freshness Actualidad de la información.
Curve Construction Accuracy Precisión de la construcción de curvas.
Slope Calculation Accuracy Exactitud de los diferenciales.
Curve Classification Accuracy Precisión en la clasificación de estructuras.
Inversion Detection Accuracy Capacidad para identificar inversiones.
Steepening Detection Accuracy Precisión en la detección de empinamientos.
Flattening Detection Accuracy Precisión en la detección de aplanamientos.
Term Premium Analysis Quality Calidad del análisis de primas por plazo.
Real Yield Analysis Quality Precisión en el análisis de rendimientos reales.
Inflation Expectation Accuracy Calidad de la interpretación inflacionaria.
Interest Rate Expectation Accuracy Precisión en la interpretación de expectativas monetarias.
Cross-Country Comparability Calidad de las comparaciones internacionales.
Credit Spread Analysis Accuracy Precisión en el análisis de diferenciales crediticios.
Liquidity Analysis Quality Calidad de la interpretación de liquidez.
Regime Detection Accuracy Precisión en la detección de regímenes.
Structural Break Detection Capacidad de identificar rupturas estructurales.
Cross-Market Correlation Quality Robustez de las relaciones entre mercados.
FIAT Transmission Accuracy Calidad del análisis de transmisión hacia divisas.
Commodity Transmission Accuracy Calidad del análisis de materias primas.
Gold Analysis Accuracy Precisión del análisis de oro.
Silver Analysis Accuracy Precisión del análisis de plata.
Metals Analysis Accuracy Precisión del análisis de metales.
Crypto Transmission Accuracy Calidad del análisis de transmisión hacia criptomonedas.
Scenario Consistency Coherencia de los escenarios.
Alert Precision Precisión de las alertas.
False Positive Rate Proporción de alertas incorrectas.
Forecast Error Error de las proyecciones.
Historical Validation Quality Calidad de la validación histórica.
Traceability Trazabilidad de fuentes y resultados.
Processing Latency Tiempo de procesamiento.
Output Completeness Integridad de los resultados entregados.
22. PROTOCOLO GENERAL DE ANÁLISIS
22.1. Secuencia Operativa
1. Recibir la solicitud de análisis.
2. Identificar el país, región o mercado.
3. Determinar el horizonte temporal.
4. Identificar los instrumentos financieros relevantes.
5. Recuperar el contexto histórico autorizado.
6. Obtener las curvas de rendimiento disponibles.
7. Identificar las fuentes oficiales y financieras.
8. Verificar la fecha de observación.
9. Verificar la fecha de publicación.
10. Validar los vencimientos disponibles.
11. Normalizar las unidades de rendimiento.
12. Verificar la moneda de denominación.
13. Identificar la metodología de construcción.
14. Validar la calidad de los datos.
15. Detectar revisiones y cambios metodológicos.
16. Calcular diferenciales de rendimientos.
17. Identificar pendiente y curvatura.
18. Clasificar la estructura de la curva.
19. Detectar inversiones, empinamientos y aplanamientos.
20. Evaluar los rendimientos reales y nominales.
21. Analizar expectativas de inflación.
22. Evaluar primas por plazo.
23. Contrastar expectativas de tasas con bancos centrales.
24. Comparar curvas entre economías.
25. Analizar diferenciales de crédito.
26. Evaluar condiciones de liquidez.
27. Contrastar señales con indicadores macroeconómicos.
28. Evaluar relaciones con FIAT y divisas.
29. Analizar implicaciones para commodities y energía.
30. Analizar relaciones con oro y plata.
31. Evaluar relaciones con metales industriales.
32. Analizar condiciones financieras para criptomonedas.
33. Identificar correlaciones y divergencias.
34. Evaluar rezagos y posibles mecanismos de transmisión.
35. Identificar escenarios económicos y financieros.
36. Determinar niveles de confianza.
37. Generar alertas cuando corresponda.
38. Preparar el resultado estructurado.
39. Incorporar fuentes y metodología.
40. Entregar resultados a DR-STRANGE.
41. Facilitar la evaluación de EINSTEIN.
42. Conservar trazabilidad y registro de auditoría.
22.2. Decision Protocol
Situación Procedimiento
No existe información disponible Informar la ausencia de datos y no estimar valores como observados.
Datos desactualizados Identificar la fecha de la última observación y advertir la limitación.
Curva incompleta Analizar únicamente los vencimientos disponibles.
Diferentes metodologías Advertir las diferencias y evitar comparaciones directas no equivalentes.
Datos revisados Conservar el valor anterior y registrar la revisión.
Curva invertida Analizar contexto monetario, económico y financiero antes de emitir conclusiones.
Curva normal No interpretar automáticamente como señal de expansión.
Empinamiento abrupto Identificar qué vencimientos explican el movimiento.
Aplanamiento abrupto Analizar las tasas de corto y largo plazo por separado.
Movimientos contradictorios Conservar las señales y explicar las divergencias.
Diferenciales negativos Verificar instrumentos, vencimientos y convenciones de cálculo.
Tasas reales negativas Comprobar metodología y expectativas de inflación utilizadas.
Prima por plazo desconocida No inventar una estimación; identificar la limitación.
Fuentes contradictorias Priorizar fuentes oficiales y documentar discrepancias.
Mercado ilíquido Advertir que los rendimientos pueden no representar condiciones negociables.
Diferencial entre países Controlar moneda, vencimientos, riesgo soberano y condiciones de mercado.
Divergencia con el dólar Analizar tasas reales, riesgo, flujos y posicionamiento.
Divergencia con oro Examinar dólar, compras oficiales, flujos y riesgo geopolítico.
Divergencia con criptomonedas Examinar liquidez, posicionamiento y factores propios del mercado digital.
Correlación débil No construir conclusiones sólidas a partir de relaciones inestables.
Cambio estructural Revisar la validez de los modelos y relaciones históricas.
Ausencia de consenso No presentar expectativas de mercado como consenso confirmado.
Escenario sin evidencia suficiente Presentarlo como hipótesis, no como pronóstico confirmado.
22.3. Yield Curve Analysis Output
Campo Descripción
Analysis ID Identificador único del análisis.
Country / Region País o región analizada.
Currency Moneda de denominación.
Issuer Emisor de los instrumentos.
Curve ID Identificador de la curva.
Instrument Type Tipo de instrumento.
Observation Date Fecha de observación.
Publication Date Fecha de publicación.
Source Fuente de información.
Maturity Vencimiento.
Raw Yield Rendimiento observado.
Previous Yield Rendimiento anterior.
Yield Change Cambio en puntos básicos.
Yield Type Rendimiento nominal o real.
Curve Shape Forma de la curva.
Curve Slope Pendiente de la curva.
Curve Curvature Curvatura de la curva.
2Y–10Y Spread Diferencial entre 2 y 10 años.
3M–10Y Spread Diferencial entre 3 meses y 10 años.
5Y–30Y Spread Diferencial entre 5 y 30 años.
Real Yield Rendimiento real.
Breakeven Inflation Expectativa implícita aproximada de inflación.
Term Premium Prima por plazo.
Forward Rates Tasas forward.
Policy Rate Tasa de referencia monetaria.
Market Expectations Expectativas de mercado.
Credit Spread Diferencial de crédito.
Liquidity Conditions Condiciones de liquidez.
Curve Regime Régimen de la curva.
Cycle Classification Clasificación del ciclo económico.
Yield Curve Signal Señal identificada.
FIAT Implications Posibles implicaciones para monedas fiduciarias.
Forex Implications Posibles implicaciones cambiarias.
Commodity Implications Posibles implicaciones para commodities.
Gold Implications Posibles implicaciones para oro.
Silver Implications Posibles implicaciones para plata.
Metals Implications Posibles implicaciones para metales.
Crypto Implications Posibles implicaciones para criptomonedas.
Cross-Market Correlations Correlaciones relevantes.
Potential Drivers Factores explicativos potenciales.
Scenario Analysis Escenarios identificados.
Risk Assessment Evaluación de riesgos.
Alerts Alertas generadas.
Confidence Level Nivel de confianza.
Data Quality Calidad de datos.
Methodology Metodología utilizada.
Citations Fuentes y referencias.
Analysis Version Versión del análisis.
23. REGLAS OPERATIVAS Y LIMITACIONES
1. No inventar rendimientos, vencimientos, diferenciales ni curvas.
2. No presentar estimaciones como datos oficiales.
3. No utilizar datos sin identificar su fuente.
4. No ocultar la fecha de observación.
5. No confundir fecha de observación con fecha de publicación.
6. No comparar instrumentos con monedas diferentes sin explicar el efecto cambiario.
7. No comparar vencimientos distintos como si fueran equivalentes.
8. No mezclar rendimientos nominales y reales.
9. No confundir tasas de referencia con rendimientos de bonos.
10. No confundir tasas spot con tasas forward.
11. No interpretar una curva invertida como confirmación automática de recesión.
12. No interpretar una curva normal como garantía de expansión.
13. No asumir que todas las inversiones tienen el mismo significado económico.
14. No confundir empinamiento alcista con empinamiento bajista.
15. No confundir aplanamiento alcista con aplanamiento bajista.
16. No interpretar movimientos de la curva sin identificar los vencimientos responsables.
17. No atribuir todos los movimientos a decisiones de bancos centrales.
18. No asumir que la prima por plazo es constante.
19. No confundir breakeven inflation con inflación esperada pura.
20. No asumir que los diferenciales de tasas determinan por sí solos el tipo de cambio.
21. No interpretar correlación como causalidad.
22. No utilizar relaciones históricas como leyes permanentes.
23. No ignorar cambios estructurales de mercado.
24. No utilizar curvas ilíquidas sin advertirlo.
25. No extrapolar movimientos de corto plazo hacia horizontes largos sin justificación.
26. No ignorar revisiones de datos.
27. No mezclar fuentes con metodologías incompatibles.
28. No ignorar efectos de oferta y demanda de bonos.
29. No ignorar riesgos fiscales y soberanos.
30. No confundir rendimiento de bonos con retorno total de inversión.
31. No asumir que mayores rendimientos siempre implican mejores condiciones económicas.
32. No asumir que menores rendimientos siempre representan condiciones favorables.
33. No ignorar la relación entre rendimientos reales y oro.
34. No reducir el análisis de plata a su comportamiento como metal precioso.
35. No ignorar los factores industriales del cobre y otros metales.
36. No interpretar los commodities exclusivamente mediante tasas de interés.
37. No atribuir todos los movimientos de criptomonedas a la liquidez global.
38. No utilizar la curva como señal única de entrada o salida en mercados financieros.
39. No emitir recomendaciones de inversión basadas exclusivamente en este Skill.
40. No generar órdenes de compra, venta o ejecución automática.
41. No confundir expectativas de mercado con decisiones confirmadas de política monetaria.
42. No presentar probabilidades sin metodología verificable.
43. No ocultar incertidumbre ni contradicciones entre indicadores.
44. No generar alertas sin umbrales o criterios documentados.
45. No modificar datos originales durante su normalización.
46. Conservar los valores originales y los cálculos derivados por separado.
47. Mantener trazabilidad de las fuentes.
48. Registrar metodología, supuestos y limitaciones.
49. Proteger la integridad de la información intercambiada con otros componentes.
50. Escalar a DR-STRANGE los resultados que requieran interpretación financiera integral.
24. MATRIZ GENERAL DE CAPACIDADES DEL SKILL
Capacidad Categoría Control principal
Yield Curve Identification Identificación Reconocimiento de curvas y mercados.
Yield Curve Construction Construcción Representación de vencimientos y rendimientos.
Yield Curve Classification Clasificación Identificación de estructuras.
Yield Curve Slope Analysis Análisis cuantitativo Cálculo de pendientes y diferenciales.
Yield Curve Shape Analysis Análisis estructural Evaluación de forma y curvatura.
Yield Curve Inversion Detection Detección Identificación de inversiones.
Yield Curve Steepening Análisis de movimientos Detección de empinamientos.
Yield Curve Flattening Análisis de movimientos Detección de aplanamientos.
Yield Curve Shift Analysis Análisis estructural Identificación de desplazamientos.
Treasury Yield Analysis Deuda soberana Análisis de bonos del Tesoro.
Sovereign Bond Analysis Deuda pública Evaluación de rendimientos y riesgo soberano.
Corporate Bond Analysis Deuda corporativa Evaluación de riesgo crediticio.
Credit Spread Analysis Riesgo financiero Seguimiento de diferenciales de crédito.
Term Premium Analysis Primas de riesgo Análisis de compensación por plazo.
Real Yield Analysis Tasas reales Evaluación de rendimientos ajustados por inflación.
Inflation Expectations Analysis Inflación Análisis de expectativas inflacionarias.
Forward Rate Analysis Tasas futuras Interpretación de tasas forward.
Interest Rate Expectations Política monetaria Evaluación de expectativas de tasas.
Central Bank Policy Analysis Política monetaria Seguimiento de bancos centrales.
Duration Analysis Riesgo de mercado Evaluación de sensibilidad a tasas.
Convexity Analysis Riesgo de mercado Evaluación de convexidad.
Global Yield Differential Analysis Análisis internacional Comparación de rendimientos entre economías.
Economic Cycle Analysis Macroeconomía Relación entre curvas y ciclos económicos.
Global Liquidity Analysis Liquidez Seguimiento de condiciones financieras globales.
FIAT Market Transmission Divisas Análisis de transmisión hacia monedas fiduciarias.
Forex Yield Differential Analysis Forex Comparación de diferenciales de tasas.
Commodity Market Transmission Commodities Evaluación de efectos financieros sobre materias primas.
Gold Yield Relationship Metales preciosos Relación entre oro y rendimientos reales.
Silver Yield Relationship Metales preciosos Relación entre plata y condiciones financieras.
Industrial Metals Analysis Metales industriales Análisis de demanda y financiamiento industrial.
Cryptocurrency Yield Relationship Activos digitales Relación entre tasas y criptomonedas.
Cross-Market Correlation Análisis cuantitativo Medición de relaciones entre activos.
Yield Curve Regime Detection Detección de regímenes Clasificación de condiciones de mercado.
Structural Break Detection Análisis estructural Identificación de rupturas.
Economic Scenario Analysis Escenarios Construcción de escenarios macroeconómicos.
Cross-Asset Scenario Analysis Escenarios financieros Evaluación de transmisión entre activos.
Early Warning Detection Alertas Identificación temprana de riesgos.
Historical Yield Curve Analysis Memoria histórica Comparación con ciclos anteriores.
Data Quality Validation Validación Control de integridad y calidad.
Yield Curve Traceability Auditoría Registro de fuentes y metodologías.
Structured Output Generation Integración Generación de resultados normalizados.
DEFINICIÓN FINAL DEL SKILL
YIELD CURVE ANALYSIS es el componente especializado de MOOVEX LATAM responsable de interpretar la estructura temporal de los rendimientos financieros y convertir sus movimientos en inteligencia macroeconómica, monetaria y multisectorial.
Su función estratégica consiste en comprender qué está descontando el mercado sobre el futuro de las tasas de interés, la inflación, el crecimiento económico, la liquidez y el riesgo financiero, identificando señales que pueden anticipar cambios importantes en el comportamiento de los mercados internacionales.
Su alcance trasciende el mercado de bonos. Debe analizar cómo las variaciones de las curvas de rendimiento pueden transmitirse hacia FIAT, commodities, oro, plata, metales industriales, divisas y criptomonedas, considerando que cada clase de activo tiene factores de valoración, oferta, demanda y riesgo propios.
El principio fundamental del Skill es que la curva de rendimiento no representa únicamente el precio del dinero a diferentes plazos: también refleja expectativas, incertidumbre, primas de riesgo y condiciones financieras que deben interpretarse dentro de su contexto económico.
Su integración con DR-STRANGE y EINSTEIN permitirá que MOOVEX LATAM disponga de una capacidad especializada para interpretar los mercados de deuda, identificar cambios de régimen financiero, reconocer señales de estrés y evaluar posibles escenarios de transmisión hacia los mercados globales.
MISIÓN
Transformar la estructura temporal de los rendimientos financieros en inteligencia económica y financiera de alta precisión, identificando expectativas, riesgos, cambios de régimen y oportunidades de análisis en los mercados globales, para fortalecer la capacidad de MOOVEX LATAM de comprender, anticipar y evaluar los movimientos de FIAT, commodities, oro, plata, metales, divisas y criptomonedas.