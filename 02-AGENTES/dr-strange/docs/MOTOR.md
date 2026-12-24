# Motor de DR-STRANGE — OPERATIVO (Gemini)

**Estado:** motor **operativo**. Proveedor: **Gemini** (`gemini-3.5-flash-lite`),
endpoint OpenAI-compatible. Ver `motor/llm.py` y `docs/LLM.md`.

## Qué existe

- Estructura completa del cerebro (carpetas, subcarpetas, contratos).
- Registries: fundamentos (14), skills activas (36), core (12 servicios OPERATIVO_V1).
- Guardarraíles: gobernanza, permisos, límites de riesgo, validador.
- **Motor LLM**: `motor/llm.py` (Gemini) + poder `consultar_llm`.
- Servicio `moovex-dr-strange.service` **activo** (:5108).

## Poderes

| Poder | Descripción |
|-------|-------------|
| `listar_fundamentos` | Los 14 fundamentos |
| `estado_fundamento` | Detalle de un fundamento |
| `listar_skills` | Skills (todos o por fundamento) |
| `consultar_investigacion` | Lee el cuaderno `RESEARCH` en modo solo lectura: hipótesis, estado, evidencia y restricciones |
| `consultar_memoria` | Lee el registro de decisiones v1: última consulta, tokens, herramientas y snapshots del bot paper |
| `gestionar_aprendizaje` | Registra resultados, evaluación causal y lecciones con revisión obligatoria; no modifica skills ni bot |
| `consultar_llm` | Consulta al motor Gemini (solo análisis) |
| `ejecutar_skill` | Ejecuta las 36 skills activas con especificación completa |
| `datos_*` (14) | Conectores públicos de datos de mercado |

## Permisos

`real_execution: false` — el motor analiza y simula; no ejecuta operaciones
financieras reales. La clave `GEMINI_API_KEY` se lee del entorno
(`/etc/moovex-dr-strange.env`, contexto SELinux etc_t), nunca del código.

## Pendiente (no es el motor)

- Persistencia de memoria financiera.
- Informes automáticos.
- Servicios transversales planificados (andamiaje archivado).

Los conectores de datos y la ejecución de skills ya están implementados.

## Validador de guardarraíles

```
python3 TESTS/VALIDATION/validar_guardarrailes.py
```


**A-02 determinismo:** contiene 2 skills deterministas nuevas, `DRS-10-001 deterministic_financial_metrics` y `DRS-10-002 deterministic_position_sizing`, que se ejecutan en Python puro sin LLM ni red. Siguen sin ejecución real.
