# VALIDATION

Pruebas y validadores de DR-STRANGE.

## Guardarraíles

`/usr/bin/python3 TESTS/VALIDATION/validar_guardarrailes.py`

Comprueba los 14 fundamentos, las 34 skills activas, los registries y los dispositivos de seguridad. Salida esperada: `GUARDARRAILES OK`.

## Smoke test de conectores públicos

`smoke_conectores.py` ejerce los 14 conectores con parámetros de ejemplo y comprueba el sobre de respuesta y claves mínimas:

```bash
cd /home/opc/moovex-latam-v3/02-AGENTES/dr-strange
/usr/bin/python3 TESTS/VALIDATION/smoke_conectores.py --json-out /tmp/smoke-conectores.json
# Falla también ante advertencias externas transitorias:
/usr/bin/python3 TESTS/VALIDATION/smoke_conectores.py --strict
# Solo un conector:
/usr/bin/python3 TESTS/VALIDATION/smoke_conectores.py --only datos_binance
```

Clasificación:

- `passed`: respuesta OK y contrato mínimo completo.
- `warning`: error externo transitorio (`E_RATE_LIMIT`, `E_NETWORK`, `E_TIMEOUT`, `E_EMPTY`).
- `failed`: error de contrato, `E_INTERNAL`, `E_HTTP` u otra regresión.

En CI corre el workflow `.github/workflows/connectors-smoke.yml` en cambios de conectores y semanalmente (lunes 15:17 UTC). El reporte JSON se publica como artefacto `connector-smoke-report`.

## Tests unitarios

```bash
/usr/bin/python3 -m pytest -q TESTS/VALIDATION
```

## CI de validación

`.github/workflows/dr-strange-tests.yml` corre en GitHub Actions para push/PR que toquen DR-STRANGE y por `workflow_dispatch`.
Ejecuta en el runner self-hosted Linux ARM64:

```bash
python3 -m pytest -q TESTS/VALIDATION
python3 TESTS/VALIDATION/validar_guardarrailes.py
python3 -m pytest -q TESTS/VALIDATION/test_new_skills_execution.py
python3 -m pytest -q TESTS/VALIDATION/test_api_endpoints.py
```

La suite completa cubre unidad, contrato, memoria, aprendizaje, costos, ejecución de las tres skills nuevas y API HTTP (`/objetivo`, `/presupuesto`, `/metrics`).

## Reglas

- `real_execution: false` por defecto.
- Toda salida declara fuentes, confianza y limitaciones.
- No se almacenan credenciales ni claves privadas aquí.
- La auditoría real está en `logs/poderes.jsonl`, `logs/llm.jsonl` y el journal del servicio.
