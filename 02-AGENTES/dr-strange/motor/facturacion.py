"""Conciliación de facturas reales contra el costo tokenizado de DR-STRANGE."""
from __future__ import annotations

import os
import uuid
from datetime import date, datetime, time, timedelta, timezone
from typing import Any, Dict, List

from motor import costos
from motor.aprendizaje import AprendizajeError, AprendizajeNoEncontrado, AprendizajeNoPermitido


SCHEMA = """
CREATE TABLE IF NOT EXISTS costos_facturas (
    factura_id TEXT PRIMARY KEY,
    proveedor TEXT NOT NULL,
    periodo_desde TEXT NOT NULL,
    periodo_hasta TEXT NOT NULL,
    monto_usd REAL NOT NULL,
    moneda TEXT NOT NULL DEFAULT 'USD',
    identificador TEXT,
    nota TEXT,
    registrada_en TEXT NOT NULL,
    registrada_por TEXT
);
"""


def _ahora():
    return datetime.now(timezone.utc).isoformat()


def _conectar():
    conn = costos._conectar()
    conn.executescript(SCHEMA)
    return conn


def _texto(valor, nombre, requerido=True):
    if valor is None:
        if requerido:
            raise AprendizajeError("falta %s" % nombre)
        return None
    if not isinstance(valor, str) or not valor.strip():
        raise AprendizajeError("%s debe ser texto no vacío" % nombre)
    return valor.strip()


def _fecha(valor, nombre):
    text = _texto(valor, nombre)
    try:
        return date.fromisoformat(text)
    except Exception as exc:
        raise AprendizajeError("%s debe ser YYYY-MM-DD" % nombre) from exc


def _tolerancia():
    try:
        return abs(float(os.environ.get("DR_STRANGE_INVOICE_TOLERANCE_PCT", "5") or 5))
    except Exception:
        return 5.0


def registrar_factura(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    proveedor = _texto(datos.get("proveedor"), "proveedor").lower()
    desde = _fecha(datos.get("periodo_desde"), "periodo_desde")
    hasta = _fecha(datos.get("periodo_hasta"), "periodo_hasta")
    if hasta < desde:
        raise AprendizajeError("periodo_hasta no puede ser anterior a periodo_desde")
    moneda = str(datos.get("moneda") or "USD").strip().upper()
    if moneda != "USD":
        raise AprendizajeError("esta conciliación solo soporta USD")
    try:
        monto = float(datos.get("monto_usd"))
    except Exception as exc:
        raise AprendizajeError("monto_usd debe ser numérico") from exc
    if monto < 0:
        raise AprendizajeError("monto_usd no puede ser negativo")
    fid = "FAC-" + uuid.uuid4().hex[:12]
    actor = datos.get("actor") or "operador"
    conn = _conectar()
    try:
        with conn:
            conn.execute(
                "INSERT INTO costos_facturas(factura_id,proveedor,periodo_desde,periodo_hasta,"
                "monto_usd,moneda,identificador,nota,registrada_en,registrada_por) "
                "VALUES(?,?,?,?,?,?,?,?,?,?)",
                (fid, proveedor, desde.isoformat(), hasta.isoformat(), monto, moneda,
                 _texto(datos.get("identificador"), "identificador", requerido=False),
                 _texto(datos.get("nota"), "nota", requerido=False), _ahora(), actor),
            )
        row = dict(conn.execute("SELECT * FROM costos_facturas WHERE factura_id=?", (fid,)).fetchone())
        row["conciliacion"] = _conciliar(conn, row)
        return row
    finally:
        conn.close()


def _conciliar(conn, factura):
    start = datetime.combine(date.fromisoformat(factura["periodo_desde"]), time.min,
                           tzinfo=timezone.utc).isoformat()
    end = datetime.combine(date.fromisoformat(factura["periodo_hasta"]) + timedelta(days=1),
                           time.min, tzinfo=timezone.utc).isoformat()
    row = conn.execute(
        "SELECT COUNT(*) AS llamadas, COALESCE(SUM(total_tokens),0) AS tokens, "
        "COALESCE(SUM(costo_usd),0) AS costo_usd, "
        "COALESCE(SUM(CASE WHEN tarifa_encontrada=0 THEN 1 ELSE 0 END),0) AS sin_tarifa "
        "FROM costos_consumo WHERE lower(proveedor)=? AND ts_utc>=? AND ts_utc<?",
        (str(factura["proveedor"]).lower(), start, end)).fetchone()
    estimado = round(float(row["costo_usd"] or 0), 8)
    facturado = round(float(factura["monto_usd"]), 8)
    diff = round(facturado - estimado, 8)
    diff_pct = round(diff * 100.0 / estimado, 4) if estimado else None
    tol = _tolerancia()
    if int(row["sin_tarifa"] or 0) > 0:
        estado = "requiere_revision_por_sin_tarifa"
    elif diff_pct is not None and abs(diff_pct) <= tol:
        estado = "conciliada_dentro_de_tolerancia"
    else:
        estado = "diferencia_material"
    return {
        "periodo_utc": {"desde": start, "hasta_exclusivo": end},
        "llamadas": int(row["llamadas"] or 0), "tokens": int(row["tokens"] or 0),
        "costo_tokenizado_usd": estimado, "monto_facturado_usd": facturado,
        "diferencia_usd": diff, "diferencia_pct": diff_pct,
        "tolerancia_pct": tol, "llamadas_sin_tarifa": int(row["sin_tarifa"] or 0),
        "estado": estado,
        "nota": "Compara factura registrada manualmente contra costo tokenizado estándar; no incluye impuestos o cargos no-token.",
    }


def listar_facturas(conciliar=True):
    conn = _conectar()
    try:
        rows = [dict(r) for r in conn.execute(
            "SELECT * FROM costos_facturas ORDER BY registrada_en DESC").fetchall()]
        if conciliar:
            for r in rows:
                r["conciliacion"] = _conciliar(conn, r)
        return rows
    finally:
        conn.close()


def conciliar_factura(datos: Dict[str, Any]):
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    fid = _texto(datos.get("factura_id"), "factura_id")
    conn = _conectar()
    try:
        row = conn.execute("SELECT * FROM costos_facturas WHERE factura_id=?", (fid,)).fetchone()
        if row is None:
            raise AprendizajeNoEncontrado("factura_id no existe: %s" % fid)
        return {"factura": dict(row), "conciliacion": _conciliar(conn, dict(row))}
    finally:
        conn.close()


def conciliar_todas(datos=None):
    return {"facturas": listar_facturas(conciliar=True)}
