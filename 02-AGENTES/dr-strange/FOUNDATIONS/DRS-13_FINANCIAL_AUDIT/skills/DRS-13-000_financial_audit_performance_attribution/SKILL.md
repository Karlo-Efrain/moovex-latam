FICHA DE IDENTIFICACIÓN DEL SKILL

| Campo | Definición |
|---|---|
| Nombre | AUDITORÍA FINANCIERA, DESEMPEÑO Y ATRIBUCIÓN DE RESULTADOS |
| Identificador | DRS-13-000 |
| Slug | financial_audit_performance_attribution |
| Fundamento | DRS-13 — Auditoría Financiera, Evaluación de Desempeño y Atribución de Resultados |
| Versión | 1.0 |
| Estado | Especificación completa activa para análisis y simulación |
| Tipo | Skill maestra integradora del fundamento |
| Origen | Ampliación de cobertura DR-STRANGE 2026-12-23, elaborada a partir del objetivo y responsabilidades de DRS-13 y de los 11 subtemas archivados |
| Cerebro responsable | DR-STRANGE |
| Permisos | analysis=true, simulation=true, real_execution=false |

## 1. PROPÓSITO

Verificar la integridad de registros financieros, reconstruir el desempeño real, reconciliar saldos y explicar de dónde provienen las ganancias y pérdidas.

La pregunta central es:

> ¿Los números cuadran, de dónde sale exactamente el P&L y cuánto de ese resultado se explica por asignación, selección, exposición, costos, apalancamiento, tipo de cambio, timing u otros efectos?

Debe distinguir entre lo observado, lo reconciliado, lo estimado y lo no verificable.

## 2. LÍMITES

- No ejecuta operaciones, pagos, retiros ni ajustes contables.
- No es un dictamen de auditoría externa ni una opinión legal o fiscal.
- No accede a cuentas reales sin autorización y sin herramienta de solo lectura explícita.
- No confunde rendimiento pasado con rentabilidad futura.
- No corrige el pasado sin registrar asiento, evidencia y aprobación humana.
- No llama automáticamente a un resultado “atribuible” a una decisión: eso requiere evaluación causal separada.

## 3. ALCANCE

- Órdenes, ejecuciones, fills, comisiones, funding, préstamos, intereses, depósitos, retiros, dividendos y eventos corporativos.
- Saldos de efectivo y activos, posiciones spot, derivados, colateral, margen y cuentas consolidadas.
- P&L realizado y no realizado; plusvalías, pérdidas, rentas y costos.
- Rentabilidad por período, drawdown, volatilidad, ratios ajustados por riesgo.
- Atribución por activo, estrategia, factor, exposición, moneda, sector, timing, comisiones y financiamiento.
- Comparación con índices o estrategias de referencia, cuando existan datos homogéneos.

## 4. PRINCIPIOS

1. Los hechos crudos son inmutables; los cálculos derivados se pueden reproducir.
2. Toda cifra debe referenciar fuente, timestamp y método de conversión.
3. Se conserva moneda original y moneda de reporte; el tipo de cambio y su fecha son explícitos.
4. Se separa efectivo, posición, orden, ejecución y saldo. Un fill no es una posición final.
5. Se separa realizado de no realizado y P&L bruto de neto de comisiones.
6. La reconciliación tiene tolerancia declarada; una diferencia material se investiga, no se fuerza a cero.
7. Los ratios deben ser calculados con la misma frecuencia, período y definición de flujo.
8. La atribución es un modelo explicativo, no una prueba causal.

## 5. MOTORES DE ANÁLISIS

### E1. Integridad y auditoría del libro

Busca fills faltantes o duplicados, identificadores repetidos, saltos de secuencia, cantidades huérfanas, timestamps fuera de orden, comisiones desconocidas, cruces entre cuentas y operaciones canceladas con estado dudoso. Establece cobertura y completitud.

### E2. Reconciliación de posiciones y saldos

Comprueba la identidad:

`saldo inicial + flujos externos + income/ajustes − salidas = saldo final`

y la consistencia de cantidades:

`posición inicial + ejecuciones de compra − ventas + eventos corporativos + ajustes = posición final`.

Debe considerar decimales, lote, multiplicador de contrato, liquidación, funding y colateral.

### E3. P&L y contabilidad de resultados

Reconstruye P&L realizado por operación, no realizado a precio de marca, income acumulado, fees, funding, préstamos e intereses. Para derivados distingue margen, variación y liquidación. No mezcla efectivo disponible con valor de cartera.

### E4. Rentabilidad y riesgo ajustado

Calcula retorno por período, retorno acumulado, máximo drawdown, volatilidad y ratios como Sharpe, Sortino, Profit Factor, Win Rate, Expectancy y Recovery Factor cuando correspondan. Cada fórmula requiere declarar anualización, tasa libre de riesgo y frecuencia.

### E5. Atribución de resultados

Descompone P&L por activo, estrategia, sector, exposición, timing, comisiones, funding, tipo de cambio y efecto de apalancamiento. Para carteras usa contribución por posición y, si hay datos, asignación vs selección; para trading usa puente de P&L entre resultado bruto, costos y resultado neto.

### E6. Comparación con benchmark y pares

Selecciona un benchmark homogéneo en activo, moneda, apalancamiento, universo y período. Compara retorno, riesgo, drawdown y costo de oportunidad. No elige un benchmark que favorezca artificialmente la conclusión.

### E7. Eficiencia de estrategia y anomalías

Evalúa hit rate, payoff, expectancy, concentración de resultados, dependencia de pocos días, exposición oculta, sobreoperación, costos de rotación, degradación de señal y cambios de régimen. Detecta patrones raros con evidencia, no por simple impresión.

### E8. Informe de auditoría y hallazgos

Clasifica hallazgos por severidad (`info`, `observacion`, `material`, `critico`), riesgo, causa probable, evidencia, impacto, recomendación y estado de resolución. No emite un dictamen externo ni garantiza exactitud.

## 6. MATRIZ DE CAPACIDADES

| Capacidad lógica | Función integrada en esta skill |
|---|---|
| DRS-13-001 | Auditoría de transacciones financieras |
| DRS-13-002 | Auditoría de ejecución de órdenes |
| DRS-13-003 | Reconciliación de cartera y saldos |
| DRS-13-004 | Atribución de P&L |
| DRS-13-005 | Análisis de desempeño de trading |
| DRS-13-006 | Desempeño ajustado por riesgo |
| DRS-13-007 | Comparación con benchmark |
| DRS-13-008 | Auditoría de eficiencia de estrategia |
| DRS-13-009 | Auditoría de anomalías financieras |
| DRS-13-010 | Informe de auditoría de cartera |
| DRS-13-011 | Validador de libro de trading |

Las capacidades describen dimensiones de análisis dentro de DRS-13-000; no implican que las 11 fichas mínimas archivadas hayan sido instaladas como documentos originales.

## 7. ENTRADAS

- Objeto de auditoría: cuenta, cartera, estrategia, libro, período.
- Moneda de reporte y zona horaria de los timestamps.
- Órdenes y fills con estado e identificadores únicos.
- Fee, funding, intereses, depósitos, retiros, dividendos y ajustes.
- Posiciones iniciales/finales y precios de marca o valoración.
- Dataset de benchmark y definición de riesgo.
- Metodología contable y reglas de redondeo.
- Declaración de completitud: se conoce todo el libro o existe una muestra.

Si hay datos parciales, debe reportarse la cobertura y no extrapolar contabilidad como si fuera completa.

## 8. FÓRMULAS DE REFERENCIA

Deben adaptarse al mercado y documentarse:

- P&L realizado por operación: diferencia entre ingreso de venta y costo de adquisición, con multiplicador si aplica, menos costos asignables.
- P&L no realizado: cantidad abierta por diferencia entre precio de marca y costo o valor previo, respetando el contrato.
- Profit Factor: ganancias brutas / pérdidas brutas en valor absoluto.
- Win Rate: operaciones ganadoras / operaciones cerradas.
- Expectancy por operación: `win_rate * ganancia_media_ganadora + loss_rate * pérdida_media_perdedora` (la pérdida se expresa negativa).
- Drawdown: caída desde el máximo histórico de equity hasta el mínimo posterior. No confundir con pérdida de una operación.
- Sharpe: retorno medio excedente sobre tasa libre de riesgo dividido por desviación estándar, con anualización declarada.
- Sortino: retorno medio excedente dividido por desviación de retornos negativos.
- Recovery Factor: ganancia neta / máximo drawdown.

Los ratios no son comparables si cambian frecuencia, muestra, moneda, apalancamiento o método de valoración.

## 9. FLUJO DE TRABAJO

1. Definir alcance, período, moneda, entidades, fuentes y tolerancia.
2. Normalizar columnas, decimales, tipos y fechas; guardar reglas de conversión.
3. Verificar completitud, duplicados, estados y secuencia.
4. Reconstruir posiciones y saldos desde movimientos.
5. Reconciliar contra saldos/políticas informadas.
6. Calcular P&L realizado, no realizado, fees, funding e income.
7. Construir serie de equity y retornos.
8. Calcular métricas con supuestos explícitos.
9. Atribuir el resultado y cuantificar contribuciones.
10. Comparar con benchmark homogéneo.
11. Registrar anomalías como hallazgos con severidad y evidencia.
12. Entregar informe, limitaciones y acciones de remediación.

## 10. SALIDA ESTRUCTURADA

```json
{
  "skill_id": "DRS-13-000",
  "alcance": {"entidad": "...", "periodo": {"desde": "...", "hasta": "..."}, "moneda": "..."},
  "integridad": {"completitud": "alta|media|baja", "faltantes": [], "duplicados": [], "anomalias": []},
  "reconciliacion": {"saldo_inicial": 0, "flujos": 0, "pnl": 0, "saldo_final_reportado": 0, "saldo_final_reconstruido": 0, "diferencia": 0, "tolerancia": 0, "estado": "cuadra|diferencia_material|insuficiente"},
  "desempeno": {"retorno": null, "drawdown_max": null, "volatilidad": null, "sharpe": null, "sortino": null, "profit_factor": null, "win_rate": null, "expectancy": null},
  "atribucion": [],
  "benchmark": {"nombre": "...", "justificacion": "..."},
  "hallazgos": [{"severidad": "info|observacion|material|critico", "descripcion": "...", "evidencia": "..."}],
  "confianza": "alta|media|baja|insuficiente",
  "limitaciones": [],
  "real_execution": false
}
```

## 11. REGLAS DE ORO

1. Lo no reconciliado se declara, no se amortigua.
2. No se inventan fills, precios de cierre, comisiones ni dividendos.
3. No se atribuyen ganancias a habilidad sin comparar contra exposición, mercado, riesgo y costos.
4. No se puede presentar un resultado como causal por observar correlación con una decisión.
5. Los retornos de períodos con flujos externos requieren método adecuado (por ejemplo, TWR o dieta de flujos claramente explicada).
6. En derivados se respeta el multiplicador, margen y moneda de liquidación.
7. Los hallazgos críticos exigen revisión humana antes de cualquier ajuste.
8. Una métrica aislada no decide la calidad de una estrategia.

## 12. RELACIÓN CON OTROS COMPONENTES

- **Memoria/aprendizaje:** provee resultados observados y reconstrucción de P&L para los `resultados` de aprendizaje. No convierte por sí sola esas observaciones en causalidad; la evaluación causal se registra y revisa en `gestionar_aprendizaje`.
- **DRS-04/DRS-05:** pueden aportar posiciones, estrategias y trades; DRS-13-000 audita sus resultados.
- **DRS-14-000:** recibe desempeño e integridad como evidencia para nuevas decisiones.
- **Bot paper:** su estado/feedback puede usarse como insumo, pero debe identificarse como simulación y no como cuenta real.
- **Seguridad:** no maneja claves ni ejecuta operaciones.

## 13. CONTROL DE CALIDAD

- [ ] Período, moneda y entidad definidos.
- [ ] Fuentes y cobertura declaradas.
- [ ] Identidad contable reconciliada o diferencia explicada.
- [ ] Fees, funding y FX incluidos si afectan el resultado.
- [ ] Métricas con definición y período.
- [ ] Benchmark justificado.
- [ ] Atribución separada de causalidad.
- [ ] Hallazgos con severidad y evidencia.
- [ ] Limitaciones y confianza explícitas.
- [ ] real_execution=false.

## 14. PRINCIPIO RECTOR

«Si el resultado no se puede reconstruir desde los movimientos y reconciliar con los saldos, la cifra es una afirmación a verificar, no un hecho contable demostrado».
