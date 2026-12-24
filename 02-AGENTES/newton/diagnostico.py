"""Diagnostico de errores de Newton por ventana temporal.

Evita que un dashboard confunda errores historicos de pruebas con fallos
actuales. Distingue errores controlados (validacion/entrada) de fallos reales.
Solo lee logs JSONL; no modifica nada.
"""
from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict

ERRORES_CONTROLADOS = {"E_INVALID", "E_VALIDATION", "E_NOT_FOUND",
                       "E_CONFLICT", "E_PRECONDITION"}


def _parse_ts(valor):
    try:
        t = datetime.fromisoformat(str(valor))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        return t.astimezone(timezone.utc)
    except Exception:
        return None


def _es_error(item: dict) -> bool:
    estado = str(item.get("estado", "")).lower()
    status = str(item.get("status", "")).lower()
    return estado in ("error", "fallo", "failed") or status == "error" or bool(item.get("error"))


def _codigo(item: dict) -> str:
    e = item.get("error")
    if isinstance(e, dict):
        return str(e.get("code") or e.get("tipo") or "error")
    if e:
        return str(e)
    return str(item.get("estado") or item.get("status") or "error")


def analizar_errores(horas: int = 24, ahora: datetime | None = None) -> Dict[str, Any]:
    """Resumen de logs JSONL; `horas` filtra la ventana principal (1..720)."""
    from poderes import _llm_comun as _C
    horas = max(1, min(int(horas), 720))
    ahora = (ahora or datetime.now(timezone.utc)).astimezone(timezone.utc)
    desde = ahora - timedelta(hours=horas)
    entradas = errores = controlados = reales = 0
    en_ventana = reales_ventana = controlados_ventana = 0
    por_codigo = Counter()
    por_archivo = Counter()
    ultimo_error = None
    ultima_entrada = None
    try:
        rutas = sorted(Path(_C.LOGS_DIR).glob("*.jsonl"))
    except Exception:
        rutas = []
    for p in rutas:
        try:
            lineas = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        for linea in lineas:
            if not linea.strip():
                continue
            try:
                x = json.loads(linea)
            except Exception:
                continue
            if not isinstance(x, dict):
                continue
            entradas += 1
            t = _parse_ts(x.get("ts"))
            if t is not None:
                if ultima_entrada is None or t > _parse_ts(ultima_entrada["ts"]):
                    ultima_entrada = {"ts": t.isoformat(), "archivo": p.name,
                                      "estado": x.get("estado") or x.get("status")}
                if t >= desde:
                    en_ventana += 1
            if not _es_error(x):
                continue
            errores += 1
            code = _codigo(x)
            por_codigo[code] += 1
            por_archivo[p.name] += 1
            es_controlado = code in ERRORES_CONTROLADOS
            if es_controlado:
                controlados += 1
            else:
                reales += 1
            if t is not None and t >= desde:
                if es_controlado:
                    controlados_ventana += 1
                else:
                    reales_ventana += 1
            if t is not None and (ultimo_error is None or t > _parse_ts(ultimo_error["ts"])):
                ultimo_error = {"ts": t.isoformat(), "archivo": p.name,
                                "codigo": code, "controlado": es_controlado}
    return {"ventana_horas": horas, "desde_utc": desde.isoformat(), "hasta_utc": ahora.isoformat(),
            "entradas_totales": entradas, "entradas_ventana": en_ventana,
            "errores_totales": errores, "errores_controlados_totales": controlados,
            "fallos_reales_totales": reales, "errores_controlados_ventana": controlados_ventana,
            "fallos_reales_ventana": reales_ventana,
            "por_codigo_total": dict(por_codigo), "por_archivo_total": dict(por_archivo),
            "ultimo_error": ultimo_error, "ultima_entrada": ultima_entrada,
            "nota": "Errores controlados: validacion/entrada esperada. Fallos reales: E_INTERNAL u otros no controlados."}


def resumen_ventanas() -> Dict[str, Any]:
    """Tres vistas: 24h, 7d y total historico."""
    a = analizar_errores(24)
    b = analizar_errores(24 * 7)
    return {"resumen": {
        "errores_24h": a["errores_controlados_ventana"] + a["fallos_reales_ventana"],
        "fallos_reales_24h": a["fallos_reales_ventana"],
        "errores_controlados_24h": a["errores_controlados_ventana"],
        "errores_7d": b["errores_controlados_ventana"] + b["fallos_reales_ventana"],
        "fallos_reales_7d": b["fallos_reales_ventana"],
        "errores_historicos_totales": a["errores_totales"],
        "fallos_reales_historicos": a["fallos_reales_totales"],
        "errores_controlados_historicos": a["errores_controlados_totales"],
        "ultimo_error": a["ultimo_error"],
        "ultima_entrada": a["ultima_entrada"],
        "por_codigo_total": a["por_codigo_total"],
        "por_archivo_total": a["por_archivo_total"],
    }, "ventana_24h": a}
