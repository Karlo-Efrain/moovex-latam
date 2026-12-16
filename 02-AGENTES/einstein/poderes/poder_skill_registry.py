"""
poder_skill_registry — registro/consulta de skills por cerebro.

Registro persistente en 02-AGENTES/einstein/data/skills_registry.json.
Estructura: {cerebro: {skill: {descripcion, archivo, creado_en, actualizado_en}}}

Modos:
  registrar — anade/actualiza una skill para un cerebro
  consultar — devuelve skills de un cerebro (o todas)
  listar    — lista cerebros con skills registradas
  borrar    — NO implementado (regla: no borrar)

Solo escribe en 02-AGENTES/einstein/data/skills_registry.json (guard 2).
No toca el codigo de otros cerebros (solo lee su existencia para validar).
"""
import json
import os
import re
from datetime import datetime, timezone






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

RAIZ_EINSTEIN = os.path.join(BASE, "02-AGENTES", "einstein")
REGISTRY_DIR = os.path.join(RAIZ_EINSTEIN, "data")
REGISTRY_PATH = os.path.join(REGISTRY_DIR, "skills_registry.json")

AGENTES_DIR = os.path.join(BASE, "02-AGENTES")

RE_SKILL = re.compile(r"^[a-z][a-z0-9_]{2,40}$")
RE_CEREBRO = re.compile(r"^[a-z][a-z0-9_]{2,30}$")


def _dentro_de_einstein(ruta_abs):
    """True si ruta_abs esta dentro de 02-AGENTES/einstein/."""
    n_raiz = os.path.normpath(os.path.realpath(ruta_abs))
    n_ein = os.path.normpath(os.path.realpath(RAIZ_EINSTEIN))
    return n_raiz == n_ein or n_raiz.startswith(n_ein + os.sep)


def _cargar():
    """Carga el registry. Si no existe, devuelve {}."""
    if not os.path.isfile(REGISTRY_PATH):
        return {}
    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return {}
        return data
    except Exception:
        return {}


def _guardar(data):
    """Escritura atomica: .tmp + os.replace. Devuelve (ok, error)."""
    try:
        os.makedirs(REGISTRY_DIR, exist_ok=True)
    except Exception as e:
        return False, "no se pudo crear REGISTRY_DIR: " + str(e)
    tmp = REGISTRY_PATH + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
        os.replace(tmp, REGISTRY_PATH)
        return True, None
    except Exception as e:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except Exception:
            pass
        return False, "no se pudo guardar registry: " + str(e)


def _cerebro_existe(nombre):
    """True si el cerebro existe en 02-AGENTES/ y no esta excluido."""
    if not nombre or not isinstance(nombre, str):
        return False
    if nombre in EXCLUIR:
        return False
    return os.path.isdir(os.path.join(AGENTES_DIR, nombre))


def poder_skill_registry(params):
    """
    Registro/consulta de skills por cerebro.

    params:
      modo        (str, req) — registrar|consultar|listar|borrar
      cerebro     (str, req si registrar|consultar) — nombre del cerebro
      skill       (str, req si registrar) — nombre de la skill
      descripcion (str, opt si registrar) — descripcion (max 200)
      archivo     (str, opt si registrar) — ruta relativa del archivo de la skill
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    modo = params.get("modo")
    if modo not in ("registrar", "consultar", "listar", "borrar"):
        return _error("E_INVALID", "modo invalido: " + str(modo) +
                      " (registrar|consultar|listar|borrar)")

    if modo == "borrar":
        return _error("E_NOT_IMPLEMENTED",
                      "borrar no implementado: regla de no borrar en esta sesion")

    # --- listar ---
    if modo == "listar":
        data = _cargar()
        cerebros = sorted(data.keys())
        resumen = []
        for c in cerebros:
            skills = data.get(c, {})
            resumen.append({
                "cerebro": c,
                "total_skills": len(skills),
                "skills": sorted(skills.keys()),
            })
        return _ok({"total_cerebros": len(cerebros), "cerebros": resumen})

    # --- consultar ---
    if modo == "consultar":
        cerebro = params.get("cerebro")
        data = _cargar()
        if cerebro is not None:
            if not isinstance(cerebro, str):
                return _error("E_INVALID", "cerebro debe ser str")
            skills = data.get(cerebro, {})
            return _ok({
                "cerebro": cerebro,
                "total_skills": len(skills),
                "skills": skills,
            })
        return _ok({"total_cerebros": len(data), "registry": data})

    # --- registrar ---
    cerebro = params.get("cerebro")
    skill = params.get("skill")
    if not cerebro or not isinstance(cerebro, str):
        return _error("E_INVALID", "cerebro (str) es requerido")
    if not RE_CEREBRO.match(cerebro):
        return _error("E_INVALID", "cerebro invalido (a-z, 0-9, _, 3-31 chars)")
    if cerebro in EXCLUIR:
        return _error("E_FORBIDDEN", "cerebro excluido: " + cerebro)
    if not _cerebro_existe(cerebro):
        return _error("E_NOT_FOUND", "cerebro no existe en 02-AGENTES/: " + cerebro)

    if not skill or not isinstance(skill, str):
        return _error("E_INVALID", "skill (str) es requerida")
    if not RE_SKILL.match(skill):
        return _error("E_INVALID", "skill invalida (a-z, 0-9, _, 3-41 chars)")

    descripcion = params.get("descripcion", "")
    if descripcion is None:
        descripcion = ""
    if not isinstance(descripcion, str):
        return _error("E_INVALID", "descripcion debe ser str")
    if len(descripcion) > 200:
        return _error("E_INVALID", "descripcion max 200 chars")

    archivo = params.get("archivo")
    if archivo is not None and not isinstance(archivo, str):
        return _error("E_INVALID", "archivo debe ser str")

    data = _cargar()
    ahora = datetime.now(timezone.utc).isoformat()
    cerebros_data = data.get(cerebro, {})
    existente = cerebros_data.get(skill)
    if existente is None:
        cerebros_data[skill] = {
            "descripcion": descripcion,
            "archivo": archivo,
            "creado_en": ahora,
            "actualizado_en": ahora,
        }
        accion = "creada"
    else:
        existente["descripcion"] = descripcion
        existente["archivo"] = archivo
        existente["actualizado_en"] = ahora
        accion = "actualizada"
    data[cerebro] = cerebros_data

    ok, err = _guardar(data)
    if not ok:
        return _error("E_IO", err)

    return _ok({
        "cerebro": cerebro,
        "skill": skill,
        "accion": accion,
        "total_skills_cerebro": len(cerebros_data),
        "registry": REGISTRY_PATH,
    })
