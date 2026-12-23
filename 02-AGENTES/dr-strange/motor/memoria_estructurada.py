"""Memoria estructurada de DR-STRANGE: tesis, evidencia, incidentes y mandato.

Extiende la memoria de decisiones y el aprendizaje gobernado. No entrena
modelos ni modifica skills, prompts o estrategias. La evidencia congelada es
inmutable y su hash permite detectar alteraciones posteriores.
"""
from __future__ import annotations

import hashlib
import json
import math
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from motor import memoria
from motor.aprendizaje import (
    AprendizajeError,
    AprendizajeNoEncontrado,
    AprendizajeNoPermitido,
)


SCHEMA = """
CREATE TABLE IF NOT EXISTS tesis_decision (
    request_id TEXT PRIMARY KEY,
    tesis_id TEXT NOT NULL UNIQUE,
    creada_en TEXT NOT NULL,
    actualizada_en TEXT NOT NULL,
    pregunta TEXT NOT NULL,
    horizonte TEXT NOT NULL,
    alternativas_json TEXT NOT NULL,
    escenarios_json TEXT NOT NULL,
    supuestos_json TEXT NOT NULL,
    invalidacion_json TEXT NOT NULL,
    metrica TEXT NOT NULL,
    resultado_esperado TEXT,
    confianza REAL NOT NULL,
    estado TEXT NOT NULL DEFAULT 'registrada',
    actor TEXT
);
CREATE TABLE IF NOT EXISTS evidencias_congeladas (
    evidencia_id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL,
    registrada_en TEXT NOT NULL,
    fuente TEXT NOT NULL,
    endpoint TEXT,
    fetched_at TEXT NOT NULL,
    vigencia_hasta TEXT NOT NULL,
    valor_json TEXT NOT NULL,
    hash_contenido TEXT NOT NULL,
    limitaciones_json TEXT NOT NULL DEFAULT '[]',
    actor TEXT
);
CREATE INDEX IF NOT EXISTS ix_evidencias_request ON evidencias_congeladas(request_id);
CREATE TABLE IF NOT EXISTS incidentes_operativos (
    incidente_id TEXT PRIMARY KEY,
    registrado_en TEXT NOT NULL,
    tipo TEXT NOT NULL,
    severidad TEXT NOT NULL,
    descripcion TEXT NOT NULL,
    request_id TEXT,
    detectado_en TEXT NOT NULL,
    estado TEXT NOT NULL DEFAULT 'abierto',
    causa_probable TEXT,
    accion TEXT,
    resuelto_en TEXT,
    resolucion TEXT,
    actor TEXT
);
CREATE TABLE IF NOT EXISTS mandatos_inversion (
    mandato_id TEXT PRIMARY KEY,
    creado_en TEXT NOT NULL,
    nombre TEXT NOT NULL,
    horizonte TEXT NOT NULL,
    moneda_base TEXT NOT NULL,
    tolerancia_drawdown_pct REAL NOT NULL,
    liquidez_requerida_pct REAL NOT NULL DEFAULT 0,
    activos_permitidos_json TEXT NOT NULL,
    activos_prohibidos_json TEXT NOT NULL DEFAULT '[]',
    restricciones_json TEXT NOT NULL DEFAULT '[]',
    autorizado_por TEXT NOT NULL,
    vigencia_hasta TEXT,
    estado TEXT NOT NULL DEFAULT 'vigente',
    revocado_en TEXT,
    revocado_por TEXT,
    motivo_revocacion TEXT
);
"""

SEVERIDADES = {"info", "warning", "error", "critical"}


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def _conectar():
    conn = memoria._conectar()
    conn.executescript(SCHEMA)
    conn.row_factory = __import__("sqlite3").Row
    return conn


def _texto(valor: Any, nombre: str, requerido: bool = True) -> Optional[str]:
    if valor is None:
        if requerido:
            raise AprendizajeError("falta %s" % nombre)
        return None
    if not isinstance(valor, str) or not valor.strip():
        raise AprendizajeError("%s debe ser texto no vacío" % nombre)
    return valor.strip()


def _numero(valor: Any, nombre: str) -> float:
    if isinstance(valor, bool) or valor is None:
        raise AprendizajeError("%s debe ser numérico" % nombre)
    try:
        number = float(valor)
    except Exception as exc:
        raise AprendizajeError("%s debe ser numérico" % nombre) from exc
    if not math.isfinite(number):
        raise AprendizajeError("%s debe ser finito" % nombre)
    return number


def _lista(valor: Any, nombre: str, obligatoria: bool = False) -> List[Any]:
    if valor is None:
        valor = []
    if not isinstance(valor, list):
        raise AprendizajeError("%s debe ser lista" % nombre)
    if obligatoria and not valor:
        raise AprendizajeError("%s no puede estar vacía" % nombre)
    return valor


def _fecha(valor: Any, nombre: str, obligatoria: bool = True) -> Optional[str]:
    if valor is None:
        if obligatoria:
            raise AprendizajeError("falta %s" % nombre)
        return None
    text = _texto(valor, nombre)
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except Exception as exc:
        raise AprendizajeError("%s debe ser fecha ISO8601" % nombre) from exc
    if parsed.tzinfo is None:
        raise AprendizajeError("%s debe incluir zona horaria" % nombre)
    return parsed.astimezone(timezone.utc).isoformat()


def _antes_de(fecha_iso: str, otra_iso: str) -> bool:
    return datetime.fromisoformat(fecha_iso) < datetime.fromisoformat(otra_iso)


def _json(valor: Any) -> str:
    return json.dumps(valor, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _hash_evidencia(fuente, endpoint, valor, fetched_at, vigencia_hasta) -> str:
    payload = {"fuente": fuente, "endpoint": endpoint, "valor": valor,
               "fetched_at": fetched_at, "vigencia_hasta": vigencia_hasta}
    return hashlib.sha256(_json(payload).encode("utf-8")).hexdigest()


def _existe_request(conn, request_id) -> bool:
    return bool(conn.execute("SELECT 1 FROM decisiones WHERE request_id=?", (request_id,)).fetchone()
                or conn.execute("SELECT 1 FROM tesis_decision WHERE request_id=?", (request_id,)).fetchone())


def _decode(row, keys=()):
    if row is None:
        return None
    item = dict(row)
    for key in keys:
        raw = item.pop(key, None)
        try:
            item[key[:-5]] = json.loads(raw) if raw else None
        except Exception:
            item[key[:-5]] = raw
    return item


def registrar_tesis(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    request_id = _texto(datos.get("request_id"), "request_id")
    pregunta = _texto(datos.get("pregunta"), "pregunta")
    horizonte = _texto(datos.get("horizonte"), "horizonte")
    metrica = _texto(datos.get("metrica"), "metrica")
    alternativas = _lista(datos.get("alternativas"), "alternativas", True)
    escenarios = _lista(datos.get("escenarios"), "escenarios", True)
    supuestos = _lista(datos.get("supuestos"), "supuestos", True)
    invalidacion = _lista(datos.get("invalidacion"), "invalidacion", True)
    confianza = _numero(datos.get("confianza"), "confianza")
    if not 0 <= confianza <= 1:
        raise AprendizajeError("confianza debe estar entre 0 y 1")
    resultado_esperado = datos.get("resultado_esperado")
    if resultado_esperado is not None:
        resultado_esperado = _json(resultado_esperado)
    actor = datos.get("actor") or "dr-strange"
    tid = "TES-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        if conn.execute("SELECT 1 FROM tesis_decision WHERE request_id=?", (request_id,)).fetchone():
            raise AprendizajeNoPermitido("ya existe una tesis para ese request_id")
        now = _ahora()
        with conn:
            conn.execute(
                "INSERT INTO tesis_decision(request_id,tesis_id,creada_en,actualizada_en,pregunta,"
                "horizonte,alternativas_json,escenarios_json,supuestos_json,invalidacion_json,"
                "metrica,resultado_esperado,confianza,estado,actor) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (request_id, tid, now, now, pregunta, horizonte, _json(alternativas), _json(escenarios),
                 _json(supuestos), _json(invalidacion), metrica, resultado_esperado, confianza,
                 "registrada", actor),
            )
        return _decode(conn.execute("SELECT * FROM tesis_decision WHERE tesis_id=?", (tid,)).fetchone(),
                       ("alternativas_json", "escenarios_json", "supuestos_json", "invalidacion_json"))
    finally:
        conn.close()


def congelar_evidencia(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    request_id = _texto(datos.get("request_id"), "request_id")
    fuente = _texto(datos.get("fuente"), "fuente")
    endpoint = _texto(datos.get("endpoint"), "endpoint", requerido=False)
    fetched_at = _fecha(datos.get("fetched_at") or _ahora(), "fetched_at")
    vigencia_hasta = _fecha(datos.get("vigencia_hasta"), "vigencia_hasta")
    limitaciones = _lista(datos.get("limitaciones"), "limitaciones")
    actor = datos.get("actor") or "dr-strange"
    if "valor" not in datos or datos["valor"] is None:
        raise AprendizajeError("falta valor de evidencia")
    valor = datos["valor"]
    try:
        valor_json = _json(valor)
    except Exception as exc:
        raise AprendizajeError("valor no es JSON serializable") from exc
    if len(valor_json) > 100_000:
        raise AprendizajeError("valor de evidencia demasiado grande (max 100000 caracteres JSON)")
    if not _antes_de(fetched_at, vigencia_hasta):
        raise AprendizajeError("vigencia_hasta debe ser posterior a fetched_at")
    digest = _hash_evidencia(fuente, endpoint, valor, fetched_at, vigencia_hasta)
    eid = "EVI-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        if not _existe_request(conn, request_id):
            raise AprendizajeNoEncontrado("request_id no existe en memoria: %s" % request_id)
        with conn:
            conn.execute(
                "INSERT INTO evidencias_congeladas(evidencia_id,request_id,registrada_en,fuente,"
                "endpoint,fetched_at,vigencia_hasta,valor_json,hash_contenido,limitaciones_json,actor) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (eid, request_id, _ahora(), fuente, endpoint, fetched_at, vigencia_hasta,
                 valor_json, digest, _json(limitaciones), actor),
            )
        row = conn.execute("SELECT * FROM evidencias_congeladas WHERE evidencia_id=?", (eid,)).fetchone()
        out = _decode(row, ("valor_json", "limitaciones_json"))
        out["vigente"] = _antes_de(_ahora(), vigencia_hasta)
        out["hash_valido"] = out["hash_contenido"] == _hash_evidencia(
            fuente, endpoint, valor, fetched_at, vigencia_hasta)
        return out
    finally:
        conn.close()


def registrar_incidente(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    tipo = _texto(datos.get("tipo"), "tipo")
    severidad = str(datos.get("severidad") or "").strip().lower()
    if severidad not in SEVERIDADES:
        raise AprendizajeError("severidad debe ser info, warning, error o critical")
    descripcion = _texto(datos.get("descripcion"), "descripcion")
    request_id = _texto(datos.get("request_id"), "request_id", requerido=False)
    detectado_en = _fecha(datos.get("detectado_en") or _ahora(), "detectado_en")
    causa = _texto(datos.get("causa_probable"), "causa_probable", requerido=False)
    accion = _texto(datos.get("accion_remediacion") or datos.get("accion"),
                    "accion_remediacion", requerido=False)
    actor = datos.get("actor") or "dr-strange"
    iid = "INC-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        if request_id and not _existe_request(conn, request_id):
            raise AprendizajeNoEncontrado("request_id no existe en memoria: %s" % request_id)
        with conn:
            conn.execute(
                "INSERT INTO incidentes_operativos(incidente_id,registrado_en,tipo,severidad,"
                "descripcion,request_id,detectado_en,estado,causa_probable,accion,actor) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (iid, _ahora(), tipo, severidad, descripcion, request_id, detectado_en,
                 "abierto", causa, accion, actor),
            )
        return dict(conn.execute("SELECT * FROM incidentes_operativos WHERE incidente_id=?", (iid,)).fetchone())
    finally:
        conn.close()


def cerrar_incidente(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    iid = _texto(datos.get("incidente_id"), "incidente_id")
    resolucion = _texto(datos.get("resolucion"), "resolucion")
    actor = datos.get("actor") or "dr-strange"
    conn = _conectar()
    try:
        inc = conn.execute("SELECT * FROM incidentes_operativos WHERE incidente_id=?", (iid,)).fetchone()
        if inc is None:
            raise AprendizajeNoEncontrado("incidente_id no existe: %s" % iid)
        if inc["estado"] != "abierto":
            raise AprendizajeNoPermitido("el incidente ya está %s" % inc["estado"])
        with conn:
            conn.execute(
                "UPDATE incidentes_operativos SET estado='resuelto', resuelto_en=?, resolucion=?, "
                "actor=? WHERE incidente_id=?",
                (_ahora(), resolucion, actor, iid),
            )
        return dict(conn.execute("SELECT * FROM incidentes_operativos WHERE incidente_id=?", (iid,)).fetchone())
    finally:
        conn.close()


def registrar_mandato(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    nombre = _texto(datos.get("nombre"), "nombre")
    horizonte = _texto(datos.get("horizonte"), "horizonte")
    moneda = _texto(datos.get("moneda_base"), "moneda_base")
    tolerancia = _numero(datos.get("tolerancia_drawdown_pct"), "tolerancia_drawdown_pct")
    liquidez = _numero(datos.get("liquidez_requerida_pct", 0), "liquidez_requerida_pct")
    if not 0 <= tolerancia <= 100 or not 0 <= liquidez <= 100:
        raise AprendizajeError("tolerancia y liquidez deben estar entre 0 y 100")
    permitidos = _lista(datos.get("activos_permitidos"), "activos_permitidos", True)
    prohibidos = _lista(datos.get("activos_prohibidos"), "activos_prohibidos")
    restricciones = _lista(datos.get("restricciones"), "restricciones")
    autorizado_por = _texto(datos.get("autorizado_por"), "autorizado_por")
    vigencia_hasta = _fecha(datos.get("vigencia_hasta"), "vigencia_hasta", obligatoria=False)
    if vigencia_hasta and not _antes_de(_ahora(), vigencia_hasta):
        raise AprendizajeError("vigencia_hasta debe ser futura")
    mid = "MAN-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        with conn:
            conn.execute(
                "INSERT INTO mandatos_inversion(mandato_id,creado_en,nombre,horizonte,moneda_base,"
                "tolerancia_drawdown_pct,liquidez_requerida_pct,activos_permitidos_json,"
                "activos_prohibidos_json,restricciones_json,autorizado_por,vigencia_hasta,estado) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (mid, _ahora(), nombre, horizonte, moneda, tolerancia, liquidez, _json(permitidos),
                 _json(prohibidos), _json(restricciones), autorizado_por, vigencia_hasta, "vigente"),
            )
        return _decode(conn.execute("SELECT * FROM mandatos_inversion WHERE mandato_id=?", (mid,)).fetchone(),
                       ("activos_permitidos_json", "activos_prohibidos_json", "restricciones_json"))
    finally:
        conn.close()


def revocar_mandato(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    mid = _texto(datos.get("mandato_id"), "mandato_id")
    actor = datos.get("actor") or "humano"
    motivo = _texto(datos.get("motivo"), "motivo", requerido=False)
    conn = _conectar()
    try:
        row = conn.execute("SELECT * FROM mandatos_inversion WHERE mandato_id=?", (mid,)).fetchone()
        if row is None:
            raise AprendizajeNoEncontrado("mandato_id no existe: %s" % mid)
        if row["estado"] != "vigente":
            raise AprendizajeNoPermitido("el mandato ya está %s" % row["estado"])
        with conn:
            conn.execute(
                "UPDATE mandatos_inversion SET estado='revocado', revocado_en=?, revocado_por=?, "
                "motivo_revocacion=? WHERE mandato_id=?",
                (_ahora(), actor, motivo, mid),
            )
        return _decode(conn.execute("SELECT * FROM mandatos_inversion WHERE mandato_id=?", (mid,)).fetchone(),
                       ("activos_permitidos_json", "activos_prohibidos_json", "restricciones_json"))
    finally:
        conn.close()


def consultar(limite: int = 20, request_id: Optional[str] = None) -> Dict[str, Any]:
    limite = max(1, min(int(limite), 100))
    now = _ahora()
    conn = _conectar()
    try:
        req_filter = " WHERE request_id=?" if request_id else ""
        args = [request_id] if request_id else []
        tesis = [_decode(r, ("alternativas_json", "escenarios_json", "supuestos_json", "invalidacion_json"))
                 for r in conn.execute("SELECT * FROM tesis_decision" + req_filter +
                                       " ORDER BY creada_en DESC LIMIT ?", tuple(args + [limite])).fetchall()]
        evidencias = []
        for r in conn.execute("SELECT * FROM evidencias_congeladas" + req_filter +
                              " ORDER BY registrada_en DESC LIMIT ?", tuple(args + [limite])).fetchall():
            ev = _decode(r, ("valor_json", "limitaciones_json"))
            ev["vigente"] = _antes_de(now, ev["vigencia_hasta"])
            try:
                ev["hash_valido"] = ev["hash_contenido"] == _hash_evidencia(
                    ev["fuente"], ev["endpoint"], ev["valor"], ev["fetched_at"], ev["vigencia_hasta"])
            except Exception:
                ev["hash_valido"] = False
            evidencias.append(ev)
        filtro_inc = ""
        args_inc = []
        if request_id:
            filtro_inc = " WHERE request_id=?"
            args_inc = [request_id]
        incidentes = [dict(r) for r in conn.execute(
            "SELECT * FROM incidentes_operativos" + filtro_inc +
            " ORDER BY detectado_en DESC LIMIT ?", tuple(args_inc + [limite])).fetchall()]
        mandatos = []
        for r in conn.execute("SELECT * FROM mandatos_inversion ORDER BY creado_en DESC LIMIT ?",
                              (limite,)).fetchall():
            m = _decode(r, ("activos_permitidos_json", "activos_prohibidos_json", "restricciones_json"))
            m["vigente"] = bool(m["estado"] == "vigente" and (not m.get("vigencia_hasta") or _antes_de(now, m["vigencia_hasta"])))
            mandatos.append(m)
        counts = {}
        for table in ("tesis_decision", "evidencias_congeladas", "incidentes_operativos", "mandatos_inversion"):
            counts[table] = int(conn.execute("SELECT COUNT(*) FROM " + table).fetchone()[0])
        return {
            "version": "memoria_estructurada_v1",
            "tesis": tesis, "evidencias": evidencias, "incidentes": incidentes,
            "mandatos": mandatos, "conteos": counts,
            "politica": {
                "evidencia_inmutable": True,
                "hash_sha256_verificable": True,
                "vigencia_se_evalua_al_consultar": True,
                "no_guardar_secretos_ni_credenciales": True,
                "no_entrena_modelos_ni_modifica_skills_o_bot": True,
            },
        }
    finally:
        conn.close()
