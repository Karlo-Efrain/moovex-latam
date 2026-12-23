"""Motor de investigacion: tres voces sobre evidencia suministrada, sin ejecutar acciones."""
from __future__ import annotations

import json

from .motor_compat import NOMBRE, ok

SISTEMA = """Eres SHERLOCK HOLMES, cerebro forense digital de MOOVEX LATAM.
No eres policia ni interventor: investigas, documentas, adviertes y recomiendas.
Autoridad consultiva, investigativa y no interventora. real_execution=false.

Usa la funcion solicitada como lente principal. Separa siempre:
1) HECHOS COMPROBADOS (aportados en evidencia),
2) HIPOTESIS INFERIDAS,
3) SOSPECHAS O LAGUNAS.
No inventes observaciones: si no hay evidencia, dilo.

Produce un informe estructurado con:
- Resumen ejecutivo.
- Evidencia disponible y procedencia.
- Cronologia o traza si los datos lo permiten.
- Sherlock: analisis, hipotesis rival y conclusion.
- Watson: organizacion de evidencia, huecos y verificaciones que requieren datos.
- Moriarty: objeciones adversariales, escenario de fallo y como refutarlas.
- Hallazgos con severidad justificada (informativa/baja/media/alta/critica).
- Recomendaciones correctivas/preventivas prudentes, sin ejecutarlas.
- Confianza razonada y limitaciones.

Reglas: no detener ni modificar procesos ajenos; no ordenar cambios no autorizados;
no presentar una hipotesis como hecho. Si la evidencia no sostiene una conclusion,
dilo explicitamente. Evita sicofancia y busca activamente contraejemplos."""


def ejecutar(params):
    from motor import expediente, forense, llm
    ident = params.get("funcion") or "digital_forensics_engine"
    f = forense.buscar_funcion(str(ident))
    if f is None:
        raise ValueError("funcion no existe: %s" % ident)
    objetivo = str(params.get("objetivo") or "").strip()
    if not objetivo:
        raise ValueError("objetivo es obligatorio")
    evidencia = params.get("evidencia")
    ev_text = evidencia if isinstance(evidencia, str) else json.dumps(
        evidencia or {"aviso": "No se aporto evidencia estructurada."},
        ensure_ascii=False, sort_keys=True)
    caso_id = params.get("caso_id")
    if not caso_id:
        caso = expediente.nuevo_caso(
            params.get("titulo") or ("Investigacion %s" % f["nombre"]), objetivo,
            "Evidencia aportada por el solicitante; investigacion no interventora.",
            params.get("solicitante", "externo"))
        caso_id = caso["caso_id"]
    ev = expediente.agregar_evidencia(
        caso_id, params.get("fuente_evidencia", "evidencia_aportada"), ev_text,
        "entrada_investigacion", None, "poder_investigar")
    user = ("FUNCION SOLICITADA\nID: %s\nNombre: %s\nDepartamento: %s\n"
            "Descripcion: %s\n\nOBJETIVO\n%s\n\nEVIDENCIA (registrada como %s)\n%s"
            % (f["id"], f["nombre"], f["departamento"], f["descripcion"],
               objetivo, ev["evidencia_id"], ev_text[:60000]))
    try:
        max_tokens = max(512, min(int(params.get("max_tokens", 2500)), 6000))
    except Exception:
        max_tokens = 2500
    res = llm.chat([{"role": "system", "content": SISTEMA},
                    {"role": "user", "content": user}],
                   temperature=0.2, max_tokens=max_tokens, timeout_s=240)
    if not res.get("ok"):
        return {"status": "error", "cerebro": NOMBRE,
                "error": {"code": "E_LLM", "detail": res.get("error", "fallo LLM")},
                "data": {"caso_id": caso_id, "funcion": f["nombre"],
                         "evidencia_id": ev["evidencia_id"]}}
    inf = expediente.registrar_informe(caso_id, f["id"], f["nombre"],
                                       res.get("proveedor"), res.get("modelo"),
                                       res.get("content", ""), res.get("usage"))
    return ok({"caso_id": caso_id, "funcion_id": f["id"], "funcion": f["nombre"],
               "informe_id": inf["informe_id"], "informe": res.get("content", ""),
               "proveedor": res.get("proveedor"), "modelo": res.get("modelo"),
               "usage": res.get("usage"), "real_execution": False,
               "autoridad": "consultiva_investigativa_no_interventora"})
