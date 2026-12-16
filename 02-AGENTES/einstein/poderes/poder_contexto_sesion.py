"""Poder contexto_sesion - lee logs/usage.jsonl y calcula uso/costo.

Sin llamar a OpenRouter (analytics local). Si OPENROUTER_API_KEY esta
en env, se reporta que esta disponible pero NO se usa.

Precios hardcodeados (por 1M tokens) segun docs:
  gpt-6-luna:      entrada $0.10 / salida $0.50
  deepseek-flash:  entrada $0.14 / salida $0.28 (aprox)
  gpt-oss-120b:    entrada $0.15 / salida $0.60 (aprox)
"""

from __future__ import annotations

import json
import os
from pathlib import Path






BASE = "/home/opc/moovex-latam-v3"
TMP = "/tmp"


def _ok(data):
    return {"status": "ok", "data": data}


def _error(code, detail):
    return {"status": "error", "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    for base in (BASE, TMP):
        if ruta_abs == base or ruta_abs.startswith(base + os.sep):
            return True
    return False

USAGE_PATH = Path(__file__).resolve().parent.parent / "logs" / "usage.jsonl"

PRECIOS_POR_MILLON = {
    "gpt-6-luna": {"entrada": 0.10, "salida": 0.50},
    "deepseek-flash": {"entrada": 0.14, "salida": 0.28},
    "openai/gpt-oss-120b": {"entrada": 0.15, "salida": 0.60},
}


def _leer_usage() -> list[dict]:
    if not USAGE_PATH.exists():
        return []
    out = []
    for line in USAGE_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return out


def _costo_estimado(registros: list[dict]) -> float:
    total = 0.0
    for r in registros:
        if not r.get("ok"):
            continue
        modelo = r.get("modelo", "")
        precios = PRECIOS_POR_MILLON.get(modelo)
        if not precios:
            continue
        pt = int(r.get("prompt_tokens", 0))
        ct = int(r.get("completion_tokens", 0))
        total += (pt * precios["entrada"] + ct * precios["salida"]) / 1_000_000
    return round(total, 6)


def poder_contexto_sesion(params):
    """Devuelve resumen de uso de tokens/costo desde logs/usage.jsonl.

    params:
      desde: str ISO opcional - filtrar desde fecha
      hasta: str ISO opcional - filtrar hasta fecha
    """
    if not isinstance(params, dict):
        params = {}

    registros = _leer_usage()
    if not registros:
        return _ok({
            "usage_jsonl": str(USAGE_PATH),
            "existe": USAGE_PATH.exists(),
            "n_llamadas": 0,
            "tokens_total": 0,
            "costo_usd_estimado": 0.0,
            "openrouter_disponible": bool(os.environ.get("OPENROUTER_API_KEY")),
            "nota": "sin uso registrado todavia",
        })

    desde = params.get("desde")
    hasta = params.get("hasta")
    filtrados = []
    for r in registros:
        ts = r.get("ts", "")
        if desde and ts < desde:
            continue
        if hasta and ts > hasta:
            continue
        filtrados.append(r)

    n = len(filtrados)
    ok = sum(1 for r in filtrados if r.get("ok"))
    err = n - ok
    pt = sum(int(r.get("prompt_tokens", 0)) for r in filtrados)
    ct = sum(int(r.get("completion_tokens", 0)) for r in filtrados)
    tt = sum(int(r.get("total_tokens", 0)) for r in filtrados)

    por_proveedor: dict[str, dict] = {}
    for r in filtrados:
        prov = r.get("proveedor", "desconocido")
        d = por_proveedor.setdefault(prov, {"n": 0, "ok": 0, "err": 0,
                                            "prompt_tokens": 0, "completion_tokens": 0,
                                            "total_tokens": 0})
        d["n"] += 1
        if r.get("ok"):
            d["ok"] += 1
        else:
            d["err"] += 1
        d["prompt_tokens"] += int(r.get("prompt_tokens", 0))
        d["completion_tokens"] += int(r.get("completion_tokens", 0))
        d["total_tokens"] += int(r.get("total_tokens", 0))

    costo = _costo_estimado(filtrados)
    latencias = [int(r.get("latencia_ms", 0)) for r in filtrados if r.get("latencia_ms")]
    lat_prom = int(sum(latencias) / len(latencias)) if latencias else 0

    return _ok({
        "usage_jsonl": str(USAGE_PATH),
        "existe": True,
        "n_llamadas": n,
        "n_ok": ok,
        "n_error": err,
        "tokens": {"prompt": pt, "completion": ct, "total": tt},
        "costo_usd_estimado": costo,
        "por_proveedor": por_proveedor,
        "latencia_ms_promedio": lat_prom,
        "openrouter_disponible": bool(os.environ.get("OPENROUTER_API_KEY")),
        "filtros": {"desde": desde, "hasta": hasta},
    })
