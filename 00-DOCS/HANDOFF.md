# Handoff — MOOVEX LATAM v3 (23-nov-2026)

## Estado del holding
- O.R.B.I.E. (:5101) — DeepSeek API — parcial (1 skill)
- A.R.I.E.H. (:5102) — Ollama local — completo (2 skills)
- S.A.S.H.A. (:5103) — Gemini `3.5-flash-lite` — completo + proxy (1 skill)
- N.E.O.H. (:5104) — no existe (carpetas sueltas)

## S.A.S.H.A. v0.3.0
- Modelo: Gemini `gemini-3.5-flash-lite` (capa gratuita).
- Proxy de inspección: `lib/inspection_proxy.py` bloquea datos sensibles.
- API key en `/etc/moovex-secrets/sasha.env` (600 root:root).
- Blindaje: `ProtectSystem=strict` + `ReadWritePaths`.
- Tests: 3/3.
- Advertencia: capa gratuita usa prompts para entrenamiento.

## Pendiente
- 2º skill para Sasha.
- N.E.O.H. de verdad.
- O.R.B.I.E. 21 poderes.
- v4.0 completo.

## N.E.O.H. — versión 0.1.0 (23-nov-2026)
- Modelo: Groq `openai/gpt-oss-120b` (capa gratuita).
- Skill: `analyze_text` (resumen, puntos clave, clasificación).
- Proxy de inspección: `lib/inspection_proxy.py` (bloquea datos sensibles).
- API key en `/etc/moovex-secrets/neoh.env` (600 root:root).
- Blindaje: `ProtectSystem=strict` + `ReadWritePaths` (sin `ProtectHome` por `CHDIR`).
- Red: sin `IPAddressDeny=any` (necesita Groq).
- Health: `status: ok`, `skills: ["analyze_text"]`.
- Test: `ok: true` con resumen + puntos clave + clasificación.

### Lección #19 (Groq)
- `llama-3.3-70b-versatile` fue retirado de la capa gratuita el 16-ago-2026.
- Modelo vigente para capa gratuita: `openai/gpt-oss-120b` o `openai/gpt-oss-20b`.
- Groq bloquea `Python-urllib` (403 Forbidden). Solución: añadir `User-Agent` de navegador.
