# ARIEH — Independencia de ORBIE

> Auditoría 2026-12-11. Documenta que ARIEH tiene sus propios helpers
> y NO está acoplado a ORBIE.

## Estado: independiente

ARIEH no importa nada de `02-AGENTES/orbie/`. Verificado con:

    grep -rn "orbie/" 02-AGENTES/arieh --include="*.py" | grep -v venv
    # Resultado: vacío

## Lo que ARIEH SÍ tiene (propio)

| Componente | Ubicación | Notas |
|---|---|---|
| `_ok` y `_error` | `arieh/poderes/powers.py:22-26` | Copia local, no importada de ORBIE |
| `powers` (módulo) | `arieh/poderes/powers.py` | Propio, no el de ORBIE |
| `llm_impl` | `04-COMPARTIDO/lib/llm_impl.py` | Compartido con ORBIE pero autocontenido (sin acoplamiento) |

## Lo que ARIEH NO hace (verificado)

- ❌ No hace `from powers import _ok, _error` (esa era una suposición incorrecta).
- ❌ No importa de `02-AGENTES/orbie/`.
- ❌ No depende de `powers_legacy.py` (archivado en `backups/monthly/powers-legacy-20261211/`).

## Por qué se creía que había acoplamiento

El diagnóstico del 2026-12-11 decía "Otros skills de ARIEH que hacen
'from powers import _ok, _error' siguen acoplados a ORBIE". La auditoría
del mismo día demostró que era una suposición, no un hecho verificado.

Los skills de ARIEH usan `exist_ok=True` (parámetro de `os.makedirs`)
y `last_error` (variable local), no las funciones `_ok`/`_error` de ORBIE.

## Conclusión

ARIEH es independiente de ORBIE a nivel de código. La regla de
independencia del manifiesto v2 se cumple:

> Si un cerebro se cae, los demás no se ven afectados.
