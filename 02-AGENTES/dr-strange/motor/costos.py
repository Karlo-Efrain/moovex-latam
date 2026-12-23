"""Gobernanza de costos (tokens y USD estimado) para DR-STRANGE.

No recorta respuestas ni reduce max_tokens. Antes de iniciar una nueva llamada
comprueba una estimación conservadora contra el presupuesto de la solicitud y
el límite diario. En tool-calling reserva una parte para sintetizar la
respuesta final, de modo que no se quede a medias por haber gastado el límite.
"""
from __future__ import annotations

import json
import math
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional


DEFAULT_DB_PATH = "/home/opc/moovex-runtime/data/dr-strange/costos.sqlite3"
DEFAULT_POR_SOLICITUD = 120_000
DEFAULT_MAXIMO = 500_000
DEFAULT_DIARIO = 2_000_000
DEFAULT_DIARIO_USD = 10.0
DEFAULT_ALERTA_PORCENTAJE = 80
DEFAULT_RESERVA_PORCENTAJE = 25
CHARS_POR_TOKEN_CONSERVADOR = 3.0
MIN_SALIDA_HERRAMIENTA = 256
MIN_SALIDA_DIRECTA = 512
PRECIOS_PATH = Path(__file__).resolve().parents[1] / "config" / "precios_llm.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS costos_consumo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts_utc TEXT NOT NULL,
    request_id TEXT NOT NULL,
    fase TEXT,
    proveedor TEXT,
    modelo TEXT,
    prompt_tokens INTEGER NOT NULL DEFAULT 0,
    completion_tokens INTEGER NOT NULL DEFAULT 0,
    total_tokens INTEGER NOT NULL DEFAULT 0,
    cached_tokens INTEGER NOT NULL DEFAULT 0,
    costo_usd REAL,
    costo_referencia_usd REAL,
    tarifa_version TEXT,
    tarifa_encontrada INTEGER NOT NULL DEFAULT 0,
    tarifa_aplicada_json TEXT
);
CREATE INDEX IF NOT EXISTS ix_costos_ts ON costos_consumo(ts_utc);
CREATE INDEX IF NOT EXISTS ix_costos_request ON costos_consumo(request_id);
"""


class PresupuestoError(ValueError):
    """Presupuesto inválido o insuficiente (se informa sin iniciar otra llamada)."""


COLUMNAS_COSTO = {
    "cached_tokens": "INTEGER NOT NULL DEFAULT 0",
    "costo_usd": "REAL",
    "costo_referencia_usd": "REAL",
    "tarifa_version": "TEXT",
    "tarifa_encontrada": "INTEGER NOT NULL DEFAULT 0",
    "tarifa_aplicada_json": "TEXT",
}


def ruta_precios() -> Path:
    raw = os.environ.get("DR_STRANGE_PRICING_FILE")
    return Path(raw).expanduser() if raw else PRECIOS_PATH


def cargar_tarifas() -> Dict[str, Any]:
    try:
        data = json.loads(ruta_precios().read_text(encoding="utf-8"))
        if isinstance(data.get("modelos"), dict):
            return data
    except Exception:
        pass
    return {"version": "sin_tarifas", "moneda": "USD", "modelos": {}}


def _entero_no_negativo(valor: Any) -> int:
    try:
        return max(0, int(valor or 0))
    except Exception:
        return 0


def calcular_costo(proveedor, modelo, usage) -> Dict[str, Any]:
    """Costo estimado con la tarifa estándar configurada; sin tarifa devuelve None."""
    tariffs = cargar_tarifas()
    rate = (tariffs.get("modelos") or {}).get("%s|%s" % (proveedor, modelo))
    if not isinstance(rate, dict):
        return {"encontrada": False, "costo_usd": None, "moneda": tariffs.get("moneda", "USD"),
                "costo_referencia_usd": None, "plan_comercial": None,
                "tarifa_version": tariffs.get("version"), "tarifa_aplicada": None}
    prompt = _entero_no_negativo((usage or {}).get("prompt_tokens"))
    completion = _entero_no_negativo((usage or {}).get("completion_tokens"))
    cached = min(prompt, _entero_no_negativo((usage or {}).get("cached_tokens")))
    long_context = int(rate.get("long_context_umbral_tokens") or 0)
    usar_largo = bool(long_context and prompt > long_context)
    if usar_largo:
        input_rate = float(rate.get("input_largo_por_millon", rate.get("input_por_millon", 0)))
        output_rate = float(rate.get("output_largo_por_millon", rate.get("output_por_millon", 0)))
        cached_rate = float(rate.get("cached_input_largo_por_millon",
                                    rate.get("cached_input_por_millon", input_rate)))
    else:
        input_rate = float(rate.get("input_por_millon", 0))
        output_rate = float(rate.get("output_por_millon", 0))
        cached_rate = float(rate.get("cached_input_por_millon", input_rate))
    uncached = max(0, prompt - cached)
    cost = (uncached * input_rate + cached * cached_rate + completion * output_rate) / 1_000_000.0
    plan = str(rate.get("plan_comercial") or "pago").strip().lower()
    costo_referencia = round(cost, 8)
    costo_facturable = 0.0 if plan == "gratuito" else costo_referencia
    aplicada = {
        "version": tariffs.get("version"), "proveedor": proveedor, "modelo": modelo,
        "tokens_entrada": prompt, "tokens_entrada_cacheados": cached,
        "tokens_salida": completion, "contexto_largo": usar_largo,
        "input_por_millon": input_rate, "cached_input_por_millon": cached_rate,
        "output_por_millon": output_rate, "moneda": tariffs.get("moneda", "USD"),
        "plan_comercial": plan,
        "costo_referencia_usd": costo_referencia,
        "costo_facturable_esperado_usd": costo_facturable,
    }
    return {"encontrada": True, "costo_usd": costo_facturable,
            "costo_referencia_usd": costo_referencia, "plan_comercial": plan,
            "moneda": tariffs.get("moneda", "USD"),
            "tarifa_version": tariffs.get("version"), "tarifa_aplicada": aplicada}


def _migrar_columnas(conn: sqlite3.Connection) -> None:
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(costos_consumo)").fetchall()}
    changed = False
    for name, ddl in COLUMNAS_COSTO.items():
        if name not in cols:
            conn.execute("ALTER TABLE costos_consumo ADD COLUMN %s %s" % (name, ddl))
            changed = True
    conn.commit()
    if changed:
        _recalcular_pendientes(conn)


def _recalcular_pendientes(conn: sqlite3.Connection) -> int:
    """Calcula costo a filas antiguas que aún no tienen tarifa evaluada."""
    rows = conn.execute(
        "SELECT id,proveedor,modelo,prompt_tokens,completion_tokens,cached_tokens "
        "FROM costos_consumo"
    ).fetchall()
    n = 0
    for r in rows:
        info = calcular_costo(r["proveedor"], r["modelo"], {
            "prompt_tokens": r["prompt_tokens"], "completion_tokens": r["completion_tokens"],
            "cached_tokens": r["cached_tokens"]})
        if info["encontrada"]:
            conn.execute(
                "UPDATE costos_consumo SET costo_usd=?, costo_referencia_usd=?, "
                "tarifa_version=?, tarifa_encontrada=1, tarifa_aplicada_json=? WHERE id=?",
                (info["costo_usd"], info["costo_referencia_usd"], info["tarifa_version"],
                 json.dumps(info["tarifa_aplicada"], ensure_ascii=False), r["id"]))
            n += 1
        else:
            conn.execute(
                "UPDATE costos_consumo SET costo_usd=NULL, costo_referencia_usd=NULL, "
                "tarifa_version=?, tarifa_encontrada=0, tarifa_aplicada_json=NULL WHERE id=?",
                (info["tarifa_version"], r["id"]))
    conn.commit()
    return n


def _entero_env(nombre: str, predeterminado: int) -> int:
    try:
        valor = int(os.environ.get(nombre, "") or predeterminado)
        return valor if valor > 0 else predeterminado
    except Exception:
        return predeterminado


def _decimal_env(nombre: str, predeterminado: float) -> float:
    try:
        valor = float(os.environ.get(nombre, "") or predeterminado)
        return valor if valor > 0 else predeterminado
    except Exception:
        return predeterminado


def configuracion() -> Dict[str, Any]:
    default = _entero_env("DR_STRANGE_COST_DEFAULT_TOKENS", DEFAULT_POR_SOLICITUD)
    maximo = max(default, _entero_env("DR_STRANGE_COST_MAX_TOKENS", DEFAULT_MAXIMO))
    diario = _entero_env("DR_STRANGE_COST_DAILY_TOKENS", DEFAULT_DIARIO)
    diario_usd = _decimal_env("DR_STRANGE_COST_DAILY_USD", DEFAULT_DIARIO_USD)
    try:
        alerta = int(os.environ.get("DR_STRANGE_COST_SOFT_ALERT_PCT", DEFAULT_ALERTA_PORCENTAJE))
    except Exception:
        alerta = DEFAULT_ALERTA_PORCENTAJE
    alerta = max(1, min(100, alerta))
    try:
        reserva = int(os.environ.get("DR_STRANGE_COST_FINAL_RESERVE_PCT", DEFAULT_RESERVA_PORCENTAJE))
    except Exception:
        reserva = DEFAULT_RESERVA_PORCENTAJE
    reserva = max(0, min(50, reserva))
    return {
        "por_solicitud_por_defecto": default,
        "max_por_solicitud": maximo,
        "limite_diario": diario,
        "limite_diario_usd": diario_usd,
        "alerta_suave_pct": alerta,
        "reserva_final_pct": reserva,
    }


def ruta_db() -> Path:
    raw = os.environ.get("DR_STRANGE_COST_DB") or DEFAULT_DB_PATH
    return Path(raw).expanduser()


def _conectar() -> sqlite3.Connection:
    db = ruta_db()
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db), timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript(SCHEMA)
    _migrar_columnas(conn)
    return conn


def _inicio_dia_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00+00:00")


def resumen_diario() -> Dict[str, Any]:
    cfg = configuracion()
    conn = _conectar()
    try:
        row = conn.execute(
            "SELECT COUNT(*) AS llamadas, COALESCE(SUM(prompt_tokens),0) AS prompt_tokens, "
            "COALESCE(SUM(completion_tokens),0) AS completion_tokens, "
            "COALESCE(SUM(total_tokens),0) AS total_tokens, "
            "COALESCE(SUM(costo_usd),0) AS costo_usd, "
            "COALESCE(SUM(costo_referencia_usd),0) AS costo_referencia_usd, "
            "COALESCE(SUM(CASE WHEN tarifa_encontrada=0 THEN 1 ELSE 0 END),0) AS sin_tarifa "
            "FROM costos_consumo WHERE ts_utc >= ?", (_inicio_dia_utc(),),
        ).fetchone()
        usado = int(row["total_tokens"] or 0)
        limite = cfg["limite_diario"]
        costo_usd = round(float(row["costo_usd"] or 0), 8)
        costo_referencia = round(float(row["costo_referencia_usd"] or 0), 8)
        limite_usd = cfg["limite_diario_usd"]
        tarifas = cargar_tarifas()
        return {
            "fecha_utc": datetime.now(timezone.utc).date().isoformat(),
            "limite_diario": limite,
            "consumido_hoy": usado,
            "restante_hoy": max(0, limite - usado),
            "llamadas_hoy": int(row["llamadas"] or 0),
            "prompt_tokens_hoy": int(row["prompt_tokens"] or 0),
            "completion_tokens_hoy": int(row["completion_tokens"] or 0),
            "porcentaje_uso_hoy": round(usado * 100.0 / limite, 2) if limite else 0.0,
            "moneda": tarifas.get("moneda", "USD"),
            "tarifa_version": tarifas.get("version"),
            "llamadas_sin_tarifa_hoy": int(row["sin_tarifa"] or 0),
            "limite_usd_diario": limite_usd,
            "costo_usd_estimado_hoy": costo_usd,
            "costo_referencia_usd_estimado_hoy": costo_referencia,
            "restante_usd_estimado_hoy": round(max(0.0, limite_usd - costo_usd), 8),
            "porcentaje_uso_usd_hoy": round(costo_usd * 100.0 / limite_usd, 4) if limite_usd else 0.0,
        }
    finally:
        conn.close()


def resumen_por_modelo_hoy() -> list:
    conn = _conectar()
    try:
        rows = conn.execute(
            "SELECT COALESCE(proveedor,'desconocido') AS proveedor, "
            "COALESCE(modelo,'desconocido') AS modelo, COUNT(*) AS llamadas, "
            "COALESCE(SUM(total_tokens),0) AS tokens, "
            "COALESCE(SUM(costo_usd),0) AS costo_usd, "
            "COALESCE(SUM(costo_referencia_usd),0) AS costo_referencia_usd, "
            "COALESCE(SUM(CASE WHEN tarifa_encontrada=0 THEN 1 ELSE 0 END),0) AS sin_tarifa "
            "FROM costos_consumo WHERE ts_utc >= ? "
            "GROUP BY proveedor,modelo ORDER BY costo_usd DESC, tokens DESC",
            (_inicio_dia_utc(),)).fetchall()
        return [{"proveedor": r["proveedor"], "modelo": r["modelo"],
                 "llamadas": int(r["llamadas"]), "tokens": int(r["tokens"]),
                 "costo_usd_estimado": round(float(r["costo_usd"] or 0), 6),
                 "costo_referencia_usd_estimado": round(float(r["costo_referencia_usd"] or 0), 6),
                 "llamadas_sin_tarifa": int(r["sin_tarifa"] or 0)} for r in rows]
    finally:
        conn.close()


def estado_costos() -> Dict[str, Any]:
    tariffs = cargar_tarifas()
    return {
        "moneda": tariffs.get("moneda", "USD"),
        "tarifa_version": tariffs.get("version", "sin_tarifas"),
        "tipo_tarifa": tariffs.get("tipo_tarifa"),
        "nota_tarifas": tariffs.get("nota"),
        "tarifas": tariffs.get("modelos", {}),
        "hoy": resumen_diario(),
        "por_modelo_hoy": resumen_por_modelo_hoy(),
    }


def estimar_tokens_entrada(mensajes, herramientas=None) -> int:
    """Estimación conservadora (no es una cotización exacta del proveedor)."""
    chars = 0
    for message in mensajes or []:
        if not isinstance(message, dict):
            chars += len(str(message))
            continue
        chars += len(str(message.get("content") or ""))
        chars += len(str(message.get("name") or ""))
        if message.get("tool_calls"):
            try:
                chars += len(json.dumps(message["tool_calls"], ensure_ascii=False))
            except Exception:
                chars += len(str(message["tool_calls"]))
        chars += 12
    if herramientas:
        try:
            chars += len(json.dumps(herramientas, ensure_ascii=False))
        except Exception:
            chars += len(str(herramientas))
    return max(1, int(math.ceil(chars / CHARS_POR_TOKEN_CONSERVADOR)) + 8 * len(mensajes or []))


def normalizar_autorizacion(valor: Any) -> Dict[str, Any]:
    cfg = configuracion()
    if valor is None:
        return {"limite": cfg["por_solicitud_por_defecto"], "origen": "por_defecto",
                "autorizacion_explicita": False}
    if isinstance(valor, bool) or isinstance(valor, float):
        raise PresupuestoError("autorizacion_tokens debe ser entero positivo")
    if isinstance(valor, int):
        limite = valor
    elif isinstance(valor, str) and valor.strip().isdigit():
        limite = int(valor.strip())
    else:
        raise PresupuestoError("autorizacion_tokens debe ser entero positivo")
    if limite <= 0:
        raise PresupuestoError("autorizacion_tokens debe ser entero positivo")
    if limite > cfg["max_por_solicitud"]:
        raise PresupuestoError(
            "autorizacion_tokens=%d excede el máximo permitido %d" % (limite, cfg["max_por_solicitud"]))
    return {"limite": limite, "origen": "explicita", "autorizacion_explicita": True}


class Presupuesto:
    def __init__(self, request_id: Optional[str], autorizacion_tokens=None,
                 usar_herramientas: bool = False):
        self.request_id = str(request_id or "sin-request-id")
        self.cfg = configuracion()
        auth = normalizar_autorizacion(autorizacion_tokens)
        self.limite = int(auth["limite"])
        self.origen = auth["origen"]
        self.autorizacion_explicita = auth["autorizacion_explicita"]
        self.usar_herramientas = bool(usar_herramientas)
        self.reserva_final = (int(round(self.limite * self.cfg["reserva_final_pct"] / 100.0))
                              if self.usar_herramientas else 0)
        self.techo_herramientas = max(0, self.limite - self.reserva_final)
        self.gastado = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.cached_tokens = 0
        self.llamadas = 0
        self.rondas_herramientas = 0
        self.costo_usd = 0.0
        self.costo_referencia_usd = 0.0
        self.llamadas_sin_tarifa = 0

    def _disponible_solicitud(self) -> int:
        return max(0, self.limite - self.gastado)

    def _comprobar(self, mensajes, herramientas, techo, min_salida):
        entrada = estimar_tokens_entrada(mensajes, herramientas)
        diario = resumen_diario()
        necesita = entrada + int(min_salida)
        restante_solicitud = max(0, techo - self.gastado)
        if necesita > restante_solicitud:
            return {"ok": False, "codigo": "PRESUPUESTO_SOLICITUD",
                    "estimado_entrada": entrada, "min_salida": int(min_salida),
                    "necesita": necesita, "disponible_solicitud": restante_solicitud,
                    "restante_hoy": diario["restante_hoy"],
                    "motivo": "la siguiente llamada no cabe en el presupuesto de la solicitud"}
        if necesita > diario["restante_hoy"]:
            return {"ok": False, "codigo": "PRESUPUESTO_DIARIO",
                    "estimado_entrada": entrada, "min_salida": int(min_salida),
                    "necesita": necesita, "disponible_solicitud": restante_solicitud,
                    "restante_hoy": diario["restante_hoy"],
                    "motivo": "la siguiente llamada no cabe en el límite diario"}
        if diario.get("porcentaje_uso_usd_hoy", 0.0) >= 100.0:
            return {"ok": False, "codigo": "PRESUPUESTO_USD_DIARIO",
                    "estimado_entrada": entrada, "min_salida": int(min_salida),
                    "necesita": necesita, "disponible_solicitud": restante_solicitud,
                    "restante_hoy": diario["restante_hoy"],
                    "costo_usd_estimado_hoy": diario.get("costo_usd_estimado_hoy"),
                    "limite_usd_diario": diario.get("limite_usd_diario"),
                    "motivo": "el costo USD estimado del día alcanzo el limite diario"}
        return {"ok": True, "estimado_entrada": entrada, "min_salida": int(min_salida),
                "necesita": necesita, "disponible_solicitud": restante_solicitud,
                "restante_hoy": diario["restante_hoy"]}

    def permite_herramienta(self, mensajes, herramientas):
        """Antes de una ronda con tools; deja intacta la reserva de finalización."""
        return self._comprobar(mensajes, herramientas, self.techo_herramientas, MIN_SALIDA_HERRAMIENTA)

    def permite_final(self, mensajes):
        """Antes de la llamada sin tools que sintetiza la respuesta final."""
        return self._comprobar(mensajes, None, self.limite, MIN_SALIDA_DIRECTA)

    def registrar(self, res: Dict[str, Any], fase: str = "llm") -> None:
        if not isinstance(res, dict) or not res.get("ok"):
            return
        usage = res.get("usage") or {}
        prompt = int(usage.get("prompt_tokens", 0) or 0)
        completion = int(usage.get("completion_tokens", 0) or 0)
        total = int(usage.get("total_tokens", 0) or (prompt + completion))
        cached = min(prompt, _entero_no_negativo(usage.get("cached_tokens")))
        costo = calcular_costo(res.get("proveedor"), res.get("modelo"), usage)
        self.gastado += total
        self.prompt_tokens += prompt
        self.completion_tokens += completion
        self.cached_tokens += cached
        self.llamadas += 1
        if costo["encontrada"]:
            self.costo_usd += float(costo["costo_usd"] or 0)
            self.costo_referencia_usd += float(costo["costo_referencia_usd"] or 0)
        else:
            self.llamadas_sin_tarifa += 1
        conn = _conectar()
        try:
            with conn:
                conn.execute(
                    "INSERT INTO costos_consumo(ts_utc,request_id,fase,proveedor,modelo,"
                    "prompt_tokens,completion_tokens,total_tokens,cached_tokens,costo_usd,"
                    "costo_referencia_usd,tarifa_version,tarifa_encontrada,tarifa_aplicada_json) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (datetime.now(timezone.utc).isoformat(), self.request_id, fase,
                     res.get("proveedor"), res.get("modelo"), prompt, completion, total,
                     cached, costo["costo_usd"], costo["costo_referencia_usd"], costo["tarifa_version"],
                     1 if costo["encontrada"] else 0,
                     json.dumps(costo["tarifa_aplicada"], ensure_ascii=False)
                     if costo["tarifa_aplicada"] else None),
                )
        finally:
            conn.close()

    def resumen(self) -> Dict[str, Any]:
        diario = resumen_diario()
        porcentaje = round(self.gastado * 100.0 / self.limite, 2) if self.limite else 100.0
        return {
            "limite": self.limite,
            "origen": self.origen,
            "autorizacion_explicita": self.autorizacion_explicita,
            "gastado": self.gastado,
            "restante": self._disponible_solicitud(),
            "reserva_final": self.reserva_final,
            "techo_herramientas": self.techo_herramientas,
            "usar_herramientas": self.usar_herramientas,
            "llamadas_llm": self.llamadas,
            "rondas_herramientas": self.rondas_herramientas,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "cached_tokens": self.cached_tokens,
            "costo_usd_estimado": round(self.costo_usd, 8),
            "costo_referencia_usd_estimado": round(self.costo_referencia_usd, 8),
            "moneda": "USD",
            "llamadas_sin_tarifa": self.llamadas_sin_tarifa,
            "porcentaje_usado": porcentaje,
            "alerta_suave_pct": self.cfg["alerta_suave_pct"],
            "alerta_suave": porcentaje >= self.cfg["alerta_suave_pct"],
            "diario": diario,
            "nota": "Tokens reales de los proveedores; costo_usd es el costo facturable esperado según el plan comercial versionado (0 en planes gratuitos). costo_referencia_usd es el equivalente a tarifa de lista. Puede no incluir impuestos, descuentos, promociones ni cargos no-token. La estimación previa es heurística conservadora.",
        }


def previsualizar(mensajes, usar_herramientas: bool, herramientas=None,
                  autorizacion_tokens=None) -> Dict[str, Any]:
    """Previsión para UI/API: no consume tokens ni llama al LLM."""
    try:
        normalizar_autorizacion(autorizacion_tokens)
        auth_error = None
    except PresupuestoError as exc:
        auth_error = str(exc)
    entrada = estimar_tokens_entrada(mensajes, herramientas if usar_herramientas else None)
    cfg = configuracion()
    salida_estimada = max(512, min(8000, int(entrada * 0.25)))
    total_estimado = entrada + salida_estimada
    recomendado = min(cfg["max_por_solicitud"],
                      max(cfg["por_solicitud_por_defecto"], int(math.ceil(total_estimado * 2.0))))
    # Redondear a miles para que la UI muestre un número legible.
    recomendado = int(math.ceil(recomendado / 1000.0) * 1000)
    diario = resumen_diario()
    return {
        "tipo": "prevision_presupuesto_tokens",
        "estimado_entrada_tokens": entrada,
        "salida_estimada_tokens": salida_estimada,
        "total_estimado_tokens": total_estimado,
        "recomendado_autorizacion_tokens": recomendado,
        "limite_por_defecto": cfg["por_solicitud_por_defecto"],
        "max_por_solicitud": cfg["max_por_solicitud"],
        "estado_diario": diario,
        "error_autorizacion": auth_error,
        "nota": "Estimación heurística previa; no es una cotización exacta ni descuenta tokens. El gasto real se controla y se devuelve en cada respuesta.",
    }
