# Reglas vigentes — S.A.S.H.A.

## Identidad
- Nombre: S.A.S.H.A.
- Versión: 0.3.0
- Puerto: :5103
- Modelo: Gemini `gemini-3.5-flash-lite` (capa gratuita)
- Rol: agente operativo general de MOOVEX LATAM v3

## Reglas
1. Sasha usa Gemini (`gemini-3.5-flash-lite`, capa gratuita).
2. **Proxy de inspección**: antes de enviar un prompt a Gemini, `lib/inspection_proxy.py` revisa el texto. Si detecta datos sensibles (emails internos, tarjetas, palabras como "confidencial", "cliente", "factura"), **bloquea la llamada** y devuelve error.
3. Sasha solo escribe en /home/opc/moovex-latam-v3/02-AGENTES/sasha/.
4. Sasha no escala privilegios (NoNewPrivileges=yes).
5. La API key de Gemini vive en /etc/moovex-secrets/sasha.env (600 root:root).
6. **Advertencia**: la capa gratuita de Gemini usa los prompts para entrenar modelos de Google. Incluso con el proxy, no procesar datos internos sensibles.
7. Revisar periódicamente los logs de Sasha para auditar qué prompts recibió.

## Skills
- `general_assistant` — responde prompts con Gemini (con proxy de inspección).

## Contrato MOOVNET
- Acepta envelope con 5 campos: id, from, to, ts, type.
- Actores válidos: moovnet, orbie, arieh, sasha, neoh, nexus.
- `to` debe ser `sasha` (rechaza envelopes destinados a otros).
- `from` puede ser cualquiera de los actores válidos, incluido `arieh` (A.R.I.E.H.).
