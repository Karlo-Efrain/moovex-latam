"""Poder ejecutar_skill — ejecuta las skills activas con especificacion completa de DR-STRANGE.

Antes las skills solo estaban listadas (SKILL.json/SKILL.md), sin ningun ejecutor.
Solo las skills con estado active y documento completo son ejecutables. Las fichas
minimas pendientes se rechazan con E_SKILL_PENDIENTE_DE_ESPECIFICACION. Sigue siendo analisis o
simulacion: real_execution=false; no existen acciones financieras reales.

Uso:
  {"skill_id": "DRS-01-001", "entrada": "...", "contexto": "..."}
  {"skill_id": "DRS-01-002", "datos": "..."}
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import _comun as C

FOUNDATIONS = C.BASE / "FOUNDATIONS"
_RE_TV_SIMBOLO = re.compile(r"\b[A-Za-z0-9][A-Za-z0-9_.!-]{0,15}:[A-Za-z0-9_.!-]{1,24}\b")
_RE_SOLO_HORA = re.compile(r"^\d{1,2}:\d{2}(?::\d{2})?$")
_RE_FECHA_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}")


def _iter_skills():
    for p in sorted(FOUNDATIONS.glob("*/skills/*/SKILL.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            d["_dir"] = str(p.parent)
            d["_json"] = str(p)
            d["_md"] = str(p.with_name("SKILL.md"))
            yield d
        except Exception:
            continue


def _norm_nombre(texto):
    """Normaliza para aceptar slug, display_name y name sin depender de mayusculas."""
    return " ".join(str(texto or "").lower().replace("_", " ").replace("-", " ").split())


def resolver_skill(identificador=None, nombre=None):
    """Resuelve por skill_id o por nombre. Devuelve (skill|None, error|None)."""
    ident = str(identificador or "").strip()
    nom = str(nombre or "").strip()
    if not ident and not nom:
        return None, C._error("E_INVALID", "falta skill_id o skill (nombre)")
    encontrados = []
    for s in _iter_skills():
        if ident and str(s.get("skill_id", "")).lower() == ident.lower():
            return s, None
        if nom:
            alias = {_norm_nombre(s.get("name")), _norm_nombre(s.get("slug")),
                     _norm_nombre(s.get("display_name"))}
            if _norm_nombre(nom) in alias:
                encontrados.append(s)
    if nom:
        if len(encontrados) == 1:
            return encontrados[0], None
        if len(encontrados) > 1:
            ids = ", ".join(str(x.get("skill_id")) for x in encontrados)
            return None, C._error("E_AMBIGUOUS",
                                  "nombre repetido; usar skill_id: %s" % ids)
    return None, C._error("E_NOT_FOUND", "skill no existe: %s" % (ident or nom))


def _fundamento(skill):
    for p in sorted(FOUNDATIONS.glob("*/FOUNDATION.json")):
        try:
            f = json.loads(p.read_text(encoding="utf-8"))
            if f.get("id") == skill.get("foundation_id"):
                return f
        except Exception:
            continue
    return {}


def _texto_entrada(params):
    for key in ("entrada", "datos", "consulta", "pregunta", "objetivo"):
        v = params.get(key)
        if v is not None:
            if isinstance(v, str):
                return v.strip()
            return json.dumps(v, ensure_ascii=False)
    return ""


def _simbolos_tradingview(params, entrada):
    try:
        from .datos.poder_datos_tradingview import normalizar_simbolos
    except Exception:
        return []
    valor = (params.get("simbolos") or params.get("simbolos_tradingview")
             or params.get("tickers"))
    simbolos = normalizar_simbolos(valor)
    if not simbolos:
        candidatos = []
        for token in _RE_TV_SIMBOLO.findall(entrada or ""):
            # No confundir horas (23:25), timestamps ISO ni puertos con tickers.
            if _RE_SOLO_HORA.match(token) or _RE_FECHA_ISO.match(token):
                continue
            mercado = token.split(":", 1)[0]
            if len(mercado) < 2 or not any(ch.isalpha() for ch in mercado):
                continue
            candidatos.append(token)
        simbolos = normalizar_simbolos(candidatos)
    return simbolos


def _ids_coingecko(params):
    try:
        from .datos.poder_datos_coingecko import normalizar_ids
    except Exception:
        return []
    valor = (params.get("cripto_ids") or params.get("ids_coingecko")
             or params.get("coingecko_ids") or params.get("monedas_coingecko"))
    return normalizar_ids(valor)


def _simbolos_binance(params):
    try:
        from .datos.poder_datos_binance import normalizar_simbolos
    except Exception:
        return []
    return normalizar_simbolos(params.get("simbolos_binance") or params.get("binance"))


def _productos_coinbase(params):
    try:
        from .datos.poder_datos_coinbase import normalizar_productos
    except Exception:
        return []
    return normalizar_productos(params.get("productos_coinbase") or params.get("coinbase"))


def _prompt_sistema(skill, fundamento):
    input_txt = ", ".join(skill.get("inputs") or []) or "ver ficha SKILL.md"
    output_txt = ", ".join(skill.get("outputs") or []) or "ver ficha SKILL.md"
    purpose = (skill.get("purpose") or skill.get("description")
               or skill.get("subcategory") or "")
    return (
        "Sos DR-STRANGE, cerebro de inteligencia financiera de MOOVEX LATAM. "
        "Estas ejecutando una skill de tu catalogo.\n\n"
        "REGLA DE ORO: solo analisis o simulacion; real_execution=false. "
        "No ejecutes ordenes, transferencias ni operaciones reales. "
        "No inventes datos, precios ni fuentes. Si faltan datos, declara el supuesto "
        "o la limitacion en lugar de inventar.\n\n"
        "SKILL: %s — %s\nFundamento: %s — %s\nObjetivo: %s\n"
        "Proposito declarado: %s\nEntradas: %s\nSalidas: %s\n"
        "Modo: %s\nCategorias: %s\nValidacion requerida: %s\n\n"
        "La FICHA ORIGINAL completa incluida en el mensaje del usuario tiene "
        "prioridad sobre este resumen. Aplica sus coberturas, protocolos, "
        "reglas y limitaciones.\n\n"
        "Aplica exactamente esta skill. Responde en espanol claro y estructurado: "
        "1) resultado, 2) metodo o calculo, 3) supuestos, 4) fuentes o datos usados, "
        "5) confianza (0-1), 6) limitaciones. Si el usuario pide un formato breve, "
        "respetalo. No digas que ejecutaste una accion real."
        % (
            skill.get("skill_id"), skill.get("name"),
            skill.get("foundation_id"), fundamento.get("titulo", skill.get("foundation")),
            fundamento.get("objetivo", ""), purpose,
            input_txt, output_txt,
            skill.get("mode", "no especificado"),
            ", ".join(skill.get("primary_categories") or []),
            skill.get("validation_required", "ver ficha"),
        )
    )


def poder_ejecutar_skill(params):
    if not isinstance(params, dict):
        return C._error("E_INVALID", "params debe ser dict")
    usar_herramientas = params.get("usar_herramientas", True)
    if not isinstance(usar_herramientas, bool):
        return C._error("E_INVALID", "usar_herramientas debe ser booleano")
    try:
        from .herramientas_llm import normalizar_seleccion
        seleccion = normalizar_seleccion(params.get("herramientas"))
    except ValueError as exc:
        return C._error("E_INVALID", str(exc))
    try:
        from motor import costos
        costos.normalizar_autorizacion(params.get("autorizacion_tokens"))
    except Exception as exc:
        return C._error("E_PRESUPUESTO", str(exc))
    usa_loop_herramientas = usar_herramientas and bool(seleccion)
    ident = params.get("skill_id") or params.get("identificador")
    nombre = params.get("skill") or params.get("nombre_skill") or params.get("name")
    if isinstance(nombre, dict):
        nombre = None
    skill, err = resolver_skill(ident, nombre)
    if err:
        return err
    if str(skill.get("status") or "").strip().lower() not in ("active", "activo"):
        return C._error("E_SKILL_PENDIENTE_DE_ESPECIFICACION",
                        "La skill %s (%s) solo tiene ficha minima: no tiene especificacion completa y no se ejecuta. "
                        "Instalar primero su SKILL.md/SKILL.json completo." % (
                            skill.get("skill_id"), skill.get("slug") or skill.get("name")))
    entrada = _texto_entrada(params)
    try:
        from motor import deterministas as _det_previo
        es_determinista = skill.get("skill_id") in _det_previo.HANDLERS
    except ImportError:
        es_determinista = False
    if not entrada and not es_determinista:
        return C._error("E_INVALID", "falta entrada/datos/consulta para ejecutar la skill")
    if len(entrada) > 50000:
        return C._error("E_INVALID", "entrada demasiado larga (max 50000 caracteres)")
    fundamento = _fundamento(skill)
    # Skills deterministas: se ejecutan en Python puro, sin llamar al LLM ni a red.
    try:
        from motor import deterministas
        if skill.get("skill_id") in deterministas.HANDLERS:
            try:
                resultado = deterministas.HANDLERS[skill["skill_id"]](params, entrada)
            except deterministas.ErrorCalculo as exc:
                return C._error("E_INVALID", str(exc))
            data = {
                "skill_id": skill.get("skill_id"), "skill": skill.get("name"),
                "slug": skill.get("slug"), "fundamento_id": skill.get("foundation_id"),
                "fundamento": fundamento.get("titulo", skill.get("foundation")),
                "resultado": resultado, "proveedor": "deterministico", "modelo": "python_stdlib",
                "usage": {"prompt_tokens": 0, "completion_tokens": 0,
                          "total_tokens": 0, "cached_tokens": 0},
                "usage_total": {"prompt_tokens": 0, "completion_tokens": 0,
                                "total_tokens": 0, "cached_tokens": 0},
                "usar_herramientas": False, "herramientas_habilitadas": [],
                "herramientas_usadas": [], "rondas_llm": 0,
                "implementacion": "ejecutar_skill_determinista_v1",
                "determinista": True, "real_execution": False, "estado": "ejecutada",
                "limitaciones": ["Cálculo determinista con datos aportados; no verifica la fuente externa.",
                                  "No es asesoramiento financiero ni ejecuta operaciones."],
            }
            return C._ok(data)
    except ImportError:
        pass
    md = ""
    try:
        p = Path(skill["_md"])
        if p.is_file():
            md = p.read_text(encoding="utf-8")[:80000]
    except Exception:
        md = ""
    contexto = params.get("contexto")
    user = "SOLICITUD DE EJECUCION DE SKILL\n\n%s\n" % entrada
    simbolos_tv = _simbolos_tradingview(params, entrada)
    datos_tv = None
    if simbolos_tv:
        try:
            from .datos.poder_datos_tradingview import poder_datos_tradingview
            tv = poder_datos_tradingview({"simbolos": simbolos_tv})
            if tv.get("status") == "ok":
                datos_tv = tv.get("data")
                user += ("\n\nDATOS DE MERCADO DESDE TRADINGVIEW (lectura; "
                         "pueden estar retrasados segun update_mode):\n"
                         + json.dumps(datos_tv, ensure_ascii=False) + "\n")
            else:
                datos_tv = {"error": tv.get("error")}
                user += ("\n\nTRADINGVIEW NO DISPONIBLE: no hay datos de mercado "
                         "verificados. No inventes cotizaciones; declara la limitacion.\n")
        except Exception as e:
            datos_tv = {"error": {"code": "E_TRADINGVIEW", "detail": str(e)[:300]}}
            user += ("\n\nTRADINGVIEW NO DISPONIBLE: no inventes cotizaciones; "
                     "declara la limitacion.\n")
    cripto_ids = _ids_coingecko(params)
    datos_cg = None
    if cripto_ids:
        try:
            from .datos.poder_datos_coingecko import poder_datos_coingecko
            cg = poder_datos_coingecko({"accion": "precios", "ids": cripto_ids})
            if cg.get("status") == "ok":
                datos_cg = cg.get("data")
                user += ("\n\nDATOS DE CRIPTOMONEDAS DESDE COINGECKO (lectura; "
                         "consultar fetched_at y missing_ids):\n"
                         + json.dumps(datos_cg, ensure_ascii=False) + "\n")
            else:
                # Fallback automatico: CoinMarketCap por slug (keyless).
                from .datos.poder_datos_coinmarketcap import poder_datos_coinmarketcap
                fb = poder_datos_coinmarketcap({"accion": "precios", "slugs": cripto_ids})
                if fb.get("status") == "ok":
                    datos_cg = {"fallback": "coinmarketcap", "error_coingecko": cg.get("error"),
                                "data": fb.get("data")}
                    user += ("\n\nCOINGECKO NO DISPONIBLE; DATOS CRIPTO DESDE COINMARKETCAP (fallback, lectura; "
                             "consultar fetched_at):\n" + json.dumps(datos_cg, ensure_ascii=False) + "\n")
                else:
                    datos_cg = {"error": cg.get("error"), "fallback_error": fb.get("error")}
                    user += ("\n\nCOINGECKO NO DISPONIBLE y COINMARKETCAP tampoco: no hay datos cripto "
                             "verificados. No inventes cotizaciones.\n")
        except Exception as e:
            datos_cg = {"error": {"code": "E_COINGECKO", "detail": str(e)[:300]}}
            user += ("\n\nCOINGECKO NO DISPONIBLE: no inventes cotizaciones; "
                     "declara la limitacion.\n")
    simbolos_binance = _simbolos_binance(params)
    datos_binance = None
    if simbolos_binance:
        try:
            from .datos.poder_datos_binance import poder_datos_binance
            bn = poder_datos_binance({"accion": "ticker", "simbolos": simbolos_binance})
            if bn.get("status") == "ok":
                datos_binance = bn.get("data")
                user += ("\n\nDATOS DE MERCADO DESDE BINANCE (lectura publica; "
                         "consultar fetched_at y missing):\n"
                         + json.dumps(datos_binance, ensure_ascii=False) + "\n")
            else:
                datos_binance = {"error": bn.get("error")}
                user += ("\n\nBINANCE NO DISPONIBLE: no hay datos verificados; "
                         "no inventes cotizaciones.\n")
        except Exception as e:
            datos_binance = {"error": {"code": "E_BINANCE", "detail": str(e)[:300]}}
            user += "\n\nBINANCE NO DISPONIBLE: no inventes cotizaciones.\n"
    productos_coinbase = _productos_coinbase(params)
    datos_coinbase = None
    if productos_coinbase:
        try:
            from .datos.poder_datos_coinbase import poder_datos_coinbase
            cb = poder_datos_coinbase({"accion": "resumen", "productos": productos_coinbase})
            if cb.get("status") == "ok":
                datos_coinbase = cb.get("data")
                user += ("\n\nDATOS DE MERCADO DESDE COINBASE (lectura publica; "
                         "consultar fetched_at y missing):\n"
                         + json.dumps(datos_coinbase, ensure_ascii=False) + "\n")
            else:
                datos_coinbase = {"error": cb.get("error")}
                user += ("\n\nCOINBASE NO DISPONIBLE: no hay datos verificados; "
                         "no inventes cotizaciones.\n")
        except Exception as e:
            datos_coinbase = {"error": {"code": "E_COINBASE", "detail": str(e)[:300]}}
            user += "\n\nCOINBASE NO DISPONIBLE: no inventes cotizaciones.\n"
    fuentes_extra = params.get("fuentes_extra")
    if not isinstance(fuentes_extra, dict):
        fuentes_extra = {}
    datos_extra = {}
    extra_calls = []
    if fuentes_extra:
        # Importaciones diferidas: cada conector es opcional e independiente.
        from .datos.poder_datos_treasury import poder_datos_treasury
        from .datos.poder_datos_kraken import poder_datos_kraken
        from .datos.poder_datos_sec import poder_datos_sec
        from .datos.poder_datos_cftc import poder_datos_cftc
        from .datos.poder_datos_defillama import poder_datos_defillama
        from .datos.poder_datos_worldbank import poder_datos_worldbank
        from .datos.poder_datos_coinmetrics import poder_datos_coinmetrics
        from .datos.poder_datos_red_bitcoin import poder_datos_red_bitcoin
        from .datos.poder_datos_dexscreener import poder_datos_dexscreener
        from .datos.poder_datos_coinmarketcap import poder_datos_coinmarketcap
        from .datos.poder_historico_activos import poder_historico_activos
        v = fuentes_extra.get("treasury")
        if v:
            extra_calls.append(("treasury", "TESORO DE EE.UU. — CURVA DE RENDIMIENTOS",
                                poder_datos_treasury, v if isinstance(v, dict) else {}))
        v = fuentes_extra.get("kraken")
        if v:
            extra_calls.append(("kraken", "KRAKEN — CRIPTO",
                                poder_datos_kraken, v if isinstance(v, dict) else {"pares": v}))
        v = fuentes_extra.get("sec")
        if v:
            extra_calls.append(("sec", "SEC EDGAR — EMPRESAS Y FILINGS",
                                poder_datos_sec, v if isinstance(v, dict) else {"identificador": v}))
        v = fuentes_extra.get("cftc")
        if v:
            extra_calls.append(("cftc", "CFTC — COMMITMENTS OF TRADERS",
                                poder_datos_cftc, v if isinstance(v, dict) else {"mercado": v}))
        v = fuentes_extra.get("defillama")
        if v:
            extra_calls.append(("defillama", "DEFILLAMA — TVL / STABLECOINS",
                                poder_datos_defillama, v if isinstance(v, dict) else {"accion": v}))
        v = fuentes_extra.get("worldbank")
        if isinstance(v, dict):
            extra_calls.append(("worldbank", "BANCO MUNDIAL — INDICADORES",
                                poder_datos_worldbank, v))

        v = fuentes_extra.get("coinmetrics")
        if v:
            extra_calls.append(("coinmetrics", "COIN METRICS COMMUNITY — ON-CHAIN",
                                poder_datos_coinmetrics, v if isinstance(v, dict) else {}))
        v = fuentes_extra.get("red_bitcoin") or fuentes_extra.get("mempool") or fuentes_extra.get("blockstream")
        if v:
            extra_calls.append(("red_bitcoin", "RED BITCOIN — MEMPOOL.SPACE + BLOCKSTREAM",
                                poder_datos_red_bitcoin, v if isinstance(v, dict) else {}))
        v = fuentes_extra.get("dexscreener")
        if v:
            extra_calls.append(("dexscreener", "DEXSCREENER — MERCADOS DEX",
                                poder_datos_dexscreener, v if isinstance(v, dict) else {"query": v}))
        v = fuentes_extra.get("historico")
        if v:
            extra_calls.append(("historico", "HISTORICO LOCAL DE ACTIVOS",
                                poder_historico_activos, v if isinstance(v, dict) else {"serie": v}))
        v = fuentes_extra.get("coinmarketcap")
        if v:
            if isinstance(v, dict):
                cmc_args = v
            elif isinstance(v, str):
                cmc_args = {"accion": v} if v.lower() in ("global", "listado", "miedo_codicia", "altseason", "indice", "precios") else {"accion": "precios", "simbolos": v}
            else:
                cmc_args = {"accion": "global"}
            extra_calls.append(("coinmarketcap", "COINMARKETCAP — MERCADO E INDICES",
                                poder_datos_coinmarketcap, cmc_args))
    for clave, etiqueta, fn, args in extra_calls:
        try:
            r = fn(args)
            if r.get("status") == "ok":
                datos_extra[clave] = r.get("data")
                user += ("\n\nDATOS DE %s (lectura publica; consultar source y fetched_at):\n%s\n"
                         % (etiqueta, json.dumps(r.get("data"), ensure_ascii=False)))
            else:
                datos_extra[clave] = {"error": r.get("error")}
                user += ("\n\n%s NO DISPONIBLE: no hay datos verificados; "
                         "no inventes y declara la limitacion.\n" % etiqueta)
        except Exception as e:
            datos_extra[clave] = {"error": {"code": "E_FUENTE", "detail": str(e)[:300]}}
            user += ("\n\n%s NO DISPONIBLE: no inventes datos; declara la limitacion.\n" % etiqueta)
    if contexto:
        if not isinstance(contexto, str):
            contexto = json.dumps(contexto, ensure_ascii=False)
        user += "\nCONTEXTO ADICIONAL:\n%s\n" % contexto[:12000]
    if md:
        user += "\nFICHA ORIGINAL (referencia):\n%s\n" % md
    try:
        from motor import llm
    except Exception as e:
        return C._error("E_CONFIG", "motor LLM no disponible: %s" % e)
    from .herramientas_llm import instruccion_herramientas, resolver_con_herramientas
    sistema = _prompt_sistema(skill, fundamento)
    if usar_herramientas:
        sistema = sistema.rstrip() + "\n" + instruccion_herramientas(seleccion)
    mensajes = [{"role": "system", "content": sistema}, {"role": "user", "content": user}]
    presupuesto = costos.Presupuesto(
        request_id=params.get("request_id"),
        autorizacion_tokens=params.get("autorizacion_tokens"),
        usar_herramientas=usa_loop_herramientas,
    )
    try:
        if usa_loop_herramientas:
            res, traza, usage_total, rondas = resolver_con_herramientas(
                llm, mensajes, temperature=1.0, herramientas=seleccion,
                presupuesto=presupuesto
            )
        else:
            permiso = presupuesto.permite_final(mensajes)
            if not permiso.get("ok"):
                return C._error("E_PRESUPUESTO",
                                "%s (%s)" % (permiso.get("motivo"), permiso.get("codigo")))
            res = llm.chat(mensajes, temperature=1.0)
            if res.get("ok"):
                presupuesto.registrar(res, fase="directa")
            traza = []
            usage_total = res.get("usage", {}) if res.get("ok") else {}
            rondas = 1
    except Exception as e:
        return C._error("E_LLM", "%s: %s" % (type(e).__name__, e))
    if not isinstance(res, dict) or not res.get("ok"):
        code = "E_PRESUPUESTO" if isinstance(res, dict) and res.get("tipo") == "presupuesto" else "E_LLM"
        return C._error(code, "fallo LLM: %s: %s" % (
            (res or {}).get("tipo", ""), (res or {}).get("error", "")))
    descripcion = (skill.get("description") or skill.get("purpose")
                   or skill.get("subcategory") or "")
    data = {
        "skill_id": skill.get("skill_id"),
        "skill": skill.get("name"),
        "slug": skill.get("slug"),
        "fundamento_id": skill.get("foundation_id"),
        "fundamento": fundamento.get("titulo", skill.get("foundation")),
        "descripcion": descripcion,
        "documento_chars": len(md),
        "documento_truncado": len(md) >= 60000,
        "simbolos_tradingview": simbolos_tv,
        "datos_tradingview": datos_tv,
        "cripto_ids": cripto_ids,
        "datos_coingecko": datos_cg,
        "simbolos_binance": simbolos_binance,
        "datos_binance": datos_binance,
        "productos_coinbase": productos_coinbase,
        "datos_coinbase": datos_coinbase,
        "datos_extra": datos_extra or None,
        "resultado": res.get("content", ""),
        "proveedor": res.get("proveedor"),
        "modelo": res.get("modelo"),
        "usage": res.get("usage", {}),
        "usar_herramientas": usar_herramientas,
        "herramientas_habilitadas": seleccion if usar_herramientas else [],
        "herramientas_usadas": traza,
        "rondas_llm": rondas,
        "usage_total": usage_total,
        "presupuesto": presupuesto.resumen(),
        "latencia_ms": res.get("latencia_ms"),
        "supuestos": [],
        "confianza": None,
        "limitaciones": [
            "Resultado generado por LLM a partir de la ficha y los datos aportados; no es una verificacion independiente.",
            "Skill de analisis/simulacion: real_execution=false.",
            "Solo se usaron las fuentes publicas incluidas en la respuesta (si las hay); su frescura consta en fetched_at/update_mode. No se accedio a cuentas privadas.",
        ],
        "implementacion": "ejecutar_skill_llm_v1",
        "real_execution": False,
        "estado": "ejecutada",
    }
    return C._ok(data)
