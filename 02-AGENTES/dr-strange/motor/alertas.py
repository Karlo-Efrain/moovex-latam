"""Alertas operativas internas de DR-STRANGE.

El scheduler activo ejecuta `revisar()` cada 5 minutos. Las alertas se
persisten en la memoria SQLite con deduplicación por clave abierta y se
resuelven automáticamente cuando la condición desaparece.
"""
from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from motor import memoria


SCHEMA = """
CREATE TABLE IF NOT EXISTS alertas (
    alerta_id TEXT PRIMARY KEY,
    clave TEXT NOT NULL,
    ts_utc TEXT NOT NULL,
    origen TEXT NOT NULL DEFAULT 'automatico',
    tipo TEXT NOT NULL,
    severidad TEXT NOT NULL,
    mensaje TEXT NOT NULL,
    contexto_json TEXT NOT NULL DEFAULT '{}',
    estado TEXT NOT NULL DEFAULT 'abierta',
    resuelta_en TEXT,
    resuelta_por TEXT
);
CREATE INDEX IF NOT EXISTS ix_alertas_estado ON alertas(estado);
CREATE INDEX IF NOT EXISTS ix_alertas_clave ON alertas(clave);
"""


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def _conectar():
    conn = memoria._conectar()
    conn.executescript(SCHEMA)
    # En una instalación nueva las tablas de aprendizaje y memoria estructurada
    # pueden no existir todavía; el motor de alertas debe poder inicializarlas.
    from motor import aprendizaje, memoria_estructurada
    conn.executescript(aprendizaje.SCHEMA)
    conn.executescript(memoria_estructurada.SCHEMA)
    return conn


def _fila(row):
    if row is None:
        return None
    item = dict(row)
    try:
        item["contexto"] = json.loads(item.pop("contexto_json", "{}") or "{}")
    except Exception:
        item["contexto"] = {}
    return item


def _abrir_si_falta(conn, clave: str, tipo: str, severidad: str,
                    mensaje: str, contexto: Optional[Dict[str, Any]] = None) -> bool:
    existing = conn.execute(
        "SELECT alerta_id FROM alertas WHERE clave=? AND estado='abierta' LIMIT 1",
        (clave,)).fetchone()
    if existing:
        return False
    conn.execute(
        "INSERT INTO alertas(alerta_id,clave,ts_utc,origen,tipo,severidad,mensaje,"
        "contexto_json,estado) VALUES(?,?,?,?,?,?,?,?,?)",
        ("AL-" + uuid.uuid4().hex[:12], clave, _ahora(), "automatico", tipo,
         severidad, mensaje, json.dumps(contexto or {}, ensure_ascii=False), "abierta"),
    )
    return True


def revisar() -> Dict[str, Any]:
    """Evalúa condiciones actuales, crea alertas abiertas y resuelve las obsoletas."""
    active_keys = set()
    conn = _conectar()
    try:
        now = _ahora()
        # 1) Seguimientos vencidos.
        for row in conn.execute(
                "SELECT seguimiento_id,request_id,revisar_despues_utc,metrica,nota "
                "FROM seguimientos WHERE estado='pendiente' AND revisar_despues_utc<=?",
                (now,)).fetchall():
            key = "seguimiento_vencido:" + row["seguimiento_id"]
            active_keys.add(key)
            _abrir_si_falta(
                conn, key, "seguimiento_vencido", "warning",
                "Seguimiento vencido para %s (%s)" % (
                    row["request_id"], row["metrica"] or "sin metrica"),
                {"seguimiento_id": row["seguimiento_id"], "request_id": row["request_id"],
                 "revisar_despues_utc": row["revisar_despues_utc"], "nota": row["nota"]},
            )
        # 2) Incidentes abiertos.
        for row in conn.execute(
                "SELECT incidente_id,severidad,tipo,descripcion,request_id "
                "FROM incidentes_operativos WHERE estado='abierto'").fetchall():
            key = "incidente_abierto:" + row["incidente_id"]
            active_keys.add(key)
            severity = "critical" if row["severidad"] == "critical" else "warning"
            _abrir_si_falta(
                conn, key, "incidente_abierto", severity,
                "Incidente abierto %s: %s" % (row["tipo"], row["descripcion"][:180]),
                {"incidente_id": row["incidente_id"], "severidad": row["severidad"],
                 "request_id": row["request_id"]},
            )
        # 3) Costo diario: umbral suave y límite duro.
        try:
            from motor import costos
            cfg = costos.configuracion()
            daily = costos.resumen_diario()
            pct = daily.get("porcentaje_uso_hoy", 0.0)
            if pct >= cfg["alerta_suave_pct"]:
                key = "costo_diario:%s:suave" % daily["fecha_utc"]
                active_keys.add(key)
                _abrir_si_falta(conn, key, "costo_diario", "warning",
                                "Consumo de tokens del día alcanzó %.1f%% del límite" % pct,
                                {"limite_diario": daily["limite_diario"],
                                 "consumido_hoy": daily["consumido_hoy"], "porcentaje": pct})
            if pct >= 100:
                key = "costo_diario:%s:limite" % daily["fecha_utc"]
                active_keys.add(key)
                _abrir_si_falta(conn, key, "costo_diario", "critical",
                                "Límite diario de tokens agotado (%.1f%%)" % pct,
                                {"limite_diario": daily["limite_diario"],
                                 "consumido_hoy": daily["consumido_hoy"], "porcentaje": pct})
            pct_usd = daily.get("porcentaje_uso_usd_hoy", 0.0)
            if pct_usd >= cfg["alerta_suave_pct"]:
                key = "costo_usd_diario:%s:suave" % daily["fecha_utc"]
                active_keys.add(key)
                _abrir_si_falta(
                    conn, key, "costo_usd_diario", "warning",
                    "Costo USD estimado del día alcanzó %.1f%% del límite" % pct_usd,
                    {"limite_usd_diario": daily.get("limite_usd_diario"),
                     "costo_usd_estimado_hoy": daily.get("costo_usd_estimado_hoy"),
                     "porcentaje": pct_usd})
            if pct_usd >= 100:
                key = "costo_usd_diario:%s:limite" % daily["fecha_utc"]
                active_keys.add(key)
                _abrir_si_falta(
                    conn, key, "costo_usd_diario", "critical",
                    "Límite diario de costo USD agotado (%.2f%%)" % pct_usd,
                    {"limite_usd_diario": daily.get("limite_usd_diario"),
                     "costo_usd_estimado_hoy": daily.get("costo_usd_estimado_hoy"),
                     "porcentaje": pct_usd})
        except Exception as exc:
            active_keys.add("alerta_lectura_costos")
            _abrir_si_falta(conn, "alerta_lectura_costos", "observabilidad", "warning",
                            "No se pudo leer el consumo de costos: %s" % exc)
        # 4) Proveedores LLM con clave presente (no hace llamada externa).
        try:
            from motor import llm
            cadena = llm.config().get("cadena", [])
            con_clave = sum(1 for p in cadena if p.get("clave_presente"))
            if con_clave == 0:
                key = "llm_sin_claves"
                active_keys.add(key)
                _abrir_si_falta(conn, key, "llm", "critical",
                                "Ningún proveedor LLM tiene clave configurada",
                                {"n_proveedores": len(cadena)})
            elif con_clave < len(cadena):
                key = "llm_cadena_incompleta"
                active_keys.add(key)
                _abrir_si_falta(conn, key, "llm", "warning",
                                "Cadena LLM incompleta: %d de %d proveedores con clave" % (
                                    con_clave, len(cadena)))
        except Exception as exc:
            active_keys.add("alerta_lectura_llm")
            _abrir_si_falta(conn, "alerta_lectura_llm", "observabilidad", "warning",
                            "No se pudo comprobar la configuración LLM: %s" % exc)
        # 5) Servicio HTTP local.
        try:
            import urllib.request
            with urllib.request.urlopen("http://127.0.0.1:5108/health", timeout=2) as response:
                health = json.loads(response.read().decode("utf-8"))
            if health.get("status") != "ok":
                active_keys.add("servicio_sin_respuesta")
                _abrir_si_falta(conn, "servicio_sin_respuesta", "servicio", "critical",
                                "Health de DR-STRANGE no reporta ok", health)
        except Exception as exc:
            active_keys.add("servicio_sin_respuesta")
            _abrir_si_falta(conn, "servicio_sin_respuesta", "servicio", "critical",
                            "DR-STRANGE no responde en :5108: %s" % exc)
        # Resolver alertas automáticas cuya condición ya desapareció.
        resolved = 0
        for row in conn.execute(
                "SELECT alerta_id,clave FROM alertas WHERE estado='abierta' "
                "AND origen='automatico'").fetchall():
            if row["clave"] not in active_keys:
                conn.execute(
                    "UPDATE alertas SET estado='resuelta', resuelta_en=?, resuelta_por='scheduler' "
                    "WHERE alerta_id=?", (_ahora(), row["alerta_id"]))
                resolved += 1
        conn.commit()
        abiertas = conn.execute("SELECT COUNT(*) FROM alertas WHERE estado='abierta'").fetchone()[0]
        return {"status": "ok", "ts_utc": now, "abiertas": abiertas,
                "resueltas_ahora": resolved, "claves_activas": len(active_keys)}
    finally:
        conn.close()


def listar(estado: Optional[str] = None, limite: int = 100) -> Dict[str, Any]:
    limite = max(1, min(int(limite or 100), 500))
    conn = _conectar()
    try:
        if estado:
            rows = conn.execute(
                "SELECT * FROM alertas WHERE estado=? ORDER BY ts_utc DESC LIMIT ?",
                (estado, limite)).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM alertas ORDER BY ts_utc DESC LIMIT ?", (limite,)).fetchall()
        abiertas = conn.execute(
            "SELECT severidad, COUNT(*) AS n FROM alertas WHERE estado='abierta' GROUP BY severidad"
        ).fetchall()
        counts = conn.execute(
            "SELECT estado, COUNT(*) AS n FROM alertas GROUP BY estado").fetchall()
        return {"alertas": [_fila(r) for r in rows],
                "abiertas_por_severidad": {r["severidad"]: int(r["n"]) for r in abiertas},
                "conteos_por_estado": {r["estado"]: int(r["n"]) for r in counts}}
    finally:
        conn.close()
