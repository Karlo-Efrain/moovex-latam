"""Scheduler de tareas programadas MOOVEX (systemd timers + cola de tareas).

El servicio `moovex-scheduler.service` (oneshot, cada 5 min via timer) llama:
    scheduler.py --loop --iteraciones N

Cada iteracion:
  1) revisa tareas vencidas (due_date <= ahora, status pending) y las marca
     `in_progress` (evento `task.due`),
  2) ejecuta las tareas `in_progress` delegandolas al `assignee` a traves del
     bus MOOVNET (`POST /task`, skill `delegar`),
  3) guarda el resultado: `done` si el agente respondio OK, `failed` si no.

Antes (v1) solo marcaba `in_progress`; no habia ejecutor y las tareas nunca
se ejecutaban.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import subprocess
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone

SYSTEMD_DIR = "/etc/systemd/system"
USER = "opc"
DB_PATH = os.environ.get(
    "MOOVEX_SKILLS_DB",
    "/home/opc/moovex-runtime/data/workspace/db/skills.sqlite")
LOG = os.environ.get("MOOVEX_SCHEDULER_LOG",
                     "/home/opc/moovex-runtime/logs/scheduler.log")
BUS_URL = os.environ.get("MOOVEX_BUS_URL", "http://127.0.0.1:5100/task")
DISPATCH_TIMEOUT = float(os.environ.get("MOOVEX_SCHEDULER_TIMEOUT", "330"))
DELEGATE_TIMEOUT = int(os.environ.get("MOOVEX_SCHEDULER_DELEGATE_TIMEOUT", "300"))
DRSTRANGE_ALERT_HOOK = os.environ.get(
    "MOOVEX_DRSTRANGE_ALERT_HOOK",
    "/home/opc/moovex-latam-v3/02-AGENTES/dr-strange/scripts/revisar_alertas.py")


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


def _parse_dt(valor):
    """ISO-8601 -> datetime UTC. Acepta offset, Z y fechas naive (UTC)."""
    if isinstance(valor, datetime):
        dt = valor
    elif isinstance(valor, str) and valor.strip():
        txt = valor.strip()
        if txt.endswith("Z"):
            txt = txt[:-1] + "+00:00"
        try:
            dt = datetime.fromisoformat(txt)
        except ValueError:
            return None
    else:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _ahora_dt(ahora=None):
    dt = _parse_dt(ahora) if ahora is not None else None
    return dt or datetime.now(timezone.utc)


def revisar_vencidas(ahora: str | None = None) -> dict:
    """Marca `pending` con due_date vencida como `in_progress`.

    La comparacion se hace como datetime UTC real (no como texto), para
    soportar offsets horarios distintos. Devuelve tambien `ids` para que el
    ejecutor sepa que tareas se acaban de marcar.
    """
    ahora_dt = _ahora_dt(ahora)
    ahora_iso = ahora_dt.isoformat(timespec="seconds")
    res = {"vencidas": [], "marcadas": 0, "error": None, "ids": []}
    try:
        c = sqlite3.connect(DB_PATH)
        c.row_factory = sqlite3.Row
        rows = c.execute(
            "SELECT id,title,due_date FROM tasks "
            "WHERE status='pending' AND due_date IS NOT NULL"
        ).fetchall()
        vencidas = [r for r in rows if (_parse_dt(r["due_date"]) or ahora_dt) <= ahora_dt
                    and _parse_dt(r["due_date"]) is not None]
        for r in vencidas:
            c.execute("UPDATE tasks SET status='in_progress', updated_at=? "
                      "WHERE id=?", (ahora_iso, r["id"]))
            res["vencidas"].append(r["title"])
            res["ids"].append(r["id"])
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


def _dispatch_task(task: dict):
    """Delega una tarea al assignee via bus MOOVNET. Devuelve (ok, info)."""
    task_id = task.get("id")
    assignee = (task.get("assignee") or "").strip()
    if not assignee:
        return False, {"code": "E_NO_ASSIGNEE",
                       "detail": "la tarea no tiene assignee; asigna un cerebro valido"}
    objetivo = (task.get("title") or "").strip()
    descripcion = (task.get("description") or "").strip()
    if descripcion:
        objetivo = objetivo + "\n\n" + descripcion
    envelope = {
        "id": str(uuid.uuid4()),
        "ts": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "from": "moovnet",
        "to": "moovnet",
        "type": "task.request",
        "payload": {
            "skill": "delegar",
            "cerebro": assignee,
            "payload": {"objetivo": objetivo, "task_id": task_id},
            "timeout_s": DELEGATE_TIMEOUT,
        },
    }
    headers = {"Content-Type": "application/json"}
    token = os.environ.get("BUS_TOKEN", "").strip()
    if token:
        headers["X-Bus-Token"] = token
    req = urllib.request.Request(
        BUS_URL, data=json.dumps(envelope, ensure_ascii=False).encode("utf-8"),
        headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=DISPATCH_TIMEOUT) as resp:
            raw = resp.read()
        body = json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        detalle = e.read().decode("utf-8", "replace")[:400]
        return False, {"code": "E_BUS_HTTP",
                       "detail": "HTTP %s del bus: %s" % (e.code, detalle)}
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return False, {"code": "E_BUS_DOWN", "detail": str(e)}
    except Exception as e:
        return False, {"code": "E_INTERNAL", "detail": "%s: %s" % (type(e).__name__, e)}

    if not isinstance(body, dict):
        return False, {"code": "E_BAD_RESPONSE", "detail": "respuesta del bus no es objeto"}
    if body.get("type") == "task.error":
        err = (body.get("payload") or {}).get("error") or {}
        code = err.get("code") or (body.get("payload") or {}).get("code") or "E_BUS_ERROR"
        detail = err.get("message") or err.get("detail") or str(body)
        return False, {"code": code, "detail": str(detail)[:500]}

    ok = body.get("ok") is True or body.get("status") == "ok"
    resultado = body.get("resultado") or body.get("data") or {}
    if ok and isinstance(resultado, dict):
        inner = resultado.get("respuesta")
        if isinstance(inner, dict) and (inner.get("status") == "error" or inner.get("ok") is False):
            err = inner.get("error") or {}
            return False, {"code": err.get("code") or "E_AGENT_ERROR",
                           "detail": str(err.get("detail") or inner)[:500]}
    if ok:
        return True, {"cerebro": assignee, "resultado": resultado}
    err = body.get("error") or {}
    return False, {"code": err.get("code") or "E_DISPATCH",
                   "detail": str(err.get("detail") or body)[:500]}


def ejecutar_en_progreso(ahora: str | None = None) -> dict:
    """Ejecuta tareas `in_progress` con due_date (las que ya vencieron)."""
    ahora_iso = _ahora_dt(ahora).isoformat(timespec="seconds")
    res = {"total": 0, "ok": 0, "failed": 0, "detalle": []}
    try:
        c = sqlite3.connect(DB_PATH, timeout=30)
        c.row_factory = sqlite3.Row
        rows = [dict(r) for r in c.execute(
            "SELECT id,title,description,assignee,due_date FROM tasks "
            "WHERE status='in_progress' AND due_date IS NOT NULL "
            "ORDER BY due_date LIMIT 100").fetchall()]
        c.close()
    except Exception as e:
        res["error"] = str(e)
        _log("error leyendo tareas in_progress: %s" % e)
        return res
    res["total"] = len(rows)
    for task in rows:
        tid = task["id"]
        _log("task.exec id=%s assignee=%s titulo=%s" % (
            tid, task.get("assignee") or "-", (task.get("title") or "")[:160]))
        ok, info = _dispatch_task(task)
        try:
            c = sqlite3.connect(DB_PATH, timeout=30)
            c.execute("UPDATE tasks SET status=?, updated_at=? WHERE id=?",
                      ("done" if ok else "failed", ahora_iso, tid))
            c.commit()
            c.close()
        except Exception as e:
            _log("task.persist_error id=%s error=%s" % (tid, e))
            ok = False
            info = {"code": "E_PERSIST", "detail": str(e)}
        if ok:
            res["ok"] += 1
            res["detalle"].append({"id": tid, "status": "done", "info": info})
            _log("task.done id=%s assignee=%s" % (tid, task.get("assignee") or "-"))
        else:
            res["failed"] += 1
            res["detalle"].append({"id": tid, "status": "failed", "info": info})
            _log("task.failed id=%s assignee=%s code=%s detail=%s" % (
                tid, task.get("assignee") or "-", info.get("code"), str(info.get("detail"))[:300]))
    return res


def _revisar_alertas_drstange() -> None:
    """Ejecuta el chequeo de alertas de DR-STRANGE sin afectar tareas MOOVEX."""
    if not os.path.isfile(DRSTRANGE_ALERT_HOOK):
        return
    try:
        proc = subprocess.run(
            ["/usr/bin/python3", DRSTRANGE_ALERT_HOOK],
            capture_output=True, text=True, timeout=20)
        salida = (proc.stdout or "").strip()[:500]
        error = (proc.stderr or "").strip()[:500]
        if proc.returncode == 0:
            _log("drstrange.alertas " + salida)
        else:
            _log("drstrange.alertas rc=%s err=%s" % (proc.returncode, error))
    except Exception as exc:
        _log("drstrange.alertas exception=%s: %s" % (type(exc).__name__, str(exc)[:300]))


def una_iteracion() -> dict:
    r = revisar_vencidas()
    e = ejecutar_en_progreso()
    _revisar_alertas_drstange()
    _log("scheduler.iter vencidas=%d ejecutadas=%d ok=%d failed=%d" % (
        r["marcadas"], e["total"], e["ok"], e["failed"]))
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
