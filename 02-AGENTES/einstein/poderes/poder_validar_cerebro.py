"""
poder_validar_cerebro — smoke test AST/LSP post-creacion.

  1. estructura  — carpeta poderes/, _comun.py, __init__.py, AGENTE.md,
                   README.md, main.py/<nombre>.py, config.yaml
  2. sintaxis    — ast.parse de todos los .py (sin ejecutar)
  3. registro    — importa poderes.listar() del cerebro (sin ejecutar poderes)
  4. puerto      — opcional: si se pasa `puerto`, verifica libre/colision
  5. smoke       — opcional: si se pasa `smoke: true` y el cerebro es einstein,
                   invoca poder_leer_archivo sobre AGENTE.md

Solo LEE. No escribe, no borra.
No usa sys.path.insert — carga el modulo con importlib.util.
"""
import ast
import importlib.util
import os
import sys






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

EXCLUIR = {"__pycache__"}

AGENTES_DIR = os.path.join(BASE, "02-AGENTES")

# Archivos minimos esperados en un cerebro
ARCHIVOS_MIN = ("AGENTE.md", "README.md", "config.yaml")


def _cerebro_path(nombre):
    """Devuelve ruta absoluta del cerebro o None si no valido."""
    if not nombre or not isinstance(nombre, str):
        return None
    if nombre in EXCLUIR:
        return None
    ruta = os.path.join(AGENTES_DIR, nombre)
    if not os.path.isdir(ruta):
        return None
    return ruta


def _check_estructura(raiz, nombre):
    """Verifica archivos/carpetas minimas."""
    faltan = []
    if not os.path.isdir(os.path.join(raiz, "poderes")):
        faltan.append("poderes/")
    poderes_dir = os.path.join(raiz, "poderes")
    # _comun.py ya NO es obligatorio: Einstein es autocontenido (cada poder
    # tiene su propio _ok/_error/BASE/ruta_permitida). __init__.py si.
    if not os.path.isfile(os.path.join(poderes_dir, "__init__.py")):
        faltan.append("poderes/__init__.py")
    for f in ARCHIVOS_MIN:
        if not os.path.isfile(os.path.join(raiz, f)):
            faltan.append(f)
    # main.py o <nombre>.py (entrypoint)
    if not (os.path.isfile(os.path.join(raiz, "main.py"))
            or os.path.isfile(os.path.join(raiz, nombre + ".py"))):
        faltan.append("main.py o " + nombre + ".py")
    return {"ok": len(faltan) == 0, "faltan": faltan}


def _iter_py(raiz):
    """Itera .py dentro de raiz (excluye __pycache__, venv, snapshots, basurero)."""
    out = []
    for dp, dn, fn in os.walk(raiz):
        dn[:] = [d for d in dn
                 if d not in ("__pycache__", ".git", "venv", ".venv",
                              "snapshots", "basurero", "cuarentena")]
        for f in fn:
            if f.endswith(".py"):
                out.append(os.path.join(dp, f))
    return out


def _check_sintaxis(raiz):
    """ast.parse de todos los .py. Devuelve {ok, total, errores: [{ruta, error}]}."""
    errores = []
    archivos = _iter_py(raiz)
    for ruta in archivos:
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                src = f.read()
            ast.parse(src, filename=ruta)
        except SyntaxError as e:
            errores.append({"ruta": ruta, "error": "SyntaxError: " + str(e)})
        except Exception as e:
            errores.append({"ruta": ruta, "error": type(e).__name__ + ": " + str(e)})
    return {"ok": len(errores) == 0, "total": len(archivos), "errores": errores}


def _check_registro(raiz):
    """Importa poderes.listar() del cerebro sin sys.path.insert."""
    init_path = os.path.join(raiz, "poderes", "__init__.py")
    if not os.path.isfile(init_path):
        return {"ok": False, "error": "poderes/__init__.py no existe"}

    # Nombre de modulo unico para no colisionar con 'poderes' de Einstein
    mod_name = "_validar_" + os.path.basename(raiz) + "_poderes"

    try:
        spec = importlib.util.spec_from_file_location(mod_name, init_path)
        if spec is None or spec.loader is None:
            return {"ok": False, "error": "no se pudo crear spec"}
        mod = importlib.util.module_from_spec(spec)
        # Registrar en sys.modules temporalmente (importlib lo necesita para
        # imports relativos dentro del paquete)
        sys.modules[mod_name] = mod
        try:
            spec.loader.exec_module(mod)
        except Exception as e:
            sys.modules.pop(mod_name, None)
            return {"ok": False, "error": type(e).__name__ + ": " + str(e)}
        listar = getattr(mod, "listar", None)
        if not callable(listar):
            return {"ok": False, "error": "listar() no existe o no es callable"}
        try:
            poderes = listar()
        except Exception as e:
            return {"ok": False, "error": "listar() fallo: " + type(e).__name__ + ": " + str(e)}
        return {"ok": True, "total": len(poderes), "poderes": list(poderes)}
    finally:
        # Limpiar sys.modules para no dejar basura
        sys.modules.pop(mod_name, None)


def _check_puerto(nombre, puerto):
    """Verifica puerto libre/colision (logica simplificada, sin invocar otro poder)."""
    if puerto is None:
        return {"ok": None, "motivo": "no se paso puerto"}
    try:
        puerto = int(puerto)
    except Exception:
        return {"ok": False, "error": "puerto no es entero"}
    if puerto < 1 or puerto > 65535:
        return {"ok": False, "error": "puerto fuera de rango (1-65535)"}

    # Buscar si otro cerebro declara ese puerto (escaneo simple)
    ocupado_por = None
    for d in os.listdir(AGENTES_DIR):
        if d in EXCLUIR:
            continue
        r = os.path.join(AGENTES_DIR, d)
        if not os.path.isdir(r):
            continue
        for py in _iter_py(r):
            try:
                with open(py, "r", encoding="utf-8", errors="replace") as f:
                    for _ in range(100):
                        linea = f.readline()
                        if not linea:
                            break
                        if "http://" in linea or "https://" in linea:
                            continue
                        if ":" in linea and str(puerto) in linea:
                            if any(n in linea for n in ("PUERTO", "PORT", "puerto", "port")):
                                ocupado_por = d
                                break
            except Exception:
                pass
            if ocupado_por:
                break
        if ocupado_por:
            break

    # TCP check
    import socket
    escucha = False
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        escucha = s.connect_ex(("127.0.0.1", puerto)) == 0
        s.close()
    except Exception:
        pass

    libre = (ocupado_por is None) and (not escucha)
    return {
        "ok": libre,
        "puerto": puerto,
        "libre": libre,
        "ocupado_por": ocupado_por,
        "escucha": escucha,
    }


def _check_smoke(nombre):
    """Smoke test solo para einstein: invoca poder_leer_archivo sobre AGENTE.md."""
    if nombre != "einstein":
        return {"ok": None, "motivo": "smoke solo para einstein (no se invocan poderes de otros cerebros)"}
    try:
        # Importar el poder de Einstein desde su propio paquete (ya cargado)
        from .poder_leer_archivo import poder_leer_archivo
        r = poder_leer_archivo({"ruta": "02-AGENTES/einstein/AGENTE.md"})
        return {"ok": r.get("status") == "ok", "status": r.get("status"),
                "error": r.get("error")}
    except Exception as e:
        return {"ok": False, "error": type(e).__name__ + ": " + str(e)}


def poder_validar_cerebro(params):
    """

    params:
      puerto  (int, opt) — si se pasa, verifica puerto libre/colision
      smoke   (bool, opt) — si True y cerebro=einstein, invoca poder_leer_archivo
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    nombre = params.get("cerebro")
    if not nombre or not isinstance(nombre, str):
        return _error("E_INVALID", "cerebro (str) es requerido")
    if nombre in EXCLUIR:
        return _error("E_FORBIDDEN",
                      "cerebro excluido del validador: " + nombre)

    raiz = _cerebro_path(nombre)
    if raiz is None:
        return _error("E_NOT_FOUND", "cerebro no existe en 02-AGENTES/: " + nombre)

    if not ruta_permitida(raiz):
        return _error("E_FORBIDDEN", "ruta no permitida: " + raiz)

    checks = {}
    checks["estructura"] = _check_estructura(raiz, nombre)
    checks["sintaxis"] = _check_sintaxis(raiz)
    checks["registro"] = _check_registro(raiz)

    if "puerto" in params and params.get("puerto") is not None:
        checks["puerto"] = _check_puerto(nombre, params.get("puerto"))

    if params.get("smoke"):
        checks["smoke"] = _check_smoke(nombre)

    errores = []
    if not checks["estructura"]["ok"]:
        errores.append("estructura: faltan " + ", ".join(checks["estructura"]["faltan"]))
    if not checks["sintaxis"]["ok"]:
        errores.append("sintaxis: " + str(len(checks["sintaxis"]["errores"])) + " archivos con error")
    if not checks["registro"]["ok"]:
        errores.append("registro: " + str(checks["registro"].get("error")))

    ok = len(errores) == 0

    return _ok({
        "cerebro": nombre,
        "ruta": raiz,
        "ok": ok,
        "checks": checks,
        "errores": errores,
    })
