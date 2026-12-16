"""Poder crear_comando - genera scripts CLI / shell / web.

Guarda en 02-AGENTES/einstein/comandos/<nombre>.<ext>.
Valida sintaxis (py_compile para .py, bash -n para .sh).

Guardrail: bloquear (bloqueos_duros en reglas.json).

params:
  nombre: str - nombre del comando ([a-z0-9_-]) - requerido
  tipo: str - "cli" | "shell" | "web" - requerido
  contenido: str - codigo fuente - requerido
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path






BASE = "/home/opc/moovex-latam-v3"
TMP = "/tmp"


def _ok(data):
    return {"status": "ok", "data": data}


def _error(code, detail):
    return {"status": "error", "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    for base in (BASE, TMP):
        if ruta_abs == base or ruta_abs.startswith(base + os.sep):
            return True
    return False

BASE_PATH = Path(BASE)
NOMBRE_RE = re.compile(r"^[a-z][a-z0-9_-]{1,40}$")
EXT = {"cli": ".py", "shell": ".sh", "web": ".html"}


def _validar_sintaxis(tipo: str, path: Path) -> tuple[bool, str]:
    if tipo == "cli":
        try:
            proc = subprocess.run(
                [sys.executable, "-m", "py_compile", str(path)],
                capture_output=True, text=True, timeout=15, shell=False,
            )
        except Exception as e:
            return False, f"error py_compile: {e}"
        if proc.returncode != 0:
            return False, proc.stderr[:500]
        return True, ""
    if tipo == "shell":
        try:
            proc = subprocess.run(
                ["bash", "-n", str(path)],
                capture_output=True, text=True, timeout=15, shell=False,
            )
        except Exception as e:
            return False, f"error bash -n: {e}"
        if proc.returncode != 0:
            return False, proc.stderr[:500]
        return True, ""
    # web: no valida HTML (no hay validador estandar sin deps)
    return True, ""


def poder_crear_comando(params):
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    nombre = params.get("nombre")
    if not isinstance(nombre, str) or not NOMBRE_RE.match(nombre):
        return _error("E_INVALID", f"'nombre' invalido: {nombre!r}")

    tipo = params.get("tipo")
    if tipo not in EXT:
        return _error("E_INVALID", f"'tipo' invalido: {tipo!r}. Validos: {tuple(EXT.keys())}")

    contenido = params.get("contenido")
    if not isinstance(contenido, str) or not contenido.strip():
        return _error("E_INVALID", "'contenido' debe ser string no vacio")

    comandos_dir = (BASE_PATH / "02-AGENTES" / "einstein" / "comandos").resolve()
    comandos_dir.mkdir(parents=True, exist_ok=True)
    path = (comandos_dir / (nombre + EXT[tipo])).resolve()

    try:
        path.relative_to(comandos_dir)
    except ValueError:
        return _error("E_INVALID", f"path fuera de comandos/: {path}")

    try:
        path.write_text(contenido, encoding="utf-8")
    except OSError as e:
        return _error("E_IO", f"error escribiendo: {e}")

    ok, msg = _validar_sintaxis(tipo, path)
    if not ok:
        try:
            path.unlink()
        except OSError:
            pass
        return _error("E_SYNTAX", f"sintaxis invalida: {msg}")

    return _ok({"nombre": nombre, "tipo": tipo, "path": str(path),
                "bytes": path.stat().st_size, "sintaxis_ok": True})
