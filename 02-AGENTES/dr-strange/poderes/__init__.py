"""Registro de poderes de DR-STRANGE."""

_REGISTRO = {}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


# Motor DEFINIDO: Gemini (ver motor/llm.py y docs/LLM_PENDIENTE.md).
# Siguen prohibidas las ejecuciones financieras reales (real_execution=false).


def invocar(nombre, params=None):
    if params is None:
        params = {}
    fn = _REGISTRO.get(nombre)
    try:
        from motor import registro as _reg
    except Exception:
        _reg = None
    if fn is None:
        if _reg:
            _reg.registrar("invocar", {"poder": nombre, "estado": "E_NOT_IMPLEMENTED"},
                           archivo="poderes")
        return {"status": "error", "cerebro": "dr-strange",
                "error": {"code": "E_NOT_IMPLEMENTED", "detail": str(nombre)}}
    try:
        res = fn(params)
        if _reg:
            _reg.registrar("invocar", {
                "poder": nombre,
                "estado": "ok" if res.get("status") == "ok" else "error",
                "codigo": (res.get("error") or {}).get("code"),
            }, archivo="poderes")
        return res
    except Exception as e:
        if _reg:
            _reg.registrar("invocar", {"poder": nombre, "estado": "E_INTERNAL",
                                       "detalle": "%s: %s" % (type(e).__name__, e)},
                           archivo="poderes")
        return {"status": "error", "cerebro": "dr-strange",
                "error": {"code": "E_INTERNAL", "detail": "%s: %s" % (type(e).__name__, e)}}


# ---- registro de poderes ----
from . import poder_listar_fundamentos as _lf
_registrar("listar_fundamentos", _lf.poder_listar_fundamentos)

from . import poder_estado_fundamento as _ef
_registrar("estado_fundamento", _ef.poder_estado_fundamento)

from . import poder_listar_skills as _ls
_registrar("listar_skills", _ls.poder_listar_skills)


from . import poder_consultar_llm as _cl
_registrar("consultar_llm", _cl.poder_consultar_llm)
