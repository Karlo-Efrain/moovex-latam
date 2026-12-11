#!/usr/bin/env python3
"""Análisis diario bajo petición de Author o Architect.
   - Máximo 1 por día por activo (usar --force para repetir)
   - --asset TICKER: procesa solo ese activo
   - --delay N: segundos entre activos (default 90)
   - Retry con backoff: 3 intentos (30s, 60s)
"""
import argparse, json, sqlite3, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, date
from pathlib import Path

BASE      = Path('/home/opc/moovex-latam-v3')
WATCHLIST = BASE / '02-AGENTES/arieh/watchlist.json'
DB_PATH   = Path('/home/opc/moovex-runtime/data/watchlist/reports.db')
ARIEH_URL = 'http://localhost:5102/task'
ALLOWED_ROLES = {'author', 'architect'}

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL, asset TEXT NOT NULL, timeframe TEXT NOT NULL,
        capital REAL, verdict TEXT, model_used TEXT, report TEXT, raw_response TEXT,
        triggered_by TEXT, run_date TEXT)''')
    cols = [r[1] for r in conn.execute('PRAGMA table_info(reports)')]
    for c in ('triggered_by', 'run_date'):
        if c not in cols:
            conn.execute(f'ALTER TABLE reports ADD COLUMN {c} TEXT')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_asset_ts ON reports(asset, ts DESC)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_run_date ON reports(run_date)')
    conn.commit()
    return conn

def already_ran_today(conn, assets_filter):
    today = date.today().isoformat()
    placeholders = ','.join('?' * len(assets_filter))
    cur = conn.execute(
        f'SELECT COUNT(*), MIN(ts), MAX(ts) FROM reports WHERE run_date = ? AND asset IN ({placeholders})',
        (today, *assets_filter))
    return cur.fetchone()

def call_arieh(entry, idx, max_retries=3):
    task_id = f"daily-{int(time.time())}-{idx}"
    payload = {
        "id": task_id, "ts": datetime.now(timezone.utc).isoformat(),
        "from": "orbie",  # Arieh acepta "orbie" (probado); "scheduler-daily" daba 400
        "to": "arieh", "type": "task.request",
        "payload": {"skill": "analista_llm", "params": {
            "asset": entry["asset"],
            "timeframe": entry.get("timeframe", "1d"),
            "capital": entry.get("capital", 10000),
        }}}
    data = json.dumps(payload).encode('utf-8')
    headers = {'Content-Type': 'application/json'}
    last_err = None
    for attempt in range(max_retries):
        req = urllib.request.Request(ARIEH_URL, data=data, headers=headers, method='POST')
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                result = json.loads(resp.read().decode('utf-8'))
                if result.get('type') == 'task.error':
                    msg = (result.get('payload', {}).get('message')
                           or result.get('payload', {}).get('detail') or '')
                    transient = any(x in msg.lower() for x in ('429', '400', 'rate', 'timeout', 'temporary'))
                    if transient and attempt < max_retries - 1:
                        wait = 30 * (2 ** attempt)
                        print(f"    ⏳ reintento {attempt+2}/{max_retries} en {wait}s — {msg[:100]}", flush=True)
                        time.sleep(wait); last_err = msg; continue
                return result
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}: {e.reason}"
            if attempt < max_retries - 1:
                wait = 30 * (2 ** attempt)
                print(f"    ⏳ reintento {attempt+2}/{max_retries} en {wait}s — {last_err}", flush=True)
                time.sleep(wait); continue
        except Exception as e:
            last_err = str(e)
            if attempt < max_retries - 1:
                wait = 30 * (2 ** attempt)
                print(f"    ⏳ reintento {attempt+2}/{max_retries} en {wait}s — {last_err}", flush=True)
                time.sleep(wait); continue
    return {"type": "task.error", "payload": {"detail": f"Falló tras {max_retries} intentos: {last_err}"}}

def save_report(conn, entry, response, role):
    now = datetime.now(timezone.utc).isoformat()
    p = response.get('payload', {})
    ok = response.get('type') == 'task.result'
    conn.execute('''INSERT INTO reports
        (ts, asset, timeframe, capital, verdict, model_used, report, raw_response, triggered_by, run_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
        (now, entry['asset'], entry.get('timeframe','1d'), entry.get('capital',10000),
         p.get('veredicto_tecnico') if ok else 'ERROR',
         p.get('modelo_usado'),
         p.get('reporte') if ok else (p.get('detail') or p.get('message')),
         json.dumps(response), role, date.today().isoformat()))
    conn.commit()
    return ok

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--role', required=True, help='author | architect')
    ap.add_argument('--force', action='store_true', help='ignorar guard diario')
    ap.add_argument('--asset', help='procesar solo este activo (ej. NVDA)')
    ap.add_argument('--delay', type=int, default=90, help='segundos entre activos (default 90)')
    args = ap.parse_args()

    if args.role not in ALLOWED_ROLES:
        print(f"❌ Rol '{args.role}' no autorizado. Permitidos: {sorted(ALLOWED_ROLES)}", file=sys.stderr)
        sys.exit(2)

    conn = init_db()
    with open(WATCHLIST) as f:
        all_assets = json.load(f)['assets']

    targets = all_assets
    if args.asset:
        targets = [a for a in all_assets if a['asset'] == args.asset]
        if not targets:
            print(f"❌ Activo '{args.asset}' no está en watchlist. Disponibles: {[a['asset'] for a in all_assets]}", file=sys.stderr)
            conn.close(); sys.exit(2)

    filter_names = [a['asset'] for a in targets]
    count, first, last = already_ran_today(conn, filter_names)
    if count > 0 and not args.force:
        print(f"⚠️  Ya se ejecutó hoy ({date.today().isoformat()}) para: {filter_names}")
        print(f"    Reportes: {count} | primer: {first[:19]} | último: {last[:19]}")
        print(f"    Usa --force para volver a ejecutar, o --asset <OTRO> para otro activo.")
        conn.close(); sys.exit(0)

    print(f"📊 Análisis diario — {date.today().isoformat()} — activado por: {args.role}")
    print(f"   Activos: {filter_names} | delay entre activos: {args.delay}s\n")

    ok, fail = 0, 0
    for i, entry in enumerate(targets):
        print(f"[{i+1}/{len(targets)}] {entry['asset']} {entry.get('timeframe','1d')}...", flush=True)
        if save_report(conn, entry, call_arieh(entry, i), args.role):
            ok += 1; print("  ✅ OK", flush=True)
        else:
            fail += 1; print("  ❌ error (ver query_reports.py asset para detalle)", flush=True)
        if i < len(targets) - 1:
            print(f"    ⏳ esperando {args.delay}s antes del siguiente...", flush=True)
            time.sleep(args.delay)

    print(f"\nResumen: {ok} ok, {fail} fallos, {len(targets)} total — activado por {args.role}")
    conn.close()
    sys.exit(0 if fail == 0 else 1)

if __name__ == '__main__':
    main()
