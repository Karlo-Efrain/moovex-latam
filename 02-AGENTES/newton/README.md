# Newton — cerebro orquestador

Cerebro orquestador de MOOVEX LATAM: descubre los cerebros vivos, planifica y delega.

## Arranque

```
cd /home/opc/moovex-latam-v3/02-AGENTES/newton
python3 main.py
# Newton :5107 escuchando en 127.0.0.1
```

Servicio systemd: `moovex-newton.service`

## Probar

```
# /health NO requiere token
curl http://127.0.0.1:5107/health

# El resto requiere token si NEWTON_TOKEN esta configurado:
# export NEWTON_TOKEN=<token>   (esta en /etc/moovex-newton.env)
curl -H "X-Newton-Token: $NEWTON_TOKEN" http://127.0.0.1:5107/cerebros
curl -X POST http://127.0.0.1:5107/orden \
  -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{"objetivo":"hola","tareas":[{"cerebro":"einstein","payload":{"objetivo":"hola"}}]}'
```

## Newton Premium 0.3.0

El cerebro orquestador evolucionó de base v0.1 a una capa premium verificable:

- **20 poderes**, incluyendo `centro_mando` y `buscar_cerebro`.
- **Cadena LLM con costo controlado:** Gemini gratuito → Groq gratuito → OpenAI pago; DeepSeek solo si se activa explícitamente.
- **Diagnóstico de errores por ventana:** `GET /diagnostico/errores?horas=24`.
- **Centro de mando:** `GET /centro-mando`.
- **Buscador determinista de cerebro por capacidad:** `GET /buscar-cerebro?q=root%20cause%20investigation`.
- **Descubrimiento completo:** 4 cerebros disponibles y 34 skills de DR-STRANGE visibles (antes 0).
- **Tests herméticos:** 107 pruebas; ya no escriben logs/cachés en producción.
- **CI:** `Sherlock Validation` y `Newton Premium Validation` separados.

Detalles y límites en `docs/PREMIUM_0.2.0.md`.

### 0.3.0 — costos, trazabilidad y delegación real

- `GET /costos`: ledger diario con tokens, costo facturable vs referencia de lista y límite USD.
- `X-Request-ID`: aceptado/generado; se devuelve, se guarda en logs y se reenvía al delegar.
- Presupuesto diario (`NEWTON_COST_DAILY_USD`, default 10): bloquea respaldo OpenAI si se agota.
- Delegación real a Sherlock verificada con `brain_audit_engine`, pasando función y evidencia.
- **110 pruebas**. Detalles en `docs/MADUREZ_0.3.0.md`.

### 0.4.0 — 5 skills avanzadas deterministas y persistencia de objetivo

- **25 poderes**, **11 skills**, **115 pruebas**.
- Nuevas skills deterministas (sin LLM): `evaluar_plan`, `optimizar_ruta_critica`,
  `recomendar_ruta`, `recuperar_workflow`, `diagnosticar_errores`.
- `evaluar_plan` detectó un bug real: los workflows antiguos guardaban objetivo vacío.
  `orchestrate` ya inyecta el objetivo y `workflow_management` puede reparar solo
  objetivos vacíos; no sobrescribe objetivos existentes.
- `docs/PREMIUM_0.4.0.md` y las 5 fichas nuevas en `skills/`.

## Credenciales (M-06)

- `NEWTON_TOKEN` es propio de Newton y vive en `/etc/moovex-newton.env`.
- `MOOVEX_AGENTS_TOKEN` fue rotado y solo lo comparten Newton y MOOVNET (bus/worker)
  para llamadas al API de Newton; ya no está en `/etc/moovex-einstein.env`.
- Einstein no usa autenticación entrante y ya no recibe esas credenciales.
- Los archivos son `root:opc 640`; nunca se imprimen valores.
