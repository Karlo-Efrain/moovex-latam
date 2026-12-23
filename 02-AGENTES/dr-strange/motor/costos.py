"""Gobernanza de costos (tokens) para DR-STRANGE.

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
DEFAULT_ALERTA_PORCENTAJE = 80
DEFAULT_RESERVA_PORCENTAJE = 25
CHARS_POR_TOKEN_CONSERVADOR = 3.0
MIN_SALIDA_HERRAMIENTA = 256
MIN_SALIDA_DIRECTA = 512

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
    total_tokens INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS ix_costos_ts ON costos_consumo(ts_utc);
CREATE INDEX IF NOT EXISTS ix_costos_request ON costos_consumo(request_id);
"""


class PresupuestoError(ValueError):
    """Presupuesto inválido o insuficiente (se informa sin iniciar otra llamada)."""


def _entero_env(nombre: str, predeterminado: int) -> int:
    try:
        valor = int(os.environ.get(nombre, "") or predeterminado)
        return valor if valor > 0 else predeterminado
    except Exception:
        return predeterminado


def configuracion() -> Dict[str, Any]:
    default = _entero_env("DR_STRANGE_COST_DEFAULT_TOKENS", DEFAULT_POR_SOLICITUD)
    maximo = max(default, _entero_env("DR_STRANGE_COST_MAX_TOKENS", DEFAULT_MAXIMO))
    diario = _entero_env("DR_STRANGE_COST_DAILY_TOKENS", DEFAULT_DIARIO)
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
            "COALESCE(SUM(total_tokens),0) AS total_tokens "
            "FROM costos_consumo WHERE ts_utc >= ?", (_inicio_dia_utc(),),
        ).fetchone()
        usado = int(row["total_tokens"] or 0)
        limite = cfg["limite_diario"]
        return {
            "fecha_utc": datetime.now(timezone.utc).date().isoformat(),
            "limite_diario": limite,
            "consumido_hoy": usado,
            "restante_hoy": max(0, limite - usado),
            "llamadas_hoy": int(row["llamadas"] or 0),
            "prompt_tokens_hoy": int(row["prompt_tokens"] or 0),
            "completion_tokens_hoy": int(row["completion_tokens"] or 0),
            "porcentaje_uso_hoy": round(usado * 100.0 / limite, 2) if limite else 0.0,
        }
    finally:
        conn.close()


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
        self.llamadas = 0
        self.rondas_herramientas = 0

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
        self.gastado += total
        self.prompt_tokens += prompt
        self.completion_tokens += completion
        self.llamadas += 1
        conn = _conectar()
        try:
            with conn:
                conn.execute(
                    "INSERT INTO costos_consumo(ts_utc,request_id,fase,proveedor,modelo,"
                    "prompt_tokens,completion_tokens,total_tokens) VALUES(?,?,?,?,?,?,?,?)",
                    (datetime.now(timezone.utc).isoformat(), self.request_id, fase,
                     res.get("proveedor"), res.get("modelo"), prompt, completion, total),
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
            "porcentaje_usado": porcentaje,
            "alerta_suave_pct": self.cfg["alerta_suave_pct"],
            "alerta_suave": porcentaje >= self.cfg["alerta_suave_pct"],
            "diario": diario,
            "nota": "Tokens reales devueltos por los proveedores; la estimación previa es heurística conservadora.",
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
