"""Registro de poderes de Newton (cerebro orquestador)."""

from .poder_orquestar import (
    poder_salud_cerebros,
    poder_delegar,
    poder_planificar,
)
from .poder_leer_archivo import poder_leer_archivo
from .poder_memoria import (
    poder_memoria_guardar,
    poder_memoria_leer,
    poder_memoria_listar,
    poder_memoria_borrar,
    poder_memoria_buscar,
    poder_memoria_purgar,
    poder_memoria_info,
)
from .poder_task_decomposition import poder_task_decomposition
from .poder_routing_orchestration import poder_routing_orchestration
from .poder_agent_selection import poder_agent_selection
from .poder_find_skills import poder_find_skills
from .poder_workflow_management import poder_workflow_management
from .poder_task_assignment import poder_task_assignment
from .poder_orchestrate import poder_orchestrate
from .poder_premium import poder_centro_mando, poder_buscar_cerebro
from .poder_avanzado import (evaluar_calidad_plan, optimizar_ruta_critica,
                             recomendar_ruta_por_carga, planificar_recuperacion,
                             diagnosticar_errores)


_REGISTRO = {
    "salud_cerebros": poder_salud_cerebros,
    "delegar": poder_delegar,
    "planificar": poder_planificar,
    "leer_archivo": poder_leer_archivo,
    "memoria_guardar": poder_memoria_guardar,
    "memoria_leer": poder_memoria_leer,
    "memoria_listar": poder_memoria_listar,
    "memoria_borrar": poder_memoria_borrar,
    "memoria_buscar": poder_memoria_buscar,
    "memoria_purgar": poder_memoria_purgar,
    "memoria_info": poder_memoria_info,
    "task_decomposition": poder_task_decomposition,
    "routing_orchestration": poder_routing_orchestration,
    "agent_selection": poder_agent_selection,
    "find_skills": poder_find_skills,
    "workflow_management": poder_workflow_management,
    "task_assignment": poder_task_assignment,
    "orchestrate": poder_orchestrate,
    "centro_mando": poder_centro_mando,
    "buscar_cerebro": poder_buscar_cerebro,
    "evaluar_plan": evaluar_calidad_plan,
    "optimizar_ruta_critica": optimizar_ruta_critica,
    "recomendar_ruta": recomendar_ruta_por_carga,
    "recuperar_workflow": planificar_recuperacion,
    "diagnosticar_errores": diagnosticar_errores,
}



def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


def invocar(nombre, params=None):
    if params is None:
        params = {}
    fn = _REGISTRO.get(nombre)
    if fn is None:
        return {"status": "error", "cerebro": "newton",
                "error": {"code": "E_NOT_IMPLEMENTED", "detail": str(nombre)}}
    try:
        return fn(params)
    except Exception as e:
        return {"status": "error", "cerebro": "newton",
                "error": {"code": "E_INTERNAL",
                          "detail": "error interno: %s" % type(e).__name__}}
