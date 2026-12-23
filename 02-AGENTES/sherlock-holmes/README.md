# SHERLOCK HOLMES — Cerebro forense digital

**Puerto:** `127.0.0.1:5109` · **Versión:** `0.1.0` · **Servicio:** `moovex-sherlock.service`  
**Fecha de creación:** 23-12-2026  
**Autoridad:** consultiva, investigativa y no interventora · `real_execution=false`

SHERLOCK investiga el ecosistema tecnológico y sus cerebros: procesos, razonamientos,
hipótesis, código, skills, conexiones, decisiones y resultados. No es un policía: es un
detective forense. Investiga, documenta, advierte y recomienda; no detiene, suspende,
modifica ni ejecuta correcciones.

> «Cuando se ha descartado lo imposible, lo que queda, por improbable que parezca, debe ser investigado».

## Tres integrantes

| Integrante | Especialidad | Responsabilidad |
|---|---|---|
| **SHERLOCK HOLMES** | Dirección forense | Dirige, razona, investiga y emite conclusiones |
| **DR. WATSON** | Investigación documental | Recopila, organiza, registra y contrasta evidencias, cronologías y expedientes |
| **PROFESOR JAMES MORIARTY** | Investigación adversarial | Intenta refutar conclusiones, descubre debilidades y escenarios de fallo; adversario intelectual controlado, no malicioso |

## Seis departamentos, 30 funciones

La fuente única es `SHERLOCK_FUNCTIONS_REGISTRY.json`. Las fichas están en
`FOUNDATIONS/SHR-D0x_.../skills` y el registro que lee Newton en `data/skills_registry.json`.

1. **SHR-D01 — Investigación forense digital:** digital_forensics_engine, execution_trace_analyzer, error_investigation_engine, root_cause_investigation, incident_reconstruction_engine.
2. **SHR-D02 — Auditoría tecnológica y de código:** ecosystem_audit_engine, brain_audit_engine, code_forensics_analyzer, architecture_inspection_engine, skill_execution_auditor.
3. **SHR-D03 — Inteligencia crítica y razonamiento:** critical_reasoning_auditor, hypothesis_verification_engine, contradiction_detection_engine, assumption_challenger_engine, logical_fallacy_detector.
4. **SHR-D04 — Investigación adversarial (Moriarty):** adversarial_analysis_engine, failure_scenario_simulator, hidden_anomaly_detector, vulnerability_discovery_engine, conclusion_stress_tester.
5. **SHR-D05 — Evidencia, trazabilidad y documentación (Watson):** evidence_collection_engine, evidence_integrity_verifier, execution_timeline_builder, audit_trail_manager, forensic_case_documenter.
6. **SHR-D06 — Informes y seguimiento:** forensic_report_generator, severity_classification_engine, corrective_recommendation_engine, remediation_followup_engine, cross_brain_investigation_engine.

Las 30 funciones están activas v1 a través de `POST /investigar`, con un protocolo común
de tres voces. La capa v1 usa el motor de razonamiento; las comprobaciones probatorias
específicas se incorporan como herramientas de solo lectura. No se presentan como
modelos predictivos ni como peritajes legales.

## Laboratorio

- **Laboratorio forense (Sherlock):** investigación técnica, auditoría y reconstrucción.
- **Archivo de evidencias (Watson):** SQLite propio con casos, evidencias hasheadas, cronología, informes y auditoría.
- **Laboratorio adversarial (Moriarty):** objeciones, escenarios de fallo y pruebas de resistencia.

## Permisos controlados

- GET `/health` de cerebros conocidos (solo lectura).
- Lectura de logs autorizados de dr-strange, newton, einstein y sherlock-holmes; solo nombre simple del archivo, sin traversal.
- `systemctl show` de servicios autorizados, solo estado; no start/stop/restart.
- Escritura exclusivamente en el runtime propio: `/home/opc/moovex-runtime/data/sherlock-holmes/expedientes.sqlite3` y `logs/`.
- Sin acceso a claves privadas ni credenciales; sin acceso ilimitado.
- Ninguna acción de escritura sobre otros cerebros o su código.
- API enlazada a loopback; no autenticación de usuario final en v1.

## API

- `GET /`, `/health`, `/health/detalle`, `/agentes`, `/funciones`, `/poderes`, `/metrics`
- `GET /casos`, `GET /casos/{caso_id}`
- `POST /invocar` con `{nombre,args}`
- `POST /investigar` con `{objetivo,funcion,evidencia,caso_id?}`
- `POST /objetivo` alias de investigar para orquestadores

Ejemplo:

```bash
curl -sS -X POST http://127.0.0.1:5109/investigar \
  -H "Content-Type: application/json" \
  -d '{"funcion":"root_cause_investigation","objetivo":"Investigar el origen de un error","evidencia":{"error":"..."}}'
```

## Estado real

- 30 funciones activas v1, 6 departamentos, 3 agentes.
- Servicio systemd `moovex-sherlock.service` activo, hardening heredado.
- Expediente SQLite propio y cadena LLM Gemini → OpenAI → Groq.
- Pruebas en `TESTS/VALIDATION`.
- **No ejecuta acciones reales ni modifica otros sistemas.**
