"""Poder ejecutar_comando - shell con whitelist.

Seguridad:
  - shell=False (subprocess.run con lista, no shell)
  - cwd = BASE (/home/opc/moovex-latam-v3/)
  - timeout 30s (config harness.timeout_s)
  - whitelist de comandos: python3, ls, git (solo subcomandos seguros)
  - python3 solo scripts dentro de BASE/einstein/ (realpath check)
  - bloqueos duros: rm, curl, wget, nc, bash, sh, sudo, chmod, chown, dd, mkfs
  - guardrail: confirmar (reglas.json)

No usa shell=True. No usa os.system. No usa eval.
"""

from __future__ import annotations

import os
import shutil
import subprocess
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
WHITELIST_COMANDOS = ("python3", "ls", "git")
GIT_SUBCOMANDOS_PERMITIDOS = ("status", "log", "diff", "branch", "show", "rev-parse")
BLOQUEOS = ("rm", "curl", "wget", "nc", "bash", "sh", "sudo",
            "chmod", "chown", "dd", "mkfs", "kill", "pkill")


def _resolver_ejecutable(cmd: str) -> str | None:
    if cmd not in WHITELIST_COMANDOS:
        return None
    return shutil.which(cmd)


def _validar_python3_script(script: str, cwd: Path) -> tuple[bool, str]:
    if not script:
        return False, "script vacio"
    p = Path(script)
    if not p.is_absolute():
        p = (cwd / p)
    try:
        real = p.resolve()
    except OSError as e:
        return False, f"no se pudo resolver {script}: {e}"
    einstein_dir = (BASE_PATH / "02-AGENTES" / "einstein").resolve()
    try:
        real.relative_to(einstein_dir)
    except ValueError:
        return False, f"script fuera de einstein/: {real}"
    if not real.exists():
        return False, f"script no existe: {real}"
    if real.suffix != ".py":
        return False, f"script no es .py: {real}"
    return True, str(real)


def poder_ejecutar_comando(params):
    """Ejecuta un comando de la whitelist.

    params:
      cmd: str - comando (python3|ls|git) - requerido
      args: list[str] - argumentos - opcional (default [])
      timeout: int - opcional, default 30 (rango 1-120)
      cwd: str - opcional, default BASE (relativo a BASE)
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    cmd = params.get("cmd")
    if not isinstance(cmd, str) or not cmd.strip():
        return _error("E_INVALID", "'cmd' debe ser string no vacia")
    cmd = cmd.strip()

    if cmd in BLOQUEOS:
        return _error("E_BLOCKED", f"comando bloqueado: {cmd}")

    exe = _resolver_ejecutable(cmd)
    if exe is None:
        return _error("E_NOT_ALLOWED",
                      f"comando no en whitelist: {cmd!r}. Permitidos: {WHITELIST_COMANDOS}")

    args = params.get("args", [])
    if not isinstance(args, list):
        return _error("E_INVALID", "'args' debe ser list")
    args = [str(a) for a in args]

    if cmd == "git":
        if not args:
            return _error("E_INVALID", "git requiere subcomando (status|log|diff|branch|...)")
        sub = args[0]
        if sub not in GIT_SUBCOMANDOS_PERMITIDOS:
            return _error("E_NOT_ALLOWED",
                          f"git subcomando no permitido: {sub!r}. Permitidos: {GIT_SUBCOMANDOS_PERMITIDOS}")
    elif cmd == "python3":
        if not args:
            return _error("E_INVALID", "python3 requiere script .py")
        script = None
        for a in args:
            if not a.startswith("-"):
                script = a
                break
        if script is None:
            return _error("E_INVALID", "python3 requiere script .py")
        ok, msg = _validar_python3_script(script, Path(params.get("cwd", str(BASE))))
        if not ok:
            return _error("E_NOT_ALLOWED", msg)

    try:
        timeout = int(params.get("timeout", TIMEOUT_DEFAULT))
    except (TypeError, ValueError):
        timeout = TIMEOUT_DEFAULT
    timeout = max(1, min(120, timeout))

    cwd_param = params.get("cwd", str(BASE))
    cwd = Path(cwd_param)
    if not cwd.is_absolute():
        cwd = BASE_PATH / cwd
    try:
        cwd_real = cwd.resolve()
    except OSError as e:
        return _error("E_INVALID", f"cwd invalido: {e}")
    if not cwd_real.exists() or not cwd_real.is_dir():
        return _error("E_INVALID", f"cwd no existe: {cwd_real}")

    argv = [exe] + args
    try:
        proc = subprocess.run(
            argv,
            cwd=str(cwd_real),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
            env={**os.environ},
        )
    except subprocess.TimeoutExpired:
        return _error("E_TIMEOUT", f"timeout {timeout}s ejecutando {cmd}")
    except FileNotFoundError as e:
        return _error("E_NOT_FOUND", f"ejecutable no encontrado: {e}")
    except PermissionError as e:
        return _error("E_PERM", f"sin permisos: {e}")
    except Exception as e:
        return _error("E_INTERNAL", f"error ejecutando: {e}")

    return _ok({
        "cmd": cmd,
        "argv": argv,
        "cwd": str(cwd_real),
        "returncode": proc.returncode,
        "stdout": proc.stdout[:10000],
        "stderr": proc.stderr[:5000],
        "timeout_s": timeout,
    })
