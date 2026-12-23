"""Regresion: horas y timestamps no son tickers de TradingView."""
from __future__ import annotations

from poderes import poder_ejecutar_skill as ejecutar


def test_horas_y_fechas_iso_no_generan_tickers():
    texto = (
        "Datos reales al corte 2026-12-23T23:25 UTC. Última vela 2026-12-23T12:20. "
        "Hora 23:25, hora 00:00:00. Analizar BTCUSDT."
    )
    assert ejecutar._simbolos_tradingview({}, texto) == []


def test_tickers_reales_si_se_detectan():
    texto = "Revisar NASDAQ:AAPL, BITSTAMP:BTCUSD y FX:EURUSD junto a 09:30."
    assert ejecutar._simbolos_tradingview({}, texto) == [
        "NASDAQ:AAPL", "BITSTAMP:BTCUSD", "FX:EURUSD"]
