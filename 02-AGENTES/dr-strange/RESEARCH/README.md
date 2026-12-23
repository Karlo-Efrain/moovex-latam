# RESEARCH — Cuaderno de investigación de DR-STRANGE

Esta carpeta conserva hipótesis, fuentes y validaciones que **no forman parte del catálogo de skills activas**. Está separada de `FOUNDATIONS/` para que una idea, una captura o un pronóstico no pase automáticamente al comportamiento del cerebro.

## Regla principal

Una hipótesis guardada aquí:

- No es una skill.
- No es una regla operativa.
- No se envía al bot algorítmico.
- No se usa para asignar capital.
- No se presenta como hecho ni como probabilidad calibrada.

Solo puede promoverse a observación validada si existe:

1. Fuente y autoría identificables.
2. Metodología reproducible.
3. Datos con fecha, versión y cobertura.
4. Validación fuera de muestra.
5. Métricas y calibración.
6. Revisión de riesgo.
7. Aprobación explícita de MOOVEX LATAM.

## Estados

| Estado | Significado |
|---|---|
| `proposed` | Idea registrada; todavía no verificada |
| `in_validation` | Se está contrastando con datos y métodos definidos |
| `partially_refuted` | Algunas afirmaciones fallan o tienen timing contradictorio |
| `refuted` | La evidencia contradice el núcleo de la hipótesis |
| `validated_research` | Pasa pruebas fuera de muestra; sigue siendo hipótesis de investigación |
| `promoted_rule` | Aprobada formalmente como regla versionada de estrategia |
| `expired` | Su horizonte o condiciones ya no son válidos |
| `archived` | Se conserva solo como caso de estudio |

`validated_research` no equivale automáticamente a `promoted_rule`. La promoción requiere un documento de estrategia aparte, versión, parámetros, límites y aprobación.

## Estructura

```
RESEARCH/
  README.md
  CYCLE_HYPOTHESES/
    DRS-01-007_GLOBAL_MARKET_INTELLIGENCE_AND_CYCLE_ANALYTICS/
      H-BTC-CICLO-2025-2028-001/
        README.md
        hypothesis.json
        evidence/
          binance_daily_validation_2026-12-23.json
        source/
          original.png
  SESSION_HYPOTHESES/
    DRS-01-005_MARKET_SESSION_ANALYZER/
      H-BTC-VENTANAS-HORARIAS-001/
        README.md
        hypothesis.json
        evidence/
          binance_hourly_validation_2023-2026.json
        source/
          manual_original.txt
```

Los análisis técnicos derivados conservan su clasificación propia: no todo el material de una hipótesis de ciclo está validado ni todo está refutado.

## Registro inicial

| ID | Fundamento responsable | Estado | Uso operativo |
|---|---|---|---|
| `H-BTC-CICLO-2025-2028-001` | DRS-01-007 | `partially_refuted` | Prohibido |
| `H-BTC-VENTANAS-HORARIAS-001` | DRS-01-005 | `in_validation` | Solo investigación y filtros candidatos |

## Destino de cada tipo de contenido

- **Ciclos de mercado e históricos:** DRS-01-007, como anexo de investigación.
- **Fundamentos técnicos (RSI, MACD, Bollinger):** DRS-09-000 y DRS-09-013, solo tras normalización y validación.
- **Validación estadística:** DRS-10-000 y laboratorio de backtesting.
- **Escenarios extremos:** DRS-07-015, únicamente como escenario hipotético estructurado.
- **Decisión de cartera o trading real:** DRS-04-011 / DRS-05-014, solo si existe una regla promovida, versionada y aprobada.

DR-STRANGE puede consultar esta carpeta mediante el poder de solo lectura `consultar_investigacion`, disponible por `/invocar` y como tool-calling automático en `/objetivo`, `/task` y `ejecutar_skill`. La respuesta siempre se etiqueta como hipótesis y el poder no modifica la carpeta ni promueve reglas. El tool-calling está gobernado por una allowlist de nueve herramientas de solo lectura.
