# NEWTON 0.4.0 — skills avanzadas y calidad de planes

## Nuevas skills deterministas

| Poder | Uso | Resultado |
|---|---|---|
| `evaluar_plan` | Audita estructura real de un workflow (`workflow_id` o plan) | score 0-100, grado A-D, problemas, recomendaciones y métricas |
| `optimizar_ruta_critica` | Calcula camino crítico DAG con duraciones estimadas | ruta, duración, niveles paralelos, paralelismo máximo y cuellos de botella |
| `recomendar_ruta` | Ordena cerebros por requisito y carga activa actual | candidatos con match, carga, score total y recomendado |
| `recuperar_workflow` | Detecta tareas failed/error | acciones de retry solo cuando dependencias completas; no modifica estado |
| `diagnosticar_errores` | Triage 1-720 horas | errores controlados vs fallos reales, por código/archivo, último error |

Ninguna usa LLM ni red. Los resultados no equivalen a aprobación humana ni ejecución.

## Defecto real encontrado por la nueva auditoría

`evaluar_plan` sobre el workflow real `wf-audit-brains-readonly-001` devolvió
**75/B: objetivo vacío**. Se verificó el JSON y efectivamente `objetivo` era `""`.
La causa era que `orchestrate` tomaba el plan de routing y lo pasaba a
`workflow_management` sin inyectar el objetivo original.

Corrección:

- `orchestrate` inyecta `objetivo` en el plan antes de crear el workflow.
- `workflow_management` añade `reparar_objetivo`: solo completa objetivos vacíos,
  registra el cambio en historial y no sobrescribe un objetivo existente.
- En conflicto con un workflow previo vacío, `orchestrate` intenta la reparación controlada.

Verificación real:

- `wf-audit-four-brains-001` reparado: score **100/A**.
- Nuevo `wf-quality-fix-20261224-01`: objetivo persistido, 2 tareas, 1 lista
  asignada y 1 pendiente por dependencia, score **100/A**.
- `/centro-mando`: Newton `v0.4.0`, **11 skills**, 12 capacidades.
- `/poderes`: **25**.
- Suite: **115 passed**.

## Errores registrados

Al corte: `errores_24h=0`, `fallos_reales_24h=0`, `errores_controlados_24h=0`.
El histórico sigue teniendo 167 errores marcados del 19–21 de diciembre
(153 validaciones controladas; 14 fallos reales históricos). El `evaluar_plan`
encontró además un defecto de dato (objetivo vacío) que no estaba contabilizado
como error de ejecución porque el workflow se consideró exitoso. Ya fue corregido.

## Límites

- El audit de calidad es estructural/determinista, no juzga la calidad semántica
  profunda de un plan.
- Las duraciones de ruta crítica son estimaciones con default 60 s si no se aportan.
- `recuperar_workflow` propone, no reintenta; requiere autorización.
- `recomendar_ruta` usa coincidencia léxica y carga local, no embeddings.
- La causa raíz de los 14 fallos históricos (12 E_CONFIG, 2 E_INTERNAL) no está
  identificada; no reaparecieron.
