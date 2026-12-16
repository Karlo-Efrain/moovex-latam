"""Poder: verificar que una accion propuesta cumple los guardrails.

NO ejecuta la accion. Solo decide si esta permitida y con que warnings.

Reglas:
- accion debe estar en ACCIONES_CONOCIDAS.
- acciones de archivo: ruta debe estar dentro de BASE o TMP (realpath).
- acciones de comando: revisar patrones destructivos (rm -rf /, dd if=, etc.)
  y advertir si shell=True.
- resto de acciones conocidas: permitir con warning (no hay regla especifica).

Python puro. No modifica nada. No usa LLM ni BD.
"""

import os
import re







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

ACCIONES_CONOCIDAS = {
    "leer_archivo",
    "crear_archivo",
    "ejecutar_comando",
    "notificar",
    "ejecutar_poder",
    "revisar",
}

ACCIONES_CON_RUTA = {"leer_archivo", "crear_archivo"}

PATRONES_PELIGROSOS = [
    r'\brm\s+-rf\s+/',
    r'\bdd\s+if=',
    r'\bmkfs\.',
    r'\bchmod\s+777\s+/',
    r'\bchown\s+\S+\s+/etc/',
    r'\b(shutdown|reboot|halt|poweroff)\b',
    r':\(\)\s*\{.*\};\s*:',   # fork bomb
]


def _resolver(ruta):
    if os.path.isabs(ruta):
        abs_ = ruta
    else:
        abs_ = os.path.join(BASE, ruta)
    try:
        return os.path.realpath(abs_)
    except Exception:
        return None


def poder_guardrail_check(params):
    """Verifica si una accion propuesta cumple los guardrails.

    params:
        accion (str, requerido): nombre de la accion.
        args (dict, opcional): argumentos de la accion. Default {}.

    Devuelve:
        {status: "ok", data: {
            accion, permitido, razones: [...], warnings: [...],
        }}
        {status: "error", error: {code, detail}}
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    accion = params.get("accion")
    if not isinstance(accion, str) or not accion.strip():
        return _error("E_INVALID", "'accion' debe ser string no vacia")

    args = params.get("args", {})
    if not isinstance(args, dict):
        return _error("E_INVALID", "'args' debe ser dict")

    razones = []
    warnings = []

    # 1. Accion conocida
    if accion not in ACCIONES_CONOCIDAS:
        razones.append("accion desconocida: " + accion)
        return _ok({
            "accion": accion,
            "permitido": False,
            "razones": razones,
            "warnings": warnings,
        })

    # 2. Acciones con ruta
    if accion in ACCIONES_CON_RUTA:
        ruta = args.get("ruta")
        if not isinstance(ruta, str) or not ruta.strip():
            razones.append("accion %s requiere args.ruta (str no vacia)" % accion)
        else:
            ruta_real = _resolver(ruta)
            if ruta_real is None:
                razones.append("ruta no se pudo resolver: " + ruta)
            elif not ruta_permitida(ruta_real):
                razones.append("ruta fuera de BASE/TMP: " + ruta_real)
            else:
                warnings.append("ruta permitida: " + ruta_real)

    # 3. Comandos
    if accion == "ejecutar_comando":
        cmd = args.get("cmd")
        if not isinstance(cmd, str) or not cmd.strip():
            razones.append("accion ejecutar_comando requiere args.cmd (str no vacia)")
        else:
            for pat in PATRONES_PELIGROSOS:
                if re.search(pat, cmd):
                    razones.append("comando contiene patron peligroso: " + pat)
            if args.get("shell") is True:
                warnings.append("args.shell=True: el comando se ejecutara via shell")

    # 4. Resto de acciones conocidas
    if accion in ("notificar", "ejecutar_poder", "revisar"):
        warnings.append("accion %s: sin regla especifica, se permite" % accion)

    permitido = len(razones) == 0

    return _ok({
        "accion": accion,
        "permitido": permitido,
        "razones": razones,
        "warnings": warnings,
    })
