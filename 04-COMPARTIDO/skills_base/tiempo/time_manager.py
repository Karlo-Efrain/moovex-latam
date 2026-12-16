"""Gestión de tiempo — zonas horarias, fechas, duraciones, cronogramas."""
from datetime import datetime, timezone, timedelta
try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None

def now_iso(tz: str = "UTC") -> str:
    """Fecha/hora actual en ISO-8601 con zona."""
    if ZoneInfo and tz != "UTC":
        return datetime.now(ZoneInfo(tz)).isoformat(timespec="seconds")
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def convertir_zona(iso_ts: str, tz_destino: str) -> dict:
    """Convierte un timestamp ISO a otra zona horaria."""
    try:
        dt = datetime.fromisoformat(iso_ts)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        if ZoneInfo:
            return {"ok": True, "result": dt.astimezone(ZoneInfo(tz_destino)).isoformat(timespec="seconds")}
        return {"ok": True, "result": dt.astimezone(timezone.utc).isoformat(timespec="seconds")}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def duracion(iso_inicio: str, iso_fin: str) -> dict:
    """Calcula la duración entre dos timestamps ISO."""
    try:
        a = datetime.fromisoformat(iso_inicio)
        b = datetime.fromisoformat(iso_fin)
        delta = b - a
        return {"ok": True, "segundos": int(delta.total_seconds()), "humano": str(delta)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def sumar(iso_ts: str, dias: int = 0, horas: int = 0, minutos: int = 0) -> dict:
    """Suma tiempo a un timestamp ISO."""
    try:
        dt = datetime.fromisoformat(iso_ts)
        nuevo = dt + timedelta(days=dias, hours=horas, minutes=minutos)
        return {"ok": True, "result": nuevo.isoformat(timespec="seconds")}
    except Exception as e:
        return {"ok": False, "error": str(e)}
