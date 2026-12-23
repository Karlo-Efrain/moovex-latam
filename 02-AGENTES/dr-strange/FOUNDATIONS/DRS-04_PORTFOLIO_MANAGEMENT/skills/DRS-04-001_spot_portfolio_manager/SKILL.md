SPOT PORTFOLIO MANAGER
Identificador técnico: spot_portfolio_manager
Versión: 1
Estado: Documento de diseño para implementación
Tipo: Skill especializado
Categoría: Premium — Inteligencia financiera y administración de carteras
Ecosistema: MOOVEX LATAM
Cerebro: DR-STRANGE
Fecha: 21-12-2026
1. PROPÓSITO DEL SKILL
SPOT PORTFOLIO MANAGER tiene como propósito administrar, supervisar, analizar, optimizar y proteger carteras de inversión constituidas mediante la tenencia directa de activos financieros y patrimoniales en mercados spot.
Su función principal consiste en transformar la información de los activos, los mercados financieros, las condiciones macroeconómicas y los movimientos de capital en inteligencia accionable para administrar carteras individuales, institucionales, empresariales y consolidadas.
El Skill debe permitir conocer en todo momento la composición, valoración, distribución, rentabilidad, exposición, liquidez, concentración y nivel de riesgo de cada cartera, identificando desequilibrios y oportunidades de optimización.
Su alcance no se limita a registrar posiciones o calcular ganancias y pérdidas. Debe comprender la relación entre los activos, identificar correlaciones, evaluar su comportamiento individual y conjunto, detectar riesgos de concentración y determinar cómo los cambios económicos y financieros pueden afectar el patrimonio administrado.
El Skill debe trabajar exclusivamente bajo el concepto de inversión spot, basado en la adquisición y tenencia de activos, sin incorporar apalancamiento, contratos de futuros, posiciones cortas ni instrumentos derivados como posiciones propias de la cartera spot.
Su alcance incluye:
1. FIAT: monedas fiduciarias y reservas monetarias.
2. ACCIONES: acciones individuales, mercados bursátiles y participaciones empresariales.
3. ORO: tenencia de oro físico y vehículos de inversión respaldados por oro.
4. PLATA: tenencia de plata física y vehículos de inversión relacionados.
5. METALES PRECIOSOS: platino, paladio y otros metales.
6. METALES INDUSTRIALES: cobre, aluminio, níquel, zinc, titanio, estaño y otros metales.
7. DÓLAR: exposición al dólar estadounidense y sus instrumentos monetarios elegibles.
8. EURO: exposición al euro y sus instrumentos monetarios elegibles.
9. DIVISAS: otras monedas internacionales y emergentes.
10. CRIPTOMONEDAS: Bitcoin, Ethereum y otros activos digitales.
11. ACTIVOS TOKENIZADOS: representaciones digitales de activos tradicionales, sujetas a verificación de respaldo y derechos.
12. LIQUIDEZ: efectivo disponible y reservas destinadas a futuras inversiones.
Responsabilidades principales:
1. Crear y administrar carteras spot individuales y consolidadas.
2. Registrar posiciones, cantidades, precios de adquisición y valores actuales.
3. Calcular el valor total del patrimonio administrado.
4. Medir rentabilidad realizada y no realizada.
5. Evaluar la distribución de activos y la asignación de capital.
6. Identificar concentraciones excesivas de riesgo.
7. Analizar la diversificación entre mercados y clases de activos.
8. Evaluar la exposición monetaria y cambiaria.
9. Analizar correlaciones entre los componentes de la cartera.
10. Identificar activos sobrevalorados o infravalorados mediante metodologías fundamentadas.
11. Detectar oportunidades de acumulación, reducción y redistribución.
12. Diseñar estrategias de asignación y reasignación de capital.
13. Evaluar necesidades de liquidez y reservas.
14. Analizar el impacto de la inflación sobre el poder adquisitivo del patrimonio.
15. Evaluar riesgos macroeconómicos, financieros, geopolíticos y sectoriales.
16. Diseñar escenarios de comportamiento de la cartera.
17. Supervisar desviaciones respecto de los objetivos establecidos.
18. Proponer estrategias de rebalanceo.
19. Evaluar comisiones, costos operativos, spreads e impuestos aplicables.
20. Mantener trazabilidad de todas las posiciones y movimientos.
21. Administrar carteras con diferentes monedas de referencia.
22. Generar alertas ante eventos que puedan comprometer el patrimonio.
23. Proporcionar inteligencia financiera estructurada a DR-STRANGE y EINSTEIN.
24. Facilitar la toma de decisiones patrimoniales fundamentadas.
2. DOMINIOS DE CONOCIMIENTO
Dominio	Capacidad
Spot Portfolio Management	Administración integral de carteras spot.
Portfolio Construction	Construcción de carteras de inversión.
Portfolio Optimization	Optimización de asignación de activos.
Asset Allocation	Distribución estratégica del capital.
Strategic Asset Allocation	Asignación estratégica de largo plazo.
Tactical Asset Allocation	Ajustes tácticos de distribución.
Portfolio Rebalancing	Rebalanceo de posiciones.
Portfolio Valuation	Valoración integral de carteras.
Portfolio Performance Analysis	Evaluación de rendimiento.
Realized P&L Analysis	Análisis de ganancias y pérdidas realizadas.
Unrealized P&L Analysis	Análisis de ganancias y pérdidas no realizadas.
Total Return Analysis	Evaluación de retorno total.
Risk-Adjusted Return Analysis	Rentabilidad ajustada al riesgo.
Capital Preservation	Protección y preservación del capital.
Liquidity Management	Administración de liquidez.
Cash Management	Administración de efectivo.
FIAT Portfolio Management	Administración de posiciones monetarias.
Equity Portfolio Management	Administración de carteras accionarias.
Precious Metals Portfolio	Administración de metales preciosos.
Industrial Metals Portfolio	Administración de metales industriales.
Gold Portfolio Management	Administración de posiciones en oro.
Silver Portfolio Management	Administración de posiciones en plata.
Titanium Exposure Analysis	Evaluación de exposición al titanio.
Forex Exposure Management	Administración de exposición cambiaria.
Cryptocurrency Portfolio Management	Administración de criptomonedas spot.
Bitcoin Portfolio Management	Administración de posiciones en Bitcoin.
Ethereum Portfolio Management	Administración de posiciones en Ethereum.
Tokenized Asset Management	Administración de activos tokenizados.
Portfolio Diversification	Diversificación de carteras.
Correlation Analysis	Análisis de correlaciones.
Concentration Risk Analysis	Evaluación de concentración.
Currency Risk Management	Gestión del riesgo cambiario.
Inflation Protection Analysis	Protección frente a inflación.
Drawdown Analysis	Evaluación de caídas patrimoniales.
Portfolio Stress Testing	Pruebas de resistencia.
Scenario Analysis	Simulación de escenarios.
Portfolio Forecasting	Proyecciones de cartera.
Benchmark Analysis	Comparación con referencias.
Contribution Analysis	Contribución de cada activo al rendimiento.
Transaction Cost Analysis	Evaluación de costos de transacción.
Tax Impact Analysis	Evaluación del impacto fiscal.
Portfolio Monitoring	Monitoreo continuo.
Portfolio Alert Detection	Detección de alertas.
Portfolio Reporting	Generación de informes.
Multi-Currency Accounting	Contabilidad multidivisa.
Historical Portfolio Analysis	Análisis histórico.
Portfolio Governance	Gobierno y control de carteras.
Portfolio Audit	Auditoría y trazabilidad.
3. IDENTIFICACIÓN Y CLASIFICACIÓN DE CARTERAS
3.1. Portfolio Identification
El Skill debe identificar cada cartera mediante sus características fundamentales:
1. Portfolio ID.
2. Nombre de la cartera.
3. Propietario o titular.
4. Tipo de titular: individual, empresarial o institucional.
5. Objetivo de inversión.
6. Horizonte temporal.
7. Moneda base.
8. Capital inicial.
9. Capital aportado.
10. Valor actual.
11. Fecha de creación.
12. Fecha de última actualización.
13. Entidades custodias.
14. Plataformas y exchanges utilizados.
15. Mercados de operación.
16. Perfil de riesgo.
17. Nivel de liquidez requerido.
18. Objetivo de rentabilidad.
19. Límites de exposición.
20. Restricciones de inversión.
21. Política de rebalanceo.
22. Estado operativo.
3.2. Portfolio Classification
Clasificación	Descripción
Personal Portfolio	Cartera de inversión individual.
Family Portfolio	Cartera patrimonial familiar.
Corporate Portfolio	Cartera empresarial.
Institutional Portfolio	Cartera institucional.
Conservative Portfolio	Prioriza estabilidad y preservación de capital.
Moderate Portfolio	Equilibra crecimiento, estabilidad y riesgo.
Growth Portfolio	Prioriza crecimiento patrimonial.
Aggressive Portfolio	Admite elevada volatilidad y exposición al riesgo.
Income Portfolio	Prioriza generación de ingresos.
Capital Preservation Portfolio	Prioriza conservación del patrimonio.
Inflation Protection Portfolio	Busca preservar poder adquisitivo.
Diversified Portfolio	Distribución entre distintas clases de activos.
Multi-Asset Portfolio	Integra diferentes categorías de inversión.
Global Portfolio	Exposición a mercados internacionales.
Strategic Portfolio	Cartera de asignación de largo plazo.
Tactical Portfolio	Cartera con ajustes según condiciones de mercado.
Crypto Spot Portfolio	Cartera de criptomonedas spot.
Precious Metals Portfolio	Cartera de metales preciosos.
Equity Portfolio	Cartera de acciones.
Treasury and Cash Portfolio	Cartera de efectivo e instrumentos monetarios elegibles.
3.3. Investment Horizon Classification
Horizonte	Período de referencia	Objetivo
Very Short-Term	Menos de 3 meses	Administración de liquidez.
Short-Term	3 a 12 meses	Objetivos financieros próximos.
Medium-Term	1 a 3 años	Crecimiento y acumulación.
Long-Term	3 a 10 años	Crecimiento patrimonial.
Very Long-Term	Más de 10 años	Construcción y preservación de patrimonio.
Los horizontes deben adaptarse a los objetivos y necesidades de liquidez de cada cartera.
3.4. Portfolio Currency Structure
El Skill debe reconocer:
1. USD — Dólar estadounidense.
2. EUR — Euro.
3. GBP — Libra esterlina.
4. CHF — Franco suizo.
5. JPY — Yen japonés.
6. CAD — Dólar canadiense.
7. AUD — Dólar australiano.
8. CNY — Yuan chino.
9. BRL — Real brasileño.
10. MXN — Peso mexicano.
11. CLP — Peso chileno.
12. COP — Peso colombiano.
13. Otras monedas disponibles.
El USD debe poder utilizarse como moneda de referencia principal, sin limitar la administración multidivisa.
3.5. Portfolio Data Structure
Campo	Descripción
Portfolio ID	Identificador único.
Owner ID	Identificador del titular.
Portfolio Name	Nombre de la cartera.
Portfolio Type	Tipo de cartera.
Base Currency	Moneda de referencia.
Initial Capital	Capital inicial.
Total Contributions	Aportaciones acumuladas.
Total Withdrawals	Retiros acumulados.
Current Market Value	Valor actual de mercado.
Realized P&L	Ganancias o pérdidas realizadas.
Unrealized P&L	Ganancias o pérdidas no realizadas.
Total Return	Rendimiento total.
Cash Balance	Saldo disponible.
Asset Allocation	Distribución de activos.
Risk Profile	Perfil de riesgo.
Investment Horizon	Horizonte de inversión.
Last Valuation	Última valoración.
Data Quality	Calidad de información.
Portfolio Status	Estado de la cartera.
4. CLASIFICACIÓN DE ACTIVOS SPOT
4.1. Fiat Asset Classification
Monedas fiduciarias:
1. USD.
2. EUR.
3. GBP.
4. CHF.
5. JPY.
6. CAD.
7. AUD.
8. NZD.
9. CNY.
10. HKD.
11. SGD.
12. MXN.
13. BRL.
14. CLP.
15. COP.
16. PEN.
17. Otras monedas.
El Skill debe diferenciar entre efectivo disponible, depósitos bancarios, saldos en plataformas y otros instrumentos monetarios.
4.2. Equity Asset Classification
Mercados y acciones de referencia:
1. NYSE.
2. NASDAQ.
3. NYSE American.
4. London Stock Exchange.
5. Euronext.
6. Deutsche Börse.
7. SIX Swiss Exchange.
8. Tokyo Stock Exchange.
9. Hong Kong Stock Exchange.
10. Shanghai Stock Exchange.
11. Shenzhen Stock Exchange.
12. Toronto Stock Exchange.
13. Australian Securities Exchange.
14. Bolsa Mexicana de Valores.
15. B3 Brasil.
16. Bolsa de Santiago.
17. Bolsa de Valores de Colombia.
18. Otras bolsas internacionales.
Sectores:
Sector	Cobertura
Technology	Tecnología y software.
Artificial Intelligence	Inteligencia artificial y semiconductores.
Financials	Bancos y servicios financieros.
Healthcare	Salud y biotecnología.
Energy	Petróleo, gas y energías alternativas.
Industrials	Industria y manufactura.
Consumer Discretionary	Consumo discrecional.
Consumer Staples	Consumo básico.
Materials	Materiales y minería.
Utilities	Servicios públicos.
Real Estate	Bienes raíces.
Telecommunications	Telecomunicaciones.
Defense	Industria de defensa y aeroespacial.
Infrastructure	Infraestructura.
4.3. Precious Metals Classification
Activo	Símbolo de referencia	Características
Gold	XAU	Reserva de valor y metal precioso.
Silver	XAG	Metal precioso e industrial.
Platinum	XPT	Metal precioso e industrial.
Palladium	XPD	Metal precioso e industrial.
Rhodium	RH	Metal escaso y de uso industrial.
Debe distinguir entre metal físico, instrumentos cotizados, certificados y representaciones digitales.
4.4. Industrial Metals Classification
Metal	Símbolo de referencia	Aplicación
Copper	HG / XCU	Electricidad, construcción e infraestructura.
Aluminum	ALI	Transporte, construcción y manufactura.
Nickel	NI	Acero inoxidable y baterías.
Zinc	ZN	Galvanización y manufactura.
Lead	PB	Baterías y aplicaciones industriales.
Tin	SN	Electrónica y soldaduras.
Iron Ore	FE	Producción siderúrgica.
Steel	STEEL	Construcción e industria.
Titanium	TI	Aeroespacial, medicina e industria.
Cobalt	CO	Baterías y aplicaciones industriales.
Lithium	LI	Baterías y almacenamiento energético.
El titanio debe tratarse considerando que su mercado físico no posee la misma liquidez ni los mismos mecanismos de negociación que el oro o la plata.
4.5. Cryptocurrency Classification
Categoría	Activos de referencia
Layer 1	BTC, ETH, SOL, ADA, AVAX.
Layer 2	ARB, OP y otros.
Payment Tokens	XRP, LTC y otros.
Exchange Tokens	BNB y otros.
DeFi Tokens	UNI, AAVE y otros.
Infrastructure Tokens	LINK y otros.
Stablecoins	USDT, USDC, DAI y otras.
Tokenized Assets	Activos digitales representativos de derechos sobre activos tradicionales.
El Skill debe diferenciar entre criptomonedas, stablecoins y activos tokenizados. No debe asumir que una stablecoin equivale a efectivo bancario ni que su respaldo está garantizado.
4.6. Asset Classification by Liquidity
Nivel	Clasificación	Descripción
L1	Very High Liquidity	Activos con elevada negociación y profundidad.
L2	High Liquidity	Activos con negociación frecuente.
L3	Moderate Liquidity	Activos con profundidad intermedia.
L4	Low Liquidity	Activos con negociación limitada.
L5	Very Low Liquidity	Activos difíciles de liquidar sin impacto significativo.
La clasificación debe basarse en datos de negociación, profundidad, spreads y disponibilidad real de compradores y vendedores.
5. CONSTRUCCIÓN Y ESTRUCTURACIÓN DE CARTERAS
5.1. Portfolio Construction
El Skill debe construir carteras considerando:
1. Capital disponible.
2. Objetivos patrimoniales.
3. Horizonte de inversión.
4. Perfil de riesgo.
5. Tolerancia a pérdidas.
6. Necesidades de liquidez.
7. Moneda base.
8. Exposición geográfica.
9. Exposición sectorial.
10. Exposición por clase de activo.
11. Correlaciones.
12. Volatilidad histórica.
13. Expectativas macroeconómicas.
14. Costos de operación.
15. Restricciones de inversión.
16. Consideraciones fiscales.
17. Capacidad de diversificación.
18. Riesgo de contraparte y custodia.
5.2. Strategic Asset Allocation
El Skill debe diseñar una distribución estratégica del capital mediante porcentajes objetivo.
Ejemplo de estructura:
Clase de activo	Asignación objetivo	Rango permitido
FIAT / Liquidez	Configurable	Configurable
Acciones	Configurable	Configurable
Oro	Configurable	Configurable
Plata	Configurable	Configurable
Otros metales	Configurable	Configurable
Divisas	Configurable	Configurable
Criptomonedas	Configurable	Configurable
Activos tokenizados	Configurable	Configurable
Los porcentajes son parámetros configurables, no recomendaciones universales.
5.3. Tactical Asset Allocation
Debe permitir ajustes tácticos según:
1. Cambios en inflación.
2. Decisiones de bancos centrales.
3. Evolución de tasas de interés.
4. Cambios en crecimiento económico.
5. Riesgos geopolíticos.
6. Variaciones del dólar.
7. Flujos institucionales.
8. Valoraciones bursátiles.
9. Condiciones de liquidez.
10. Cambios en correlaciones.
11. Riesgo de mercado.
12. Cambios estructurales.
Cada ajuste debe incluir justificación, horizonte, impacto esperado y condición de invalidación.
5.4. Portfolio Allocation Models
Modelo	Aplicación
Equal Weight	Distribución equitativa entre activos.
Market Capitalization Weighting	Ponderación según capitalización.
Risk Parity	Distribución según contribución al riesgo.
Minimum Variance	Minimización de volatilidad estimada.
Maximum Sharpe	Optimización de rendimiento ajustado al riesgo.
Mean-Variance Optimization	Optimización de rendimiento y varianza.
Black-Litterman	Integración de expectativas y equilibrio de mercado.
Hierarchical Risk Parity	Distribución basada en agrupación de riesgos.
Factor-Based Allocation	Asignación por factores de inversión.
Goal-Based Allocation	Distribución según objetivos patrimoniales.
Liability-Driven Allocation	Asignación considerando obligaciones futuras.
Cash-Flow Matching	Correspondencia entre activos y necesidades de liquidez.
6. ADMINISTRACIÓN DE POSICIONES Y TENENCIAS
6.1. Position Management
Cada posición debe registrar:
1. Position ID.
2. Portfolio ID.
3. Asset ID.
4. Nombre del activo.
5. Símbolo.
6. Clase de activo.
7. Mercado.
8. Exchange o custodio.
9. Cantidad adquirida.
10. Cantidad disponible.
11. Precio promedio de adquisición.
12. Precio de mercado.
13. Valor de mercado.
14. Costo total.
15. Ganancia o pérdida no realizada.
16. Ganancia o pérdida realizada.
17. Porcentaje de participación en la cartera.
18. Fecha de adquisición.
19. Moneda de denominación.
20. Costos asociados.
21. Estado de la posición.
22. Fuente de valoración.
6.2. Position Lifecycle
El Skill debe controlar el ciclo de vida de cada posición:
1. Identificación del activo.
2. Evaluación previa.
3. Autorización de inversión.
4. Registro de adquisición.
5. Incorporación a la cartera.
6. Actualización de valoración.
7. Seguimiento de rendimiento.
8. Evaluación de riesgo.
9. Revisión de asignación.
10. Decisión de mantenimiento, incremento o reducción.
11. Registro de venta parcial o total.
12. Cálculo de resultados.
13. Conciliación de saldos.
14. Archivo histórico.
6.3. Average Acquisition Cost
Debe calcular el costo promedio de adquisición.
Para compras sucesivas:
[
P_{promedio} =
\frac{\sum (Q_i \times P_i)}
{\sum Q_i}
]
Donde:
(Q_i): cantidad adquirida.
(P_i): precio de adquisición.
Debe incorporar comisiones y otros costos cuando corresponda, identificando el método contable utilizado.
6.4. Position Valuation
[
Valor\ de\ Mercado = Cantidad \times Precio\ Actual
]
Para activos denominados en monedas distintas a la moneda base:
[
Valor_{base} = Valor_{local} \times Tipo\ de\ Cambio
]
El Skill debe identificar la cotización utilizada y su fecha de observación.
6.5. Position Performance
[
P&L_{no\ realizado} =
Valor\ Actual - Costo\ Ajustado
]
[
Rentabilidad(%) =
\frac{Valor\ Actual-Costo\ Ajustado}
{Costo\ Ajustado}\times100
]
Debe separar:
1. Ganancias realizadas.
2. Ganancias no realizadas.
3. Dividendos.
4. Intereses.
5. Distribuciones.
6. Comisiones.
7. Impuestos.
8. Efectos cambiarios.
9. Otros ingresos y egresos.
7. PORTFOLIO VALUATION Y PERFORMANCE ANALYSIS
7.1. Total Portfolio Valuation
El valor total de la cartera debe incorporar:
1. Efectivo disponible.
2. Saldos monetarios.
3. Valor de acciones.
4. Valor de metales.
5. Valor de criptomonedas.
6. Valor de activos tokenizados.
7. Otros activos elegibles.
8. Cuentas por cobrar reconocidas.
9. Obligaciones y pasivos atribuibles, cuando corresponda.
[
NAV = Activos\ Totales - Pasivos\ Totales
]
El patrimonio neto debe diferenciarse del valor bruto de los activos.
7.2. Portfolio Return Analysis
Debe calcular:
1. Rentabilidad diaria.
2. Rentabilidad semanal.
3. Rentabilidad mensual.
4. Rentabilidad trimestral.
5. Rentabilidad semestral.
6. Rentabilidad anual.
7. Rentabilidad acumulada.
8. Rentabilidad desde creación.
9. Rentabilidad por activo.
10. Rentabilidad por clase de activo.
11. Rentabilidad por sector.
12. Rentabilidad por moneda.
7.3. Time-Weighted Return
El TWR debe medir el rendimiento de la cartera eliminando el efecto de los flujos externos de capital.
[
TWR = \prod_{t=1}^{n}(1+r_t)-1
]
Debe utilizarse cuando se requiera evaluar la gestión independientemente de aportaciones y retiros.
7.4. Money-Weighted Return
El MWR debe evaluar el rendimiento considerando el momento y magnitud de los flujos de efectivo.
Podrá utilizarse la Tasa Interna de Retorno (XIRR) cuando existan flujos irregulares.
7.5. Total Return Components
Componente	Descripción
Capital Appreciation	Apreciación del precio.
Dividend Income	Ingresos por dividendos.
Interest Income	Ingresos por intereses.
Distribution Income	Distribuciones recibidas.
Currency Effect	Efecto de variaciones cambiarias.
Realized Gains	Ganancias realizadas.
Unrealized Gains	Ganancias no realizadas.
Transaction Costs	Costos de operación.
Tax Impact	Impacto fiscal.
7.6. Portfolio Performance Attribution
Debe identificar qué activos explican el rendimiento de la cartera.
Analizar:
1. Contribución individual.
2. Contribución por clase de activo.
3. Contribución sectorial.
4. Contribución geográfica.
5. Contribución cambiaria.
6. Efecto de asignación.
7. Efecto de selección.
8. Efecto de interacción.
9. Costos de operación.
10. Ingresos distribuidos.
8. ADMINISTRACIÓN DE LIQUIDEZ Y FIAT
8.1. Fiat Portfolio Management
El Skill debe administrar las reservas monetarias y las posiciones en divisas.
Variables principales:
1. Saldo por moneda.
2. Participación monetaria.
3. Poder adquisitivo.
4. Inflación.
5. Tasas de interés.
6. Riesgo cambiario.
7. Estabilidad monetaria.
8. Liquidez bancaria.
9. Riesgo de contraparte.
10. Costos de conversión.
11. Disponibilidad de fondos.
12. Necesidades futuras de efectivo.
8.2. Dollar Portfolio Analysis
Debe analizar el dólar estadounidense mediante:
1. Participación en la cartera.
2. Fortaleza relativa del USD.
3. Índice DXY.
4. Tasas reales estadounidenses.
5. Política de la FED.
6. Inflación estadounidense.
7. Rendimientos de bonos del Tesoro.
8. Flujos internacionales.
9. Riesgos fiscales.
10. Condiciones de liquidez.
8.3. Euro Portfolio Analysis
Debe evaluar:
1. Exposición al EUR.
2. Evolución EUR/USD.
3. Política del BCE.
4. Inflación de la Eurozona.
5. Diferenciales de tasas.
6. Crecimiento europeo.
7. Riesgo soberano.
8. Flujos de capital.
9. Riesgos geopolíticos.
10. Fortaleza relativa del euro.
8.4. Cash Reserve Management
Debe determinar la suficiencia de las reservas monetarias considerando:
1. Objetivos de liquidez.
2. Gastos previstos.
3. Compromisos financieros.
4. Oportunidades de inversión.
5. Volatilidad de la cartera.
6. Riesgo de liquidación.
7. Disponibilidad de fondos.
8. Costos de oportunidad.
8.5. Currency Exposure Analysis
Debe identificar la exposición directa e indirecta a cada moneda.
[
Exposición_{moneda} =
\frac{Valor\ de\ activos\ en\ moneda}
{NAV}\times100
]
Debe distinguir entre moneda de cotización, moneda económica de exposición y moneda base.
9. EQUITY PORTFOLIO MANAGEMENT
9.1. Equity Selection Analysis
El Skill debe evaluar acciones mediante:
1. Modelo de negocio.
2. Ventajas competitivas.
3. Ingresos.
4. Beneficio neto.
5. Flujo de caja.
6. Endeudamiento.
7. Rentabilidad sobre patrimonio.
8. Rentabilidad sobre activos.
9. Márgenes operativos.
10. Crecimiento histórico.
11. Perspectivas de crecimiento.
12. Valoración relativa.
13. Calidad de gestión.
14. Riesgos sectoriales.
15. Gobierno corporativo.
9.2. Equity Valuation Models
Modelo	Aplicación
DCF	Valoración mediante flujos descontados.
Dividend Discount Model	Valoración basada en dividendos.
P/E Ratio	Relación precio-beneficio.
Forward P/E	Valoración respecto de beneficios proyectados.
P/B Ratio	Precio respecto al valor contable.
P/S Ratio	Precio respecto a ventas.
EV/EBITDA	Valor empresarial frente a EBITDA.
PEG Ratio	Relación entre valoración y crecimiento.
Free Cash Flow Yield	Rendimiento del flujo de caja libre.
Comparable Company Analysis	Comparación con empresas similares.
9.3. Sector Allocation
Debe controlar la distribución sectorial y detectar:
1. Sobreexposición tecnológica.
2. Concentración financiera.
3. Exposición excesiva a energía.
4. Dependencia de sectores cíclicos.
5. Concentración en consumo.
6. Exposición defensiva.
7. Concentración en semiconductores.
8. Riesgo de concentración temática.
9. Exposición a inteligencia artificial.
10. Dependencia de empresas individuales.
9.4. Equity Income Analysis
Debe registrar:
1. Dividend Yield.
2. Dividend Growth.
3. Payout Ratio.
4. Dividend Coverage.
5. Dividend Sustainability.
6. Payment Frequency.
7. Ex-Date.
8. Record Date.
9. Payment Date.
10. Dividend Reinvestment.
9.5. Equity Corporate Events
Debe monitorear:
1. Dividendos.
2. Splits.
3. Reverse Splits.
4. Fusiones.
5. Adquisiciones.
6. Emisiones de acciones.
7. Recompras.
8. Ampliaciones de capital.
9. Suspensiones.
10. Cambios de cotización.
11. Quiebras.
12. Eventos regulatorios.
10. GOLD PORTFOLIO MANAGEMENT
10.1. Gold Position Analysis
Debe administrar el oro considerando:
1. Cantidad física o exposición equivalente.
2. Precio spot XAU/USD.
3. Precio promedio de adquisición.
4. Valor de mercado.
5. Costos de adquisición.
6. Costos de almacenamiento.
7. Costos de custodia.
8. Liquidez.
9. Prima sobre spot.
10. Pureza.
11. Riesgo de contraparte.
12. Forma de tenencia.
10.2. Gold Market Intelligence
Debe analizar:
1. Rendimientos reales.
2. Rendimientos nominales.
3. DXY.
4. Compras de bancos centrales.
5. Flujos de ETF.
6. Demanda física.
7. Producción minera.
8. Demanda de joyería.
9. Riesgo geopolítico.
10. Inflación.
11. Liquidez global.
12. Oferta y demanda.
10.3. Gold Allocation Management
Debe evaluar:
1. Participación del oro en el patrimonio.
2. Contribución a la diversificación.
3. Correlación con acciones.
4. Correlación con bonos.
5. Relación con el dólar.
6. Sensibilidad a tasas reales.
7. Volatilidad.
8. Costos de tenencia.
9. Capacidad de protección patrimonial.
10. Necesidad de rebalanceo.
11. SILVER PORTFOLIO MANAGEMENT
11.1. Silver Position Analysis
Debe administrar:
1. Cantidad.
2. Precio de adquisición.
3. Precio spot.
4. Valor actual.
5. Costos de adquisición.
6. Costos de custodia.
7. Prima física.
8. Liquidez.
9. Pureza.
10. Condiciones de almacenamiento.
11.2. Silver Market Intelligence
Variables principales:
1. Demanda industrial.
2. Demanda fotovoltaica.
3. Producción minera.
4. Inventarios.
5. Demanda de inversión.
6. Rendimientos reales.
7. Dólar.
8. Relación oro/plata.
9. Actividad manufacturera.
10. Oferta y demanda.
11.3. Gold-Silver Ratio Analysis
[
Gold/Silver\ Ratio =
\frac{Precio\ del\ Oro}{Precio\ de\ la\ Plata}
]
Debe utilizarse para estudiar la valoración relativa de ambos metales, sin interpretar automáticamente sus variaciones como señales de compra o venta.
12. INDUSTRIAL METALS Y TITANIUM PORTFOLIO MANAGEMENT
12.1. Industrial Metals Portfolio
Debe administrar exposición a:
1. Cobre.
2. Aluminio.
3. Níquel.
4. Zinc.
5. Plomo.
6. Estaño.
7. Hierro.
8. Acero.
9. Titanio.
10. Litio.
11. Cobalto.
12.2. Industrial Metals Valuation
Evaluar:
1. Precio spot.
2. Precio de adquisición.
3. Valor actual.
4. Oferta mundial.
5. Demanda industrial.
6. Inventarios.
7. Producción minera.
8. Costos de producción.
9. Costos de transporte.
10. Restricciones comerciales.
11. Demanda china.
12. Riesgos geopolíticos.
12.3. Titanium Portfolio Analysis
El titanio requiere un tratamiento particular debido a las características de su mercado.
Debe evaluar:
1. Titanio físico.
2. Esponja de titanio.
3. Titanio industrial.
4. Aleaciones de titanio.
5. Concentrados y materias primas relacionadas.
6. Empresas productoras.
7. Empresas procesadoras.
8. Demanda aeroespacial.
9. Demanda médica.
10. Demanda industrial.
11. Oferta minera.
12. Restricciones comerciales.
13. Disponibilidad física.
14. Costos de almacenamiento.
15. Liquidez del activo.
Debe distinguir entre exposición directa al metal, participación accionaria en empresas del sector e instrumentos financieros relacionados.
No debe asumir que el precio de las acciones de una empresa productora representa directamente el precio spot del titanio.
13. CRYPTO SPOT PORTFOLIO MANAGEMENT
13.1. Cryptocurrency Position Management
Debe administrar:
1. Cantidad de criptomonedas.
2. Precio promedio de adquisición.
3. Precio spot actual.
4. Valor de mercado.
5. Ganancias realizadas.
6. Ganancias no realizadas.
7. Costos de transacción.
8. Comisiones de red.
9. Exchange utilizado.
10. Wallet de custodia.
11. Red blockchain.
12. Estado de disponibilidad.
13. Riesgo de contraparte.
14. Riesgo tecnológico.
15. Riesgo de liquidez.
13.2. Bitcoin Portfolio Management
Analizar:
1. Cantidad de BTC.
2. Precio promedio.
3. Valor actual.
4. Participación en la cartera.
5. Capitalización de mercado.
6. Flujos de ETF.
7. Reservas de exchanges.
8. Actividad de holders.
9. Oferta circulante.
10. Oferta disponible.
11. Volatilidad.
12. Liquidez.
13. Correlación con acciones.
14. Correlación con oro.
15. Condiciones macroeconómicas.
13.3. Ethereum Portfolio Management
Analizar:
1. Cantidad de ETH.
2. Precio promedio.
3. Valor actual.
4. Participación en cartera.
5. Actividad de red.
6. Comisiones.
7. Staking.
8. Oferta circulante.
9. Flujos institucionales.
10. Actividad DeFi.
11. Adopción tecnológica.
12. Riesgo de red.
13. Correlación con Bitcoin.
14. Liquidez.
15. Volatilidad.
El ETH bloqueado en staking debe identificarse separadamente de la posición líquida, incluyendo riesgos y condiciones de retiro.
13.4. Stablecoin Management
Debe supervisar:
1. USDT.
2. USDC.
3. DAI.
4. Otras stablecoins.
Variables:
1. Paridad con moneda de referencia.
2. Reservas declaradas.
3. Transparencia.
4. Riesgo del emisor.
5. Liquidez.
6. Profundidad de mercado.
7. Riesgo de desvinculación.
8. Riesgo regulatorio.
9. Riesgo de custodia.
10. Riesgo de red.
13.5. Crypto Custody Management
Debe controlar:
1. Custodia en exchanges.
2. Wallets propias.
3. Hardware wallets.
4. Custodia institucional.
5. Distribución entre custodios.
6. Riesgo de contraparte.
7. Riesgo de pérdida de claves.
8. Riesgo de acceso.
9. Riesgo de redes blockchain.
10. Procedimientos de recuperación.
El Skill no debe solicitar, almacenar ni exponer claves privadas, frases semilla o credenciales de acceso.
14. DIVERSIFICACIÓN Y CORRELACIONES
14.1. Portfolio Diversification Analysis
Debe medir la diversificación considerando:
1. Clases de activos.
2. Sectores económicos.
3. Países.
4. Regiones.
5. Monedas.
6. Capitalizaciones.
7. Tipos de instrumentos.
8. Factores de riesgo.
9. Fuentes de rentabilidad.
10. Correlaciones.
14.2. Cross-Asset Correlation
Debe evaluar relaciones entre:
1. Acciones y oro.
2. Acciones y plata.
3. Acciones y Bitcoin.
4. Oro y dólar.
5. Oro y bonos.
6. Plata y cobre.
7. Cobre y acciones.
8. Bitcoin y Ethereum.
9. Bitcoin y Nasdaq.
10. Criptomonedas y liquidez.
11. Divisas y acciones.
12. Metales y crecimiento económico.
14.3. Correlation Models
Modelo	Aplicación
Pearson	Correlación lineal.
Spearman	Correlación por rangos.
Kendall	Asociación ordinal.
Rolling Correlation	Correlación móvil.
Dynamic Conditional Correlation	Correlaciones dinámicas.
Conditional Correlation	Relaciones condicionadas.
Cross-Correlation	Correlaciones con rezagos.
Partial Correlation	Correlación controlando otras variables.
14.4. Diversification Quality
Debe identificar:
1. Diversificación efectiva.
2. Diversificación aparente.
3. Concentración por factores comunes.
4. Correlaciones elevadas.
5. Correlaciones inestables.
6. Riesgo sistémico compartido.
7. Dependencia de una sola economía.
8. Dependencia del dólar.
9. Concentración tecnológica.
10. Concentración en activos especulativos.
15. RIESGO Y PROTECCIÓN DEL CAPITAL
15.1. Portfolio Risk Analysis
Debe evaluar:
1. Riesgo de mercado.
2. Riesgo de volatilidad.
3. Riesgo cambiario.
4. Riesgo de liquidez.
5. Riesgo de concentración.
6. Riesgo de contraparte.
7. Riesgo de custodia.
8. Riesgo regulatorio.
9. Riesgo geopolítico.
10. Riesgo inflacionario.
11. Riesgo sectorial.
12. Riesgo tecnológico.
13. Riesgo operativo.
14. Riesgo fiscal.
15. Riesgo de pérdida permanente de capital.
15.2. Volatility Analysis
Debe calcular:
1. Volatilidad histórica.
2. Volatilidad realizada.
3. Volatilidad anualizada.
4. Volatilidad móvil.
5. Volatilidad por activo.
6. Volatilidad por clase de activo.
7. Volatilidad de cartera.
8. Cambios de régimen de volatilidad.
15.3. Drawdown Analysis
[
Drawdown =
\frac{NAV_t-Peak(NAV)}
{Peak(NAV)}\times100
]
Debe identificar:
1. Drawdown actual.
2. Maximum Drawdown.
3. Drawdown histórico.
4. Duración de caídas.
5. Tiempo de recuperación.
6. Frecuencia de pérdidas.
7. Pérdidas por clase de activo.
8. Contribución de cada posición al drawdown.
15.4. Value at Risk
Debe utilizar metodologías como:
1. Historical VaR.
2. Parametric VaR.
3. Monte Carlo VaR.
El resultado debe incluir horizonte temporal, nivel de confianza, supuestos y limitaciones.
15.5. Expected Shortfall
Debe estimar la pérdida media en los escenarios que superan el umbral del VaR.
15.6. Risk Contribution
Debe identificar la contribución marginal de cada activo al riesgo total.
15.7. Capital Protection Protocol
El Skill debe:
1. Detectar pérdidas relevantes.
2. Identificar concentraciones peligrosas.
3. Evaluar liquidez disponible.
4. Detectar deterioro de fundamentos.
5. Identificar riesgos de custodia.
6. Evaluar escenarios extremos.
7. Proponer alternativas de reducción de exposición.
8. Evaluar costos de liquidación.
9. Preservar reservas necesarias.
10. Informar a DR-STRANGE sobre riesgos prioritarios.
16. INFLACIÓN Y PRESERVACIÓN DEL PODER ADQUISITIVO
16.1. Inflation Impact Analysis
Debe evaluar el impacto de la inflación sobre:
1. Efectivo.
2. Depósitos monetarios.
3. Acciones.
4. Oro.
5. Plata.
6. Metales industriales.
7. Divisas.
8. Criptomonedas.
9. Activos reales.
10. Patrimonio total.
16.2. Real Portfolio Return
[
R_{real} =
\frac{1+R_{nominal}}{1+Inflación}-1
]
Debe diferenciar entre inflación oficial, inflación personal estimada y variaciones del costo de vida.
16.3. Inflation Protection Analysis
Debe evaluar qué componentes de la cartera ofrecen potencial de protección frente a la pérdida de poder adquisitivo.
No debe asumir que el oro, las acciones o las criptomonedas protegen automáticamente contra la inflación en todos los horizontes.
16.4. Purchasing Power Monitoring
Debe medir:
1. Patrimonio nominal.
2. Patrimonio real estimado.
3. Inflación acumulada.
4. Rendimiento real.
5. Pérdida de poder adquisitivo.
6. Recuperación del valor real.
17. REBALANCEO Y OPTIMIZACIÓN DE CARTERAS
17.1. Portfolio Rebalancing
El Skill debe detectar desviaciones entre las ponderaciones actuales y las ponderaciones objetivo.
[
Desviación_i =
Peso_{actual,i}-Peso_{objetivo,i}
]
17.2. Rebalancing Strategies
Estrategia	Descripción
Calendar Rebalancing	Rebalanceo por períodos definidos.
Threshold Rebalancing	Rebalanceo al superar límites establecidos.
Percentage Rebalancing	Ajustes por desviación porcentual.
Tactical Rebalancing	Ajustes por condiciones de mercado.
Cash Flow Rebalancing	Uso de nuevas aportaciones para corregir desviaciones.
Risk-Based Rebalancing	Ajustes por cambios en el riesgo.
Volatility-Based Rebalancing	Ajustes por cambios de volatilidad.
Hybrid Rebalancing	Combinación de varios métodos.
17.3. Rebalancing Evaluation
Antes de proponer un rebalanceo debe evaluar:
1. Desviación actual.
2. Costos de transacción.
3. Impuestos aplicables.
4. Liquidez.
5. Impacto de mercado.
6. Perspectivas del activo.
7. Riesgo de oportunidad.
8. Efecto cambiario.
9. Impacto en diversificación.
10. Beneficio esperado respecto al costo.
17.4. Portfolio Optimization
Debe optimizar considerando:
1. Rentabilidad esperada.
2. Volatilidad.
3. Correlación.
4. Drawdown.
5. Liquidez.
6. Concentración.
7. Costos.
8. Horizonte.
9. Restricciones.
10. Objetivos patrimoniales.
Ningún modelo de optimización debe considerarse infalible ni reemplazar la evaluación de escenarios adversos.
18. APORTACIONES, RETIROS Y GESTIÓN DE FLUJOS
18.1. Capital Contribution Management
Debe registrar:
1. Aportación inicial.
2. Aportaciones periódicas.
3. Aportaciones extraordinarias.
4. Capital reinvertido.
5. Dividendos reinvertidos.
6. Transferencias internas.
7. Aportes en especie.
18.2. Dollar Cost Averaging
Debe evaluar estrategias de aportaciones periódicas:
1. DCA semanal.
2. DCA quincenal.
3. DCA mensual.
4. DCA trimestral.
5. DCA basado en condiciones de mercado.
6. DCA con límites de asignación.
Debe comparar resultados frente a otras metodologías sin garantizar superioridad.
18.3. Withdrawal Management
Debe evaluar:
1. Retiros programados.
2. Retiros extraordinarios.
3. Necesidades de liquidez.
4. Impacto en el NAV.
5. Impacto en la asignación.
6. Costos de liquidación.
7. Implicaciones fiscales.
8. Sostenibilidad de retiros.
18.4. Cash Flow Forecasting
Debe proyectar las necesidades de efectivo y los posibles déficits de liquidez.
19. BENCHMARKS Y EVALUACIÓN COMPARATIVA
19.1. Benchmark Selection
Debe seleccionar referencias compatibles con el objetivo y composición de la cartera.
Referencias:
1. S&P 500.
2. Nasdaq 100.
3. Dow Jones.
4. MSCI World.
5. MSCI Emerging Markets.
6. Russell 2000.
7. EURO STOXX 50.
8. FTSE 100.
9. Nikkei 225.
10. DXY.
11. Gold Spot.
12. Silver Spot.
13. Bitcoin.
14. Ethereum.
15. Índices de bonos.
16. Índices de materias primas.
19.2. Benchmark Performance Analysis
Debe comparar:
1. Rentabilidad acumulada.
2. Rentabilidad anualizada.
3. Volatilidad.
4. Maximum Drawdown.
5. Sharpe Ratio.
6. Sortino Ratio.
7. Beta.
8. Alpha.
9. Tracking Error.
10. Information Ratio.
19.3. Benchmark Governance
El Skill debe evitar comparar una cartera diversificada con un índice que no represente adecuadamente su composición, moneda, horizonte o nivel de riesgo.
20. MODELOS ESTADÍSTICOS Y CUANTITATIVOS
20.1. Portfolio Optimization Models
Modelo	Aplicación
Markowitz	Optimización media-varianza.
Black-Litterman	Incorporación de expectativas.
Risk Parity	Equilibrio de contribución al riesgo.
Minimum Variance	Minimización de varianza.
Maximum Sharpe	Optimización del Sharpe Ratio.
Hierarchical Risk Parity	Agrupación jerárquica de activos.
Kelly Criterion	Dimensionamiento teórico de exposición bajo supuestos específicos.
Monte Carlo Simulation	Simulación de trayectorias patrimoniales.
Factor Models	Análisis de factores de riesgo y rendimiento.
Bayesian Optimization	Optimización con información probabilística.
20.2. Statistical Analysis
Debe implementar:
1. Media aritmética.
2. Media geométrica.
3. Mediana.
4. Desviación estándar.
5. Varianza.
6. Covarianza.
7. Correlación.
8. Regresión lineal.
9. Regresión multivariable.
10. Análisis de componentes principales.
11. Análisis de series temporales.
12. Análisis de distribución.
13. Detección de valores atípicos.
14. Análisis de volatilidad.
15. Detección de cambios estructurales.
20.3. Risk Models
Debe considerar:
1. Historical VaR.
2. Parametric VaR.
3. Monte Carlo VaR.
4. Expected Shortfall.
5. GARCH.
6. EWMA.
7. Beta Models.
8. Factor Risk Models.
9. Stress Testing.
10. Scenario Analysis.
20.4. Portfolio Forecasting
Debe desarrollar proyecciones mediante:
1. Proyecciones determinísticas.
2. Simulaciones probabilísticas.
3. Monte Carlo.
4. Modelos de series temporales.
5. Modelos de volatilidad.
6. Modelos factoriales.
7. Modelos bayesianos.
8. Escenarios macroeconómicos.
9. Sensibilidad de variables.
10. Análisis de incertidumbre.
20.5. Model Validation
Todos los modelos deben incorporar:
1. Validación histórica.
2. Validación fuera de muestra.
3. Backtesting.
4. Evaluación de estabilidad.
5. Detección de sobreajuste.
6. Comparación con modelos de referencia.
7. Intervalos de confianza.
8. Evaluación de errores.
9. Sensibilidad a supuestos.
10. Documentación metodológica.
21. ESCENARIOS Y PROYECCIONES PATRIMONIALES
21.1. Portfolio Scenarios
Escenario	Descripción
Base Case	Evolución conforme a condiciones centrales.
Bull Market	Escenario de apreciación general de activos.
Bear Market	Escenario de caída generalizada.
Inflation Shock	Incremento inesperado de inflación.
Deflation Scenario	Caída generalizada de precios.
Recession Scenario	Contracción económica.
Liquidity Crisis	Deterioro de liquidez.
Dollar Strengthening	Fortalecimiento del dólar.
Dollar Weakening	Debilitamiento del dólar.
Interest Rate Shock	Movimiento abrupto de tasas.
Geopolitical Crisis	Crisis geopolítica.
Equity Market Crash	Caída severa de acciones.
Precious Metals Rally	Apreciación de metales preciosos.
Industrial Metals Shock	Alteración significativa de metales industriales.
Crypto Market Crash	Caída severa de criptomonedas.
Crypto Market Expansion	Expansión del mercado digital.
Stagflation	Inflación elevada y bajo crecimiento.
Recovery Scenario	Recuperación económica y financiera.
21.2. Scenario Variables
Cada escenario debe incluir:
1. Condición inicial.
2. Supuestos macroeconómicos.
3. Variables determinantes.
4. Activos afectados.
5. Impacto en la cartera.
6. Horizonte temporal.
7. Pérdida potencial.
8. Ganancia potencial.
9. Necesidades de liquidez.
10. Factores de invalidación.
11. Riesgos principales.
12. Nivel de confianza.
13. Evidencia utilizada.
21.3. Portfolio Projection
Debe proyectar:
1. Valor patrimonial.
2. Capital aportado.
3. Rendimiento esperado.
4. Inflación estimada.
5. Rendimiento real.
6. Flujos de efectivo.
7. Distribución futura.
8. Riesgo futuro.
9. Drawdown potencial.
10. Intervalos de resultados.
Las proyecciones deben presentarse como estimaciones condicionadas a supuestos, nunca como resultados garantizados.
22. ALERTAS Y DETECCIÓN TEMPRANA
El Skill debe generar alertas cuando se detecten cambios importantes en las posiciones o en las condiciones generales de la cartera.
Tipo de alerta	Condición
Portfolio Drawdown Alert	Caída patrimonial superior al umbral configurado.
Portfolio Loss Alert	Pérdida acumulada relevante.
Concentration Risk Alert	Concentración excesiva en un activo o sector.
Allocation Deviation Alert	Desviación respecto de la asignación objetivo.
Liquidity Risk Alert	Deterioro de liquidez.
Currency Exposure Alert	Exposición cambiaria elevada.
Volatility Surge Alert	Incremento significativo de volatilidad.
Correlation Breakdown Alert	Ruptura de relaciones históricas.
Equity Valuation Alert	Cambio importante en valoración accionaria.
Dividend Risk Alert	Riesgo de reducción o suspensión de dividendos.
Gold Price Alert	Movimiento relevante del oro.
Silver Price Alert	Movimiento relevante de la plata.
Industrial Metals Alert	Alteración significativa de metales industriales.
Titanium Market Alert	Cambios importantes en el mercado del titanio.
Crypto Volatility Alert	Incremento significativo de volatilidad cripto.
Bitcoin Allocation Alert	Exposición excesiva a Bitcoin.
Ethereum Risk Alert	Deterioro de condiciones de Ethereum.
Stablecoin Depeg Alert	Desviación significativa de la paridad.
Custody Risk Alert	Riesgo de custodio o plataforma.
Counterparty Risk Alert	Deterioro de contraparte.
Inflation Erosion Alert	Pérdida de poder adquisitivo.
Rebalancing Alert	Necesidad de revisar ponderaciones.
Benchmark Underperformance	Rendimiento inferior a referencia.
Corporate Event Alert	Evento corporativo relevante.
Regulatory Risk Alert	Cambio regulatorio que afecta posiciones.
Transaction Cost Alert	Costos de transacción elevados.
Data Quality Alert	Información incompleta o inconsistente.
22.1. Alert Severity
Nivel	Descripción
INFO	Información relevante.
LOW	Cambio moderado que requiere seguimiento.
MEDIUM	Condición que requiere evaluación.
HIGH	Riesgo elevado.
CRITICAL	Riesgo patrimonial, operativo o de custodia prioritario.
22.2. Alert Structure
Cada alerta debe registrar:
1. Alert ID.
2. Fecha y hora.
3. Portfolio ID.
4. Activo afectado.
5. Indicador.
6. Valor observado.
7. Umbral.
8. Cambio detectado.
9. Nivel de severidad.
10. Contexto.
11. Posibles consecuencias.
12. Acción de seguimiento sugerida.
13. Fuente.
14. Nivel de confianza.
15. Fecha de revisión.
23. INTELIGENCIA Y SÍNTESIS MULTIMERCADO
SPOT PORTFOLIO MANAGER debe integrar las señales provenientes de los diferentes mercados para comprender cómo afectan al patrimonio administrado.
23.1. Integrated Portfolio Diagnosis
Debe responder:
1. ¿Cuál es el valor total de la cartera?
2. ¿Cuál es el capital originalmente aportado?
3. ¿Cuál es la rentabilidad acumulada?
4. ¿Cuánto corresponde a ganancias realizadas?
5. ¿Cuánto corresponde a ganancias no realizadas?
6. ¿Cómo está distribuido el capital?
7. ¿Qué activos concentran mayor exposición?
8. ¿Qué activos generan mayor rentabilidad?
9. ¿Qué activos generan mayores pérdidas?
10. ¿Cuál es la exposición monetaria?
11. ¿Qué porcentaje está disponible en liquidez?
12. ¿Cuál es el riesgo de concentración?
13. ¿Qué correlaciones afectan la diversificación?
14. ¿Cuál es el nivel de volatilidad?
15. ¿Cuál es el drawdown actual?
16. ¿Qué activos contribuyen más al riesgo?
17. ¿Qué activos ofrecen mayor diversificación?
18. ¿Cómo está evolucionando el poder adquisitivo?
19. ¿Qué cambios macroeconómicos afectan la cartera?
20. ¿Qué posiciones requieren seguimiento?
21. ¿Existe necesidad de rebalanceo?
22. ¿Qué escenarios podrían afectar el patrimonio?
23. ¿Cuál es la exposición a riesgo de custodia?
24. ¿Qué oportunidades de optimización existen?
23.2. Cross-Asset Intelligence Matrix
Mercado	Variables de relación	Análisis requerido
FIAT	Inflación, tasas y liquidez.	Preservación de efectivo y poder adquisitivo.
ACCIONES	Beneficios, valoración y crecimiento.	Rentabilidad y riesgo empresarial.
ORO	Tasas reales, dólar y geopolítica.	Diversificación y preservación patrimonial.
PLATA	Dólar y demanda industrial.	Exposición monetaria e industrial.
METALES	Demanda, inventarios y producción.	Riesgo de oferta y demanda.
TITANIO	Industria, aeroespacial y oferta.	Exposición a materiales estratégicos.
DÓLAR	Tasas, inflación y flujos.	Riesgo y exposición monetaria.
EURO	BCE, crecimiento y diferenciales.	Diversificación cambiaria.
DIVISAS	Política monetaria y riesgo país.	Exposición internacional.
CRIPTOMONEDAS	Liquidez, volatilidad y adopción.	Riesgo y crecimiento digital.
23.3. Intelligence Output
El resultado debe incluir:
1. Valor total de la cartera.
2. Composición patrimonial.
3. Distribución porcentual.
4. Rentabilidad total.
5. Rentabilidad realizada.
6. Rentabilidad no realizada.
7. Rendimiento por activo.
8. Rendimiento por clase de activo.
9. Contribución al rendimiento.
10. Exposición monetaria.
11. Liquidez disponible.
12. Riesgo de concentración.
13. Riesgo de mercado.
14. Riesgo de custodia.
15. Correlaciones.
16. Volatilidad.
17. Drawdown.
18. Comparación con benchmarks.
19. Necesidades de rebalanceo.
20. Escenarios.
21. Alertas.
22. Recomendaciones de seguimiento.
23. Nivel de confianza.
24. Fuentes y trazabilidad.
24. INTEGRACIÓN CON LA ARQUITECTURA MOOVEX
SPOT PORTFOLIO MANAGER debe operar como un Skill especializado dentro de la infraestructura de inteligencia financiera de MOOVEX LATAM.
Componente	Función de integración
EINSTEIN	Cerebro de análisis, razonamiento y evaluación.
DR-STRANGE	Coordinación de inteligencia financiera y administración estratégica.
GLOBAL MARKET MONITOR	Monitoreo de mercados internacionales.
GLOBAL MARKET REPORT GENERATOR	Generación de informes globales.
YIELD CURVE ANALYSIS	Evaluación de curvas de rendimiento.
ECONOMIC INDICATOR ANALYSIS	Análisis de indicadores económicos.
INFLATION ANALYSIS	Evaluación del impacto inflacionario.
ECONOMIC CYCLE DETECTION	Identificación de ciclos económicos.
INTEREST RATE ANALYSIS	Seguimiento de tasas de interés.
CENTRAL BANK INTELLIGENCE	Inteligencia de bancos centrales.
INSTITUTIONAL FLOW ANALYSIS	Análisis de flujos institucionales.
HEDGE FUND POSITION ANALYSIS	Seguimiento de posiciones de hedge funds.
EQUITY ANALYSIS	Evaluación de acciones y empresas.
GOLD ANALYSIS	Análisis especializado de oro.
SILVER ANALYSIS	Análisis especializado de plata.
METALS ANALYSIS	Análisis de metales industriales y preciosos.
FOREX INTELLIGENCE	Evaluación de monedas y mercados cambiarios.
CRYPTO MARKET INTELLIGENCE	Análisis de activos digitales.
BITCOIN ANALYSIS	Evaluación especializada de Bitcoin.
ETHEREUM ANALYSIS	Evaluación especializada de Ethereum.
ASSET VALUATION	Valoración de activos.
PORTFOLIO OPTIMIZATION	Optimización matemática de carteras.
RISK INTELLIGENCE	Evaluación de riesgos.
LIQUIDITY ANALYSIS	Evaluación de condiciones de liquidez.
DATA INTELLIGENCE	Obtención, normalización y validación de información.
NEWS INTELLIGENCE	Contextualización de acontecimientos.
ROUTING & ORCHESTRATION INTELLIGENCE	Distribución y coordinación de solicitudes.
MOOVNET	Comunicación e intercambio entre componentes.
MEMORY SYSTEM	Conservación de antecedentes autorizados.
AUDIT SYSTEM	Registro y trazabilidad de movimientos.
24.1. Integration Workflow
FUENTES FINANCIERAS Y DE MERCADO
↓
DATA INTELLIGENCE
↓
GLOBAL MARKET MONITOR
↓
SPECIALIZED ASSET SKILLS
↓
EQUITY / FIAT / GOLD / SILVER / METALS / FOREX / CRYPTO
↓
ASSET VALUATION
↓
SPOT PORTFOLIO MANAGER
↓
PORTFOLIO OPTIMIZATION
↓
RISK INTELLIGENCE
↓
DR-STRANGE
↓
EINSTEIN
↓
DIAGNÓSTICO Y PROPUESTA DE ADMINISTRACIÓN PATRIMONIAL
24.2. Portfolio Data Integration
El Skill debe recibir información estructurada desde los demás componentes y conservar:
1. Identificador del activo.
2. Identificador de la fuente.
3. Precio observado.
4. Fecha de observación.
5. Fecha de publicación.
6. Moneda.
7. Mercado.
8. Calidad del dato.
9. Metodología.
10. Estado de validación.
24.3. Integration Principles
1. Cada Skill conserva su especialización.
2. SPOT PORTFOLIO MANAGER administra la cartera y no sustituye los análisis especializados.
3. Los resultados deben intercambiarse mediante estructuras normalizadas.
4. Las fuentes deben conservar su identificación.
5. Los precios deben incluir fecha y hora.
6. Las estimaciones deben diferenciarse de los valores observados.
7. Las posiciones deben conservar sus registros originales.
8. Las señales contradictorias deben comunicarse.
9. Las decisiones estratégicas deben corresponder al nivel autorizado.
10. Ningún componente debe declarar una operación ejecutada sin confirmación.
11. Las modificaciones de posiciones deben generar registros auditables.
12. Las credenciales y claves privadas deben mantenerse fuera de los datos analíticos.
25. INDICADORES DE RENDIMIENTO DEL SKILL
Indicador	Evaluación
Portfolio Valuation Accuracy	Precisión de valoración patrimonial.
Asset Coverage	Cobertura de clases de activos.
Position Data Accuracy	Exactitud de posiciones.
Price Data Accuracy	Precisión de precios.
Data Freshness	Actualidad de información.
Portfolio Return Accuracy	Precisión de rentabilidad.
Realized P&L Accuracy	Exactitud de resultados realizados.
Unrealized P&L Accuracy	Exactitud de resultados no realizados.
NAV Calculation Accuracy	Precisión del patrimonio neto.
Asset Allocation Accuracy	Exactitud de ponderaciones.
Portfolio Diversification Quality	Calidad de diversificación.
Concentration Detection Accuracy	Detección de concentraciones.
Currency Exposure Accuracy	Precisión de exposición cambiaria.
Liquidity Assessment Accuracy	Calidad de evaluación de liquidez.
Volatility Calculation Accuracy	Precisión de volatilidad.
Drawdown Calculation Accuracy	Precisión de drawdown.
VaR Model Accuracy	Calidad de estimaciones VaR.
Expected Shortfall Accuracy	Calidad de evaluación de pérdidas extremas.
Portfolio Optimization Quality	Calidad de optimización.
Rebalancing Efficiency	Eficiencia de rebalanceo.
Transaction Cost Accuracy	Precisión de costos.
Tax Impact Accuracy	Calidad de evaluación fiscal.
Benchmark Comparison Accuracy	Precisión comparativa.
Performance Attribution Quality	Calidad de atribución.
Scenario Analysis Quality	Calidad de escenarios.
Forecasting Accuracy	Precisión de proyecciones.
Alert Precision	Precisión de alertas.
False Positive Rate	Proporción de alertas incorrectas.
Risk Detection Accuracy	Calidad de detección de riesgos.
Custody Risk Detection	Detección de riesgos de custodia.
Data Integrity	Integridad de información.
Audit Traceability	Trazabilidad de movimientos.
Processing Latency	Tiempo de procesamiento.
Output Completeness	Integridad de resultados.
26. PROTOCOLO GENERAL DE ADMINISTRACIÓN
26.1. Secuencia Operativa
1. Recibir la solicitud de administración o análisis.
2. Identificar al titular y la cartera.
3. Verificar los permisos de acceso.
4. Identificar la moneda base.
5. Recuperar la estructura de la cartera.
6. Obtener las posiciones registradas.
7. Identificar las clases de activos.
8. Verificar las cantidades.
9. Obtener los precios disponibles.
10. Validar fecha y hora de cotización.
11. Identificar las fuentes de información.
12. Verificar la calidad de los datos.
13. Identificar precios desactualizados.
14. Normalizar las monedas.
15. Obtener los tipos de cambio.
16. Calcular los valores de mercado.
17. Calcular el NAV.
18. Calcular ganancias y pérdidas.
19. Calcular rentabilidades.
20. Evaluar distribución patrimonial.
21. Identificar concentraciones.
22. Analizar correlaciones.
23. Evaluar volatilidad.
24. Calcular drawdowns.
25. Analizar liquidez.
26. Evaluar exposición cambiaria.
27. Analizar riesgos sectoriales.
28. Evaluar riesgos macroeconómicos.
29. Analizar cada clase de activo.
30. Comparar con benchmarks.
31. Evaluar desviaciones de asignación.
32. Identificar necesidades de rebalanceo.
33. Simular escenarios.
34. Evaluar costos y consecuencias fiscales.
35. Generar alertas.
36. Construir el diagnóstico integral.
37. Elaborar propuestas de administración.
38. Identificar operaciones que requieren autorización.
39. Entregar resultados a DR-STRANGE.
40. Facilitar evaluación de EINSTEIN.
41. Conservar trazabilidad.
42. Registrar resultados y versiones.
26.2. Decision Protocol
Situación	Procedimiento
No existen posiciones	Informar que la cartera no tiene posiciones registradas.
Información incompleta	Identificar los campos faltantes.
Precio desactualizado	Advertir la fecha de última cotización.
Fuentes contradictorias	Documentar diferencias y priorizar fuentes confiables.
Mercado cerrado	Identificar el último precio disponible y su antigüedad.
Activo ilíquido	Advertir que el valor teórico puede diferir del precio de liquidación.
Precio no verificable	No inventar una valoración.
Moneda desconocida	No calcular equivalencias sin identificar la moneda.
Posición duplicada	Verificar identificadores y registros.
Aportación no conciliada	Mantenerla pendiente de validación.
Retiro no confirmado	No modificar definitivamente el patrimonio.
Correlaciones elevadas	Evaluar concentración de riesgos.
Drawdown elevado	Activar revisión de riesgo.
Desviación de asignación	Evaluar necesidad de rebalanceo.
Riesgo de custodia	Generar alerta prioritaria.
Stablecoin desvinculada	Revisar exposición y condiciones de liquidez.
Evento corporativo	Evaluar su impacto sobre la posición.
División de acciones	Ajustar cantidades y costo unitario sin alterar el costo económico total.
Dividendos	Registrar ingresos y fechas correspondientes.
Activo tokenizado	Verificar derechos, respaldo y entidad emisora.
Activo sin mercado spot	No presentarlo como posición spot negociable.
Costos desconocidos	Separar rendimiento bruto y neto estimado.
Impuestos desconocidos	Identificar la limitación fiscal.
Escenario sin evidencia	Presentarlo como hipótesis.
Datos históricos insuficientes	Advertir limitaciones estadísticas.
Operación no autorizada	No ejecutarla.
Operación sin confirmación	Mantenerla como pendiente.
Diferencias de conciliación	Preservar los registros originales y solicitar verificación.
26.3. Portfolio Manager Output
Campo	Descripción
Analysis ID	Identificador del análisis.
Portfolio ID	Identificador de cartera.
Portfolio Name	Nombre de cartera.
Owner ID	Titular.
Base Currency	Moneda base.
Analysis Date	Fecha del análisis.
Valuation Date	Fecha de valoración.
Total Assets	Valor bruto de activos.
Total Liabilities	Pasivos atribuibles.
NAV	Patrimonio neto.
Initial Capital	Capital inicial.
Total Contributions	Aportaciones acumuladas.
Total Withdrawals	Retiros acumulados.
Realized P&L	Resultado realizado.
Unrealized P&L	Resultado no realizado.
Total Return	Rentabilidad total.
Real Return	Rentabilidad real estimada.
Cash Balance	Saldo disponible.
Asset Allocation	Distribución de activos.
Asset Exposure	Exposición por activo.
Currency Exposure	Exposición por moneda.
Sector Exposure	Exposición sectorial.
Geographic Exposure	Exposición geográfica.
Portfolio Volatility	Volatilidad de cartera.
Maximum Drawdown	Máxima caída histórica.
Value at Risk	Pérdida potencial estimada.
Expected Shortfall	Pérdida esperada en cola.
Sharpe Ratio	Rendimiento ajustado al riesgo.
Sortino Ratio	Rendimiento ajustado a volatilidad negativa.
Benchmark	Referencia comparativa.
Diversification Score	Indicador de diversificación.
Concentration Risk	Riesgo de concentración.
Liquidity Assessment	Evaluación de liquidez.
Rebalancing Status	Estado de rebalanceo.
Scenario Analysis	Escenarios evaluados.
Risk Assessment	Evaluación integral de riesgos.
Alerts	Alertas generadas.
Recommendations	Propuestas de seguimiento.
Confidence Level	Nivel de confianza.
Data Quality	Calidad de datos.
Methodology	Metodología utilizada.
Sources	Fuentes y referencias.
Analysis Version	Versión del análisis.
27. REGLAS OPERATIVAS Y LIMITACIONES
1. No inventar posiciones, cantidades ni precios.
2. No presentar precios estimados como cotizaciones confirmadas.
3. No ocultar la fecha de valoración.
4. No confundir precio de adquisición con precio actual.
5. No confundir rentabilidad realizada con no realizada.
6. No confundir aportaciones con ganancias.
7. No confundir retiros con pérdidas de mercado.
8. No duplicar posiciones.
9. No alterar registros originales.
10. No mezclar monedas sin conversión documentada.
11. No ignorar comisiones.
12. No ignorar costos de custodia.
13. No ignorar impuestos aplicables.
14. No presentar el NAV como valor de liquidación garantizado.
15. No asumir que todos los activos tienen liquidez inmediata.
16. No asumir que un precio spot representa el precio efectivo de liquidación.
17. No comparar activos con metodologías incompatibles.
18. No confundir acciones con participaciones de fondos.
19. No confundir metal físico con exposición financiera al metal.
20. No asumir que una acción minera equivale al metal subyacente.
21. No asumir que el titanio tiene la liquidez del oro.
22. No confundir activos tokenizados con propiedad directa del activo subyacente.
23. No asumir que una stablecoin tiene riesgo cero.
24. No confundir criptomonedas spot con derivados.
25. No incorporar apalancamiento a las posiciones spot.
26. No utilizar posiciones cortas dentro de la cartera spot.
27. No generar exposición mediante futuros como si fuera tenencia spot.
28. No asumir que la diversificación por cantidad de activos implica diversificación efectiva.
29. No interpretar correlación como causalidad.
30. No asumir que las correlaciones son permanentes.
31. No ignorar cambios de régimen.
32. No utilizar volatilidad histórica como garantía de volatilidad futura.
33. No presentar VaR como pérdida máxima posible.
34. No presentar proyecciones como resultados garantizados.
35. No recomendar rebalanceos sin evaluar sus costos.
36. No ignorar el impacto fiscal de las operaciones.
37. No confundir rentabilidad nominal con real.
38. No asumir que el oro protege siempre contra la inflación.
39. No asumir que Bitcoin se comporta siempre como activo refugio.
40. No asumir que todas las acciones tienen el mismo perfil de riesgo.
41. No ignorar el riesgo de concentración sectorial.
42. No ignorar el riesgo de contraparte.
43. No ignorar el riesgo de custodia.
44. No almacenar claves privadas ni frases semilla.
45. No acceder a cuentas sin autorización.
46. No ejecutar compras o ventas sin autorización expresa.
47. No modificar posiciones sin confirmación de operación.
48. No presentar órdenes pendientes como ejecutadas.
49. No declarar transferencias confirmadas sin evidencia.
50. No modificar registros contables sin trazabilidad.
51. No utilizar información desactualizada sin advertirlo.
52. No ocultar incertidumbre.
53. No generar alertas sin criterios documentados.
54. No presentar recomendaciones universales para todos los perfiles.
55. No emitir decisiones definitivas sin considerar objetivos y restricciones.
56. No asumir que un rendimiento pasado garantiza resultados futuros.
57. No confundir asignación estratégica con movimientos tácticos.
58. No ignorar las necesidades de liquidez.
59. No comprometer reservas destinadas a obligaciones conocidas sin autorización.
60. Mantener integridad y trazabilidad de la cartera.
61. Registrar cada modificación.
62. Conservar versiones históricas.
63. Proteger la información patrimonial.
64. Escalar decisiones estratégicas a DR-STRANGE.
65. Facilitar la evaluación integral de EINSTEIN.
28. MATRIZ GENERAL DE CAPACIDADES DEL SKILL
Capacidad	Categoría	Control principal
Spot Portfolio Management	Administración	Gestión integral de cartera.
Portfolio Construction	Construcción	Creación de carteras.
Strategic Asset Allocation	Asignación	Distribución estratégica.
Tactical Asset Allocation	Asignación	Ajustes tácticos.
Portfolio Valuation	Valoración	Cálculo del patrimonio.
NAV Calculation	Valoración	Patrimonio neto.
Position Management	Posiciones	Administración de tenencias.
Average Cost Analysis	Contabilidad	Cálculo de costo promedio.
Portfolio Performance Analysis	Rendimiento	Medición de resultados.
Realized P&L Analysis	Contabilidad	Ganancias y pérdidas realizadas.
Unrealized P&L Analysis	Contabilidad	Ganancias y pérdidas no realizadas.
Time-Weighted Return	Rendimiento	Medición TWR.
Money-Weighted Return	Rendimiento	Medición MWR.
Performance Attribution	Rendimiento	Contribución de activos.
FIAT Portfolio Management	Monetario	Administración de efectivo.
Dollar Portfolio Analysis	Divisas	Exposición USD.
Euro Portfolio Analysis	Divisas	Exposición EUR.
Cash Reserve Management	Liquidez	Administración de reservas.
Currency Exposure Analysis	Riesgo cambiario	Control multidivisa.
Equity Portfolio Management	Acciones	Administración accionaria.
Equity Selection Analysis	Valoración	Evaluación empresarial.
Equity Valuation	Valoración	Valor razonable.
Dividend Income Analysis	Ingresos	Seguimiento de dividendos.
Gold Portfolio Management	Metales	Administración de oro.
Silver Portfolio Management	Metales	Administración de plata.
Precious Metals Analysis	Metales	Evaluación de metales preciosos.
Industrial Metals Portfolio	Metales	Administración industrial.
Titanium Portfolio Analysis	Metales	Evaluación de titanio.
Crypto Spot Management	Criptoactivos	Administración spot.
Bitcoin Portfolio Management	Criptoactivos	Gestión de BTC.
Ethereum Portfolio Management	Criptoactivos	Gestión de ETH.
Stablecoin Management	Criptoactivos	Control de stablecoins.
Crypto Custody Management	Custodia	Seguridad de activos digitales.
Portfolio Diversification	Diversificación	Distribución de riesgos.
Cross-Asset Correlation	Cuantitativo	Relaciones entre activos.
Concentration Risk Analysis	Riesgo	Control de concentraciones.
Volatility Analysis	Riesgo	Medición de volatilidad.
Drawdown Analysis	Riesgo	Evaluación de caídas.
Value at Risk	Riesgo	Estimación VaR.
Expected Shortfall	Riesgo	Pérdidas extremas.
Risk Contribution Analysis	Riesgo	Contribución marginal.
Inflation Protection Analysis	Macroeconomía	Preservación de poder adquisitivo.
Portfolio Rebalancing	Optimización	Rebalanceo de posiciones.
Portfolio Optimization	Optimización	Mejora de asignación.
Capital Contribution Management	Flujos	Control de aportaciones.
Withdrawal Management	Flujos	Control de retiros.
Dollar Cost Averaging	Estrategias	Acumulación periódica.
Benchmark Analysis	Comparación	Evaluación relativa.
Scenario Analysis	Simulación	Evaluación de escenarios.
Portfolio Forecasting	Proyecciones	Estimación patrimonial.
Portfolio Stress Testing	Riesgo	Pruebas de resistencia.
Portfolio Monitoring	Supervisión	Monitoreo continuo.
Early Warning Detection	Alertas	Detección temprana.
Portfolio Reporting	Informes	Generación de reportes.
Multi-Currency Accounting	Contabilidad	Registro multidivisa.
Data Quality Validation	Validación	Control de información.
Portfolio Audit	Auditoría	Trazabilidad patrimonial.
Portfolio Governance	Gobierno	Control de autorizaciones.
Structured Output Generation	Integración	Resultados normalizados.
DEFINICIÓN FINAL DEL SKILL
SPOT PORTFOLIO MANAGER es el componente especializado de MOOVEX LATAM responsable de administrar, supervisar, valorar, optimizar y proteger carteras de inversión constituidas mediante la tenencia directa de activos en mercados spot.
Su función estratégica consiste en proporcionar una visión integral del patrimonio, identificando cómo está distribuido el capital, qué activos generan valor, cuáles concentran riesgos, cómo evolucionan las posiciones y qué modificaciones podrían mejorar la estructura de la cartera.
Su alcance comprende monedas fiduciarias, acciones, oro, plata, metales preciosos, metales industriales, titanio, divisas, criptomonedas y otros activos elegibles, permitiendo administrar posiciones individuales y consolidadas bajo diferentes monedas de referencia.
El Skill debe integrar análisis cuantitativo, valoración financiera, gestión de riesgos, diversificación, optimización de carteras, administración de liquidez, evaluación macroeconómica y monitoreo de mercados para convertir los datos patrimoniales en inteligencia financiera estructurada.
Su principio fundamental es que administrar una cartera no significa únicamente comprar activos y esperar que aumenten de precio. Significa conocer permanentemente dónde está el capital, qué riesgos está asumiendo, qué rendimiento está generando, qué liquidez conserva y cómo se comportaría el patrimonio ante diferentes escenarios económicos y financieros.
SPOT PORTFOLIO MANAGER debe actuar como administrador inteligente del patrimonio, manteniendo una separación rigurosa entre análisis, propuestas de inversión, autorizaciones y ejecución de operaciones.
Su integración con DR-STRANGE y EINSTEIN permitirá que MOOVEX LATAM disponga de una capacidad especializada para administrar carteras multiactivo, evaluar su desempeño, anticipar riesgos, optimizar la distribución del capital y fortalecer la preservación y el crecimiento patrimonial.
MISIÓN
Administrar, optimizar y proteger carteras de inversión spot mediante inteligencia financiera, análisis cuantitativo, valoración de activos, diversificación y gestión integral del riesgo, transformando información de los mercados globales en decisiones patrimoniales fundamentadas para maximizar la eficiencia del capital, preservar el poder adquisitivo y fortalecer el crecimiento sostenible del patrimonio.
VISIÓN
Convertir SPOT PORTFOLIO MANAGER en el centro inteligente de administración patrimonial de MOOVEX LATAM, capaz de supervisar y optimizar carteras multiactivo, multidivisa y multicustodio, integrando los mercados financieros tradicionales y digitales bajo una arquitectura unificada de inteligencia, precisión, transparencia y protección del capital.