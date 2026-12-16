"""Programación de tareas periódicas vía systemd timers (sin dependencias)."""
import os
import subprocess

SYSTEMD_DIR = "/etc/systemd/system"
USER = "opc"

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
        subprocess.run(["systemctl", "enable", "--now", f"moovex-{nombre}.timer"], check=True)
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
