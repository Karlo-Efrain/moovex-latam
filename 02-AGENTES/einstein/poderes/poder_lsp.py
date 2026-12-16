"""Poder lsp - diagnosticos via pyright CLI (B) o fallback py_compile+ast.

No implementa LSP JSON-RPC completo (seria muy complejo). Usa:
  1. pyright --outputjson <archivo>  (si pyright esta instalado)
  2. fallback: python3 -m py_compile + ast.parse (diagnosticos basicos)

params:
  ruta: str - archivo .py relativo a BASE - requerido
  modo: str - "diagnostico" (default) | "py_compile" | "ast"
"""

from __future__ import annotations

import ast
import json
import shutil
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
TIMEOUT_DEFAULT = 30


def _validar_ruta(ruta: str) -> tuple[Path | None, str]:
    if not isinstance(ruta, str) or not ruta.strip():
        return None, "ruta vacia"
    p = Path(ruta)
    if not p.is_absolute():
        p = BASE_PATH / p
    try:
        real = p.resolve()
    except OSError as e:
        return None, f"no se pudo resolver: {e}"
    einstein_dir = (BASE_PATH / "02-AGENTES" / "einstein").resolve()
    try:
        real.relative_to(einstein_dir)
    except ValueError:
        return None, f"ruta fuera de einstein/: {real}"
    if not real.exists():
        return None, f"no existe: {real}"
    if real.suffix != ".py":
        return None, f"no es .py: {real}"
    return real, ""


def _diag_pyright(real: Path) -> dict:
    pyright = shutil.which("pyright")
    if not pyright:
        return {"disponible": False, "razon": "pyright no instalado"}
    try:
        proc = subprocess.run(
            [pyright, "--outputjson", str(real)],
            capture_output=True, text=True, timeout=TIMEOUT_DEFAULT, shell=False,
        )
    except subprocess.TimeoutExpired:
        return {"disponible": True, "error": "timeout"}
    except Exception as e:
        return {"disponible": True, "error": str(e)}
    try:
        data = json.loads(proc.stdout or "{}")
    except ValueError:
        return {"disponible": True, "error": "json invalido", "stdout": proc.stdout[:500]}
    diags = []
    for d in data.get("generalDiagnostics", []):
        diags.append({
            "archivo": d.get("file", ""),
            "linea": d.get("range", {}).get("start", {}).get("line", 0) + 1,
            "col": d.get("range", {}).get("start", {}).get("character", 0) + 1,
            "severidad": d.get("severity", ""),
            "mensaje": d.get("message", ""),
            "regla": d.get("rule", ""),
        })
    return {"disponible": True, "n_diagnosticos": len(diags),
            "diagnosticos": diags, "returncode": proc.returncode}


def _diag_py_compile(real: Path) -> dict:
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "py_compile", str(real)],
            capture_output=True, text=True, timeout=TIMEOUT_DEFAULT, shell=False,
        )
    except subprocess.TimeoutExpired:
        return {"error": "timeout"}
    return {"returncode": proc.returncode, "stdout": proc.stdout[:500],
            "stderr": proc.stderr[:1000], "ok": proc.returncode == 0}


def _diag_ast(real: Path) -> dict:
    try:
        texto = real.read_text(encoding="utf-8")
    except Exception as e:
        return {"error": f"no se pudo leer: {e}"}
    try:
        ast.parse(texto)
        return {"ok": True, "n_lineas": len(texto.splitlines())}
    except SyntaxError as e:
        return {"ok": False, "error": "SyntaxError",
                "linea": e.lineno, "col": e.offset, "mensaje": e.msg}


def poder_lsp(params):
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    ruta = params.get("ruta")
    real, err = _validar_ruta(ruta)
    if real is None:
        return _error("E_INVALID" if "fuera" not in err and "no es" not in err else "E_NOT_ALLOWED", err)

    modo = params.get("modo", "diagnostico")
    if modo == "py_compile":
        return _ok({"modo": modo, "ruta": str(real), "py_compile": _diag_py_compile(real)})
    if modo == "ast":
        return _ok({"modo": modo, "ruta": str(real), "ast": _diag_ast(real)})

    # modo diagnostico: pyright si esta, si no fallback
    r = _diag_pyright(real)
    if not r.get("disponible"):
        r["fallback"] = {
            "py_compile": _diag_py_compile(real),
            "ast": _diag_ast(real),
        }
    return _ok({"modo": modo, "ruta": str(real), **r})
