"""Ledger de costos de Newton por proveedor/modelo y presupuesto diario USD.

La tarifa versionada distingue plan gratuito (Gemini/Groq) de pago (OpenAI).
costo_usd = facturable esperado; costo_referencia_usd = precio de lista.
Nunca convierte un modelo desconocido en costo cero.
"""
from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
PRECIOS = BASE / "config" / "precios_llm.json"
RUTA_DB_DEFAULT = "/home/opc/moovex-runtime/data/newton/costos.sqlite3"
SCHEMA = """
CREATE TABLE IF NOT EXISTS costos_consumo (
 id INTEGER PRIMARY KEY AUTOINCREMENT, ts_utc TEXT NOT NULL,
 request_id TEXT, etapa TEXT, workflow_id TEXT, proveedor TEXT, modelo TEXT,
 prompt_tokens INTEGER NOT NULL DEFAULT 0, completion_tokens INTEGER NOT NULL DEFAULT 0,
 cached_tokens INTEGER NOT NULL DEFAULT 0, total_tokens INTEGER NOT NULL DEFAULT 0,
 costo_usd REAL, costo_referencia_usd REAL, tarifa_version TEXT,
 plan_comercial TEXT, tarifa_encontrada INTEGER NOT NULL DEFAULT 0,
 tarifa_aplicada_json TEXT
);
"""


def cargar_tarifas():
    return json.loads(PRECIOS.read_text(encoding="utf-8"))


def ruta_db():
    return Path(os.environ.get("NEWTON_COST_DB", RUTA_DB_DEFAULT))


def _conectar():
    ruta = ruta_db()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(ruta))
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def _inicio_dia_utc():
    return datetime.now(timezone.utc).date().isoformat() + "T00:00:00+00:00"


def calcular_costo(proveedor, modelo, usage=None):
    """Devuelve cargo facturable, costo de referencia y tarifa aplicada."""
    usage = usage or {}
    tariffs = cargar_tarifas()
    key = "%s|%s" % (proveedor, modelo)
    rate = tariffs.get("modelos", {}).get(key)
    if not isinstance(rate, dict):
        return {"encontrada": False, "costo_usd": None, "costo_referencia_usd": None,
                "plan_comercial": None, "tarifa_version": tariffs.get("version"),
                "moneda": tariffs.get("moneda", "USD"), "tarifa_aplicada": None}
    p = max(0, int(usage.get("prompt_tokens") or 0))
    c = max(0, int(usage.get("completion_tokens") or 0))
    cached = max(0, min(int(usage.get("cached_tokens") or 0), p))
    inp = float(rate.get("input_por_millon") or 0)
    out = float(rate.get("output_por_millon") or 0)
    cached_rate = float(rate.get("cached_input_por_millon", inp))
    long_context = False
    threshold = rate.get("long_context_umbral_tokens")
    if threshold is not None and p > int(threshold):
        long_context = True
        inp = float(rate.get("input_largo_por_millon", inp))
        out = float(rate.get("output_largo_por_millon", out))
        cached_rate = float(rate.get("cached_input_largo_por_millon", cached_rate))
    ref = round(((p - cached) * inp + cached * cached_rate + c * out) / 1_000_000.0, 8)
    plan = str(rate.get("plan_comercial") or "pago").lower()
    billable = 0.0 if plan == "gratuito" else ref
    tarifa = {"proveedor": proveedor, "modelo": modelo, "plan_comercial": plan,
              "contexto_largo": long_context, "input_por_millon": inp,
              "output_por_millon": out, "cached_input_por_millon": cached_rate,
              "costo_referencia_usd": ref, "costo_facturable_esperado_usd": billable}
    return {"encontrada": True, "costo_usd": billable, "costo_referencia_usd": ref,
            "plan_comercial": plan, "tarifa_version": tariffs.get("version"),
            "moneda": tariffs.get("moneda", "USD"), "tarifa_aplicada": tarifa}


def registrar(proveedor, modelo, usage=None, request_id=None, etapa=None, workflow_id=None):
    usage = usage or {}
    info = calcular_costo(proveedor, modelo, usage)
    p = max(0, int(usage.get("prompt_tokens") or 0))
    c = max(0, int(usage.get("completion_tokens") or 0))
    cached = max(0, int(usage.get("cached_tokens") or 0))
    total = int(usage.get("total_tokens") or (p + c))
    conn = _conectar()
    try:
        cur = conn.execute(
            "INSERT INTO costos_consumo(ts_utc,request_id,etapa,workflow_id,proveedor,modelo,"
            "prompt_tokens,completion_tokens,cached_tokens,total_tokens,costo_usd,"
            "costo_referencia_usd,tarifa_version,plan_comercial,tarifa_encontrada,"
            "tarifa_aplicada_json) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (datetime.now(timezone.utc).isoformat(), request_id, etapa, workflow_id,
             proveedor, modelo, p, c, cached, total, info["costo_usd"],
             info["costo_referencia_usd"], info["tarifa_version"], info["plan_comercial"],
             1 if info["encontrada"] else 0,
             json.dumps(info["tarifa_aplicada"], ensure_ascii=False) if info["tarifa_aplicada"] else None))
        conn.commit()
        rid = cur.lastrowid
    finally:
        conn.close()
    return {"registro_id": rid, **info}


def resumen_diario():
    cfg = float(os.environ.get("NEWTON_COST_DAILY_USD", "10.0") or "10.0")
    conn = _conectar()
    try:
        row = conn.execute(
            "SELECT COUNT(*) AS llamadas, COALESCE(SUM(prompt_tokens),0) AS prompt_tokens, "
            "COALESCE(SUM(completion_tokens),0) AS completion_tokens, "
            "COALESCE(SUM(total_tokens),0) AS total_tokens, "
            "COALESCE(SUM(costo_usd),0) AS costo_usd, "
            "COALESCE(SUM(costo_referencia_usd),0) AS costo_ref, "
            "COALESCE(SUM(CASE WHEN tarifa_encontrada=0 THEN 1 ELSE 0 END),0) AS sin_tarifa "
            "FROM costos_consumo WHERE ts_utc>=?", (_inicio_dia_utc(),)).fetchone()
        costo = round(float(row["costo_usd"] or 0), 8)
        return {"fecha_utc": datetime.now(timezone.utc).date().isoformat(),
                "llamadas_hoy": int(row["llamadas"] or 0),
                "tokens_hoy": int(row["total_tokens"] or 0),
                "prompt_tokens_hoy": int(row["prompt_tokens"] or 0),
                "completion_tokens_hoy": int(row["completion_tokens"] or 0),
                "llamadas_sin_tarifa_hoy": int(row["sin_tarifa"] or 0),
                "costo_usd_estimado_hoy": costo,
                "costo_referencia_usd_estimado_hoy": round(float(row["costo_ref"] or 0), 8),
                "limite_usd_diario": cfg,
                "porcentaje_uso_usd_hoy": round(costo * 100.0 / cfg, 4) if cfg else 0.0,
                "restante_usd_estimado_hoy": round(max(0.0, cfg - costo), 8),
                "tarifa_version": cargar_tarifas().get("version")}
    finally:
        conn.close()


def permite_pago():
    s = resumen_diario()
    return (s["costo_usd_estimado_hoy"] < s["limite_usd_diario"]), s


def resumen_por_proveedor_hoy():
    conn = _conectar()
    try:
        rows = conn.execute(
            "SELECT proveedor,modelo,COUNT(*) AS llamadas,SUM(total_tokens) AS tokens,"
            "COALESCE(SUM(costo_usd),0) AS costo,COALESCE(SUM(costo_referencia_usd),0) AS ref "
            "FROM costos_consumo WHERE ts_utc>=? GROUP BY proveedor,modelo "
            "ORDER BY llamadas DESC", (_inicio_dia_utc(),)).fetchall()
        return [{"proveedor": r["proveedor"], "modelo": r["modelo"],
                 "llamadas": int(r["llamadas"]), "tokens": int(r["tokens"] or 0),
                 "costo_usd_estimado": round(float(r["costo"] or 0), 8),
                 "costo_referencia_usd_estimado": round(float(r["ref"] or 0), 8)} for r in rows]
    finally:
        conn.close()


def estado_costos():
    return {"moneda": cargar_tarifas().get("moneda", "USD"),
            "tarifa_version": cargar_tarifas().get("version"),
            "hoy": resumen_diario(), "por_proveedor_hoy": resumen_por_proveedor_hoy()}
