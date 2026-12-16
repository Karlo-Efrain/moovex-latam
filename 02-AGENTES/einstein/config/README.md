# config/

Sub-configs estructuradas.
- lsp.yaml           — servidores LSP
- models.yaml        — modelos LLM y parámetros
- limits.yaml        — límites (tokens, iter, costo)
- integraciones.yaml — env vars para servicios externos

config.yaml en la raíz es el principal; config/ tiene sub-configs referenciadas.
