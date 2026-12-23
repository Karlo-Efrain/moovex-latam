# H-BTC-CICLO-2025-2028-001

**Mapa de ciclo BTC/USDT 2025–2028 a partir de una imagen proporcionada por el usuario**

| Campo | Valor |
|---|---|
| ID | `H-BTC-CICLO-2025-2028-001` |
| Versión | 1.0 |
| Fecha de registro | 2026-12-23 |
| Fundamento responsable | DRS-01-007 — Global Market Intelligence & Cycle Analytics |
| Tipo | Hipótesis de ciclo de mercado / pronóstico narrativo |
| Estado epistémico | **`partially_refuted` (parcialmente refutada)** |
| Uso en decisiones | **Prohibido hasta nueva validación** |
| Autor / fecha de generación | No consta |
| Metodología declarada | Ninguna; solo secuencia de fechas y narrativa |
| Fuente | Captura suministrada por el usuario |

## Contenido de la hipótesis

La imagen propone una secuencia:

1. Bear market con ondas A (7 oct–24 dic 2025), B (25 dic 2025–25 ene 2026) y C (26 ene–26 mar 2026).
2. Lateralización del 27 mar al 31 oct 2026.
3. Bull market con fases 1 a 5: nov 2026–ene 2027, 1 feb–15 mar 2027, 16 mar 2027–31 mar 2028, 1 abr–30 jun 2028 y 1 jul–31 oct 2028.
4. Fechas y amplitudes específicas, además de máximos y retornos esperados.

También aporta notas sobre temporalidades, RSI, MACD, Bandas de Bollinger, compresión, expansión y filtros múltiples.

## Verificación empírica

Fecha de corte: **2026-12-23** (UTC). Serie usada: Binance Spot BTCUSDT, velas diarias públicas, desde el 1 sep 2025 hasta el 23 dic 2026. Total: 479 velas. El detalle reproducible está en `evidence/binance_daily_validation_2026-12-23.json`.

| Afirmación temporal | Evidencia observada | Resultado |
|---|---|---|
| Onda A: 7 oct–24 dic 2025, caída fuerte | Máximo ~125.126 el 7 oct 2025. Mínimo del tramo ~80.600 el 21 nov 2025. Cierre del 24 dic ~87.669. | Dirección bajista sí; mínimo y fin de onda no coinciden. |
| Onda B: 25 dic 2025–25 ene 2026, rebote/pump | Máximo ~97.924 el 14 ene 2026; al 25 ene cerró ~86.670, ligeramente por debajo del 24 dic. | Rebote parcial, pero el tramo no termina en impulso alcista. |
| Onda C: 26 ene–26 mar 2026, “la más dura” | El mínimo del tramo fue ~60.000 el 6 feb 2026; el 26 mar cerró ~68.820. | Dirección bajista general sí; mínimo y duración no coinciden. |
| Lateralización “estrecha” 27 mar–31 oct 2026 | Rango aproximado 57.800–87.396 (amplitud ~51%). Mínimo 1 jul 2026 y máximo 21 sep 2026. | No fue un rango estrecho. |
| Bull Fase 1 inicia 1 nov 2026 con ruptura y volumen creciente | El 1 nov abrió ~77.582; máximo cercano ~81.196 el 4 nov; mínimo ~40.833 el 5 dic; cierre del 22 dic ~48.034 y ticker intradía ~47.370 el 23 dic (vela diaria aún en curso). | Contradicho: no hubo ruptura alcista sostenida; hubo caída fuerte. |

**Interpretación:** el mapa no supera validación. Algunas direcciones generales eran razonables, pero las fechas de giro, la caracterización de la lateralización y el inicio de la fase alcista fallan. No se le asigna probabilidad porque no tiene modelo probabilístico ni calibración.

## Partes con valor potencial

No todo el documento se descarta:

- **Delimitación multi-temporal:** útil como hipótesis para medir duraciones de swings por timeframe; no está demostrado que sean 8–16 velas universales.
- **RSI:** recordar que mide impulso y no dirección, y que los rangos operativos cambian con el régimen.
- **MACD:** separar línea, señal e histograma y usar contexto; no tomar el cruce de cero como confirmación infalible.
- **Bollinger:** recordar que mide volatilidad; un squeeze no da dirección; no vender solo por tocar la banda superior.
- **Confluencia:** usar contexto y no un indicador aislado.

Las frases “5x–20x en proyectos sólidos”, “altseason real”, “aquí se construyen las fortunas” y el título “cuadro realista” no se registran como hechos ni expectativas. Son narrativa no verificada.

## Dónde encaja cada parte

| Parte | Destino propuesto | Estado |
|---|---|---|
| Secuencia A-B-C y Bull 1–5 con fechas | DRS-01-007, este expediente | Parcialmente refutada; prohibido usarla en decisiones |
| Duraciones de movimientos por temporalidad | DRS-01-007 / DRS-09-013 | Hipótesis técnica pendiente de backtest |
| RSI, MACD, Bollinger | DRS-09-000 / DRS-09-013 | Material de estudio para depurar y validar |
| Escenario futuro fechado | DRS-07-015 | Solo si se convierte en escenario con supuestos, triggers e invalidación |
| Métricas y calibración | DRS-10-000 | Validación cuantitativa |
| Posible uso para cartera o bot | DRS-04-011 / DRS-05-014 | Bloqueado; solo tras regla promovida |

## Por qué no se integra al bot actual

El bot `DRS-05-014` en ejecución es una estrategia determinista long-only con reglas numéricas y backtest. No recibe pronósticos narrativos ni fechas futuras. Para que esta investigación influyera en él haría falta:

1. Convertir una afirmación en regla medible.
2. Definir datos y condiciones de activación.
3. Validar fuera de muestra y en varios regímenes.
4. Especificar límites y criterios de invalidación.
5. Aprobar una versión nueva de estrategia.

## Próximos pasos

- Contrastar las duraciones de swings por temporalidad con datos reales y definir swings de forma reproducible.
- Evaluar cada idea de RSI/MACD/Bollinger por separado, con costos y muestra amplia.
- Registrar nuevas predicciones con fecha, método y probabilidades antes de observar el resultado.
- Mantener el expediente en `partially_refuted`; no reinterpretarlo retrospectivamente para que parezca acertado.

## Archivos

- `hypothesis.json`: ficha estructurada, afirmaciones y estado de validación.
- `evidence/binance_daily_validation_2026-12-23.json`: resumen mensual y comprobaciones con la serie pública.
- `source/original.png`: imagen aportada por el usuario.

## Aviso

Este expediente es un registro interno de investigación. No es una recomendación de inversión. Las fechas futuras mencionadas en la imagen no deben tratarse como pronóstico confirmado.
