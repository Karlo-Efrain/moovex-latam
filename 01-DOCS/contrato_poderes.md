# Contrato de Poderes Compartidos — MOOVEX LATAM v3

Propósito: fijar la firma exacta y la forma de `data` de los poderes que existen
en más de un cerebro, para que las 4 copias no diverjan. Cualquier cerebro que
implemente un poder compartido DEBE respetar este contrato. Si necesita
extenderlo, lo añade como campo opcional y lo documenta aquí.

Versión: 1.1 — 2026-11-26 (corregido tras ejecución real en orbie)
Poderes cubiertos: 1 (salud_cerebros), 3 (memoria), 8 (inspeccionar)

---

## Convención general

Firma: `def poder_<nombre>(params: dict) -> dict`

Devuelve SIEMPRE:
    {
      "status": "ok" | "error",
      "poder":  "<nombre del poder>",   # p.ej. "poder_memoria"
      "data":   {...},                  # solo si status == "ok"
      "error":  {"code": "E_...", "message": "..."}   # solo si status == "error"
    }

Reglas:
- No lanzar excepciones hacia el bus: capturar y devolver status="error".
- Errores usan códigos: E_BAD_REQUEST, E_FORBIDDEN, E_NOT_FOUND, E_INTERNAL.
- Logging: `logger = logutil.get_logger("<cerebro>"); logger.info(...)`.
  NO existe `logutil.info()` ni `logutil.warning()` (lección #38).

---

## Poder 1 — poder_salud_cerebros

Implementado en: orbie, neoh.
Firma: `poder_salud_cerebros(params: dict) -> dict`
Params: {} (sin parámetros; ignora extras).

data (status == "ok"):
    {
      "servicios": { "moovex-orbie": "active", ... },  # nombre -> estado
      "vivos": <int>,
      "total": <int>,
      "todos_ok": <bool>
    }

Errores: E_INTERNAL si systemctl no responde.

---

## Poder 3 — poder_memoria

Implementado en: orbie, arieh, sasha, neoh.
Firma: `poder_memoria(params: dict) -> dict`

Params:
    accion: "guardar" | "consultar"      (obligatorio)
    # guardar:
    texto: str                            (obligatorio; OJO: "texto", NO "contenido")
    # consultar:
    query: str                            (obligatorio)
    limite: int                           (opcional, default 5)

data — accion="guardar" (status=="ok"):
    {
      "id":       "<uuid>",   # id del registro
      "chunk_id": "<uuid>"    # id del chunk (pgvector)
    }

data — accion="consultar" (status=="ok"):
    {
      "query": "<str>",
      "resultados": [
        { "content": "<str>", "similitud": <float> }   # 0..1
      ]
    }

Errores:
    E_BAD_REQUEST si accion no es "guardar"/"consultar" o faltan params.
    E_INTERNAL si falla Postgres (p.ej. fe_sendauth sin PGPASSWORD).

Notas: requiere pgvector + 5 vars PG en el EnvironmentFile del service.
Verificar con el python EXACTO del ExecStart (lección #47).

---

## Poder 8 — poder_inspeccionar

Implementado en: orbie, arieh.
Firma: `poder_inspeccionar(params: dict) -> dict`

Params:
    texto: str        (obligatorio; OJO: "texto", NO "ruta")

data (status=="ok"):
    {
      "pii":       [ "<coincidencia>", ... ],   # lista
      "kpis":      [ "<coincidencia>", ... ],
      "api_keys":  [ "<prefijo...>", ... ],      # solo prefijo, nunca el secreto completo
      "local_only": true
    }

Errores:
    E_BAD_REQUEST si falta "texto".

Notas: regex de secretos = prefijos conocidos (sk-, AIza, gsk_, ghp_, xoxb-,
AKIA, sk_live_) — NO {32,} genérico (lección #41). Nunca devolver el secreto
completo.
