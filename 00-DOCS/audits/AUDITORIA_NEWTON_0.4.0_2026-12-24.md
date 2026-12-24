# NEWTON 0.4.0 — más fuerte: skills avanzadas y reparación de objetivo

**Fecha:** 2026-12-24 (UTC)  
**Servicio:** `moovex-newton.service`, puerto 5107  
**Versión:** 0.3.0 → **0.4.0**  
**Motivo:** el usuario seguía viendo errores registrados y consideraba básicas las 6 skills de Newton.

## 1. Qué dicen los errores al corte

- `/health/detalle` → `ok`.
- `/diagnostico/errores?horas=24` → errores 24 h **0**, fallos reales 24 h **0**.
- Último error en logs: **2026-12-21T19:00:34Z**, `E_VALIDATION` de prueba.
- Histórico: 167 marcados = 153 controlados + 14 fallos reales históricos
  (12 E_CONFIG + 2 E_INTERNAL). No reaparecieron desde el arranque actual.
- Total de entradas del diagnóstico al corte: 751; ventana 24 h: 275.

Los errores visibles son históricos. Ahora `/diagnostico/errores`, `/metrics.errores`
y `/centro-mando` los separan de fallos actuales.

## 2. Skills nuevas — 6 → 11

Se añadieron 5 poderes/skills **deterministas**, sin LLM ni red:

| Poder | Función | Verificación real |
|---|---|---|
| `evaluar_plan` | Score estructural 0-100, grado, problemas y recomendaciones | workflow real: score 100/A tras reparar objetivo |
| `optimizar_ruta_critica` | Camino más largo DAG, duración estimada, niveles paralelos y cuellos | 4 niveles→2, ruta correcta A-C-D, duración 8 s en test |
| `recomendar_ruta` | Ranking por capacidad + carga actual de workflows | `root cause investigation` → sherlock-holmes (carga 8) |
| `recuperar_workflow` | Detecta failed/error y propone retry solo si dependencias listas | no modifica archivo; T3 espera T2 en test |
| `diagnosticar_errores` | Triage por ventana y por código | ejecutado real: 0 errores 24 h |

- `poderes/poder_avanzado.py` es Python puro.
- Registro: 6 → **11 skills** en `data/skills_registry.json`.
- Poderes: 20 → **25**.
- Fichas en `skills/*_intelligence.md`.
- Todos los contratos indican determinismo y límites.

## 3. Defecto real encontrado y corregido

`evaluar_plan` auditó el workflow real `wf-audit-brains-readonly-001` y devolvió
**score 75/B: objetivo vacío**. Se abrió el JSON y se confirmó: `objetivo` era `""`.

**Causa:** `orchestrate` pasaba a `workflow_management` el plan de routing sin inyectar
el objetivo original; `workflow_management` creaba el workflow con objetivo vacío.

**Corrección:**

1. `orchestrate` inyecta `objetivo` en el plan antes de `workflow_management.iniciar`.
2. `workflow_management` añade acción `reparar_objetivo`: solo completa objetivos
   vacíos, registra el cambio en historial y nunca sobrescribe un objetivo existente.
3. En conflicto con un workflow previo sin objetivo, `orchestrate` intenta la reparación.
4. Test de regresión añadido al pipeline de retry: captura el plan y exige objetivo.

**Verificación real:**

- `wf-audit-four-brains-001`: antes 75/B con objetivo vacío → reparado → **100/A**.
- Nuevo `wf-quality-fix-20261224-01`: `orchestrate` real en 15,43 s,
  objetivo persistido, 2 tareas, 1 asignada y 1 pendiente por dependencia → **100/A**.

## 4. Suite

- **115 pruebas** pasan (antes 110).
- Nuevas pruebas: evaluación buena/mala, ruta crítica, ranking con carga,
  recuperación sin modificar estado, registro de poderes nuevos, regresión de objetivo.
- `/centro-mando`: versión 0.4.0, Newton con 11 skills y 12 capacidades.
- `/poderes`: 25.

## 5. Límites

- Las 5 nuevas skills son estructurales/deterministas; no hacen razonamiento semántico.
- El objetivo se repara solo si estaba vacío; no se altera uno existente.
- `recuperar_workflow` recomienda, no reintenta ni ejecuta.
- La ruta crítica usa duraciones estimadas (default 60 s).
- Los 14 fallos históricos reales (E_CONFIG/E_INTERNAL) siguen sin causa raíz confirmada.
