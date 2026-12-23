# Guardarraíles de DR-STRANGE

Los guardarraíles son **duros y verificables**. No son sugerencias.

## G1 — Gobernanza

| Regla | Verificación |
|-------|--------------|
| Einstein es la autoridad superior | `GOVERNANCE.json → autoridad_superior == "einstein"` |
| DR-STRANGE no asume gobernanza central | `no_puede` incluye "asumir la gobernanza central" |
| No ejecuta operaciones reales sin autorización | `real_execution: false` en todos los skills |
| No modifica permisos ni límites de Einstein | `puede_modificarlos_dr_strange == false` |

## G2 — Permisos

Por defecto, todo skill: `analysis: true`, `simulation: true`,
`real_execution: false`, `network_write: false`, `credential_access: false`.
Solo Einstein puede escalar.

## G3 — Seguridad

- Las credenciales viven en `/etc/moovex-dr-strange.env` (no en el cerebro).
- La memoria financiera no almacena contraseñas ni claves privadas.
- Cada acción se registra en `logs/`.

## G4 — Evidencia

Toda salida de un skill declara:
- fuentes utilizadas
- nivel de confianza
- limitaciones
- datos faltantes (si los hay)

## G5 — Motor

El motor está **operativo**: Gemini (`gemini-3.5-flash-lite`) con fallback a OpenAI y Groq (`docs/LLM.md`). Ejecuta análisis/simulación; nunca operaciones financieras reales.

## Validador automático

```
python3 TESTS/VALIDATION/validar_guardarrailes.py
```
Devuelve 0 si los 5 guardarraíles se cumplen; 1 y detalle si no.
