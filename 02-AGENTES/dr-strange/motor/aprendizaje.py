"""Aprendizaje gobernado v1 para DR-STRANGE.

Separación estricta:
  resultado observado -> evaluación causal revisada -> lección propuesta -> revisión humana/Einstein.

Ninguna función modifica skills, prompts, modelos o estrategias. La aprobación
solo habilita una lección para experimentación; no la activa.
"""
from __future__ import annotations

import json
import math
import sqlite3
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from motor import memoria


SCHEMA = """
CREATE TABLE IF NOT EXISTS resultados (
    resultado_id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL,
    registrado_en TEXT NOT NULL,
    metrica TEXT NOT NULL,
    valor_observado REAL NOT NULL,
    unidad TEXT,
    fuente TEXT NOT NULL,
    horizonte TEXT,
    notas TEXT,
    actor TEXT
);
CREATE INDEX IF NOT EXISTS ix_resultados_request ON resultados(request_id);
CREATE TABLE IF NOT EXISTS evaluaciones_causales (
    evaluacion_id TEXT PRIMARY KEY,
    resultado_id TEXT NOT NULL,
    request_id TEXT NOT NULL,
    creada_en TEXT NOT NULL,
    metodo_contrafactual TEXT NOT NULL,
    valor_contrafactual REAL NOT NULL,
    efecto_estimado REAL NOT NULL,
    grado_evidencia TEXT NOT NULL,
    confounders_json TEXT NOT NULL DEFAULT '[]',
    supuestos_json TEXT NOT NULL DEFAULT '[]',
    estado TEXT NOT NULL,
    causal_claim_allowed INTEGER NOT NULL DEFAULT 0,
    revisada_por TEXT,
    revisada_en TEXT,
    notas_revision TEXT,
    actor TEXT
);
CREATE INDEX IF NOT EXISTS ix_eval_resultado ON evaluaciones_causales(resultado_id);
CREATE TABLE IF NOT EXISTS lecciones (
    leccion_id TEXT PRIMARY KEY,
    creada_en TEXT NOT NULL,
    evaluacion_id TEXT NOT NULL,
    titulo TEXT NOT NULL,
    enunciado TEXT NOT NULL,
    alcance TEXT,
    propuesta_de_cambio TEXT,
    confianza REAL,
    estado TEXT NOT NULL,
    propuesta_por TEXT,
    revisada_por TEXT,
    revisada_en TEXT,
    notas_revision TEXT
);
CREATE INDEX IF NOT EXISTS ix_lecciones_eval ON lecciones(evaluacion_id);
CREATE TABLE IF NOT EXISTS aprendizaje_eventos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts_utc TEXT NOT NULL,
    entidad TEXT NOT NULL,
    entidad_id TEXT NOT NULL,
    accion TEXT NOT NULL,
    actor TEXT,
    detalle_json TEXT
);
CREATE TABLE IF NOT EXISTS seguimientos (
    seguimiento_id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL,
    creado_en TEXT NOT NULL,
    revisar_despues_utc TEXT NOT NULL,
    metrica TEXT,
    nota TEXT,
    estado TEXT NOT NULL DEFAULT 'pendiente',
    atendido_en TEXT,
    resultado_id TEXT,
    notas_cierre TEXT,
    actor TEXT
);
CREATE INDEX IF NOT EXISTS ix_seguimientos_fecha ON seguimientos(revisar_despues_utc);
"""

REVISORES_VALIDOS = {"humano", "einstein"}
GRADOS_VALIDOS = {"asociativo", "cuasi_experimental", "experimental"}
ESTADOS_EVALUACION = {"pendiente_revision", "validada", "rechazada"}
ESTADOS_LECCION = {"propuesta", "aprobada_para_experimentacion", "rechazada"}
ESTADOS_SEGUIMIENTO = {"pendiente", "atendido", "cancelado"}


class AprendizajeError(ValueError):
    """Error de validación de una entrada de aprendizaje."""


class AprendizajeNoPermitido(PermissionError):
    """Transición no autorizada por la política de aprendizaje."""


class AprendizajeNoEncontrado(LookupError):
    """Entidad de aprendizaje inexistente."""


def _conectar() -> sqlite3.Connection:
    conn = memoria._conectar()
    conn.executescript(SCHEMA)
    conn.row_factory = sqlite3.Row
    return conn


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def _fecha_iso(valor: Any, nombre: str) -> str:
    text = _texto(valor, nombre)
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except Exception as exc:
        raise AprendizajeError("%s debe ser fecha ISO8601" % nombre) from exc
    if parsed.tzinfo is None:
        raise AprendizajeError("%s debe incluir zona horaria" % nombre)
    return parsed.astimezone(timezone.utc).isoformat()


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


def _lista_texto(valor: Any, nombre: str, permitir_vacia: bool = True) -> List[str]:
    if valor is None:
        if permitir_vacia:
            return []
        raise AprendizajeError("falta %s" % nombre)
    if not isinstance(valor, list) or any(not isinstance(x, str) or not x.strip() for x in valor):
        raise AprendizajeError("%s debe ser lista de textos no vacíos" % nombre)
    if not permitir_vacia and not valor:
        raise AprendizajeError("%s no puede estar vacía" % nombre)
    return [x.strip() for x in valor]


def _evento(conn, entidad, entidad_id, accion, actor, detalle=None):
    conn.execute(
        "INSERT INTO aprendizaje_eventos(ts_utc,entidad,entidad_id,accion,actor,detalle_json) "
        "VALUES(?,?,?,?,?,?)",
        (_ahora(), entidad, entidad_id, accion, actor, json.dumps(detalle or {}, ensure_ascii=False)),
    )


def _existe_request(conn, request_id):
    return conn.execute("SELECT 1 FROM decisiones WHERE request_id=?", (request_id,)).fetchone() is not None


def _fila(row, parse_json=()):
    if row is None:
        return None
    item = dict(row)
    for key in parse_json:
        raw = item.pop(key, None)
        try:
            item[key.replace("_json", "")] = json.loads(raw) if raw else []
        except Exception:
            item[key.replace("_json", "")] = []
    return item


def registrar_resultado(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    request_id = _texto(datos.get("request_id"), "request_id")
    metrica = _texto(datos.get("metrica"), "metrica")
    observado = _numero(datos.get("valor_observado"), "valor_observado")
    fuente = _texto(datos.get("fuente"), "fuente")
    unidad = _texto(datos.get("unidad"), "unidad", requerido=False)
    horizonte = _texto(datos.get("horizonte"), "horizonte", requerido=False)
    notas = _texto(datos.get("notas"), "notas", requerido=False)
    actor = datos.get("actor") or "dr-strange"
    rid = "RES-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        if not _existe_request(conn, request_id):
            raise AprendizajeNoEncontrado("request_id no existe en memoria: %s" % request_id)
        with conn:
            conn.execute(
                "INSERT INTO resultados(resultado_id,request_id,registrado_en,metrica,valor_observado,"
                "unidad,fuente,horizonte,notas,actor) VALUES(?,?,?,?,?,?,?,?,?,?)",
                (rid, request_id, _ahora(), metrica, observado, unidad, fuente, horizonte, notas, actor),
            )
            _evento(conn, "resultado", rid, "registrar", actor,
                    {"request_id": request_id, "metrica": metrica, "valor_observado": observado})
        return _fila(conn.execute("SELECT * FROM resultados WHERE resultado_id=?", (rid,)).fetchone())
    finally:
        conn.close()


def registrar_evaluacion(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    resultado_id = _texto(datos.get("resultado_id"), "resultado_id")
    metodo = _texto(datos.get("metodo_contrafactual"), "metodo_contrafactual")
    contra = _numero(datos.get("valor_contrafactual"), "valor_contrafactual")
    grado = str(datos.get("grado_evidencia") or "asociativo").strip().lower()
    if grado not in GRADOS_VALIDOS:
        raise AprendizajeError("grado_evidencia debe ser asociativo, cuasi_experimental o experimental")
    supuestos = _lista_texto(datos.get("supuestos"), "supuestos", permitir_vacia=False)
    confounders = _lista_texto(datos.get("confounders"), "confounders")
    actor = datos.get("actor") or "dr-strange"
    conn = _conectar()
    try:
        res = conn.execute("SELECT * FROM resultados WHERE resultado_id=?", (resultado_id,)).fetchone()
        if res is None:
            raise AprendizajeNoEncontrado("resultado_id no existe: %s" % resultado_id)
        eid = "EV-" + uuid.uuid4().hex[:12]
        with conn:
            conn.execute(
                "INSERT INTO evaluaciones_causales(evaluacion_id,resultado_id,request_id,creada_en,"
                "metodo_contrafactual,valor_contrafactual,efecto_estimado,grado_evidencia,"
                "confounders_json,supuestos_json,estado,causal_claim_allowed,actor) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (eid, resultado_id, res["request_id"], _ahora(), metodo, contra,
                 float(res["valor_observado"]) - contra, grado,
                 json.dumps(confounders, ensure_ascii=False),
                 json.dumps(supuestos, ensure_ascii=False),
                 "pendiente_revision", 0, actor),
            )
            _evento(conn, "evaluacion", eid, "registrar", actor,
                    {"resultado_id": resultado_id, "grado_evidencia": grado, "efecto_estimado": float(res["valor_observado"]) - contra})
        return _fila(
            conn.execute("SELECT * FROM evaluaciones_causales WHERE evaluacion_id=?", (eid,)).fetchone(),
            ("confounders_json", "supuestos_json"),
        )
    finally:
        conn.close()


def revisar_evaluacion(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    eid = _texto(datos.get("evaluacion_id"), "evaluacion_id")
    decision = _texto(datos.get("decision"), "decision")
    revisor = (_texto(datos.get("revisor"), "revisor") or "").lower()
    notas = _texto(datos.get("notas"), "notas", requerido=False)
    if revisor not in REVISORES_VALIDOS:
        raise AprendizajeNoPermitido("revisor debe ser humano o einstein")
    if decision not in ("validar", "rechazar"):
        raise AprendizajeError("decision debe ser validar o rechazar")
    conn = _conectar()
    try:
        ev = conn.execute("SELECT * FROM evaluaciones_causales WHERE evaluacion_id=?", (eid,)).fetchone()
        if ev is None:
            raise AprendizajeNoEncontrado("evaluacion_id no existe: %s" % eid)
        if ev["estado"] != "pendiente_revision":
            raise AprendizajeNoPermitido("la evaluación ya fue revisada: %s" % ev["estado"])
        if decision == "validar" and ev["grado_evidencia"] == "asociativo":
            raise AprendizajeNoPermitido(
                "una asociación no puede validarse como afirmación causal; use un diseño cuasi_experimental o experimental"
            )
        if decision == "validar" and not notas:
            raise AprendizajeError("validar una evaluación requiere notas de revisión")
        estado = "validada" if decision == "validar" else "rechazada"
        allowed = 1 if decision == "validar" else 0
        with conn:
            conn.execute(
                "UPDATE evaluaciones_causales SET estado=?, causal_claim_allowed=?, revisada_por=?, "
                "revisada_en=?, notas_revision=? WHERE evaluacion_id=?",
                (estado, allowed, revisor, _ahora(), notas, eid),
            )
            _evento(conn, "evaluacion", eid, decision, revisor, {"estado": estado, "notas": notas})
        return _fila(
            conn.execute("SELECT * FROM evaluaciones_causales WHERE evaluacion_id=?", (eid,)).fetchone(),
            ("confounders_json", "supuestos_json"),
        )
    finally:
        conn.close()


def proponer_leccion(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    evaluacion_id = _texto(datos.get("evaluacion_id"), "evaluacion_id")
    titulo = _texto(datos.get("titulo"), "titulo")
    enunciado = _texto(datos.get("enunciado"), "enunciado")
    alcance = _texto(datos.get("alcance"), "alcance", requerido=False)
    propuesta = _texto(datos.get("propuesta_de_cambio"), "propuesta_de_cambio", requerido=False)
    confianza = datos.get("confianza")
    if confianza is not None:
        confianza = _numero(confianza, "confianza")
        if not 0 <= confianza <= 1:
            raise AprendizajeError("confianza debe estar entre 0 y 1")
    actor = datos.get("actor") or "dr-strange"
    conn = _conectar()
    try:
        ev = conn.execute("SELECT * FROM evaluaciones_causales WHERE evaluacion_id=?", (evaluacion_id,)).fetchone()
        if ev is None:
            raise AprendizajeNoEncontrado("evaluacion_id no existe: %s" % evaluacion_id)
        if ev["estado"] != "validada" or not ev["causal_claim_allowed"]:
            raise AprendizajeNoPermitido("la lección requiere una evaluación causal validada")
        lid = "LEC-" + uuid.uuid4().hex[:12]
        with conn:
            conn.execute(
                "INSERT INTO lecciones(leccion_id,creada_en,evaluacion_id,titulo,enunciado,alcance,"
                "propuesta_de_cambio,confianza,estado,propuesta_por) VALUES(?,?,?,?,?,?,?,?,?,?)",
                (lid, _ahora(), evaluacion_id, titulo, enunciado, alcance, propuesta, confianza,
                 "propuesta", actor),
            )
            _evento(conn, "leccion", lid, "proponer", actor,
                    {"evaluacion_id": evaluacion_id, "titulo": titulo, "estado": "propuesta"})
        return _fila(conn.execute("SELECT * FROM lecciones WHERE leccion_id=?", (lid,)).fetchone())
    finally:
        conn.close()


def revisar_leccion(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    leccion_id = _texto(datos.get("leccion_id"), "leccion_id")
    decision = _texto(datos.get("decision"), "decision")
    revisor = (_texto(datos.get("revisor"), "revisor") or "").lower()
    notas = _texto(datos.get("notas"), "notas", requerido=False)
    if revisor not in REVISORES_VALIDOS:
        raise AprendizajeNoPermitido("revisor debe ser humano o einstein")
    if decision not in ("aprobar_para_experimentacion", "rechazar"):
        raise AprendizajeError("decision debe ser aprobar_para_experimentacion o rechazar")
    if decision == "aprobar_para_experimentacion" and not notas:
        raise AprendizajeError("la aprobación requiere notas de revisión")
    conn = _conectar()
    try:
        lec = conn.execute("SELECT * FROM lecciones WHERE leccion_id=?", (leccion_id,)).fetchone()
        if lec is None:
            raise AprendizajeNoEncontrado("leccion_id no existe: %s" % leccion_id)
        if lec["estado"] != "propuesta":
            raise AprendizajeNoPermitido("la lección ya fue revisada: %s" % lec["estado"])
        estado = "aprobada_para_experimentacion" if decision.startswith("aprobar") else "rechazada"
        with conn:
            conn.execute(
                "UPDATE lecciones SET estado=?, revisada_por=?, revisada_en=?, notas_revision=? "
                "WHERE leccion_id=?",
                (estado, revisor, _ahora(), notas, leccion_id),
            )
            _evento(conn, "leccion", leccion_id, decision, revisor,
                    {"estado": estado, "notas": notas,
                     "aplicado_a_skills": False, "aplicado_a_bot": False})
        return _fila(conn.execute("SELECT * FROM lecciones WHERE leccion_id=?", (leccion_id,)).fetchone())
    finally:
        conn.close()


def programar_seguimiento(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    request_id = _texto(datos.get("request_id"), "request_id")
    revisar = _fecha_iso(datos.get("revisar_despues_utc"), "revisar_despues_utc")
    metrica = _texto(datos.get("metrica"), "metrica", requerido=False)
    nota = _texto(datos.get("nota"), "nota", requerido=False)
    actor = datos.get("actor") or "dr-strange"
    sid = "SEG-" + uuid.uuid4().hex[:12]
    conn = _conectar()
    try:
        if not _existe_request(conn, request_id):
            raise AprendizajeNoEncontrado("request_id no existe en memoria: %s" % request_id)
        with conn:
            conn.execute(
                "INSERT INTO seguimientos(seguimiento_id,request_id,creado_en,revisar_despues_utc,"
                "metrica,nota,estado,actor) VALUES(?,?,?,?,?,?,?,?)",
                (sid, request_id, _ahora(), revisar, metrica, nota, "pendiente", actor),
            )
            _evento(conn, "seguimiento", sid, "programar", actor,
                    {"request_id": request_id, "revisar_despues_utc": revisar, "metrica": metrica})
        return _fila(conn.execute("SELECT * FROM seguimientos WHERE seguimiento_id=?", (sid,)).fetchone())
    finally:
        conn.close()


def cerrar_seguimiento(datos: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(datos, dict):
        raise AprendizajeError("datos debe ser objeto")
    sid = _texto(datos.get("seguimiento_id"), "seguimiento_id")
    resultado_id = datos.get("resultado_id")
    if resultado_id is not None:
        resultado_id = _texto(resultado_id, "resultado_id")
    notas = _texto(datos.get("notas"), "notas", requerido=False)
    actor = datos.get("actor") or "dr-strange"
    cancelar = bool(datos.get("cancelar", False))
    conn = _conectar()
    try:
        seg = conn.execute("SELECT * FROM seguimientos WHERE seguimiento_id=?", (sid,)).fetchone()
        if seg is None:
            raise AprendizajeNoEncontrado("seguimiento_id no existe: %s" % sid)
        if seg["estado"] != "pendiente":
            raise AprendizajeNoPermitido("el seguimiento ya no está pendiente: %s" % seg["estado"])
        if resultado_id is not None and conn.execute(
            "SELECT 1 FROM resultados WHERE resultado_id=? AND request_id=?",
            (resultado_id, seg["request_id"]),
        ).fetchone() is None:
            raise AprendizajeNoEncontrado("resultado_id no existe para este request_id")
        estado = "cancelado" if cancelar else "atendido"
        with conn:
            conn.execute(
                "UPDATE seguimientos SET estado=?, atendido_en=?, resultado_id=?, notas_cierre=? "
                "WHERE seguimiento_id=?",
                (estado, _ahora(), resultado_id, notas, sid),
            )
            _evento(conn, "seguimiento", sid, "cancelar" if cancelar else "cerrar", actor,
                    {"estado": estado, "resultado_id": resultado_id, "notas": notas})
        return _fila(conn.execute("SELECT * FROM seguimientos WHERE seguimiento_id=?", (sid,)).fetchone())
    finally:
        conn.close()


def consultar(limite: int = 20, estado: Optional[str] = None) -> Dict[str, Any]:
    limite = max(1, min(int(limite), 100))
    conn = _conectar()
    try:
        resultados = [_fila(r) for r in conn.execute(
            "SELECT * FROM resultados ORDER BY registrado_en DESC LIMIT ?", (limite,)
        ).fetchall()]
        evwhere = ""
        args: List[Any] = []
        if estado:
            evwhere = " WHERE estado=?"
            args.append(estado)
        evaluaciones = [_fila(r, ("confounders_json", "supuestos_json")) for r in conn.execute(
            "SELECT * FROM evaluaciones_causales" + evwhere + " ORDER BY creada_en DESC LIMIT ?",
            tuple(args + [limite]),
        ).fetchall()]
        lecciones = [_fila(r) for r in conn.execute(
            "SELECT * FROM lecciones ORDER BY creada_en DESC LIMIT ?", (limite,)
        ).fetchall()]
        seguimientos = []
        now = _ahora()
        for row in conn.execute(
            "SELECT * FROM seguimientos ORDER BY revisar_despues_utc ASC LIMIT ?", (limite,)
        ).fetchall():
            seg = _fila(row)
            seg["vencido"] = bool(seg["estado"] == "pendiente" and seg["revisar_despues_utc"] <= now)
            seguimientos.append(seg)
        counts = {}
        for name in ("resultados", "evaluaciones_causales", "lecciones", "seguimientos"):
            counts[name] = int(conn.execute("SELECT COUNT(*) FROM " + name).fetchone()[0])
        return {
            "memoria_aprendizaje": {
                "version": "aprendizaje_gobernado_v1",
                "resultados": resultados,
                "evaluaciones_causales": evaluaciones,
                "lecciones": lecciones,
                "seguimientos": seguimientos,
                "conteos": counts,
                "politica": {
                    "aprobacion_por": ["humano", "einstein"],
                    "una_asociacion_no_es_causal": True,
                    "una_leccion_aprobada_no_se_aplica_automaticamente": True,
                    "un_seguimiento_vencido_no_cambia_estado_automaticamente": True,
                    "ninguna_funcion_modifica_skills_prompts_o_bot": True,
                },
                "nota": "Un resultado observado no prueba causalidad por sí solo. La evaluación causal debe registrar contrafactual, supuestos, confounders y revisión.",
            }
        }
    finally:
        conn.close()
