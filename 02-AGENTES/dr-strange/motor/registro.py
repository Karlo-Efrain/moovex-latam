"""Registro (logging) de DR-STRANGE — audit trail de actividad.

Escribe JSONL en logs/ (uno por poder + audit) sin lanzar nunca.
Cada skill debe registrar su actividad (guardarrail de la seccion IV).
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
LOGS = Path(os.environ.get("DR_STRANGE_LOG_DIR") or (BASE / "logs"))

MAX_BYTES = 5_000_000  # rota a los 5 MB
MAX_BACKUPS = 10


def _ts() -> str:
    return datetime.now(timezone.utc).isoformat()


def _sano(valor):
    """Deja json-serializable (repr de lo que no lo sea)."""
    try:
        json.dumps(valor)
        return valor
    except Exception:
        return repr(valor)


def _rotar(ruta: Path) -> None:
    try:
        if ruta.is_file() and ruta.stat().st_size > MAX_BYTES:
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            destino = ruta.with_name("%s.%s.bak" % (ruta.name, stamp))
            n = 1
            while destino.exists():
                destino = ruta.with_name("%s.%s-%d.bak" % (ruta.name, stamp, n))
                n += 1
            ruta.replace(destino)
            backs = sorted(ruta.parent.glob(ruta.name + ".*.bak"))
            for viejo in backs[:-MAX_BACKUPS]:
                try:
                    viejo.unlink()
                except Exception:
                    pass
    except Exception:
        pass


def registrar(evento: str, datos: dict | None = None,
              archivo: str = "audit") -> None:
    """Añade una linea JSONL a logs/<archivo>.jsonl. Nunca lanza."""
    try:
        LOGS.mkdir(parents=True, exist_ok=True)
        ruta = LOGS / (archivo + ".jsonl")
        _rotar(ruta)
        registro = {"ts": _ts(), "evento": evento,
                    "datos": _sano(datos or {})}
        with open(ruta, "a", encoding="utf-8") as f:
            f.write(json.dumps(registro, ensure_ascii=False) + "\n")
    except Exception:
        pass


def leer(archivo: str = "audit", limite: int = 20) -> list[dict]:
    """Ultimas `limite` lineas del log."""
    ruta = LOGS / (archivo + ".jsonl")
    if not ruta.is_file():
        return []
    salida = []
    for linea in ruta.read_text(encoding="utf-8").splitlines()[-limite:]:
        try:
            salida.append(json.loads(linea))
        except Exception:
            pass
    return salida
