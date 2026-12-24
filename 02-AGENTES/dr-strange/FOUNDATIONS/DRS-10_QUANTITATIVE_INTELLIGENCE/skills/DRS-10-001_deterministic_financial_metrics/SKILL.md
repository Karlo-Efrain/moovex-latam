# DRS-10-001 — deterministic_financial_metrics

**Fundamento:** DRS-10 Inteligencia Predictiva y Modelado Cuantitativo. **Estado:** activa v1 determinista. **real_execution=false.**

## Propósito
Calcular estadísticas descriptivas reproducibles de una serie de precios usando Python puro (math, statistics). No usa LLM, no predice, no ejecuta operaciones.

## Entrada
`datos`/`precios`/`serie` puede ser una lista de números positivos (al menos 2) o JSON. Opcional `periodos_anuales` (default 365; usar 252 para días hábiles).
```json
{"skill_id":"DRS-10-001","precios":[100,102,101,105,103],"periodos_anuales":365}
```
## Cálculo
- Retorno total = `(precio_final/precio_inicial - 1)*100`.
- Volatilidad log anualizada = desviación estándar poblacional de `ln(Pt/Pt-1)` × sqrt(periodos_anuales) × 100.
- Máximo drawdown = mínimo de `Pt/max(P0..Pt) - 1`, expresado en %.
- SMA20/SMA50: media simple de los últimos 20/50 precios solo si hay suficientes observaciones.
- RSI14 Wilder: media simple inicial de ganancias/pérdidas de los primeros 14 cambios; después suavizado `(anterior*13 + actual)/14`.
## Salida
JSON con `n_observaciones`, precios inicial/final, retorno total %, volatilidad anualizada %, max drawdown % e índices de pico/valle, SMA20, SMA50, RSI14 Wilder, periodos anuales y método.
## Limitaciones
Los cálculos describen la muestra. La calidad depende de precios y orden correctos: la skill no descarga ni valida la fuente externa. Las convenciones de retorno/volatilidad y anualización son supuestos explícitos. No es recomendación de inversión.
