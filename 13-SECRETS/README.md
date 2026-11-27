# 13-SECRETS — Gestión de claves

## Propósito
Centralizar claves API (DeepSeek, Groq, Gemini) y la clave `age` de backups.

## Reglas
- NUNCA commitear claves reales.
- Las claves viven en `.env` (no versionado) o en un vault.
- La clave `age` de backups debe estar FUERA del servidor (USB / gestor de passwords).

## Archivos previstos
- `.env.example` — plantilla sin valores reales.
- `.gitignore` — excluye `.env`, `*.key`, `*.age`.

## Estado
- [ ] .env.example
- [ ] .gitignore
- [ ] Verificar clave age fuera del servidor
