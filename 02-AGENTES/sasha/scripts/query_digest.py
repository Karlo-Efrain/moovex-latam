#!/usr/bin/env python3
"""Consulta el digest de noticias."""
import sqlite3, sys
from pathlib import Path

DB = Path('/home/opc/moovex-latam-v3/02-AGENTES/sasha/data/news_digest.db')


def main():
    if len(sys.argv) < 2:
        print("Uso:\n  query_digest.py latest\n  query_digest.py history [N]\n  query_digest.py show YYYY-MM-DD")
        return
    if not DB.exists():
        print(f"No hay BD en {DB}. Ejecuta digest_noticias.py primero.")
        return
    conn = sqlite3.connect(DB)
    cmd = sys.argv[1]

    if cmd == "latest":
        cur = conn.execute(
            "SELECT run_date, run_ts, answer FROM news_digest ORDER BY run_ts DESC LIMIT 3"
        )
        for row in cur:
            print(f"--- {row[0]} ({row[1][:19]}) ---")
            print(row[2])
            print()
    elif cmd == "history":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        cur = conn.execute(
            "SELECT run_date, run_ts, char_count, web_used FROM news_digest "
            "ORDER BY run_ts DESC LIMIT ?", (n,)
        )
        print(f"{'DATE':12} {'TS':19} {'CHARS':6} WEB")
        for row in cur:
            print(f"{row[0]:12} {row[1][:19]} {row[2]:6} {'yes' if row[3] else 'no'}")
    elif cmd == "show" and len(sys.argv) >= 3:
        cur = conn.execute(
            "SELECT answer FROM news_digest WHERE run_date = ? ORDER BY run_ts DESC LIMIT 1",
            (sys.argv[2],),
        )
        row = cur.fetchone()
        print(row[0] if row else f"Sin digest para {sys.argv[2]}")
    conn.close()


if __name__ == "__main__":
    main()
