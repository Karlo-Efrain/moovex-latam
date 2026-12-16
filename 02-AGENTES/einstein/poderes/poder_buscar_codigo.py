"""
poder_buscar_codigo — grep estructurado sobre 02-AGENTES/einstein/

Modos:
  archivos     — lista archivos que matchean un regex de nombre
  funciones    — encuentra def <nombre>
  clases       — encuentra class <nombre>
  variables    — encuentra asignaciones <nombre> =
  referencias  — encuentra usos de <nombre> (cualquier aparición)
  texto        — búsqueda libre de un patrón (regex opcional)

Solo LEE. No escribe, no borra.
Solo opera dentro de 02-AGENTES/einstein/ (guard propio, defensa en profundidad).
No usa shell=True. Imports relativos.
"""
import os
import re
import shutil
import subprocess



# Raíz canónica de Einstein: TODO lo que este poder puede leer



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

RAIZ_EINSTEIN = os.path.join(BASE, "02-AGENTES", "einstein")

EXT_CODIGO = (".py", ".js", ".ts", ".sh", ".yaml", ".yml", ".json", ".md", ".txt")

MAX_ARCHIVOS = 5000
MAX_RESULTADOS = 200
MAX_LINEA = 400


def _normalizar_extensiones(extensiones):
    """Devuelve tupla de extensiones. Acepta None, lista o tupla."""
    if extensiones is None:
        return EXT_CODIGO
    if isinstance(extensiones, str):
        return (extensiones,)
    return tuple(extensiones)


def _rg_disponible():
    return shutil.which("rg") is not None


def _iter_archivos(raiz, extensiones=None):
    """os.walk con límites. extensiones: tupla o None. Devuelve rutas absolutas."""
    ext = _normalizar_extensiones(extensiones)
    out = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames
                       if d not in ("__pycache__", ".git", "venv", ".venv",
                                    "snapshots", "basurero", "cuarentena")]
        for fn in filenames:
            if ext and not fn.endswith(ext):
                continue
            out.append(os.path.join(dirpath, fn))
            if len(out) >= MAX_ARCHIVOS:
                return out
    return out


def _lineas_match(ruta, patron_re, max_res=MAX_RESULTADOS):
    res = []
    try:
        with open(ruta, "r", encoding="utf-8", errors="replace") as f:
            for i, linea in enumerate(f, 1):
                if patron_re.search(linea):
                    res.append((i, linea.rstrip("\n")[:MAX_LINEA]))
                    if len(res) >= max_res:
                        break
    except Exception:
        pass
    return res


def _buscar_con_rg(patron, raiz, extensiones):
    """Intento con ripgrep. extensiones: tupla. Devuelve lista de dicts o None."""
    if not _rg_disponible():
        return None
    argv = ["rg", "--no-heading", "--line-number", "--color", "never"]
    ext = _normalizar_extensiones(extensiones)
    if ext:
        for e in ext:
            argv += ["--glob", "*" + e]
    argv += [patron, raiz]
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=10)
    except Exception:
        return None
    if p.returncode not in (0, 1):
        return None
    out = []
    for linea in p.stdout.splitlines():
        partes = linea.split(":", 2)
        if len(partes) < 3:
            continue
        ruta, num, texto = partes[0], partes[1], partes[2]
        try:
            num_i = int(num)
        except Exception:
            continue
        out.append({"ruta": ruta, "linea": num_i, "texto": texto[:MAX_LINEA]})
        if len(out) >= MAX_RESULTADOS:
            break
    return out


def _dentro_de_einstein(raiz_abs):
    """True si raiz_abs está dentro de 02-AGENTES/einstein/."""
    n_raiz = os.path.normpath(os.path.realpath(raiz_abs))
    n_ein = os.path.normpath(os.path.realpath(RAIZ_EINSTEIN))
    return n_raiz == n_ein or n_raiz.startswith(n_ein + os.sep)


def poder_buscar_codigo(params):
    """
    Busca en el código de Einstein (solo dentro de 02-AGENTES/einstein/).

    params:
      modo        (str, req) — archivos|funciones|clases|variables|referencias|texto
      patron      (str, req) — nombre o regex a buscar
      raiz        (str, opt) — subruta dentro de 02-AGENTES/einstein/
                               (default: 02-AGENTES/einstein)
      extensiones (list, opt) — [".py"] etc. (default: EXT_CODIGO)
      max         (int, opt) — máx resultados (default 50, tope 200)
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    modo = params.get("modo")
    patron = params.get("patron")
    if modo not in ("archivos", "funciones", "clases", "variables",
                    "referencias", "texto"):
        return _error("E_INVALID",
                      "modo invalido: " + str(modo) +
                      " (archivos|funciones|clases|variables|referencias|texto)")
    if not patron or not isinstance(patron, str):
        return _error("E_INVALID", "patron (str) es requerido")

    raiz_rel = params.get("raiz", "02-AGENTES/einstein")
    raiz = os.path.join(BASE, raiz_rel)

    # Guard 1: dentro de BASE o TMP (ruta_permitida devuelve bool)
    if not ruta_permitida(raiz):
        return _error("E_FORBIDDEN", "raiz no permitida: " + raiz)

    # Guard 2: solo dentro de 02-AGENTES/einstein/ (defensa en profundidad)
    if not _dentro_de_einstein(raiz):
        return _error(
            "E_FORBIDDEN",
            "poder_buscar_codigo solo busca dentro de 02-AGENTES/einstein/ "
            "(recibido: " + raiz_rel + ")"
        )

    if not os.path.isdir(raiz):
        return _error("E_NOT_FOUND", "raiz no existe: " + raiz)

    extensiones = params.get("extensiones")
    if extensiones is not None and not isinstance(extensiones, (list, tuple, str)):
        return _error("E_INVALID", "extensiones debe ser lista o tupla")
    extensiones = _normalizar_extensiones(extensiones)

    try:
        max_res = int(params.get("max", 50))
    except Exception:
        max_res = 50
    max_res = max(1, min(max_res, MAX_RESULTADOS))

    # --- modo archivos: match por nombre ---
    if modo == "archivos":
        try:
            rx = re.compile(patron)
        except re.error as e:
            return _error("E_INVALID", "regex invalida: " + str(e))
        archivos = _iter_archivos(raiz, extensiones)
        hits = []
        for a in archivos:
            if rx.search(os.path.basename(a)):
                hits.append({"ruta": a, "rel": os.path.relpath(a, BASE)})
                if len(hits) >= max_res:
                    break
        return _ok({"modo": modo, "patron": patron, "raiz": raiz,
                    "total": len(hits), "resultados": hits})

    # --- modos estructurados: construir regex ---
    if modo == "funciones":
        regex = r"^\s*(async\s+)?def\s+" + re.escape(patron) + r"\b"
    elif modo == "clases":
        regex = r"^\s*class\s+" + re.escape(patron) + r"\b"
    elif modo == "variables":
        regex = r"^\s*" + re.escape(patron) + r"\s*="
    elif modo == "referencias":
        regex = r"\b" + re.escape(patron) + r"\b"
    else:  # texto
        regex = patron

    try:
        rx = re.compile(regex)
    except re.error as e:
        return _error("E_INVALID", "regex invalida: " + str(e))

    rg_hits = _buscar_con_rg(rx.pattern, raiz, extensiones)
    fuente = "rg" if rg_hits is not None else "python"

    if rg_hits is not None:
        resultados = rg_hits[:max_res]
    else:
        archivos = _iter_archivos(raiz, extensiones)
        resultados = []
        for a in archivos:
            for num, texto in _lineas_match(a, rx, max_res - len(resultados)):
                resultados.append({
                    "ruta": a,
                    "rel": os.path.relpath(a, BASE),
                    "linea": num,
                    "texto": texto,
                })
                if len(resultados) >= max_res:
                    break
            if len(resultados) >= max_res:
                break

    return _ok({
        "modo": modo,
        "patron": patron,
        "raiz": raiz,
        "fuente": fuente,
        "total": len(resultados),
        "resultados": resultados,
    })
