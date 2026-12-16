# MODELOS DE MOOVNET

## Principio de oro

**"El coordinador paga, los agentes pueden ser gratis."**

- MOOVNET (el que decide, enruta, valida y audita) usa API estable y barata.
- Los agentes (los que ejecutan tareas puntuales) pueden usar free tiers.
- Si un agente free falla, MOOVNET lo detecta y reasigna.

## Componentes y modelos

| Componente | Modelo | Costo | Por que |
|---|---|---|---|
| MOOVNET Bus | deepseek-flash (API) | ~$1.35/mes off-peak | Estabilidad y concurrencia |
| MOOVNET Task Router | deepseek-flash (API) | incluido | Clasificacion rapida |
| MOOVNET Quality Gate | deepseek-flash (API) | incluido | Validacion de respuestas |
| MOOVNET Audit Log | No usa modelo | $0 | Solo registra |
| MOOVNET Failure Handler | No usa modelo | $0 | Solo reintenta |
| O.R.B.I.E. (agente 1) | deepseek-flash (API) | incluido | El Roadmap dice DeepSeek |
| A.R.I.E.H. (agente 2) | Gemini 3.8 Flash (free) | $0 | Free tier de Google |
| S.A.S.H.A. (agente 3) | Claude (free limitado) o local | $0 | Free tier limitado |
| N.E.O.H. (agente 4) | Gemini 3.5 Flash-Lite (free) | $0 | Free tier de Google |
| Fallback de cualquier agente | Ollama local (qwen3.5:9b) | $0 | Sin limites, datos privados |

## Precios de DeepSeek Flash

| Concepto | Precio off-peak | Precio pico |
|---|---|---|
| Entrada (cache miss) | $0.15 / 1M tokens | $0.30 / 1M |
| Salida | $0.60 / 1M tokens | $1.20 / 1M |

**Horas pico:** 01:00-04:00 y 06:00-10:00 UTC (lunes a viernes).
**Fuera de pico:** todo lo demas (mitad de precio).

## Costo estimado para MOOVNET

| Volumen mensual | Costo off-peak |
|---|---|
| 5M entrada + 1M salida | ~$1.35 USD |
| 50M entrada + 10M salida | ~$13.50 USD |
| 500M entrada + 100M salida | ~$135 USD |

## Regla de oro: programar en off-peak

Los trabajos por lotes (auditorias, backups, informes) deben ejecutarse fuera de las horas pico para pagar la mitad.

## Lo que NO se debe hacer

| Error | Por que |
|---|---|
| Usar OpenRouter free para MOOVNET | Rate limits de 50-200 req/dia. Solo prototipos |
| Confiar en credito de prueba de DeepSeek | No publica free tier. No garantizado |
| Usar deepseek-v4-pro para todo | ~3x mas caro que Flash. Solo para razonamiento complejo |

## Configuracion del harness dsh

El harness dsh usa el perfil moovnet en 127.0.0.1:3080.
La API key de DeepSeek esta en /home/opc/moovex-latam/.env.

Pendiente: añadir la API key al servicio systemd dsh-moovnet.service
y configurar el proveedor DeepSeek en la interfaz web de dsh.
