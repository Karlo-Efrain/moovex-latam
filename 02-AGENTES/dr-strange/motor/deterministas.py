"""Cálculos deterministas de DR-STRANGE: Python puro, sin red ni LLM.

No son asesoramiento financiero ni ejecutan operaciones. Las entradas deben
ser precios/parámetros conocidos; ante datos inválidos devuelven E_INVALID.
"""
from __future__ import annotations

import json
import math
import statistics
from typing import Any, Dict, List


class ErrorCalculo(ValueError):
    pass


def _serie(params: Dict[str, Any], entrada: str) -> List[float]:
    raw = params.get("precios") or params.get("serie") or params.get("datos") or entrada
    if isinstance(raw, dict):
        raw = raw.get("precios") or raw.get("serie") or raw.get("datos")
    if isinstance(raw, str):
        try:
            parsed = json.loads(raw)
            raw = parsed
        except Exception:
            partes = [p.strip() for p in raw.replace(";", ",").split(",") if p.strip()]
            try:
                raw = [float(p) for p in partes]
            except Exception:
                raise ErrorCalculo("precios debe ser lista de números o JSON válido")
    if isinstance(raw, dict):
        raw = raw.get("precios") or raw.get("serie") or raw.get("datos")
    if not isinstance(raw, list) or len(raw) < 2:
        raise ErrorCalculo("se requieren al menos 2 precios en una lista")
    try:
        vals = [float(x) for x in raw]
    except Exception:
        raise ErrorCalculo("todos los precios deben ser numéricos")
    if any((not math.isfinite(x)) or x <= 0 for x in vals):
        raise ErrorCalculo("todos los precios deben ser finitos y positivos")
    return vals


def _rsi_wilder(closes: List[float], n: int = 14):
    if len(closes) < n + 1:
        return None
    diffs = [b - a for a, b in zip(closes, closes[1:])]
    avg_gain = sum(max(d, 0) for d in diffs[:n]) / n
    avg_loss = sum(max(-d, 0) for d in diffs[:n]) / n
    for d in diffs[n:]:
        avg_gain = (avg_gain * (n - 1) + max(d, 0)) / n
        avg_loss = (avg_loss * (n - 1) + max(-d, 0)) / n
    if avg_loss == 0:
        return 100.0 if avg_gain > 0 else 50.0
    rs = avg_gain / avg_loss
    return 100.0 - 100.0 / (1.0 + rs)


def metricas_financieras(params: Dict[str, Any], entrada: str = "") -> Dict[str, Any]:
    """Retorno total, volatilidad anualizada, drawdown y SMA/RSI básicos."""
    prices = _serie(params, entrada)
    try:
        periodos = float(params.get("periodos_anuales", 365))
        if not math.isfinite(periodos) or periodos <= 0:
            raise ValueError
    except Exception:
        raise ErrorCalculo("periodos_anuales debe ser número positivo")
    retorno_total = (prices[-1] / prices[0] - 1.0) * 100.0
    log_rets = [math.log(b / a) for a, b in zip(prices, prices[1:])]
    vol = statistics.pstdev(log_rets) * math.sqrt(periodos) * 100.0 if len(log_rets) >= 2 else None
    peak = prices[0]
    peak_i = trough_i = 0
    mdd = 0.0
    for i, p in enumerate(prices):
        if p > peak:
            peak, peak_i = p, i
        dd = p / peak - 1.0
        if dd < mdd:
            mdd, trough_i = dd, i
    rsi = _rsi_wilder(prices)
    return {"n_observaciones": len(prices), "precio_inicial": prices[0], "precio_final": prices[-1],
            "retorno_total_pct": round(retorno_total, 8),
            "volatilidad_log_anualizada_pct": round(vol, 8) if vol is not None else None,
            "max_drawdown_pct": round(mdd * 100.0, 8),
            "max_drawdown_pico_indice": peak_i, "max_drawdown_valle_indice": trough_i,
            "sma20": round(sum(prices[-20:]) / 20.0, 8) if len(prices) >= 20 else None,
            "sma50": round(sum(prices[-50:]) / 50.0, 8) if len(prices) >= 50 else None,
            "rsi14_wilder": round(rsi, 8) if rsi is not None else None,
            "periodos_anuales_supuestos": periodos,
            "metodo": "Python puro; volatilidad con desviación poblacional de log-retornos y raíz anual; RSI Wilder."}


def dimensionar_posicion(params: Dict[str, Any], entrada: str = "") -> Dict[str, Any]:
    """Calcula unidades y pérdida máxima a partir de capital, entrada y stop."""
    try:
        capital = float(params.get("capital"))
        entrada_precio = float(params.get("precio_entrada"))
        stop = float(params.get("precio_stop"))
        riesgo_pct = float(params.get("riesgo_pct", 1.0))
    except Exception:
        raise ErrorCalculo("capital, precio_entrada y precio_stop deben ser numéricos")
    if not all(math.isfinite(x) and x > 0 for x in (capital, entrada_precio, stop, riesgo_pct)):
        raise ErrorCalculo("capital, precios y riesgo_pct deben ser positivos y finitos")
    direccion = str(params.get("direccion", "long")).lower()
    if direccion not in ("long", "short"):
        raise ErrorCalculo("direccion debe ser long o short")
    if direccion == "long" and stop >= entrada_precio:
        raise ErrorCalculo("en long el stop debe estar por debajo de la entrada")
    if direccion == "short" and stop <= entrada_precio:
        raise ErrorCalculo("en short el stop debe estar por encima de la entrada")
    riesgo_usd = capital * riesgo_pct / 100.0
    riesgo_por_unidad = abs(entrada_precio - stop)
    unidades = riesgo_usd / riesgo_por_unidad
    max_exp = params.get("max_exposicion_pct")
    cap_exposicion = None
    if max_exp is not None:
        try:
            max_exp = float(max_exp)
            if not (math.isfinite(max_exp) and 0 < max_exp <= 100):
                raise ValueError
        except Exception:
            raise ErrorCalculo("max_exposicion_pct debe estar entre 0 y 100")
        cap_unidades = capital * max_exp / 100.0 / entrada_precio
        cap_exposicion = unidades > cap_unidades
        unidades = min(unidades, cap_unidades)
    valor_posicion = unidades * entrada_precio
    perdida_max = unidades * riesgo_por_unidad
    out = {"capital": capital, "direccion": direccion, "precio_entrada": entrada_precio,
           "precio_stop": stop, "riesgo_pct_solicitado": riesgo_pct,
           "riesgo_por_unidad": riesgo_por_unidad, "riesgo_usd_presupuestado": round(riesgo_usd, 8),
           "unidades": round(unidades, 8), "valor_posicion": round(valor_posicion, 8),
           "exposicion_pct": round(valor_posicion / capital * 100.0, 8),
           "perdida_maxima_en_stop": round(perdida_max, 8),
           "riesgo_efectivo_pct": round(perdida_max / capital * 100.0, 8),
           "limitada_por_exposicion": cap_exposicion,
           "metodo": "Riesgo monetario / distancia al stop; sin comisiones, slippage, gap ni apalancamiento."}
    objetivo = params.get("objetivo_precio")
    if objetivo is not None:
        try:
            objetivo = float(objetivo)
            if not math.isfinite(objetivo) or objetivo <= 0:
                raise ValueError
        except Exception:
            raise ErrorCalculo("objetivo_precio debe ser número positivo")
        movimiento = (objetivo - entrada_precio) if direccion == "long" else (entrada_precio - objetivo)
        out["objetivo_precio"] = objetivo
        out["r_multiple_bruto"] = round(movimiento / riesgo_por_unidad, 8)
    return out


HANDLERS = {
    "DRS-10-001": lambda params, entrada: metricas_financieras(params, entrada),
    "DRS-10-002": lambda params, entrada: dimensionar_posicion(params, entrada),
}
