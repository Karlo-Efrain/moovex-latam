# Protocolo MOOVNET ↔ Agentes

Fecha: 2026-11-12
Estado: Documentación (Prioridad 1.2). Implementación pendiente.
Aplica a: MOOVNET (:5100) y los 4 agentes (O.R.B.I.E. :5101, A.R.I.E.H. :5102, S.A.S.H.A. :5103, N.E.O.H. :5104) + NEXUS (:5105).

---

## 1. Transporte

- HTTP/1.1 sobre `127.0.0.1` (loopback). Sin TLS en Fase 1 (todo local); TLS solo si se expone fuera.
- JSON UTF-8 en `Content-Type: application/json`.
- Timeout por petición: 30 s. Reintentos: 0 (el Failure Handler decide).

## 2. Sobre (envelope) común

Toda petición y respuesta usa este sobre:

```json
{
  "id": "uuid-v4",
  "ts": "2026-11-12T08:00:00-06:00",
  "from": "moovnet",
  "to": "orbie",
  "type": "task.request",
  "payload": {},
  "signature": null
}
```

Campos:
- `id`: UUID v4 único por mensaje.
- `ts`: ISO-8601 con zona.
- `from`/`to`: `moovnet`, `orbie`, `arieh`, `sasha`, `neoh`, `nexus`.
- `type`: ver sección 3.
- `payload`: específico del tipo.
- `signature`: reservado para Fase 2 (HMAC con clave compartida).

## 3. Tipos de mensaje

| type | Dirección | Payload | Respuesta |
|---|---|---|---|
| `task.request` | MOOVNET → agente | `{task_id, skill, input, constraints}` | `task.result` o `task.error` |
| `task.result` | agente → MOOVNET | `{task_id, output, metrics}` | — |
| `task.error` | agente → MOOVNET | `{task_id, code, message}` | — |
| `health.ping` | MOOVNET → agente | `{}` | `health.pong` |
| `health.pong` | agente → MOOVNET | `{status, model, uptime_s}` | — |
| `audit.event` | cualquiera → MOOVNET | `{event, detail}` | `audit.ack` |

## 4. Endpoints por agente

Cada agente expone:

- `POST /task` — recibe `task.request`, devuelve `task.result` o `task.error`.
- `GET /health` — devuelve `health.pong` (sin payload).
- `GET /metrics` — métricas Prometheus-lite (texto plano).

MOOVNET expone:

- `POST /task` — punto de entrada único (Task Router).
- `GET /health` — salud del coordinador.
- `GET /audit` — últimas N entradas del Audit Log.
- `GET /metrics` — métricas agregadas.

## 5. Flujo de una tarea

1. Cliente externo → NEXUS (:5105) valida.
2. NEXUS → MOOVNET `POST /task` con `task.request`.
3. Task Router elige agente según `skill` y salud (`health.ping` previo).
4. MOOVNET → agente `POST /task` con el sobre.
5. Agente procesa y responde `task.result` o `task.error`.
6. Quality Gate valida el `task.result` (esquema + reglas de negocio).
7. Si OK: Audit Log registra y MOOVNET responde al cliente.
8. Si falla: Failure Handler decide reintento / fallback / escalado.

## 6. Códigos de error

| code | Significado |
|---|---|
| `E_BAD_REQUEST` | Payload inválido (esquema). |
| `E_UNAUTHORIZED` | Firma o credencial inválida. |
| `E_TIMEOUT` | Agente no respondió en 30 s. |
| `E_AGENT_DOWN` | Agente no responde `health.ping`. |
| `E_QUALITY_GATE` | Resultado rechazado por Quality Gate. |
| `E_RATE_LIMIT` | Límite del proveedor de modelo alcanzado. |
| `E_INTERNAL` | Error no clasificado. |

## 7. Fallback

Si el agente primario falla:
1. Reintento 1 vez (mismo agente).
2. Si falla: fallback a Ollama local (`qwen3.5:9b`).
3. Si falla: `task.error` a MOOVNET con `E_AGENT_DOWN`.

Regla de oro: "El coordinador paga, los agentes pueden ser gratis."

## 8. Audit Log (formato mínimo)

Cada entrada:

```json
{
  "ts": "2026-11-12T08:00:00-06:00",
  "id": "uuid-v4",
  "from": "moovnet",
  "to": "orbie",
  "type": "task.request",
  "status": "ok",
  "latency_ms": 812,
  "detail": null
}
```

Retención: 30 días en caliente (`06-LOGS/audit/`), rotación diaria, comprimido `.gz`.

