# H-BTC-VENTANAS-HORARIAS-001

**Revisión del manual de ventanas de alta volatilidad, sesiones globales y patrones horarios**

| Campo | Valor |
|---|---|
| ID | `H-BTC-VENTANAS-HORARIAS-001` |
| Versión | 1.0 |
| Fecha de registro | 2026-12-23 |
| Fundamento responsable primario | **DRS-01-005 — Market Session Analyzer** |
| Fundamentos relacionados | DRS-01-004, DRS-09-000, DRS-09-013, DRS-11-000, DRS-05-014 |
| Tipo | Revisión de manual táctico / hipótesis de patrones horarios |
| Estado epistémico | **`in_validation`** |
| Uso operativo | **Solo investigación; no es señal ni regla del bot** |
| Fuente | Texto aportado por el usuario; autoría y fecha original no constan |

## Veredicto breve

La parte más sólida es una observación que el dataset respalda: **la actividad de BTC/USDT no es uniforme por hora**. Las horas **07:00–11:59 CST** concentraron la mayor mediana de rango y volumen en 34.854 velas horarias de Binance Spot (2023-01-01 a 2026-12-23), y el top cinco de horas fue el mismo conjunto —7, 8, 9, 10, 11 CST— en los cuatro años.

Eso valida una **hipótesis de ventanas de actividad**, no el manual completo. El documento mezcla:

1. horarios oficiales de bolsas;
2. sesiones aproximadas de Forex;
3. comportamiento de futuros CME;
4. flujos de cripto 24/7;
5. reglas discrecionales de trading.

Son objetos distintos y deben validarse por separado.

## Evidencia cuantitativa inicial

Serie: Binance Spot BTCUSDT, intervalo 1h, velas cerradas. Muestra: **34.854 velas**, desde 2023-01-01 00:00 UTC hasta la vela 06:00–07:00 UTC del 2026-12-23. Hora de análisis: **CST fijo UTC−6** (El Salvador).

Definiciones:

- `rango% = (high − low) / open × 100`.
- `retorno% = (close / open − 1) × 100`.
- `volumen índice = mediana del quote volume de la hora / mediana global`.
- La mediana reduce el peso de picos extremos.

### Actividad por hora

Mediana global de rango: **0,508%**. Mediana global de quote volume: **52,2 M USD**.

| Hora CST | Índice de rango vs. global | Índice de volumen |
|---:|---:|---:|
| 07 | 1,38× | 1,59× |
| 08 | 1,74× | 2,09× |
| 09 | 1,54× | 1,83× |
| 10 | 1,37× | 1,50× |
| 11 | 1,28× | 1,26× |
| 12 | 1,14× | 1,10× |

Las horas 07–11 CST tienen mediana de rango **0,754%**, ~**1,48×** el promedio global, y volumen mediano ~**1,73×**. El retorno medio por vela fue −0,0061% y la proporción positiva 48,8%: es una ventana de **movimiento**, no una ventaja direccional comprobada.

El top cinco de rango fue el mismo conjunto horario en cada año:

- 2023: 8, 9, 10, 11, 7.
- 2024: 8, 9, 7, 10, 11.
- 2025: 8, 9, 7, 10, 11.
- 2026: 8, 9, 7, 10, 11.

### Otras ventanas

| Ventana CST (aprox. por barras horarias) | Mediana rango% | Volumen índice | Retorno medio por hora | Veredicto inicial |
|---|---:|---:|---:|---|
| Asia pura 22–04 | 0,418 | 0,89× | +0,0047% | Actividad menor que la global |
| Solapamiento 07–11 | 0,754 | 1,73× | −0,0061% | Mayor actividad; sin dirección estable |
| CME 17–18 | 0,493 | 0,88× | −0,0057% | No muestra pico extremo a resolución horaria |
| Apertura Asia 21 | 0,415 | 0,81× | +0,0093% | No muestra pico extremo a resolución horaria |
| Sunday Pump dom 19–22 | 0,615 | 1,13× | +0,0026% | Actividad algo mayor; sin sesgo alcista relevante |
| Valle fin de semana sáb 22–dom 04 | 0,293 | 0,52× | +0,0143% | Menor actividad confirmada; dirección no concluyente |

Advertencias: una vela horaria no permite aislar los primeros 5–10 minutos, el subperíodo 17:30–18:00, el cierre 14:00–14:05 ni el 05:00–05:45. Para esos casos se necesita una prueba con datos de 1–5 minutos. Los datos de Spot BTCUSDT no demuestran por sí mismos flujos institucionales ni una causalidad de sesión.

## Errores de calendario y zona horaria

El manual usa “CST” para El Salvador (UTC−6), pero mezcla horas de Nueva York en invierno y verano. El Salvador no observa horario de verano; Nueva York y Chicago sí.

| Tema | Lo que dice el manual | Verificación |
|---|---|---|
| NYSE | 8:30–9:30 CST para la apertura; en otra parte cierre 2:00 PM CST | La sesión oficial es 9:30–16:00 ET. En horario estándar es 8:30–15:00 CST; en horario de verano es 7:30–14:00 CST. Ambas horas del manual corresponden a estaciones distintas. |
| CME | “5:00 PM EST = 4:00 PM CST”; en otra parte 5:00–6:00 PM CST | Los futuros de índices CME operan de domingo a viernes, 17:00–16:00 **CT**, con pausa diaria 16:00–17:00 CT. En invierno Chicago coincide con CST; en verano la apertura es 16:00 CST. CME usa hora Central, no Eastern. |
| Forex | Cierre viernes 4:00 PM CST; ventana Londres–NY 7:00–11:00 CST | El cierre de Forex suele referirse a las 17:00 ET: 16:00 CST en invierno y 15:00 CST en verano. La ventana de solapamiento depende de la definición y de DST; no es fija a 7–11 CST. |
| Eventos macroeconómicos | NFP/CPI a las 6:30 CST; FOMC 1:00 PM CST | Las 8:30 ET son 7:30 CST en invierno y 6:30 CST en verano. Las 14:00 ET son 13:00 CST en invierno y 12:00 CST en verano. Debe usarse calendario y conversión, no una hora fija. |
| Asia | Apertura Tokio/Hong Kong a las 21:00 CST | Tokio abre a las 9:00 JST: 18:00 CST del día anterior. Hong Kong abre a las 9:30 HKT: 19:30 CST del día anterior. No son las 21:00. |
| Cripto Spot | “Riesgo de gap del fin de semana” | BTC/USDT Spot en Binance opera 24/7. El fin de semana tiene menor liquidez y volumen, pero no presenta el mismo cierre/gap de Forex. El CME sí tiene pausas propias. |
| RSI/MACD/Order Book | Recomendaciones tácticas y “señales” | No se validaron en esta prueba de horarios; requieren investigación separada. |

Fuentes oficiales consultadas:

- [NYSE — Holidays & Trading Hours](https://www.nyse.com/trade/hours-calendars): sesión principal 9:30–16:00 ET.
- [CME Group — S&P 500 and Nasdaq-100 futures](https://www.cmegroup.com/markets/equities/sp-500-and-nasdaq-100-futures.html): domingo–viernes 17:00–16:00 CT, pausa 16:00–17:00 CT.
- [JPX — Market Holidays](https://www.jpx.co.jp/english/corporate/about-jpx/calendar/index.html): calendario y referencia oficial del grupo japonés.

## Qué sí podemos ocupar, de momento

La ubicación propuesta es **DRS-01-005 Market Session Analyzer**, porque su alcance ya incluye patrones horarios, superposiciones, volatilidad, liquidez, volumen y eventos por sesión. No hace falta crear otra skill.

### Candidatos a manual de investigación

1. **Mapa de actividad horaria BTC/USDT en CST:** tabla de rango mediano, volumen y retorno por hora, actualizable por régimen y año.
2. **Filtro candidato de vigilancia:** elevar alertas en 07:00–11:59 CST; no usar como señal de compra, venta ni dirección.
3. **Filtro candidato de baja actividad:** sábado 22:00 a domingo 04:00 CST; considerar spreads, slippage, tamaños y evitar confundir baja actividad con seguridad.
4. **Distinción volatilidad–dirección:** una ventana puede tener movimientos fuertes sin sesgo direccional. Debe medirse por separado rango/volumen y retorno neto de costos.
5. **Principio de protección:** stop definido antes de ventanas de alta volatilidad y conciencia de gaps; es una práctica de gestión, no una prueba de rentabilidad.
6. **Hipótesis de calendario:** Horario oficial y festivos por bolsa calculados dinámicamente con zona horaria IANA y DST.

### No aceptar todavía como reglas

- “Operar solo en ventana crítica” como filtro duro.
- “Entrar después de 5 min” sin backtest de 1–5 minutos.
- “Asia vende si EE.UU. cerró bajista” como regla.
- “Sunday Pump alcista” como sesgo confiable.
- “Riesgo de 1–3% por operación”: el bot actual usa 0,5% por operación y pérdida diaria 1%. No se cambia.
- “5x–20x”, “mechazo asesino”, “mejor momento del día”, “alta probabilidad”: lenguaje no cuantificado que debe sustituirse por métricas.
- Cruces, divergencias y niveles de RSI/MACD del manual: solo después de especificación y validación.
- Interpretación de order book: solo con datos de profundidad de nivel 2, medición de spoofing, desequilibrios y validación microestructural.

## Cómo se validará correctamente

### A) Prerregistrar cada afirmación

Convertirla en una prueba medible. Ejemplo:

> “En BTCUSDT Spot, las velas horarias cuyo inicio está entre 07:00 y10:59 CST tienen mediana de rango mayor que el resto.”

No mezclar varias hipótesis en una sola. Fijar antes:

- activo, exchange, tipo de mercado y período;
- zona horaria IANA (`America/El_Salvador`, `America/New_York`, `America/Chicago`);
- definición exacta de la ventana y de la métrica;
- hipótesis nula y nivel de significancia;
- tratamiento de festivos, mantenimiento y horario de verano;
- regla de decisión y qué resultado la refutaría.

### B) Datos y granularidad

- Para “horas” usar velas de 1h y también 5m/15m como robustez.
- Para “primeros 5 min de NYSE”, “CME 17:00–17:10”, “cierre NY 14:00–14:05” usar 1m/5m y calendario exacto.
- Usar velas cerradas; incluir `open_time`, `close_time`, UTC y fuente.
- Separar Spot de futuros perpetuos y de CME; sus horas y comportamiento no son equivalentes.

### C) Estadística

- Comparar contra una línea base: las demás horas, el mismo día de otra semana y el mismo año.
- Reportar mediana, media, intervalos de confianza por bootstrap, número de velas y estabilidad anual.
- Establecer la dirección separada de la volatilidad: retorno medio, hit rate, expectativa neta de comisiones y funding/slippage según instrumento.
- Hacer prueba fuera de muestra temporal: calibrar con 2023–2025 y evaluar 2026, por ejemplo.
- Corregir por comparaciones múltiples si se prueban 24 horas, muchos umbrales o varios activos.
- Comparar entre BTC, ETH y SOL; los patrones de BTC no se extrapolan a altcoins.
- Probar regímenes: volatilidad alta/baja, alcista/bajista, eventos macro y crisis.

### D) Del evento al edge

Que una ventana sea más volátil no demuestra que se pueda ganar dinero. La secuencia de validación es:

1. ¿Existe heterogeneidad horaria en volatilidad?
2. ¿Persiste fuera de muestra y por año?
3. ¿Sobrevive a costos, spread y slippage?
4. ¿Aporta algo a una estrategia existente frente a operar sin el filtro?
5. ¿Supera robustez, sensibilidad y control de sobreajuste?

### E) Pruebas específicas pendientes

- “Sunday Pump”: probar retornos acumulados domingo 19–22 CST con distribución, signo y significancia.
- “Asia sigue a NY”: evaluar retorno de Asia condicionado al cierre y velocidad del impulso estadounidense.
- “CME mechazo”: medir rango, retorno absoluto, volumen y reversión en ventanas 1m/5m alrededor de la apertura, ajustando DST.
- “Evitar primeros 3–5 min de NYSE”: comparar retorno, slippage y reversión antes y después.
- “Viernes toma de ganancias”: comparar viernes con otros días y con el desempeño semanal 4H previo.
- “RSI/MACD/orderbook”: validación técnica y microestructural independiente dentro de DRS-09 y DRS-11.

## Ruteo al cerebro

| Contenido | Dónde encaja | Estado |
|---|---|---|
| Horarios, ventanas, volumen y volatilidad por sesión | **DRS-01-005 Market Session Analyzer** | Investigación en curso; candidatos a manual |
| Medición de expansión de volatilidad | DRS-01-004 Market Volatility Monitor | Relacionado; usar métricas robustas |
| RSI, MACD, Bollinger, divergencias | DRS-09-000 / DRS-09-013 | Pendiente de especificación y backtest |
| Order book, desequilibrio y muros | DRS-11-000 | Pendiente de datos L2 |
| Gestión de riesgo | DRS-04-011 / DRS-08-000 | No aceptar 1–3% ni reglas táctiles sin prueba |
| Bot BTCUSDT | DRS-05-014 | **No se modifica**; no usar este manual como señal todavía |

## Próxima acción concreta

Convertir este expediente en un **anexo de investigación de DRS-01-005** solo después de que:

1. se complete la prueba intradía 1–5m;
2. las ventanas estén definidas con zona horaria IANA y DST;
3. se almacene evidencia de otros activos y fuera de muestra;
4. se apruebe una versión de regla con costos y límites.

Por ahora queda como base de trabajo del “Manual de ventanas de alta volatilidad y patrones horarios”, sin tocar la skill activa ni el bot.
