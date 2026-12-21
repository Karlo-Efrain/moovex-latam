# LLM de DR-STRANGE — cadena con fallback (ACTIVO)

**Estado:** activo. Primario **Gemini** (`gemini-3.5-flash-lite`) con **fallback**
a OpenAI → DeepSeek → Groq si Gemini falla (401/429/5xx/timeout).

## Cadena (orden de prioridad)

| # | Proveedor | Modelo | Env |
|---|-----------|--------|-----|
| 1 | gemini | gemini-3.5-flash-lite | GEMINI_API_KEY |
| 2 | openai | gpt-6-luna | OPENAI_API_KEY |
| 3 | deepseek | deepseek-flash | DEEPSEEK_API_KEY |
| 4 | groq | openai/gpt-oss-120b | GROQ_API_KEY |

`fallback_usado: true` indica que respondió un proveedor no primario.
Reintenta 429/5xx/timeout (1 intento por proveedor).

## Datos

| Campo | Valor |
|-------|-------|
| Proveedor | Gemini |
| Modelo | `gemini-3.5-flash-lite` |
| Endpoint | `https://generativelanguage.googleapis.com/v1beta/openai` (OpenAI-compatible) |
| Variable | `GEMINI_API_KEY` |
| Archivo del servicio | `/etc/moovex-dr-strange.env` (root:opc, 640, SELinux etc_t) |
| Cliente | `motor/llm.py` |
| Poder | `consultar_llm` |
| Permisos | analysis/simulation; `real_execution: false` |

## Modelos que responden con esta clave

- `gemini-3.5-flash-lite` ✅ (elegido)
- `gemini-3.1-flash-lite` ✅
- `gemini-3.5-flash` (satura en horas pico → 503)
- `gemini-2.5-*` / `gemini-2.0-*` → 404 retirados para cuentas nuevas

## Verificación

```
curl -s -X POST localhost:5108/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"consultar_llm","args":{"pregunta":"responde solo: activo"}}'
```

## Nota

Gemini **no** está en la cadena LLM de Einstein ni de Newton: la clave es
exclusiva de DR-STRANGE.
