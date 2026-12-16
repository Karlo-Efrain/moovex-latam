"""
poder_verificar_puerto_y_colision — valida puerto libre y nombre sin colisión.

Solo LEE. No escribe, no borra.
y nombres de cerebros existentes. También prueba conexión TCP local al puerto.

params:
  puerto  (int, opt) — puerto a verificar (ej. 5106)
  nombre  (str, opt) — nombre de cerebro a verificar (ej. "einstein")

return:
  {status: ok, data: {
     puerto, libre, en_uso_por,
     nombre, nombre_valido, colisiona, cerebro_existente,
     puertos_ocupados (dict nombre->puerto),
     cerebros_existentes (list)
  }}
"""
import os
import re
import socket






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

# Nombres de cerebro permitidos: minúsculas, dígitos, underscore, 3-31 chars
RE_NOMBRE = re.compile(r"^[a-z][a-z0-9_]{2,30}$")


# Patrón para detectar puerto PROPIO declarado en archivos de cerebro.
# No capturamos URLs de health (127.0.0.1:<puerto>) porque esas son de
# SERVICIOS (otros cerebros/bus), no el puerto de escucha del cerebro.
RE_PUERTO = re.compile(r"(?:PUERTO|PORT|puerto|port)\s*[:=]\s*(\d{4,5})")

# Nombres de servicios del mesh: si una linea los menciona, no es puerto propio.

# Timeout corto para probar si algo escucha
TCP_TIMEOUT = 0.3


def _cerebros_existentes():
    if not os.path.isdir(AGENTES_DIR):
        return []
    out = []
    for d in sorted(os.listdir(AGENTES_DIR)):
        if d in EXCLUIR:
            continue
        ruta = os.path.join(AGENTES_DIR, d)
        if os.path.isdir(ruta):
            out.append(d)
    return out


def _puerto_de_cerebro(nombre):
    """Busca el puerto declarado en los archivos del cerebro. Devuelve int o None."""
    raiz = os.path.join(AGENTES_DIR, nombre)
    if not os.path.isdir(raiz):
        return None
    # Archivos candidatos (solo lectura, con límites)
    candidatos = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames
                       if d not in ("__pycache__", ".git", "venv", ".venv",
                                    "snapshots", "basurero", "cuarentena")]
        for fn in filenames:
            if fn.endswith((".py", ".yaml", ".yml", ".json", ".md", ".txt")):
                candidatos.append(os.path.join(dirpath, fn))
        if len(candidatos) >= 200:
            break
    for ruta in candidatos:
        try:
            with open(ruta, "r", encoding="utf-8", errors="replace") as f:
                for _ in range(200):  # primeras 200 líneas por archivo
                    linea = f.readline()
                    if not linea:
                        break
                    # Ignorar lineas que sean de SERVICIOS o URLs de health
                    if ("http://" in linea or "https://" in linea
                            or any(n in linea for n in _SERVICIOS_NOMBRES)):
                        continue
                    m = RE_PUERTO.search(linea)
                    if m:
                        try:
                            return int(m.group(1))
                        except Exception:
                            pass
        except Exception:
            continue
    return None


def _puertos_ocupados():
    """dict nombre->puerto de todos los cerebros existentes."""
    out = {}
    for n in _cerebros_existentes():
        p = _puerto_de_cerebro(n)
        if p is not None:
            out[n] = p
    return out


def _tcp_escucha(puerto):
    """True si algo acepta conexión TCP en 127.0.0.1:puerto."""
    s = None
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(TCP_TIMEOUT)
        return s.connect_ex(("127.0.0.1", int(puerto))) == 0
    except Exception:
        return False
    finally:
        if s is not None:
            try:
                s.close()
            except Exception:
                pass


def poder_verificar_puerto_y_colision(params):
    """
    Verifica si un puerto está libre y si un nombre de cerebro colisiona.

    params:
      puerto (int, opt) — puerto a verificar
      nombre (str, opt) — nombre de cerebro a verificar
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    # --- validar puerto ---
    puerto = params.get("puerto")
    if puerto is not None:
        try:
            puerto = int(puerto)
        except Exception:
            return _error("E_INVALID", "puerto debe ser entero")
        if puerto < 1 or puerto > 65535:
            return _error("E_INVALID", "puerto fuera de rango (1-65535)")

    # --- validar nombre ---
    nombre = params.get("nombre")
    if nombre is not None and not isinstance(nombre, str):
        return _error("E_INVALID", "nombre debe ser str")

    # --- mapa de puertos existentes ---
    ocupados = _puertos_ocupados()
    cerebros = _cerebros_existentes()

    # --- analizar puerto ---
    libre = None
    en_uso_por = None
    if puerto is not None:
        # 1) ¿Algún cerebro declara este puerto?
        for n, p in ocupados.items():
            if p == puerto:
                en_uso_por = n
                break
        # 2) ¿Algo escucha en ese puerto?
        escucha = _tcp_escucha(puerto)
        libre = (en_uso_por is None) and (not escucha)
        if libre is False and en_uso_por is None and escucha:
            en_uso_por = "<proceso desconocido escuchando>"

    # --- analizar nombre ---
    nombre_valido = None
    colisiona = None
    cerebro_existente = None
    if nombre is not None:
        nombre_valido = bool(RE_NOMBRE.match(nombre))
        cerebro_existente = nombre in cerebros
        colisiona = cerebro_existente

    return _ok({
        "puerto": puerto,
        "libre": libre,
        "en_uso_por": en_uso_por,
        "nombre": nombre,
        "nombre_valido": nombre_valido,
        "colisiona": colisiona,
        "cerebro_existente": cerebro_existente,
        "puertos_ocupados": ocupados,
        "cerebros_existentes": cerebros,
    })
