#!/usr/bin/env python3
"""Consulta los reportes del análisis diario."""
import sqlite3, sys
from pathlib import Path
DB = Path('/home/opc/moovex-latam-v3/09-DATA/watchlist/reports.db')

def main():
    if len(sys.argv) < 2:
        print("Uso:\n  query_reports.py latest\n  query_reports.py asset <TICKER>\n  query_reports.py stats\n  query_reports.py runs")
        return
    if not DB.exists():
        print(f"No hay BD aún en {DB}. Ejecuta trigger_daily.py primero."); return
    conn = sqlite3.connect(DB); cmd = sys.argv[1]

    if cmd == 'latest':
        cur = conn.execute('''SELECT r.asset, r.timeframe, r.ts, r.verdict, r.triggered_by, r.model_used
            FROM reports r INNER JOIN (SELECT asset, MAX(ts) AS ts FROM reports GROUP BY asset) l
            ON r.asset = l.asset AND r.ts = l.ts ORDER BY r.asset''')
        print(f"{'ASSET':10} {'TF':4} {'TS':19} {'VERDICT':16} {'BY':10} {'MODEL'}")
        for row in cur:
            print(f"{row[0]:10} {row[1]:4} {row[2][:19]} {row[3] or '':16} {row[4] or '':10} {row[5] or ''}")
    elif cmd == 'asset' and len(sys.argv) >= 3:
        cur = conn.execute('SELECT ts, timeframe, verdict, triggered_by, report FROM reports WHERE asset = ? ORDER BY ts DESC LIMIT 5', (sys.argv[2],))
        for row in cur:
            print(f"--- {row[0][:19]} ({row[1]}) {row[2]} — activado por {row[3]} ---\n{row[4] or '(sin reporte)'}\n")
    elif cmd == 'stats':
        cur = conn.execute('SELECT verdict, COUNT(*) FROM reports GROUP BY verdict ORDER BY COUNT(*) DESC')
        for row in cur: print(f"{row[0] or 'N/A':20} {row[1]}")
    elif cmd == 'runs':
        cur = conn.execute('''SELECT run_date, triggered_by, COUNT(*), MIN(ts), MAX(ts)
            FROM reports GROUP BY run_date, triggered_by ORDER BY run_date DESC, MIN(ts) DESC LIMIT 20''')
        for row in cur:
            print(f"{row[0]} | {row[1]:10} | {row[2]:2} reportes | {row[3][:19]} → {row[4][:19]}")
    conn.close()

if __name__ == '__main__':
    main()
