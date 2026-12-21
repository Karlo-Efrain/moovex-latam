# Motor de DR-STRANGE — DEFINIDO (Gemini)

**Estado:** motor **definido**. Proveedor: **Gemini** (`gemini-3.5-flash-lite`),
endpoint OpenAI-compatible. Ver `motor/llm.py` y `docs/LLM_PENDIENTE.md`.

## Qué existe

- Estructura completa del cerebro (carpetas, subcarpetas, contratos).
- Registries: fundamentos (14), skills (152), core (12 servicios).
- Guardarraíles: gobernanza, permisos, límites de riesgo, validador.
- **Motor LLM**: `motor/llm.py` (Gemini) + poder `consultar_llm`.
- Servicio `moovex-dr-strange.service` **activo** (:5108).

## Poderes

| Poder | Descripción |
|-------|-------------|
| `listar_fundamentos` | Los 14 fundamentos |
| `estado_fundamento` | Detalle de un fundamento |
| `listar_skills` | Skills (todos o por fundamento) |
| `consultar_llm` | Consulta al motor Gemini (solo análisis) |

## Permisos

`real_execution: false` — el motor analiza y simula; no ejecuta operaciones
financieras reales. La clave `GEMINI_API_KEY` se lee del entorno
(`/etc/moovex-dr-strange.env`, contexto SELinux etc_t), nunca del código.

## Pendiente (no es el motor)

- Integración con fuentes de datos reales.
- Ejecución de skills de los 14 fundamentos.
- Persistencia de memoria financiera.
- Informes automáticos.

## Validador de guardarraíles

```
python3 TESTS/VALIDATION/validar_guardarrailes.py
```
