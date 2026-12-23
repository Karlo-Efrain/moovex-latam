"""Registro de poderes de DR-STRANGE."""
import uuid

_REGISTRO = {}
_CON_MEMORIA = ("consultar_llm", "ejecutar_skill")


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


# Motor DEFINIDO: Gemini (ver motor/llm.py y docs/LLM.md).
# Siguen prohibidas las ejecuciones financieras reales (real_execution=false).


def invocar(nombre, params=None):
    if params is None:
        params = {}
    request_id = None
    if nombre in _CON_MEMORIA and isinstance(params, dict):
        params = dict(params)
        request_id = params.get("request_id") or uuid.uuid4().hex
        params["request_id"] = request_id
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
        if request_id:
            try:
                from motor import memoria
                memoria.registrar_invocacion(nombre, params, res, request_id)
            except Exception:
                pass
            if isinstance(res, dict):
                res["request_id"] = request_id
                if isinstance(res.get("data"), dict):
                    res["data"]["request_id"] = request_id
        return res
    except Exception as e:
        if _reg:
            _reg.registrar("invocar", {"poder": nombre, "estado": "E_INTERNAL",
                                       "detalle": "%s: %s" % (type(e).__name__, e)},
                           archivo="poderes")
        out = {"status": "error", "cerebro": "dr-strange",
               "error": {"code": "E_INTERNAL", "detail": "%s: %s" % (type(e).__name__, e)}}
        if request_id:
            out["request_id"] = request_id
            try:
                from motor import memoria
                memoria.registrar_invocacion(nombre, params, out, request_id)
            except Exception:
                pass
        return out


# ---- registro de poderes ----
from . import poder_listar_fundamentos as _lf
_registrar("listar_fundamentos", _lf.poder_listar_fundamentos)

from . import poder_estado_fundamento as _ef
_registrar("estado_fundamento", _ef.poder_estado_fundamento)

from . import poder_listar_skills as _ls
_registrar("listar_skills", _ls.poder_listar_skills)

from . import poder_consultar_investigacion as _ci
_registrar("consultar_investigacion", _ci.poder_consultar_investigacion)

from . import poder_consultar_memoria as _cm
_registrar("consultar_memoria", _cm.poder_consultar_memoria)

from . import poder_gestionar_aprendizaje as _ga
_registrar("gestionar_aprendizaje", _ga.poder_gestionar_aprendizaje)

from . import poder_gestionar_costos as _gc
_registrar("gestionar_costos", _gc.poder_gestionar_costos)


from . import poder_consultar_llm as _cl
_registrar("consultar_llm", _cl.poder_consultar_llm)

from . import poder_ejecutar_skill as _es
_registrar("ejecutar_skill", _es.poder_ejecutar_skill)

from .datos import poder_datos_tradingview as _dtv
_registrar("datos_tradingview", _dtv.poder_datos_tradingview)

from .datos import poder_datos_coingecko as _dcg
_registrar("datos_coingecko", _dcg.poder_datos_coingecko)

from .datos import poder_datos_binance as _dbn
_registrar("datos_binance", _dbn.poder_datos_binance)

from .datos import poder_datos_coinbase as _dcb
_registrar("datos_coinbase", _dcb.poder_datos_coinbase)

from .datos import poder_datos_treasury as _m_treasury
_registrar("datos_treasury", _m_treasury.poder_datos_treasury)

from .datos import poder_datos_kraken as _m_kraken
_registrar("datos_kraken", _m_kraken.poder_datos_kraken)

from .datos import poder_datos_sec as _m_sec
_registrar("datos_sec", _m_sec.poder_datos_sec)

from .datos import poder_datos_cftc as _m_cftc
_registrar("datos_cftc", _m_cftc.poder_datos_cftc)

from .datos import poder_datos_defillama as _m_defillama
_registrar("datos_defillama", _m_defillama.poder_datos_defillama)

from .datos import poder_datos_worldbank as _m_worldbank
_registrar("datos_worldbank", _m_worldbank.poder_datos_worldbank)

from .datos import poder_historico_activos as _hact
_registrar("historico_activos", _hact.poder_historico_activos)

from .datos import poder_datos_coinmetrics as _m_coinmetrics
_registrar("datos_coinmetrics", _m_coinmetrics.poder_datos_coinmetrics)

from .datos import poder_datos_red_bitcoin as _m_red_bitcoin
_registrar("datos_red_bitcoin", _m_red_bitcoin.poder_datos_red_bitcoin)

from .datos import poder_datos_dexscreener as _m_dexscreener
_registrar("datos_dexscreener", _m_dexscreener.poder_datos_dexscreener)

from .datos import poder_datos_coinmarketcap as _m_cmc
_registrar("datos_coinmarketcap", _m_cmc.poder_datos_coinmarketcap)
