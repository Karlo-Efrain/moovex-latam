"""Scheduler de tareas programadas MOOVEX (systemd timers + cola de tareas).

El servicio `moovex-scheduler.service` (oneshot, cada 5 min via timer) llama:
    scheduler.py --loop --iteraciones N

Cada iteracion:
  1) revisa tareas vencidas (due_date <= ahora, status pending) y las marca
     `in_progress` (evento `task.due`),
  2) reporta los timers systemd activos.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import subprocess
import time
from datetime import datetime, timezone

SYSTEMD_DIR = "/etc/systemd/system"
USER = "opc"
DB_PATH = os.environ.get(
    "MOOVEX_SKILLS_DB",
    "/home/opc/moovex-runtime/data/workspace/db/skills.sqlite")
LOG = os.environ.get("MOOVEX_SCHEDULER_LOG",
                     "/home/opc/moovex-runtime/logs/scheduler.log")


def _log(msg: str) -> None:
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write("%s %s\n" % (
            datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), msg))


def crear_timer(nombre: str, comando: str, on_calendar: str = "daily") -> dict:
    """Crea un systemd timer. on_calendar: 'daily', 'hourly', '*:0/15', etc."""
    if not nombre.replace("_", "").isalnum():
        return {"ok": False, "error": "nombre inválido (solo alfanumérico y _)"}
    svc = f"{SYSTEMD_DIR}/moovex-{nombre}.service"
    tmr = f"{SYSTEMD_DIR}/moovex-{nombre}.timer"
    try:
        with open(svc, "w") as f:
            f.write(f"""[Unit]
Description=MOOVEX skill timer {nombre}

[Service]
Type=oneshot
User={USER}
ExecStart=/bin/bash -c '{comando}'
""")
        with open(tmr, "w") as f:
            f.write(f"""[Unit]
Description=MOOVEX skill timer {nombre}

[Timer]
OnCalendar={on_calendar}
Persistent=true

[Install]
WantedBy=timers.target
""")
        subprocess.run(["systemctl", "daemon-reload"], check=True)
        subprocess.run(["systemctl", "enable", "--now",
                        f"moovex-{nombre}.timer"], check=True)
        return {"ok": True, "timer": f"moovex-{nombre}.timer"}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def listar_timers() -> dict:
    try:
        out = subprocess.run(["systemctl", "list-timers", "--no-pager", "--all"],
                             capture_output=True, text=True, check=True).stdout
        return {"ok": True, "output": out}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def revisar_vencidas(ahora: str | None = None) -> dict:
    """Marca `pending` con due_date vencida como `in_progress`."""
    ahora = ahora or datetime.now(timezone.utc).isoformat(timespec="seconds")
    res = {"vencidas": [], "marcadas": 0, "error": None}
    try:
        c = sqlite3.connect(DB_PATH)
        c.row_factory = sqlite3.Row
        rows = c.execute(
            "SELECT id,title,due_date FROM tasks "
            "WHERE status='pending' AND due_date IS NOT NULL "
            "AND due_date <= ?", (ahora,)).fetchall()
        for r in rows:
            c.execute("UPDATE tasks SET status='in_progress', updated_at=? "
                      "WHERE id=?", (ahora, r["id"]))
            res["vencidas"].append(r["title"])
        c.commit()
        c.close()
        res["marcadas"] = len(res["vencidas"])
        if res["marcadas"]:
            _log("task.due marcadas=%d %s" % (res["marcadas"],
                                              json.dumps(res["vencidas"],
                                                         ensure_ascii=False)))
    except Exception as e:
        res["error"] = str(e)
        _log("error revisando vencidas: %s" % e)
    return res


def una_iteracion() -> dict:
    r = revisar_vencidas()
    _log("scheduler.iter vencidas=%d" % r["marcadas"])
    return r


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description="MOOVEX scheduler")
    ap.add_argument("--loop", action="store_true",
                    help="repetir N veces (o hasta Ctrl-C)")
    ap.add_argument("--iteraciones", type=int, default=1)
    ap.add_argument("--intervalo", type=float, default=30.0)
    args = ap.parse_args(argv)
    n = args.iteraciones if args.loop else 1
    for i in range(n):
        una_iteracion()
        if args.loop and i + 1 < n:
            time.sleep(args.intervalo)


if __name__ == "__main__":
    main()
