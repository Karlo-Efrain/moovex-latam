"""Gestión de calendarios — eventos, citas, recordatorios."""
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

def crear_evento(title: str, start_at: str, end_at: str = None,
                 location: str = None, description: str = None) -> dict:
    """Crea un evento. start_at/end_at en ISO-8601."""
    ev_id = str(uuid.uuid4())
    try:
        with schema.conn() as c:
            c.execute(
                "INSERT INTO events (id, title, start_at, end_at, location, description, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (ev_id, title, start_at, end_at, location, description, _now()),
            )
        return {"ok": True, "event_id": ev_id}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def listar_eventos(desde: str = None, hasta: str = None) -> dict:
    """Lista eventos, opcionalmente filtrados por rango ISO."""
    q = "SELECT * FROM events WHERE 1=1"
    params = []
    if desde:
        q += " AND start_at >= ?"
        params.append(desde)
    if hasta:
        q += " AND start_at <= ?"
        params.append(hasta)
    q += " ORDER BY start_at"
    try:
        with schema.conn() as c:
            rows = c.execute(q, params).fetchall()
        return {"ok": True, "events": [dict(r) for r in rows]}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def eliminar_evento(event_id: str) -> dict:
    try:
        with schema.conn() as c:
            c.execute("DELETE FROM events WHERE id=?", (event_id,))
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}
