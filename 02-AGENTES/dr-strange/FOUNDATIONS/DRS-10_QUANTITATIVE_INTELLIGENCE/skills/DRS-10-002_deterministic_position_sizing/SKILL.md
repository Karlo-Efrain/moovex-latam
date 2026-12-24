# DRS-10-002 — deterministic_position_sizing

**Fundamento:** DRS-10 Inteligencia Predictiva y Modelado Cuantitativo. **Estado:** activa v1 determinista. **real_execution=false.**

## Propósito
Calcular tamaño de posición y pérdida máxima en el stop a partir de capital, entrada, stop y riesgo porcentual, con Python puro. No usa LLM ni ejecuta órdenes.

## Entrada
`capital`, `precio_entrada`, `precio_stop` >0; `riesgo_pct` default 1.0; `direccion` long (default) o short. En long el stop debe ser menor a la entrada; en short mayor. Opcionales: `max_exposicion_pct` (0-100) y `objetivo_precio`.
```json
{"capital":10000,"precio_entrada":100,"precio_stop":95,"riesgo_pct":1,"max_exposicion_pct":25}
```
## Cálculo
- Riesgo monetario = capital × riesgo_pct/100.
- Distancia de riesgo por unidad = |precio_entrada - precio_stop|.
- Unidades = riesgo monetario / distancia; si hay `max_exposicion_pct`, se limita a `capital × max_exp/100 / precio_entrada`.
- Valor de posición = unidades × precio_entrada; pérdida máxima en stop = unidades × distancia al stop.
- Exposición % = valor de posición / capital ×100; riesgo efectivo % = pérdida máxima / capital ×100.
- Si hay objetivo, R múltiplo bruto = movimiento favorable por unidad / distancia de riesgo.
## Salida
`unidades`, `valor_posicion`, `exposicion_pct`, `perdida_maxima_en_stop`, `riesgo_efectivo_pct`, `riesgo_usd_presupuestado`, bandera de limitación por exposición, método y R múltiplo si se aporta objetivo.
## Limitaciones
Cálculo teórico sin comisiones, slippage, spread, gaps ni apalancamiento. Un gap puede exceder la pérdida máxima en stop. La decisión y el dato de stop son del usuario; no ejecuta órdenes ni recomienda entrar.
