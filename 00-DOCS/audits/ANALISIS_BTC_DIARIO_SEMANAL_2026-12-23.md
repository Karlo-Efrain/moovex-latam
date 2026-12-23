# DR-STRANGE — Análisis BTC/USDT diario y semanal

**Corte:** 2026-12-23 23:25 UTC  
**Skill ejecutada:** DRS-09-013 — Trend, Chart & Market Cycle Intelligence Engine  
**request_id:** `btc-daily-weekly-analysis-20261223-01`  
**Proveedor/modelo:** Gemini `gemini-3.5-flash-lite`  
**Tokens:** 20.315 (19.035 prompt + 1.280 completion)  
**Costo facturable esperado:** USD 0 (Gemini gratuito)  
**Referencia a tarifa de lista:** USD 0,0089105  
**Uso del presupuesto de 90.000 tokens:** 22,57%  
**real_execution:** false. Es análisis, no orden ni recomendación de inversión.

## Datos y método

- Serie local: `data/historicos/cripto/binance_BTCUSDT_1d.json`, 501 velas diarias, `fetched_at` 2026-12-23T12:20:14Z, fuente Binance klines spot.
- 500 velas diarias cerradas usadas. Se excluyó 2026-12-23 por ser una vela parcial.
- Semanal: 72 semanas completas, OHLC agregado desde las velas diarias, semana iniciada lunes.
- Precio spot adicional: USD 47.082,74 a las 23:25:25 UTC, cambio 24 h -2,662%.
- RSI14 calculado con suavizado Wilder. SMA/EMA sobre cierres diarios/semanales.

## Cuadro técnico verificado

| Indicador | Diario | Semanal |
|---|---:|---:|
| Último cierre / semanal completo | 48.033,77 (22-dic) | 46.442,97 (semana del 14-dic) |
| SMA20 | 46.671,50 | 70.946,91 |
| SMA50 | 58.430,17 | 71.336,06 |
| SMA200 | 68.708,39 | — |
| EMA20 | 48.613,03 | 66.134,38 |
| RSI14 Wilder | 43,35 | 27,11 |
| ATR14 | 2.580,40 | — |
| Retornos relevantes | 1d +6,63% · 7d +8,41% · 30d -21,60% · 90d -43,09% · 365d -45,80% | 1w -2,43% · 4w -24,20% · 13w -42,79% · 52w -47,62% |
| Rango | 30d 40.832,87–64.603,12 · 52w 40.832,87–97.924,49 | 52w 40.832,87–97.924,49 |

Con el precio vivo de **47.082,74**:

- está **+0,88% sobre la SMA20 diaria**, pero **-3,15% bajo la EMA20 diaria**;
- está **-19,42% bajo la SMA50 diaria** y **-31,47% bajo la SMA200 diaria**;
- está **-33,64% bajo la SMA20 semanal** y **-34,00% bajo la SMA50 semanal**;
- está **-51,92% bajo el máximo de 52 semanas** y **+15,31% sobre el mínimo de 52 semanas**;
- se ubica aproximadamente en el **26,3%** del rango diario de 30 días.
- volatilidad anualizada de 30 días: 86,48%; máximo drawdown de 90 días: -50,22%.

## Lectura de DR-STRANGE

### Diario

Tendencia principal bajista de corto/mediano plazo: el cierre permanece bajo SMA50 y SMA200. El precio recuperó la SMA20 y el RSI mejoró a 43,35, pero sigue **bajo la EMA20** y muy lejos de la SMA50/SMA200. Es un rebote incipiente dentro de una tendencia descendente, no una confirmación de cambio de tendencia.

### Semanal

Estructura bajista macro: el último cierre semanal completo está muy por debajo de sus SMA20 y SMA50 semanales. El RSI semanal en 27,11 muestra sobreventa profunda; la sobreventa indica presión vendedora extrema, no garantiza suelo ni rebote. Los retornos de 4, 13 y 52 semanas son negativos y el drawdown supera el 50% desde máximos.

### Escenarios condicionados

Son escenarios descriptivos, no probabilidades pronosticadas:

- **Recuperación:** sostener la SMA20 diaria (~46.671) y recuperar/consolidar sobre la EMA20 (~48.613). Sin eso, el rebote sigue siendo frágil.
- **Rango neutro:** movimiento entre aproximadamente 44.468 y 48.392, los extremos recientes observados.
- **Continuación bajista:** pérdida sostenida de los mínimos recientes y del soporte de 40.832, mínimo de 30 y 365 días.
- **Invalidación de la lectura alcista de corto plazo:** precio de forma sostenida por debajo de 44.468.
- **Invalidación de la lectura bajista macro:** recuperación consistente de las SMA semanales, en torno a 70.000–71.300.

## Confianza, límites y correcciones

- La skill autoevaluó confianza 0,85/1. La evidencia de precio/OHLC es sólida, pero esa cifra es una autoevaluación cualitativa del modelo, no una probabilidad estadística calibrada.
- **Corrección aplicada al texto de la skill:** decía que el precio estaba sobre SMA20 y EMA20; la comprobación numérica muestra que está sobre SMA20 pero **bajo EMA20**. El rebote no está confirmado.
- USD 48.033,77 es el cierre de la última vela **diaria** (22-dic); el último cierre **semanal completo** es USD 46.442,97. La semana en curso está parcial.
- La mención a “fase post-halving” es interpretativa; el dataset suministrado no incluye calendario de halvings ni on-chain.
- Faltan datos on-chain, funding, open interest, liquidez de libro, flujos y contexto macro. No se usaron en esta ejecución.
- No es asesoría financiera, no ejecuta órdenes ni promete rentabilidad.

## Hallazgo técnico de la ejecución

La extracción automática de símbolos de TradingView detectó falsos positivos desde las horas del prompt (`23:25`, `2026-12-23T12:20`, `00:00`) e hizo una consulta auxiliar que devolvió 0 cotizaciones. No contaminó el análisis, que usó la serie de Binance provista, pero conviene corregir ese regex y probar que no confunda timestamps con tickers.

## Evidencia

- Respuesta completa: `ANALISIS_BTC_DIARIO_SEMANAL_2026-12-23_resultado.md`
- Respuesta estructurada de la API: `ANALISIS_BTC_DIARIO_SEMANAL_2026-12-23.json`
- `request_id` trazable en `decisiones` y logs de poderes.

## Seguimiento prospectivo registrado

Después del análisis se registró una tesis falsable y evidencia congelada para medir su evolución futura:

- **request_id:** `btc-daily-weekly-analysis-20261223-01`
- **Tesis:** `TES-f72ff3bfc04e`, creada 2026-12-23T23:35:20Z, confianza declarada 0,6.
- **Evidencia congelada:** `EVI-71d8b7a595ac`, con precio 47.082,74 USD y niveles SMA de referencia.
- **Seguimiento 7d:** `SEG-b141fa021c4a`, vence 2026-12-30T23:25:25Z. Compara retorno vs 47.082,74 y si el precio queda sobre la SMA20 diaria congelada 46.671,50.
- **Seguimiento 30d:** `SEG-cb81c3e96c1a`, vence 2027-01-22T23:25:25Z. Compara retorno vs 47.082,74 y si el precio permanece bajo o recupera la SMA20 semanal congelada 70.946,91.

Ambos seguimientos están `pendiente`. La tesis se registró después de la foto de análisis, pero antes de que exista resultado a 7/30 días: mide la evolución futura, no afirma que el análisis haya sido correctamente pre-registrado antes de la foto inicial.

## Corrección del falso positivo de tickers

En `poder_ejecutar_skill._simbolos_tradingview` se excluyeron formatos de hora (`23:25`) y de fecha ISO (`2026-12-23T23:25`) y se exigió un mercado alfanumérico real. Pruebas nuevas en `test_ticker_detection.py`; la suite pasa a **92 pruebas**.
