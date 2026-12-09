# S.A.S.H.A. — Agente Operativo General (MOOVEX LATAM v3)

**Puerto:** 5103 · **Modelo:** Gemini con fallback · **Privacidad:** proxy de anonimización

## Arquitectura

Cliente -> Sasha (:5103) -> general_assistant.py
  - _needs_web(prompt) -> NO -> Gemini directo
  - _needs_web(prompt) -> SI -> poder_busqueda_web (DuckDuckGo + trafilatura)
                              -> contexto con fuentes -> Gemini
  -> HTTPS_PROXY :8080 (claude-anonymizer) -> redacta PII
  -> generativelanguage.googleapis.com
  -> respuesta -> proxy desanonimiza -> Sasha -> cliente

## Componentes

- sasha.py — servidor HTTP (5103)
- skills/general_assistant.py — skill con LLM + búsqueda + fecha
- poderes/poder_busqueda_web.py — DuckDuckGo + trafilatura
- config.yaml — modelo, timeout, límites
- /etc/moovex-secrets/sasha.env — GEMINI_API_KEY, PG*
- /etc/systemd/system/moovex-anonymizer-proxy.service — proxy (8080)
- /home/opc/.compliance-proxy/config.yaml — config del proxy

## Modelos (fallback en orden)

1. gemini-3.5-flash-lite (~0.7s)
2. gemini-3.6-flash (~1.5s)
3. gemini-3.5-flash

## Tests de humo

Rapido (<2s):
curl -s -X POST http://localhost:5103/task -H "Content-Type: application/json" -d '{"id":"t1","ts":"2026-12-04T08:00:00-06:00","from":"orbie","to":"sasha","type":"task.request","payload":{"skill":"general_assistant","prompt":"Explica qué es Python"}}'

Fecha (debe decir "Viernes, 4 de diciembre de 2026 (2026-12-04)"):
curl -s -X POST http://localhost:5103/task -H "Content-Type: application/json" -d '{"id":"t2","ts":"2026-12-04T08:00:00-06:00","from":"orbie","to":"sasha","type":"task.request","payload":{"skill":"general_assistant","prompt":"¿Qué día es hoy?"}}'

Busqueda web (15-40s):
curl -s -X POST http://localhost:5103/task -H "Content-Type: application/json" -d '{"id":"t3","ts":"2026-12-04T08:00:00-06:00","from":"orbie","to":"sasha","type":"task.request","payload":{"skill":"general_assistant","prompt":"¿Qué novedad hay en el planeta Tierra hoy?"}}'

## Backups (en skills/)

- .bak-antes-websearch — Original (sin web, sin fecha)
- .bak-v2 — Antes de v2
- .bak-v3-fallback — Antes de fallback
- .bak-v4-needs — Antes de needs ampliado
- .bak-v5-fecha — Antes de día de semana

Revertir: cp general_assistant.py.bak-v5-fecha general_assistant.py && sudo systemctl restart moovex-sasha

## Verificar proxy

curl -s http://127.0.0.1:8081/healthz
sudo journalctl -u moovex-anonymizer-proxy -f | grep -E "anonymized|deanonymized"

## Limitaciones

- Clima/precio cripto no extraen valor exacto (Sasha dice "no dispongo")
- trafilatura falla en páginas JS pesadas
- DuckDuckGo puede rate-limitar (reintentar 30s)
- audit.jsonl no se crea (cosmético)

## Estado verificado (2026-12-04)

- Latencia <2s sin web, 15-40s con web
- Fecha: día + fecha en español calculados por Python
- Fallback: 3 modelos
- Búsqueda web con fuentes citadas
- Proxy redacta PII y tickers, fail_mode: strict

---

## Skills disponibles (v13 — 2026-12-04)

Sasha expone dos skills vía `POST /task` en `:5103`. El envelope debe llevar
`from: "orbie"` (Arieh y Sasha rechazan `scheduler-daily` con HTTP 400).

### 1) `general_assistant` — LLM + web + fecha

**Archivo:** `skills/general_assistant.py` (versión actual: `bak-v7-sysprompt`, 7265 B)

**Funciones clave (verificadas con grep):**
- `_gemini_chat(model_cfg, system_prompt, user_prompt)` — llamada base
- `_gemini_chat_with_fallback(...)` — fallback de 3 modelos
- `_needs_web(prompt)` — decide si buscar en web
- `_load_poder_web()` — carga el poder de búsqueda
- `run(payload, effective_config)` — entrypoint del skill

**Qué hace:**
- Fallback de 3 modelos Gemini:
  1. `gemini-3.5-flash-lite` (~0.7s) ← preferido
  2. `gemini-3.6-flash` (~1.5s)
  3. `gemini-3.5-flash`
- **Fecha real inyectada por Python** en `sys_prompt` (línea 128). Gemini NO calcula la fecha.
- `_needs_web`: NO busca en fechas; SÍ en noticias/clima/precio/cripto/deportes.
- `web_context` se inyecta en `sys_prompt` (línea 156) sin duplicar.
- Pasa por el proxy MITM `:8080` (`HTTPS_PROXY` en el `.service`) → anonimización con `fail_mode=strict`.

**Request:**
    curl -s -X POST http://localhost:5103/task -H "Content-Type: application/json" \
      -d '{"id":"t2","ts":"2026-12-04T12:00:00-06:00","from":"orbie","to":"sasha","type":"task.request","payload":{"skill":"general_assistant","prompt":"¿Qué día es hoy?"}}'

**Response (verificado 2026-12-04):**
    {"ok": true, "envelope_id": "t2",
     "result": {"ok": true, "skill": "general_assistant",
                "answer": "viernes, 4 de diciembre de 2026 (2026-12-04)",
                "web_used": false}}

**Prohibido:** `gemini-3.8-flash` (4m17s por saturación). Nunca usarlo.

---

### 2) `busqueda_web` — búsqueda con DDG + RSS sectoriales

**Archivo:** `poderes/poder_busqueda_web.py` (v12 aplicado, backup `.bak-v12-rss-sectorial`)
**Wrapper:** `skills/busqueda_web.py`

**Funciones clave (verificadas con grep):**
- `_query_variants(query)` — variantes si 0 resultados
- `_search_duckduckgo(query, max_results=5)` — búsqueda primaria
- `_search_google_cse(query, max_results=5)` — Google Custom Search (si hay key)
- `_fetch_content(url)` — descarga contenido
- `_cross_check(results)` — validación cruzada de fuentes
- `_fetch_rss(max_items=5)` — titulares RSS (feeds sectoriales v12)
- `run(params, effective_config)` — entrypoint del skill

**RSS sectoriales aplicados (v12):**
- El País - Internacional (contexto)
- BBC Mundo (contexto)
- El Economista - Economía
- Reuters - Business
- Xataka (tech)
- Hipertextual (tech)
- The Logistics World (logística)

**Filtro:** `MOOVEX_KEYWORDS` → logística/transporte/comercio/economía/tech/geopolítica.

**Request (datos crudos, sin fetch):**
    curl -s -X POST http://localhost:5103/task -H "Content-Type: application/json" \
      -d '{"id":"t3","ts":"2026-12-04T12:00:00-06:00","from":"orbie","to":"sasha","type":"task.request","payload":{"skill":"busqueda_web","params":{"query":"logistica El Salvador","max_results":3,"fetch_top_k":0}}}'

**Response esperada:**
    {"ok": true, "data": {"sources": ["url1", "url2", "url3"]}}

**Parámetros:**
- `query` (str): término de búsqueda
- `max_results` (int): cuántas URLs devolver
- `fetch_top_k` (int): cuántas URLs descargar y pasar al LLM (0 = solo metadatos)

---

### Flujo del digest de noticias

**Script:** `scripts/digest_noticias.py` (query mejorada v2)
**Timer:** `moovex-news-digest.timer` → `Mon,Wed,Thu,Fri 07:00`
**DB:** `data/news_digest.db` (SQLite)

**Funciones clave (verificadas con grep):**
- `init_db()` — inicializa SQLite
- `call_sasha(query, timeout=180)` — invoca a Sasha vía HTTP
- `main()` — orquestador con `--force`

**Query actual (verificada en archivo, línea 12):**
    QUERIES = [
        "Resume en 4 viñetas las noticias MÁS IMPORTANTES de hoy sobre logística, "
        "transporte, comercio o economía en Latinoamérica. Cada viñeta: titular + "
        "1 frase de contexto + URL. NO recomiendes portales, cita noticias concretas "
        "con sus enlaces. Si no hay noticias relevantes, dilo.",
    ]

**Operación:**
    cd /home/opc/moovex-latam-v3/02-AGENTES/sasha
    ./venv/bin/python scripts/digest_noticias.py            # respeta guard diario
    ./venv/bin/python scripts/digest_noticias.py --force    # fuerza regeneración
    ./venv/bin/python scripts/query_digest.py latest
    ./venv/bin/python scripts/query_digest.py history
    ./venv/bin/python scripts/query_digest.py show <fecha>

**Estado verificado (2026-12-04):**
- Timer: `enabled` + `active`
- NEXT: `Mon 2026-12-07 07:04:29 CST`
- Backup patch RSS: `poderes/poder_busqueda_web.py.bak-v12-rss-sectorial`
- Backup digest: `scripts/digest_noticias.py.bak-v2`
