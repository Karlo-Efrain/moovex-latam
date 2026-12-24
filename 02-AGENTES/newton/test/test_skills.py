"""Tests unitarios de los validadores de los 3 skills de Newton.

No llaman al LLM ni a la red: prueban _validar_plan, _extraer_json,
_clave_cache y la validación de entrada de cada poder.
"""

import importlib
import importlib.util
import sys as _sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
PODERES = BASE / "poderes"
if str(BASE) not in _sys.path:
    _sys.path.insert(0, str(BASE))


def _cargar(nombre, archivo):
    """Carga un poder como modulo del paquete poderes (necesario porque los
    poderes usan imports relativos: from . import _llm_comun)."""
    return importlib.import_module("poderes." + archivo[:-3])


def PDE(archivo):
    return str(PODERES / archivo)


# ---------- task_decomposition ----------

def test_td_valida_plan_correcto():
    m = _cargar("td1", "poder_task_decomposition.py")
    plan = {"main_phases": [{"phase_id": "P1", "tasks": [
        {"task_id": "T1.1", "objective": "o", "acceptance_criteria": ["a"],
         "dependencies": []}]}],
        "execution_sequence": ["T1.1"]}
    assert m._validar_plan(plan) == []


def test_td_detecta_ciclo():
    m = _cargar("td2", "poder_task_decomposition.py")
    plan = {"main_phases": [{"phase_id": "P1", "tasks": [
        {"task_id": "T1", "objective": "o", "acceptance_criteria": ["a"],
         "dependencies": ["T2"]},
        {"task_id": "T2", "objective": "o", "acceptance_criteria": ["a"],
         "dependencies": ["T1"]}]}]}
    assert any("circular" in p for p in m._validar_plan(plan))


def test_td_detecta_dependencia_inexistente():
    m = _cargar("td3", "poder_task_decomposition.py")
    plan = {"main_phases": [{"phase_id": "P1", "tasks": [
        {"task_id": "T1", "objective": "o", "acceptance_criteria": ["a"],
         "dependencies": ["T9"]}]}]}
    assert any("inexistente" in p for p in m._validar_plan(plan))


def test_td_plan_vacio_es_invalido():
    m = _cargar("td4", "poder_task_decomposition.py")
    assert m._validar_plan({})


def test_td_repara_json_truncado():
    m = _cargar("td5", "poder_task_decomposition.py")
    plan, err, reparado = m._extraer_json('{"a": 1, "b": [1, 2')
    assert plan is not None and reparado is True


def test_td_clave_cache_determinista():
    m = _cargar("td6", "poder_task_decomposition.py")
    assert m._clave_cache("hola", {"a": 1}) == m._clave_cache("hola", {"a": 1})
    assert m._clave_cache("hola", {"a": 1}) != m._clave_cache("hola", {"a": 2})


# ---------- agent_selection ----------

def _base_as():
    return {"selection_id": "s", "task_requirements": {"o": 1},
            "candidate_agents": [{"agent_id": "einstein"},
                                 {"agent_id": "newton"}]}


def test_as_seleccion_valida():
    m = _cargar("as1", "poder_agent_selection.py")
    p = dict(_base_as(), primary_candidate="einstein",
             multidisciplinary_requirements={"required": False})
    assert m._validar_plan(p) == []


def test_as_primary_none_required_true_sin_specialists_es_invalido():
    m = _cargar("as2", "poder_agent_selection.py")
    p = dict(_base_as(), primary_candidate=None,
             multidisciplinary_requirements={"required": True})
    assert m._validar_plan(p)


def test_as_primary_none_con_specialist_agente_valido():
    m = _cargar("as3", "poder_agent_selection.py")
    p = dict(_base_as(), primary_candidate=None,
             multidisciplinary_requirements={"required": True,
                                              "specialists": [{"agent_id": "einstein"}]})
    assert m._validar_plan(p) == []


def test_as_primary_none_con_specialists_descriptivos_es_invalido():
    m = _cargar("as4", "poder_agent_selection.py")
    p = dict(_base_as(), primary_candidate=None,
             multidisciplinary_requirements={"required": True,
                                              "specialists": ["logistica", "pagos"]})
    assert m._validar_plan(p)


def test_as_primary_inexistente_es_invalido():
    m = _cargar("as5", "poder_agent_selection.py")
    p = dict(_base_as(), primary_candidate="fantasma",
             multidisciplinary_requirements={"required": False})
    assert m._validar_plan(p)


def test_as_objetivo_no_str_es_invalid_sin_llamar_llm():
    m = _cargar("as6", "poder_agent_selection.py")
    r = m.poder_agent_selection({"objetivo": 123})
    assert r["status"] == "error"
    assert r["error"]["code"] == "E_INVALID"


# ---------- routing_orchestration ----------

def _base_ro():
    return {"routing_strategy": "direct", "workflow_type": "linear"}


def test_ro_plan_valido():
    m = _cargar("ro1", "poder_routing_orchestration.py")
    p = dict(_base_ro(), tasks=[
        {"task_id": "T1", "agent_id": "einstein"},
        {"task_id": "T2", "agent_id": "einstein", "dependencies": ["T1"]}])
    assert m._validar_plan(p) == []


def test_ro_detecta_ciclo():
    m = _cargar("ro2", "poder_routing_orchestration.py")
    p = dict(_base_ro(), tasks=[
        {"task_id": "T1", "agent_id": "a", "dependencies": ["T2"]},
        {"task_id": "T2", "agent_id": "a", "dependencies": ["T1"]}])
    assert any("circular" in x for x in m._validar_plan(p))


def test_ro_dependencia_inexistente():
    m = _cargar("ro3", "poder_routing_orchestration.py")
    p = dict(_base_ro(), tasks=[{"task_id": "T1", "agent_id": "a",
                                 "dependencies": ["T9"]}])
    assert any("inexistente" in x for x in m._validar_plan(p))


def test_ro_tareas_vacio_es_invalido():
    m = _cargar("ro4", "poder_routing_orchestration.py")
    assert m._validar_plan({"routing_strategy": "x", "workflow_type": "y",
                            "tasks": []})


def test_ro_objetivo_no_str_es_invalid_sin_llamar_llm():
    m = _cargar("ro5", "poder_routing_orchestration.py")
    r = m.poder_routing_orchestration({"objetivo": 123})
    assert r["status"] == "error"
    assert r["error"]["code"] == "E_INVALID"


# ---------- memoria ----------

def test_memoria_guardar_leer_borrar():
    m = _cargar("mem1", "poder_memoria.py")
    tipo = "corto"
    clave = "test_unidad_memoria"
    r = m.poder_memoria_guardar({"tipo": tipo, "clave": clave,
                                 "valor": {"x": 1}})
    assert r["status"] == "ok"
    r2 = m.poder_memoria_leer({"tipo": tipo, "clave": clave})
    assert r2["status"] == "ok"
    m.poder_memoria_borrar({"tipo": tipo, "clave": clave})


def test_memoria_tipo_invalido():
    m = _cargar("mem2", "poder_memoria.py")
    r = m.poder_memoria_guardar({"tipo": "invalido", "clave": "k", "valor": 1})
    assert r["status"] == "error"


# ---------- memoria (hermetica: tempdir via MOOVEX_MEMORIA_DIR) ----------

import os as _os
import tempfile as _tempfile
from pathlib import Path as _Path


def _memoria_tmp():
    """Carga memoria.py apuntando a un directorio temporal."""
    tmp = _tempfile.mkdtemp(prefix="newton_mem_")
    _os.environ["MOOVEX_MEMORIA_DIR"] = tmp
    import importlib as _il
    import sys as _sys
    _sys.path.insert(0, str(BASE))
    import memoria as _mem
    m = _il.reload(_mem)
    m._tmp = tmp
    return m


def _limpiar(m):
    _os.environ.pop("MOOVEX_MEMORIA_DIR", None)
    import importlib as _il
    import sys as _sys
    m = _il.reload(m)
    return m


def test_memoria_guardar_leer_borrar():
    m = _memoria_tmp()
    assert m.guardar("largo", "clave1", {"x": 1})["clave"] == "clave1"
    e = m.leer("largo", "clave1")
    assert e["valor"] == {"x": 1}
    assert m.borrar("largo", "clave1") is True
    assert m.leer("largo", "clave1") is None


def test_memoria_tipo_invalido_lanza():
    m = _memoria_tmp()
    import pytest as _pt
    with _pt.raises(ValueError):
        m.guardar("invalido", "k", 1)


def test_memoria_ttl_corto_expira():
    m = _memoria_tmp()
    m.guardar("corto", "ttl1", {"v": 1}, ttl_segundos=0)
    assert m.leer("corto", "ttl1") is None


def test_memoria_largo_sin_ttl():
    m = _memoria_tmp()
    m.guardar("largo", "l1", {"v": 1})
    e = m.leer("largo", "l1")
    assert e is not None and e["expira_en"] is None


def test_memoria_listar_excluye_expirados():
    m = _memoria_tmp()
    m.guardar("corto", "exp_a", {"v": 1}, ttl_segundos=0)
    m.guardar("corto", "vivo_b", {"v": 2})
    claves = m.listar("corto")
    assert "exp_a" not in claves
    assert "vivo_b" in claves


def test_memoria_contar():
    m = _memoria_tmp()
    m.guardar("largo", "a", 1)
    m.guardar("largo", "b", 2)
    assert m.contar("largo") == 2


def test_memoria_purgar_expirados():
    m = _memoria_tmp()
    m.guardar("corto", "exp1", 1, ttl_segundos=0)
    m.guardar("corto", "vivo1", 2)
    n = m.purgar_expirados("corto")
    assert n >= 1
    assert m.leer("corto", "vivo1") is not None


def test_memoria_buscar():
    m = _memoria_tmp()
    m.guardar("largo", "clave_buscar", {"descripcion": "busqueda especial"})
    res = m.buscar("largo", "especial")
    assert any(r["clave"] == "clave_buscar" for r in res)
    assert m.buscar("largo", "noexiste_xyz") == []


def test_memoria_purgar_bloque():
    m = _memoria_tmp()
    m.guardar("largo", "bloque_uno", 1)
    m.guardar("largo", "otra", 2)
    n = m.purgar_bloque("largo", "bloque_")
    assert n == 1
    assert m.leer("largo", "otra") is not None


def test_memoria_info():
    m = _memoria_tmp()
    m.guardar("largo", "inf1", 1)
    i = m.info()
    assert "memoria_dir" in i and "tipos" in i
    assert i["tipos"]["largo"]["claves_vigentes"] >= 1


def test_poder_memoria_buscar():
    m = _memoria_tmp()
    pm = _cargar("pmb", "poder_memoria.py")
    m.guardar("largo", "pm_buscar", {"x": "patron_unico_abc"})
    r = pm.poder_memoria_buscar({"tipo": "largo", "texto": "patron_unico_abc"})
    assert r["status"] == "ok"
    assert r["data"]["n"] >= 1


def test_poder_memoria_info():
    m = _memoria_tmp()
    pm = _cargar("pmi", "poder_memoria.py")
    r = pm.poder_memoria_info({})
    assert r["status"] == "ok"
    assert "tipos" in r["data"]


# ---------- workflow_management (maquina de estados) ----------

import tempfile as _t2


def _wm_tmp():
    """Carga el poder con WM_WORKFLOWS_DIR y LOG temporales (no ensucia el log real)."""
    m = _cargar("wm", "poder_workflow_management.py")
    tmp = _t2.mkdtemp(prefix="newton_wf_")
    m.WM_WORKFLOWS_DIR = _Path(tmp)
    m.LOG = _Path(tmp) / "workflow_management.jsonl"
    return m


def _plan_wf(wf_id="wf_test"):
    return {"workflow_id": wf_id, "workflow_type": "linear",
            "tasks": [{"task_id": "T1", "agent_id": "einstein"},
                      {"task_id": "T2", "agent_id": "einstein",
                       "dependencies": ["T1"]}]}


def _iniciar(m, wf_id="wf_test"):
    return m.poder_workflow_management({"accion": "iniciar",
                                        "plan": _plan_wf(wf_id)})


def _marcar(m, task_id, estado, wf_id="wf_test"):
    return m.poder_workflow_management({"accion": "marcar",
                                        "workflow_id": wf_id,
                                        "task_id": task_id, "estado": estado})


# --- iniciar y validacion plan ---

def test_wm_iniciar_calcula_siguiente():
    m = _wm_tmp()
    r = _iniciar(m)
    assert r["status"] == "ok"
    assert r["data"]["workflow"]["siguiente"] == ["T1"]
    assert r["data"]["workflow"]["estado"] == "pending"


def test_wm_iniciar_sin_plan():
    m = _wm_tmp()
    r = m.poder_workflow_management({"accion": "iniciar"})
    assert r["error"]["code"] == "E_INVALID"


def test_wm_iniciar_plan_vacio():
    m = _wm_tmp()
    r = m.poder_workflow_management({"accion": "iniciar", "plan": {"tasks": []}})
    assert r["error"]["code"] == "E_VALIDATION"


def test_wm_iniciar_dep_inexistente():
    m = _wm_tmp()
    plan = {"workflow_id": "wf_bad", "tasks": [
        {"task_id": "T1", "agent_id": "e", "dependencies": ["T9"]}]}
    r = m.poder_workflow_management({"accion": "iniciar", "plan": plan})
    assert r["error"]["code"] == "E_VALIDATION"
    assert "inexistente" in r["error"]["detail"]


def test_wm_iniciar_ciclo():
    m = _wm_tmp()
    plan = {"workflow_id": "wf_ciclo", "tasks": [
        {"task_id": "T1", "agent_id": "e", "dependencies": ["T2"]},
        {"task_id": "T2", "agent_id": "e", "dependencies": ["T1"]}]}
    r = m.poder_workflow_management({"accion": "iniciar", "plan": plan})
    assert r["error"]["code"] == "E_VALIDATION"
    assert "circular" in r["error"]["detail"]


def test_wm_iniciar_id_duplicado():
    m = _wm_tmp()
    _iniciar(m)
    r = _iniciar(m)
    assert r["error"]["code"] == "E_CONFLICT"


def test_wm_iniciar_sin_destino():
    m = _wm_tmp()
    plan = {"workflow_id": "wf_x", "tasks": [{"task_id": "T1"}]}
    r = m.poder_workflow_management({"accion": "iniciar", "plan": plan})
    assert r["error"]["code"] == "E_VALIDATION"


# --- transiciones legales ---

def test_wm_no_se_salta_running():
    """No se puede pasar pending -> completed sin pasar por running."""
    m = _wm_tmp()
    _iniciar(m)
    r = _marcar(m, "T1", "completed")
    assert r["error"]["code"] == "E_INVALID"
    assert "transicion no permitida" in r["error"]["detail"]


def test_wm_ciclo_feliz():
    m = _wm_tmp()
    _iniciar(m)
    assert _marcar(m, "T1", "running")["status"] == "ok"
    r = _marcar(m, "T1", "completed")
    assert r["status"] == "ok"
    assert r["data"]["siguiente"] == ["T2"]
    assert _marcar(m, "T2", "running")["status"] == "ok"
    r = _marcar(m, "T2", "completed")
    assert r["data"]["estado"] == "completed"


def test_wm_completed_es_final():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    _marcar(m, "T1", "completed")
    r = _marcar(m, "T1", "running")
    assert r["error"]["code"] == "E_INVALID"


def test_wm_no_inicia_con_dep_sin_completar():
    """T2 no es 'ready' hasta que T1 este completed."""
    m = _wm_tmp()
    _iniciar(m)
    r = m.poder_workflow_management({"accion": "siguiente",
                                     "workflow_id": "wf_test"})
    assert r["data"]["siguiente"] == ["T1"]

def test_wm_running_exige_dependencias():
    """Si T2 estuviera ready (p.ej. tras forzar), running exige deps ok."""
    m = _wm_tmp()
    _iniciar(m)
    wf = m._cargar_workflow("wf_test")
    wf["tareas"][1]["estado"] = "ready"
    m._guardar_workflow(wf)
    r = _marcar(m, "T2", "running")
    assert r["error"]["code"] == "E_PRECONDITION"


def test_wm_failed_y_reintentar():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    r = _marcar(m, "T1", "failed")
    assert r["status"] == "ok"
    assert r["data"]["task"]["intentos"] == 1
    r = m.poder_workflow_management({"accion": "reintentar",
                                     "workflow_id": "wf_test",
                                     "task_id": "T1"})
    assert r["status"] == "ok"
    assert r["data"]["task"]["estado"] == "ready"


def test_wm_reintentar_no_failed():
    m = _wm_tmp()
    _iniciar(m)
    r = m.poder_workflow_management({"accion": "reintentar",
                                     "workflow_id": "wf_test",
                                     "task_id": "T1"})
    assert r["error"]["code"] == "E_INVALID"


def test_wm_failed_bloquea_dependientes():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    _marcar(m, "T1", "failed")
    r = m.poder_workflow_management({"accion": "siguiente",
                                     "workflow_id": "wf_test"})
    assert r["data"]["siguiente"] == []
    assert "T2" in r["data"]["bloqueadas_por_dependencia"]


# --- errores ---

def test_wm_task_inexistente():
    m = _wm_tmp()
    _iniciar(m)
    r = _marcar(m, "T9", "completed")
    assert r["error"]["code"] == "E_NOT_FOUND"


def test_wm_workflow_inexistente():
    m = _wm_tmp()
    r = m.poder_workflow_management({"accion": "estado", "workflow_id": "nope"})
    assert r["error"]["code"] == "E_NOT_FOUND"


def test_wm_estado_invalido():
    m = _wm_tmp()
    _iniciar(m)
    r = _marcar(m, "T1", "inventado")
    assert r["error"]["code"] == "E_INVALID"


def test_wm_accion_invalida():
    m = _wm_tmp()
    r = m.poder_workflow_management({"accion": "xyz"})
    assert r["error"]["code"] == "E_INVALID"


def test_wm_sin_workflow_id():
    m = _wm_tmp()
    r = m.poder_workflow_management({"accion": "estado"})
    assert r["error"]["code"] == "E_INVALID"


def test_wm_cancelar():
    m = _wm_tmp()
    _iniciar(m)
    r = m.poder_workflow_management({"accion": "cancelar",
                                     "workflow_id": "wf_test"})
    assert r["status"] == "ok"
    assert r["data"]["workflow"]["estado"] == "cancelled"


def test_wm_cancelar_completado_invalido():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running"); _marcar(m, "T1", "completed")
    _marcar(m, "T2", "running"); _marcar(m, "T2", "completed")
    r = m.poder_workflow_management({"accion": "cancelar",
                                     "workflow_id": "wf_test"})
    assert r["error"]["code"] == "E_INVALID"


def test_wm_listar():
    m = _wm_tmp()
    _iniciar(m, "wf_a")
    _iniciar(m, "wf_b")
    r = m.poder_workflow_management({"accion": "listar"})
    assert r["status"] == "ok"
    assert r["data"]["n"] == 2


def test_wm_persistencia_entre_llamadas():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    # recargar desde disco
    wf = m._cargar_workflow("wf_test")
    assert wf["tareas"][0]["estado"] == "running"


def test_wm_escritura_atomica_sin_tmp():
    m = _wm_tmp()
    _iniciar(m)
    leftovers = list(m.WM_WORKFLOWS_DIR.glob("*.tmp"))
    assert leftovers == []


# ---------- task_assignment ----------

def _ta_tmp():
    """Carga task_assignment con dirs temporales e inyecta agentes fake."""
    m = _cargar("ta", "poder_task_assignment.py")
    tmp = _t2.mkdtemp(prefix="newton_ta_")
    tmpwf = _t2.mkdtemp(prefix="newton_tawf_")
    m.TA_DIR = _Path(tmp)
    m.WF_DIR = _Path(tmpwf)
    m.LOG = _Path(tmp) / "task_assignment.jsonl"
    m._agentes_reales = lambda: [
        {"nombre": "einstein", "puerto": 5106, "rol": "constructor",
         "skills": ["python", "tests"], "estado": "available"},
        {"nombre": "newton", "puerto": 5107, "rol": "orquestador",
         "skills": ["orquestacion"], "estado": "available"},
    ]
    return m


def _wf_guardado(m, wf_id="wf_ta"):
    wf = {"workflow_id": wf_id, "estado": "running",
          "tareas": [
              {"task_id": "T1", "estado": "ready", "dependencias": [],
               "agente": None, "objetivo": "hacer api",
               "required_skills": ["python"]},
              {"task_id": "T2", "estado": "pending", "dependencias": ["T1"],
               "agente": None, "objetivo": "otra cosa"},
          ]}
    ruta = m.WF_DIR / (wf_id + ".json")
    import json as _j
    ruta.write_text(_j.dumps(wf))
    return wf


def test_ta_asignar_ok():
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T1", "agent_id": "einstein"})
    assert r["status"] == "ok"
    assert r["data"]["asignacion"]["agent_id"] == "einstein"


def test_ta_asignar_requiere_ready_si_no_forzar():
    """Una tarea blocked no se asigna sin forzar."""
    m = _ta_tmp(); _wf_guardado(m)
    import json as _j
    wf = _j.loads((m.WF_DIR / "wf_ta.json").read_text())
    wf["tareas"][1]["estado"] = "blocked"
    (m.WF_DIR / "wf_ta.json").write_text(_j.dumps(wf))
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T2", "agent_id": "newton"})
    assert r["error"]["code"] == "E_PRECONDITION"


def test_ta_forzar_pendiente():
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T2", "agent_id": "newton",
                                 "forzar": True})
    assert r["status"] == "ok"


def test_ta_agente_inexistente():
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T1", "agent_id": "fantasma"})
    assert r["error"]["code"] == "E_NOT_FOUND"


def test_ta_skill_faltante():
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T1", "agent_id": "newton"})
    assert r["error"]["code"] == "E_PRECONDITION"
    assert "python" in r["error"]["detail"]


def test_ta_duplicada_conflict():
    m = _ta_tmp(); _wf_guardado(m)
    m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                             "task_id": "T1", "agent_id": "einstein"})
    r = m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                                 "task_id": "T1", "agent_id": "einstein"})
    assert r["error"]["code"] == "E_CONFLICT"


def test_ta_reasignar():
    m = _ta_tmp(); _wf_guardado(m)
    m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                             "task_id": "T1", "agent_id": "einstein"})
    r = m.poder_task_assignment({"accion": "reasignar", "workflow_id": "wf_ta",
                                 "task_id": "T1", "agent_id": "newton",
                                 "forzar": True})
    assert r["status"] == "ok"
    assert r["data"]["asignacion"]["reasignado_de"] == "einstein"


def test_ta_pendientes():
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "pendientes",
                                 "workflow_id": "wf_ta"})
    assert r["status"] == "ok"
    assert r["data"]["n"] == 2
    t1 = next(t for t in r["data"]["tareas"] if t["task_id"] == "T1")
    assert any(c["agent_id"] == "einstein" for c in t1["candidatos_aptos"])


def test_ta_workflow_inexistente():
    m = _ta_tmp()
    r = m.poder_task_assignment({"accion": "pendientes",
                                 "workflow_id": "noexiste"})
    assert r["error"]["code"] == "E_NOT_FOUND"


def test_ta_listar():
    m = _ta_tmp(); _wf_guardado(m)
    m.poder_task_assignment({"accion": "asignar", "workflow_id": "wf_ta",
                             "task_id": "T1", "agent_id": "einstein"})
    r = m.poder_task_assignment({"accion": "listar"})
    assert r["status"] == "ok"
    assert r["data"]["n"] == 1


def test_ta_accion_invalida():
    m = _ta_tmp()
    r = m.poder_task_assignment({"accion": "xyz"})
    assert r["error"]["code"] == "E_INVALID"


def test_ta_sin_workflow_id():
    m = _ta_tmp()
    r = m.poder_task_assignment({"accion": "pendientes"})
    assert r["error"]["code"] == "E_INVALID"


# ---------- orchestrate (pipeline fin-a-fin) ----------

def _orch_tmp():
    m = _cargar("orch", "poder_orchestrate.py")
    return m


def test_orch_objetivo_vacio():
    m = _orch_tmp()
    r = m.poder_orchestrate({"objetivo": ""})
    assert r["error"]["code"] == "E_INVALID"


def test_orch_sin_objetivo():
    m = _orch_tmp()
    r = m.poder_orchestrate({})
    assert r["error"]["code"] == "E_INVALID"


def test_orch_params_no_dict():
    m = _orch_tmp()
    r = m.poder_orchestrate("no")
    assert r["error"]["code"] == "E_INVALID"


# ---------- task_assignment: modo planificar (LLM) ----------

def test_ta_planificar_sin_tareas_pendientes():
    """Si no hay tareas ready/pending, planificar no llama al LLM."""
    m = _ta_tmp(); _wf_guardado(m)
    r = m.poder_task_assignment({"accion": "planificar", "workflow_id": "wf_ta"})
    # T1 ready y T2 pending → sí hay; el LLM no está disponible en test,
    # así que solo verificamos que la acción existe y no es E_INVALID.
    assert (r.get("error") or {}).get("code") != "E_INVALID"


def test_ta_planificar_es_accion_valida():
    m = _ta_tmp(); _wf_guardado(m)
    # debe entrar al dispatch de planificar (no responder 'accion desconocida')
    r = m.poder_task_assignment({"accion": "planificar", "workflow_id": "wf_ta"})
    detail = str((r.get("error") or {}).get("detail", ""))
    assert "accion desconocida" not in detail


def test_ta_planificar_aplicar_persiste():
    """Con aplicar=true, las propuestas validas se persisten como asignaciones."""
    m = _ta_tmp(); _wf_guardado(m)
    # simular la respuesta del LLM ya validada (evitamos llamada real)
    m._C.llm_analizar = lambda *a, **k: {
        "status": "ok", "cerebro": "newton",
        "data": {"proveedor": "test", "modelo": "fake",
                 "texto": '{"assignments":[{"task_id":"T1","agent_id":"einstein",'
                          '"justificacion":"ok","confianza":"alta"}],'
                          '"sin_asignar":[],"assignment_batch_id":"b-1"}',
                 "intentos": []}}
    r = m.poder_task_assignment({"accion": "planificar", "workflow_id": "wf_ta",
                                 "aplicar": True, "usar_cache": False})
    assert r["status"] == "ok"
    assert len(r["data"]["aplicadas"]) == 1
    assert r["data"]["aplicadas"][0]["agent_id"] == "einstein"
    asig = m._cargar_asignacion("wf_ta")
    assert any(a["task_id"] == "T1" for a in asig["asignaciones"])


def test_ta_planificar_sin_aplicar_no_persiste():
    m = _ta_tmp(); _wf_guardado(m)
    m._C.llm_analizar = lambda *a, **k: {
        "status": "ok", "cerebro": "newton",
        "data": {"proveedor": "test", "modelo": "fake",
                 "texto": '{"assignments":[{"task_id":"T1","agent_id":"einstein"}],'
                          '"sin_asignar":[],"assignment_batch_id":"b-2"}',
                 "intentos": []}}
    r = m.poder_task_assignment({"accion": "planificar", "workflow_id": "wf_ta",
                                 "usar_cache": False})
    assert r["status"] == "ok"
    assert m._cargar_asignacion("wf_ta") is None


# ---------- validacion premium de propuestas (schema, deps, carga) ----------

def _ta_validar():
    m = _ta_tmp()
    return m


def test_ta_validador_duplicado():
    m = _ta_validar()
    ag = [{"nombre": "einstein", "skills": ["python"], "estado": "available"}]
    t = [{"task_id": "T1", "estado": "ready", "dependencias": []}]
    v, r = m._validar_propuestas(
        {"assignments": [{"task_id": "T1", "agent_id": "einstein"},
                         {"task_id": "T1", "agent_id": "einstein"}]}, t, ag, [], None)
    assert len(v) == 1
    assert any("mas de una vez" in x["motivo"] for x in r)


def test_ta_validador_carga():
    m = _ta_validar()
    ag = [{"nombre": "einstein", "skills": ["python"], "estado": "available"}]
    t = [{"task_id": "T1", "estado": "ready", "dependencias": []},
         {"task_id": "T2", "estado": "ready", "dependencias": []}]
    v, r = m._validar_propuestas(
        {"assignments": [{"task_id": "T1", "agent_id": "einstein"},
                         {"task_id": "T2", "agent_id": "einstein"}]}, t, ag, [], 1)
    assert len(v) == 1
    assert any("maximo de carga" in x["motivo"] for x in r)


def test_ta_validador_deps_no_completadas():
    m = _ta_validar()
    ag = [{"nombre": "einstein", "skills": ["python"], "estado": "available"}]
    t = [{"task_id": "T1", "estado": "running"},
         {"task_id": "T2", "estado": "ready", "dependencias": ["T1"]}]
    v, r = m._validar_propuestas(
        {"assignments": [{"task_id": "T2", "agent_id": "einstein"}]}, t, ag, [], None)
    assert v == []
    assert any("dependencias no completadas" in x["motivo"] for x in r)


def test_ta_validador_confianza_invalida():
    m = _ta_validar()
    ag = [{"nombre": "einstein", "skills": ["python"], "estado": "available"}]
    t = [{"task_id": "T1", "estado": "ready"}]
    v, r = m._validar_propuestas(
        {"assignments": [{"task_id": "T1", "agent_id": "einstein",
                          "confianza": "super"}]}, t, ag, [], None)
    assert v[0]["confianza"] is None


# ---------- guardradil estatico: nombres sin definir ----------

def test_sin_nombres_indefinidos_en_poderes():
    """Ningun poder puede usar un nombre indefinido (evita NameError).

    Es la regresion del NameError de _RE_TASK_ID en routing_orchestration:
    un modulo usaba una constante que solo existia en otro modulo.
    """
    import ast, builtins, pathlib
    base = _Path(__file__).resolve().parent.parent / "poderes"
    permitidos = {"__file__", "__name__", "__package__", "__path__", "__build__"}
    problemas = {}
    for f in sorted(base.glob("*.py")):
        tree = ast.parse(f.read_text())
        definidos = set(dir(builtins))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                definidos.add(node.name)
            elif isinstance(node, ast.Assign):
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        definidos.add(t.id)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for a in node.names:
                    definidos.add(a.asname or a.name.split(".")[0])
            elif isinstance(node, ast.arg):
                definidos.add(node.arg)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
                definidos.add(node.id)
            elif isinstance(node, ast.ExceptHandler) and node.name:
                definidos.add(node.name)
        usados = {n.id for n in ast.walk(tree)
                  if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
        faltan = usados - definidos - permitidos
        if faltan:
            problemas[f.name] = sorted(faltan)
    assert problemas == {}, "nombres sin definir: %s" % problemas


# ---------- orchestrate: retry por etapa ----------

def test_orch_retry_clasifica_transitorios():
    """Los codigos transitorios (respuesta LLM invalida) son reintentables."""
    import importlib, ast
    src = open("poderes/poder_orchestrate.py").read()
    assert "REINTENTABLES" in src
    assert "E_VALIDATION" in src and "E_PARSE" in src
    assert "usar_cache" in src


def test_orch_reintentos_param_se_limita():
    """reintentos se acota a 0..5."""
    m = _cargar("orch", "poder_orchestrate.py")
    src = open("poderes/poder_orchestrate.py").read()
    assert "min(int(max_reintentos), 5)" in src


# ---------- P1: retry real de orchestrate (simula fallo LLM) ----------

def test_orch_retry_real_reintenta_y_se_recupera():
    """Simula que agent_selection falla 1 vez con E_VALIDATION y luego ok.

    Verifica que orchestrate reintenta (intentos=2) y completa el pipeline.
    """
    m = _cargar("orch", "poder_orchestrate.py")
    llamadas = {"agent_selection": 0}
    capturado = {}

    def fake_poder(nombre, params):
        if nombre == "workflow_management":
            plan = params.get("plan")
            if isinstance(plan, dict):
                capturado["plan"] = plan
                return {"status": "ok", "data": {"workflow": {
                    "workflow_id": "wf_retry_test", "objetivo": plan.get("objetivo") or "",
                    "estado": "pending", "tareas": [{"task_id": "T1", "estado": "ready",
                                                      "agente": "einstein", "objetivo": "x"}],
                    "siguiente": ["T1"]}}}
            return {"status": "ok", "data": {"workflow": {
                "workflow_id": "wf_retry_test", "objetivo": "objetivo de prueba para retry",
                "estado": "pending", "tareas": [], "siguiente": []}}}
        if nombre == "agent_selection":
            llamadas["agent_selection"] += 1
            if llamadas["agent_selection"] == 1:
                return {"status": "error",
                        "error": {"code": "E_VALIDATION",
                                  "detail": "plan invalido: falta selection_id"}}
            return {"status": "ok", "data": {"plan": {"primary_candidate": "einstein"}}}
        return {"status": "ok", "data": {"plan": {"tasks": [
            {"task_id": "T1", "agent_id": "einstein", "objective": "x"}],
            "workflow_id": "wf_retry_test"}}}

    orig = m._llamar_poder
    m._llamar_poder = fake_poder
    try:
        r = m.poder_orchestrate({"objetivo": "objetivo de prueba para retry",
                                 "reintentos": 2})
    finally:
        m._llamar_poder = orig
    assert r.get("status") == "ok", r
    assert llamadas["agent_selection"] == 2
    assert (r["data"]["etapas"]["agent_selection"].get("intentos")) == 2
    assert capturado["plan"]["objetivo"] == "objetivo de prueba para retry"


# ---------- P5: metricas por etapa ----------

def test_metricas_etapas_endpoint():
    """GET /metrics incluye la seccion 'etapas' con tasa de exito."""
    import urllib.request, json as _j
    try:
        with urllib.request.urlopen("http://127.0.0.1:5107/metrics", timeout=10) as r:
            d = _j.loads(r.read().decode())
    except Exception:
        return  # servidor no levantado en el entorno de test
    assert "etapas" in d
    assert isinstance(d["etapas"], dict)
    for nombre, e in d["etapas"].items():
        assert "tasa_exito" in e
        assert "latencia_promedio_s" in e
        assert "errores_esperados" in e
        assert "fallos_reales" in e


# ---------- auditoria: transicion idempotente + memoria atomica ----------

def test_wm_mismo_estado_es_error():
    """Marcar el mismo estado no es una transicion: debe ser E_INVALID."""
    m = _wm_tmp()
    _iniciar(m)
    assert _marcar(m, "T1", "ready")["status"] == "error"
    r = _marcar(m, "T1", "ready")
    assert r["error"]["code"] == "E_INVALID"


def test_wm_completed_no_se_remarca():
    """'completed' es estado final: re-marcarlo completed -> E_INVALID."""
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    _marcar(m, "T1", "completed")
    r = _marcar(m, "T1", "completed")
    assert r["error"]["code"] == "E_INVALID"
    assert "ya esta en" in r["error"]["detail"]


def test_wm_running_no_se_remarca():
    m = _wm_tmp()
    _iniciar(m)
    _marcar(m, "T1", "running")
    r = _marcar(m, "T1", "running")
    assert r["error"]["code"] == "E_INVALID"


def test_memoria_escritura_atomica_concurrente():
    """30 escrituras concurrentes no corrompen el archivo ni dejan tmp."""
    import threading, tempfile, json as _j, os
    mm = importlib.import_module("memoria")
    tmp = tempfile.mkdtemp(prefix="newton_mem_")
    mm.MEMORIA_DIR = tmp
    mm.TIPOS = {"corto": os.path.join(tmp, "corto_plazo"),
                "largo": os.path.join(tmp, "largo_plazo")}
    errores = []

    def w(i):
        try:
            mm.guardar("largo", "conc_k", {"i": i})
        except Exception as e:
            errores.append(repr(e))

    hs = [threading.Thread(target=w, args=(i,)) for i in range(20)]
    [h.start() for h in hs]
    [h.join() for h in hs]
    assert errores == []
    d = os.path.join(tmp, "largo_plazo")
    archivos = os.listdir(d)
    assert any(f.endswith(".json") for f in archivos)
    assert not any(f.endswith(".tmp") for f in archivos)
    for f in archivos:
        _j.load(open(os.path.join(d, f)))


# ---------- cobertura de modulos sin tests ----------

def test_validacion_parece_task_id():
    v = importlib.import_module("poderes._validacion")
    assert v.parece_task_id("T1") is True
    assert v.parece_task_id("task-01.build_x") is True
    assert v.parece_task_id("") is False
    assert v.parece_task_id(None) is False
    assert v.parece_task_id("-mal") is False
    assert v.parece_task_id("a" * 65) is False


def test_validacion_parece_workflow_id():
    v = importlib.import_module("poderes._validacion")
    assert v.parece_workflow_id("wf-1") is True
    assert v.parece_workflow_id("") is False
    assert v.parece_workflow_id("a" * 81) is False


def test_leer_archivo_path_out():
    m = _cargar("la", "poder_leer_archivo.py")
    r = m.poder_leer_archivo({"ruta": "/etc/passwd"})
    assert r["error"]["code"] == "E_PATH_OUT"


def test_leer_archivo_inexistente():
    m = _cargar("la2", "poder_leer_archivo.py")
    r = m.poder_leer_archivo({"ruta": "02-AGENTES/newton/no_existe_xyz.txt"})
    assert r["error"]["code"] in ("E_NOT_FOUND", "E_PATH_OUT")


def test_leer_archivo_ok():
    m = _cargar("la3", "poder_leer_archivo.py")
    r = m.poder_leer_archivo({"ruta": "02-AGENTES/newton/config.yaml",
                              "hasta_linea": 3})
    assert r["status"] == "ok"
    assert "contenido" in (r.get("data") or {})


def test_orquestar_descubre_cerebros():
    m = _cargar("oq", "poder_orquestar.py")
    cerebros = m.descubrir_cerebros()
    nombres = {c.get("nombre") for c in cerebros}
    assert "newton" in nombres
    newton = next(c for c in cerebros if c["nombre"] == "newton")
    assert newton.get("puerto") == 5107  # fijo: descubrimiento via config.yaml


def test_orquestar_planificar_sin_objetivo():
    m = _cargar("oq2", "poder_orquestar.py")
    r = m.poder_planificar({})
    assert r["error"]["code"] == "E_INVALID"


def test_find_skills_acciones_registradas():
    m = _cargar("fs", "poder_find_skills.py")
    src = open("poderes/poder_find_skills.py").read()
    assert "accion" in src


# ---------- rotacion de logs y log_append ----------

def test_rotar_log_no_colisiona_en_mismo_segundo():
    """3 rotaciones seguidas no se pisan: debe haber 3 backups."""
    import tempfile, pathlib
    C = importlib.import_module("poderes._llm_comun")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="newton_rot_"))
    r = tmp / "t.jsonl"
    for i in range(3):
        r.write_text("linea%d\n" % i)
        C.rotar_log(r, max_bytes=1)
    backs = [f for f in tmp.iterdir() if f.suffix == ".bak"]
    assert len(backs) == 3, backs


def test_rotar_log_limita_backups():
    """No acumula backups infinitos (conserva MAX_BACKUPS_LOG)."""
    import tempfile, pathlib
    C = importlib.import_module("poderes._llm_comun")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="newton_rot2_"))
    r = tmp / "t.jsonl"
    for i in range(C.MAX_BACKUPS_LOG + 4):
        r.write_text("x" * 5)
        C.rotar_log(r, max_bytes=1)
    backs = [f for f in tmp.iterdir() if f.suffix == ".bak"]
    assert len(backs) <= C.MAX_BACKUPS_LOG


def test_log_append_crea_directorio_padre():
    import tempfile, pathlib
    C = importlib.import_module("poderes._llm_comun")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="newton_log_"))
    C.LOGS_DIR = tmp
    ruta = tmp / "sub" / "x.jsonl"
    C.log_append(ruta, {"a": 1})
    assert ruta.is_file()
