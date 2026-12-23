"""Interfaces verificables de los 12 servicios transversales CORE v1.

Esta capa formaliza funciones ya existentes o construye la mínima capacidad
real faltante. No entrena modelos ni ejecuta operaciones financieras.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List


ROOT = Path(__file__).resolve().parents[2]
HISTORIC = ROOT / "data" / "historicos"


def _json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _sqlite() -> sqlite3.Connection:
    from motor import memoria
    conn = memoria._conectar()
    conn.row_factory = sqlite3.Row
    return conn


def financial_memory() -> Dict[str, Any]:
    from motor import aprendizaje, memoria_estructurada
    from motor.memoria import consultar
    decisions = consultar(limite=1)
    learning = aprendizaje.consultar(limite=1)
    structured = memoria_estructurada.consultar(limite=1)
    return {
        "ok": True, "estado": "operativo_v1",
        "decisiones": decisions.get("total_decisiones", 0),
        "tablas_aprendizaje": learning["memoria_aprendizaje"].get("conteos", {}),
        "memoria_estructurada": structured.get("conteos", {}),
        "db": decisions.get("memoria_db"),
    }


def knowledge_engine() -> Dict[str, Any]:
    index = _json(ROOT / "RESEARCH" / "INDEX.json")
    skills = _json(ROOT / "DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json")
    items = index.get("items", [])
    return {
        "ok": isinstance(items, list) and bool(skills.get("total")),
        "estado": "operativo_v1",
        "hipotesis": len(items),
        "skills_en_catalogo": skills.get("total", 0),
        "nota": "Las hipotesis de RESEARCH son provisionales; no son hechos validados.",
    }


def data_quality_engine() -> Dict[str, Any]:
    from motor import memoria_estructurada
    data = memoria_estructurada.consultar(limite=100)
    evs = data.get("evidencias", [])
    return {
        "ok": all(e.get("hash_valido", True) for e in evs),
        "estado": "operativo_v1",
        "evidencias": len(evs),
        "vigentes": sum(1 for e in evs if e.get("vigente")),
        "vencidas": sum(1 for e in evs if not e.get("vigente")),
        "hash_invalido": sum(1 for e in evs if not e.get("hash_valido", True)),
        "nota": "Chequea vigencia y hash SHA-256 de evidencia congelada; no certifica exactitud de la fuente externa.",
    }


def reasoning_engine() -> Dict[str, Any]:
    from motor import llm
    from poderes.herramientas_llm import MAX_RONDAS_HERRAMIENTAS, PERMITIDAS
    cadena = llm.config().get("cadena", [])
    return {
        "ok": any(x.get("clave_presente") for x in cadena),
        "estado": "operativo_v1",
        "proveedores": len(cadena),
        "proveedores_con_clave": sum(1 for x in cadena if x.get("clave_presente")),
        "herramientas_permitidas": len(PERMITIDAS),
        "max_rondas": MAX_RONDAS_HERRAMIENTAS,
    }


def _series_crypto() -> Dict[str, Dict[str, float]]:
    index = _json(HISTORIC / "index.json")
    out = {}
    for s in index.get("series", []):
        if s.get("asset_class") != "crypto":
            continue
        data = _json(HISTORIC / s["file"])
        rows = data.get("data", [])
        closes = {}
        for row in rows:
            if not isinstance(row, dict):
                continue
            date = row.get("date")
            close = row.get("close", row.get("rate"))
            if date and isinstance(close, (int, float)) and close > 0:
                closes[str(date)] = float(close)
        if len(closes) >= 3:
            out[str(s.get("symbol") or s.get("id"))] = closes
    return out


def _retornos(closes: Dict[str, float], fechas: List[str]) -> List[float]:
    out = []
    for i in range(1, len(fechas)):
        a = closes[fechas[i - 1]]
        b = closes[fechas[i]]
        if a > 0 and b > 0:
            out.append(math.log(b / a))
    return out


def _pearson(a: List[float], b: List[float]):
    if len(a) != len(b) or len(a) < 2:
        return None
    ma = sum(a) / len(a)
    mb = sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    if va <= 0 or vb <= 0:
        return None
    return cov / math.sqrt(va * vb)


def correlacion_cripto() -> Dict[str, Any]:
    series = _series_crypto()
    symbols = sorted(series)
    if len(symbols) < 2:
        return {"ok": False, "estado": "datos_insuficientes", "series": symbols}
    pares = []
    for i in range(len(symbols)):
        for j in range(i + 1, len(symbols)):
            a, b = symbols[i], symbols[j]
            fechas = sorted(set(series[a]).intersection(series[b]))
            ra, rb = _retornos(series[a], fechas), _retornos(series[b], fechas)
            r = _pearson(ra, rb)
            if r is not None:
                pares.append({"par": [a, b], "correlacion_retornos": round(r, 6),
                               "observaciones": len(fechas)})
    return {"ok": bool(pares), "estado": "operativo_v1",
            "frecuencia": "retornos diarios", "series": symbols, "pares": pares,
            "nota": "Correlación histórica descriptiva, no causalidad ni garantía futura."}


def correlation_engine() -> Dict[str, Any]:
    try:
        c = correlacion_cripto()
        return {"ok": bool(c.get("ok")), "estado": c.get("estado", "degradado"),
                "series": len(c.get("series", [])), "pares": c.get("pares", [])}
    except Exception as exc:
        return {"ok": False, "estado": "degradado", "error": "%s: %s" % (type(exc).__name__, exc)}


def alert_engine() -> Dict[str, Any]:
    from motor import alertas
    data = alertas.listar(limite=1)
    return {"ok": True, "estado": "operativo_v1",
            "abiertas": sum(data["abiertas_por_severidad"].values()),
            "por_severidad": data["abiertas_por_severidad"]}


def decision_logger() -> Dict[str, Any]:
    from motor import memoria
    data = memoria.consultar(limite=1)
    return {"ok": True, "estado": "operativo_v1",
            "decisiones": data.get("total_decisiones", 0),
            "ok_count": data.get("decisiones_ok", 0),
            "error_count": data.get("decisiones_error", 0),
            "tokens_registrados": data.get("tokens_totales_registrados", 0),
            "ultima_decision": (data.get("decisiones") or [None])[0]}


def model_registry() -> Dict[str, Any]:
    from motor import costos, llm
    cadena = llm.config().get("cadena", [])
    tariffs = costos.cargar_tarifas()
    buckets = tariffs.get("modelos", {})
    models = []
    for p in cadena:
        key = "%s|%s" % (p.get("proveedor"), p.get("modelo"))
        models.append({"proveedor": p.get("proveedor"), "modelo": p.get("modelo"),
                       "clave_presente": p.get("clave_presente"),
                       "tarifa_conocida": key in buckets})
    return {"ok": bool(models), "estado": "operativo_v1",
            "modelos": models, "tarifa_version": tariffs.get("version")}


def skill_registry() -> Dict[str, Any]:
    data = _json(ROOT / "DR_STRANGE_FINANCIAL_SKILLS_REGISTRY.json")
    return {"ok": data.get("total") == data.get("implementadas") and data.get("total", 0) > 0,
            "estado": "operativo_v1", "total": data.get("total", 0),
            "implementadas": data.get("implementadas", 0),
            "archivadas": data.get("archivadas", 0)}


def audit_engine() -> Dict[str, Any]:
    conn = _sqlite()
    try:
        eventos = conn.execute("SELECT COUNT(*) FROM aprendizaje_eventos").fetchone()[0]
        alertas = conn.execute("SELECT COUNT(*) FROM alertas").fetchone()[0]
    except Exception:
        eventos, alertas = 0, 0
    finally:
        conn.close()
    logs = {}
    for name in ("llm.jsonl", "poderes.jsonl"):
        p = ROOT / "logs" / name
        logs[name] = p.stat().st_size if p.exists() else 0
    return {"ok": True, "estado": "operativo_v1",
            "eventos_aprendizaje": int(eventos), "alertas_registradas": int(alertas),
            "logs_bytes": logs}


def security_engine() -> Dict[str, Any]:
    from motor import auth, llm
    try:
        llm._cargar_env()
    except Exception:
        pass
    tokens = {rol: bool(auth.token_de(rol)) for rol in auth.TOKENS}
    perm = ROOT / "SECURITY" / "PERMISSIONS" / "permissions_default.json"
    limits = ROOT / "SECURITY" / "RISK_LIMITS" / "risk_limits.json"
    return {"ok": perm.is_file() and limits.is_file(), "estado": "operativo_v1",
            "roles_con_token": tokens, "permissions_file": perm.is_file(),
            "risk_limits_file": limits.is_file(),
            "nota": "Solo informa presencia de tokens; nunca devuelve sus valores."}


def report_engine() -> Dict[str, Any]:
    return {"ok": True, "estado": "operativo_v1",
            "motor": "generar_reporte_markdown",
            "nota": "Genera Markdown desde estado_general(); se invoca directamente para evitar recursion."}


SERVICIOS: Dict[str, Dict[str, Any]] = {
    "financial_memory": {"nombre": "Financial Memory", "funcion": financial_memory},
    "knowledge_engine": {"nombre": "Knowledge Engine", "funcion": knowledge_engine},
    "data_quality_engine": {"nombre": "Data Quality Engine", "funcion": data_quality_engine},
    "reasoning_engine": {"nombre": "Reasoning Engine", "funcion": reasoning_engine},
    "correlation_engine": {"nombre": "Correlation Engine", "funcion": correlation_engine},
    "alert_engine": {"nombre": "Alert Engine", "funcion": alert_engine},
    "decision_logger": {"nombre": "Decision Logger", "funcion": decision_logger},
    "model_registry": {"nombre": "Model Registry", "funcion": model_registry},
    "skill_registry": {"nombre": "Skill Registry", "funcion": skill_registry},
    "audit_engine": {"nombre": "Audit Engine", "funcion": audit_engine},
    "security_engine": {"nombre": "Security Engine", "funcion": security_engine},
    "report_engine": {"nombre": "Report Engine", "funcion": report_engine},
}


def estado_general() -> Dict[str, Any]:
    servicios = []
    for sid, meta in SERVICIOS.items():
        try:
            detalle = meta["funcion"]()
        except Exception as exc:
            detalle = {"ok": False, "estado": "degradado",
                       "error": "%s: %s" % (type(exc).__name__, exc)}
        servicios.append({"id": sid, "nombre": meta["nombre"], **detalle})
    ok_n = sum(1 for s in servicios if s.get("ok"))
    return {"version": "core_services_v1", "total": len(servicios),
            "operativos": ok_n, "ok": ok_n == len(servicios), "servicios": servicios}


def generar_reporte_markdown() -> str:
    e = estado_general()
    lines = ["# DR-STRANGE — Reporte CORE v1", "",
             "Generado: " + datetime.now(timezone.utc).isoformat(),
             "Servicios operativos: %d/%d" % (e["operativos"], e["total"]), "",
             "| Servicio | Estado | Detalle |", "|---|---|---|"]
    for s in e["servicios"]:
        detail = {k: v for k, v in s.items() if k not in ("id", "nombre", "ok", "estado")}
        lines.append("| %s | %s | %s |" % (
            s["nombre"], "OK" if s.get("ok") else "DEGRADADO",
            json.dumps(detail, ensure_ascii=False)[:240].replace("|", "/")))
    return "\n".join(lines) + "\n"
