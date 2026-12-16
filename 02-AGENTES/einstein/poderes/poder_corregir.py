"""Poder corregir - ciclo diagnostico -> fix -> re-diagnostico.

Usa poder_lsp (diagnostico) + leer/crear archivo. Propone el fix,
NO lo aplica automaticamente (aplicar requiere confirmar).

params:
  ruta: str - archivo .py relativo a BASE - requerido
  tipo: str - "syntax" (default) | "imports" - opcional
  aplicar: bool - si True, aplica el fix (requiere guardrail confirmar) - opcional, default False
"""

from __future__ import annotations

import ast
import re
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


def _validar(ruta: str) -> tuple[Path | None, str]:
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


def _diagnosticar(real: Path) -> dict:
    """Usa lsp si esta; si no, ast."""
    try:
        from .poder_lsp import poder_lsp
        r = poder_lsp({"ruta": str(real), "modo": "diagnostico"})
        if isinstance(r, dict) and r.get("status") == "ok":
            return r
    except Exception:
        pass
    try:
        texto = real.read_text(encoding="utf-8")
        ast.parse(texto)
        return {"status": "ok", "data": {"modo": "ast", "ast": {"ok": True}}}
    except SyntaxError as e:
        return {"status": "ok", "data": {"modo": "ast", "ast": {
            "ok": False, "error": "SyntaxError", "linea": e.lineno,
            "col": e.offset, "mensaje": e.msg}}}
    except Exception as e:
        return {"status": "error", "error": {"code": "E_INTERNAL", "detail": str(e)}}


def poder_corregir(params):
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    real, err = _validar(params.get("ruta"))
    if real is None:
        return _error("E_NOT_ALLOWED" if "fuera" in err else "E_INVALID", err)

    diag = _diagnosticar(real)
    fix = {"propuesto": None, "aplicado": False, "razon": ""}

    if diag.get("status") == "ok":
        ast_info = (diag.get("data", {}).get("ast") or {})
        if ast_info.get("ok") is False and ast_info.get("error") == "SyntaxError":
            linea = ast_info.get("linea", 0)
            msg = ast_info.get("mensaje", "")
            fix["propuesto"] = {
                "tipo": "syntax", "linea": linea, "mensaje": msg,
                "accion": "revisar manualmente la linea " + str(linea),
            }
            fix["razon"] = f"SyntaxError en linea {linea}: {msg}"
        else:
            fix["razon"] = "sin errores de sintaxis detectados"

    if params.get("aplicar") and fix.get("propuesto"):
        # no aplicamos automaticamente en esta version
        fix["aplicado"] = False
        fix["nota"] = "aplicar=True pero esta version solo propone; revisar manualmente"

    return _ok({"ruta": str(real), "diagnostico": diag, "fix": fix})
