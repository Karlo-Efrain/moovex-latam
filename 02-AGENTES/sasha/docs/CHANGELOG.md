# Changelog — S.A.S.H.A.

## [0.2.0] — 2026-11-22
### Cambiado
- Modelo: de Ollama local (qwen2.5:3b) a Gemini `gemini-3.5-flash-lite` (capa gratuita).
- `config.yaml`: ahora usa `models.gemini` con `gemini-3.5-flash-lite`.
- `skills/general_assistant.py`: llama a Gemini con `system_instruction` + `contents`.
- Servicio systemd: eliminado `ProtectHome=yes` (rompía `WorkingDirectory`) y `IPAddressDeny=any` (necesita salir a Google).
- API key en `/etc/moovex-secrets/sasha.env` (600 root:root).

### Mantenido
- `ProtectSystem=strict`, `ReadWritePaths=.../sasha`.
- `NoNewPrivileges=yes`, `ProtectKernelTunables=yes`, etc.
- Tests 3/3 (health, envelope válido, envelope inválido).

### Advertencia
- Gemini capa gratuita: Google usa los prompts para entrenar modelos.
- No procesar datos internos sensibles con Sasha en capa gratuita.

## [0.1.0] — 2026-11-22
### Añadido
- Estructura base del agente (14 carpetas).
- Paquetes `__init__.py` en raíz, `skills/` y `brain/`.
- `config.yaml` (puerto :5103, Ollama qwen2.5:3b).
- `brain/models.py` + `brain/prompts.py`.
- `skills/general_assistant.py` (skill funcional con Ollama).
- `sasha.py` (backend HTTP :5103 con /health, /config, /task).
- Servicio systemd `moovex-sasha.service` (enabled + active).
- Blindaje systemd: ProtectSystem=strict, ProtectHome=yes, ReadWritePaths, IPAddressDeny=any.
- Test de integración `11-TESTS/test_sasha_integration.py` (3/3 pasan).
- Documentación: README, CHANGELOG, REGLAS_SASHA, HANDOFF.
