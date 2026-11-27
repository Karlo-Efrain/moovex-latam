# Handoff — S.A.S.H.A. (Sesión 22-nov-2026)

## Estado: ✅ COMPLETO Y BLINDADO

## Identidad
- Nombre: S.A.S.H.A.
- Versión: 0.1.0
- Puerto: :5103
- Modelo: Ollama local qwen2.5:3b
- Rol: agente operativo general (responder, resumir, clasificar)

## Estructura (14 carpetas)
- brain/          → models.py + prompts.py (contenido)
- skills/         → general_assistant.py (contenido)
- docs/           → README, CHANGELOG, REGLAS, HANDOFF (contenido)
- data/           → vacía (persistencia futura)
- prompts/        → vacía
- lib/            → vacía
- models/         → vacía
- backups/        → vacía
- basurero/       → vacía
- handoff/        → vacía
- plugins/        → vacía
- tests/          → vacía
- __pycache__/    → generada
- __init__.py     → raíz

## Servicio systemd
- Archivo: /etc/systemd/system/moovex-sasha.service
- Estado: enabled + active (running)
- Blindaje:
  - ProtectSystem=strict
  - ProtectHome=yes
  - ReadWritePaths=/home/opc/moovex-latam-v3/02-AGENTES/sasha
  - PrivateTmp=yes
  - NoNewPrivileges=yes
  - IPAddressAllow=localhost
  - IPAddressDeny=any

## Seguridad
- Solo escribe en su propia carpeta.
- No ve /home (ni claves SSH, ni otras carpetas).
- No puede conectarse a internet (solo a 127.0.0.1 para Ollama).
- No puede escalar privilegios.

## Tests
- Archivo: /home/opc/moovex-latam-v3/11-TESTS/test_sasha_integration.py
- Resultado: ✅ 3/3 tests pasaron
  - test_health → status ok + skill general_assistant
  - test_envelope_valido → ok: true + answer
  - test_envelope_actor_invalido → ok: false + error

## Pendiente (no crítico)
- 2º skill (summarizer, classifier, etc.)
- Memoria persistente en data/
- Logging estructurado (JSON a 06-LOGS/)
- Rate limiting por actor

## Lecciones aplicadas
- #1 SELinux (203/EXEC) → no aplicó, arrancó bien
- #2 daemon-reload → aplicado
- #4 no nano (backends) → aplicado (tee + heredoc)
- #16 urllib HTTPError → test corregido para leer body en 4xx/5xx
- #17 verificar números de carpeta antes de crear → pendiente de aplicar en el holding
