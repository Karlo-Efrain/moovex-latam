# N.E.O.H. — Documentación

Agente analista de MOOVEX LATAM v3. Modelo: Groq `openai/gpt-oss-120b`.

## Rol
Resumir, extraer puntos clave, clasificar y detectar temas.

## Skills
- `analyze_text` — analiza un texto y devuelve resumen + puntos clave + clasificación.

## Puerto
:5104

## Seguridad
- Proxy de inspección: bloquea datos sensibles antes de Groq.
- Blindaje systemd: `ProtectSystem=strict` + `ReadWritePaths`.
- API key en `/etc/moovex-secrets/neoh.env` (600 root:root).
