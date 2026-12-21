# LLM de DR-STRANGE — pendiente de activar

**Estado:** la clave de Gemini está guardada en `.env` (600, fuera de git),
pero **no hay configuración LLM activa** porque el motor está pendiente de
definición (`docs/MOTOR_PENDIENTE.md`).

## Datos

| Campo | Valor |
|-------|-------|
| Proveedor previsto | Gemini |
| Modelo verificado | `gemini-3.5-flash-lite` |
| Endpoint OpenAI-compatible | `https://generativelanguage.googleapis.com/v1beta/openai` |
| Variable de entorno | `GEMINI_API_KEY` (en `.env`, no versionado) |
| Estado de la clave | activa (verificada: HTTP 200, responde) |

## Modelos que responden con esta clave

- `gemini-3.5-flash-lite` ✅ (recomendado)
- `gemini-3.1-flash-lite` ✅
- `gemini-3.5-flash` (satura en horas pico → 503)
- `gemini-2.5-*` / `gemini-2.0-*` → 404 retirados para cuentas nuevas

## Cuándo se activa

Cuando se defina el motor de DR-STRANGE. Hasta entonces:
- `moovex-dr-strange.service` detenido y deshabilitado
- solo poderes de consulta habilitados (`listar_fundamentos`,
  `estado_fundamento`, `listar_skills`)
- `real_execution: false`

## Nota

Gemini **no** está en la cadena LLM de Einstein ni de Newton. La clave es
exclusiva de DR-STRANGE.
