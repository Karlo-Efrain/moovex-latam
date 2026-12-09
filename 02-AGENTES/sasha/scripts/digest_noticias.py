#!/usr/bin/env python3
"""Digest de noticias MOOVEX LATAM. Llama a Sasha, guarda en SQLite."""
import argparse, json, sqlite3, sys, urllib.request
from datetime import datetime, timezone, date
from pathlib import Path

BASE      = Path('/home/opc/moovex-latam-v3/02-AGENTES/sasha')
DB_PATH   = BASE / 'data' / 'news_digest.db'
SASHA_URL = 'http://localhost:5103/task'

# Queries por defecto (una sola llamada cubre todos los intereses MOOVEX)
QUERIES = [
    "Resume en 4 viñetas las noticias MÁS IMPORTANTES de hoy sobre logística, "
    "transporte, comercio o economía en Latinoamérica. Cada viñeta: titular + "
    "1 frase de contexto + URL. NO recomiendes portales, cita noticias concretas "
    "con sus enlaces. Si no hay noticias relevantes, dilo.",
]


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""CREATE TABLE IF NOT EXISTS news_digest (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        run_date TEXT NOT NULL,
        run_ts TEXT NOT NULL,
        query TEXT,
        answer TEXT,
        web_used INTEGER,
        char_count INTEGER
    )""")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_run_date ON news_digest(run_date)")
    conn.commit()
    return conn


def call_sasha(query, timeout=180):
    payload = {
        "id": f"digest-{int(datetime.now().timestamp())}",
        "ts": datetime.now(timezone.utc).isoformat(),
        "from": "orbie",
        "to": "sasha",
        "type": "task.request",
        "payload": {"skill": "general_assistant", "prompt": query},
    }
    req = urllib.request.Request(
        SASHA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read().decode("utf-8", "ignore")[:300]
        except Exception:
            pass
        return {"ok": False, "error": f"HTTP {e.code}: {body or e.reason}"}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="ignorar guard diario")
    ap.add_argument("--query", help="query custom (default: la de MOOVEX)")
    args = ap.parse_args()

    conn = init_db()
    today = date.today().isoformat()

    if not args.force:
        cur = conn.execute(
            "SELECT COUNT(*) FROM news_digest WHERE run_date = ?", (today,)
        )
        if cur.fetchone()[0] > 0:
            print(f"Ya hay digest para {today}. Usa --force para repetir.")
            conn.close()
            sys.exit(0)

    queries = [args.query] if args.query else QUERIES
    ok, fail = 0, 0

    for q in queries:
        print(f"[{q[:60]}...]", flush=True)
        result = call_sasha(q)

        # Fase 6D: guardar digest en memoria semántica
        try:
            import sys as _sys
            _sys.path.insert(0, '/home/opc/moovex-latam-v3/02-AGENTES/sasha')
            from memoria.poder_embeddings import PoderEmbeddings
            _mem = PoderEmbeddings('sasha')
            _mem.remember(
                f"Digest {today}: {result}",
                {"tipo": "digest", "fecha": today, "query": q},
            )
            print(f"[DIGEST-MEM] guardado digest {today}", flush=True)
        except Exception as e:
            print(f"[DIGEST-MEM] fallo: {e}", flush=True)
        if not result.get("ok") or not result.get("result", {}).get("ok"):
            print(f"  error: {result}", flush=True)
            fail += 1
            continue
        r = result["result"]
        answer = r.get("answer", "")
        web_used = 1 if r.get("web_used") else 0
        conn.execute(
            """INSERT INTO news_digest
               (run_date, run_ts, query, answer, web_used, char_count)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                today,
                datetime.now(timezone.utc).isoformat(),
                q,
                answer,
                web_used,
                len(answer),
            ),
        )
        conn.commit()
        ok += 1
        print(f"  OK ({len(answer)} chars, web_used={web_used})", flush=True)

    conn.close()
    print(f"\nResumen: {ok} ok, {fail} fallos")
    sys.exit(0 if fail == 0 else 1)


if __name__ == "__main__":
    main()
