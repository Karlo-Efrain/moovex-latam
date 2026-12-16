"""Gestión de tareas — crear, asignar, priorizar, cerrar."""
import uuid
from datetime import datetime
try:
    from . import _time_schema as schema
except ImportError:
    import _time_schema as schema

def init():
    schema.init()

def _now():
    return datetime.utcnow().isoformat(timespec="seconds")

def crear_tarea(title: str, description: str = None, assignee: str = None,
                priority: str = "medium", due_date: str = None) -> dict:
    """Crea una tarea. priority: low|medium|high|critical."""
    if priority not in ("low", "medium", "high", "critical"):
        return {"ok": False, "error": "priority inválida"}
    tid = str(uuid.uuid4())
    try:
        with schema.conn() as c:
            c.execute(
                "INSERT INTO tasks (id, title, description, status, priority, assignee, due_date, created_at, updated_at) "
                "VALUES (?, ?, ?, 'pending', ?, ?, ?, ?, ?)",
                (tid, title, description, priority, assignee, due_date, _now(), _now()),
            )
        return {"ok": True, "task_id": tid}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def actualizar_estado(task_id: str, status: str) -> dict:
    """status: pending|in_progress|done|cancelled."""
    if status not in ("pending", "in_progress", "done", "cancelled"):
        return {"ok": False, "error": "status inválido"}
    try:
        with schema.conn() as c:
            c.execute("UPDATE tasks SET status=?, updated_at=? WHERE id=?",
                      (status, _now(), task_id))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_tareas(status: str = None, assignee: str = None) -> dict:
    q = "SELECT * FROM tasks WHERE 1=1"
    params = []
    if status:
        q += " AND status=?"
        params.append(status)
    if assignee:
        q += " AND assignee=?"
        params.append(assignee)
    q += " ORDER BY priority DESC, due_date"
    try:
        with schema.conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "tasks": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}
