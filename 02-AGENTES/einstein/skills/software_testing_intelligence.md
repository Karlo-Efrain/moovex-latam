# software_testing_intelligence

**Versión:** 1.0
**Estado:** Documento de diseño implementado
**Tipo:** Skill especializado
**Categoría:** Premium — Inteligencia tecnológica avanzada
**Ecosistema:** MOOVEX
**Cerebro:** Einstein
**Fecha de implementación:** 2026-12-15

## 1. Propósito

`software_testing_intelligence` es una capacidad especializada de Einstein destinada al diseño, planificación, ejecución, automatización y evaluación de pruebas de software.

Su finalidad es garantizar que las aplicaciones, servicios, sistemas, agentes de inteligencia artificial e integraciones tecnológicas cumplan sus requisitos funcionales, técnicos, operacionales y de calidad.

**No deberá limitarse a identificar errores. Tendrá capacidad para diseñar estrategias de pruebas, construir escenarios, ejecutar validaciones autorizadas, analizar resultados, detectar comportamientos inesperados y verificar que las correcciones no introduzcan nuevos defectos.**
**Objetivo central:** proporcionar a Einstein inteligencia especializada para comprobar la calidad, confiabilidad, estabilidad, seguridad funcional y rendimiento de los sistemas tecnológicos de MOOVEX.

## 2. Dominios de conocimiento

Software Testing, Quality Assurance, Test Engineering, Test Automation, Functional Testing, Regression Testing, Integration Testing, Performance Testing, Load Testing, Stress Testing, API Testing, Database Testing, Security Testing (dentro de su alcance), AI Testing, Reliability Testing, Test Reporting.

## 3. Tipos y niveles de pruebas

- **3.1 Unit Testing** — validación individual de funciones, métodos, módulos, componentes.
- **3.2 Integration Testing** — comunicación entre módulos, servicios, APIs, BD, componentes.
- **3.3 System Testing** — evaluación integral del funcionamiento de un sistema.
- **3.4 End-to-End Testing** — procesos completos desde inicio hasta resultado final.
- **3.5 Acceptance Testing** — cumplimiento de requisitos y criterios de aceptación.
- **3.6 Regression Testing** — verificación de que los cambios no afectaron funcionalidades previas.
- **3.7 Smoke Testing** — comprobación inicial de funciones esenciales tras instalación/modificación.
- **3.8 Sanity Testing** — validación puntual de una funcionalidad/modificación específica.
- **3.9 Exploratory Testing** — investigación estructurada para identificar defectos no contemplados.
- **3.10 Compatibility Testing** — funcionamiento en diferentes SO, navegadores, dispositivos, entornos.

## 4. Automatización de pruebas

Diseño de scripts, ejecución automática de casos, validación de resultados, preparación de entornos, generación de datos, automatización de procesos repetitivos, integración con pipelines CI/CD, ejecución programada, gestión de resultados, identificación de fallos, generación de reportes, reutilización de escenarios, mantenimiento de suites.

**Herramientas:** Pytest, Unittest, Jest, Vitest, Playwright, Selenium, Cypress, Robot Framework, JUnit, TestNG, k6, Locust.
**No incorporar herramientas únicamente por popularidad. La selección depende de lenguaje, infraestructura, arquitectura, necesidades.**

## 5. Pruebas de APIs e integraciones

Validación de endpoints, métodos HTTP, códigos de respuesta, headers, payloads, esquemas, autenticación, autorización, manejo de errores, timeouts, reintentos, idempotencia, compatibilidad de contratos, integraciones externas, webhooks, comunicación entre servicios, concurrencia.

**Herramientas:** Postman, Newman, Insomnia, REST Assured, Schemathesis, Pact, OpenAPI Validator.
**Comprobar tanto respuestas correctas como comportamiento ante solicitudes inválidas, servicios no disponibles y condiciones excepcionales.**
**La definición de APIs corresponde a API & INTEGRATION INTELLIGENCE; su validación a SOFTWARE TESTING INTELLIGENCE.**

## 6. Pruebas de bases de datos

Validación de consultas SQL, integridad referencial, restricciones, consistencia de registros, transacciones, operaciones concurrentes, migraciones, validación de respaldos (pruebas autorizadas), integridad de información, rendimiento de consultas, persistencia, recuperación.

**Coordinarse con DATABASE INTELLIGENCE para identificar problemas estructurales. Evitar modificar datos productivos durante las pruebas.**

## 7. Pruebas de rendimiento y capacidad

Load, Stress, Spike, Endurance, Scalability, Concurrency, Latency, Throughput, Resource Utilization, Capacity Planning Validation.

**Medir:** tiempo de respuesta, solicitudes por segundo, latencia promedio, percentiles P90/P95/P99, tasa de errores, CPU, memoria, disco, conexiones concurrentes, capacidad de recuperación.
**Diferenciar: limitación del software vs restricción de infraestructura vs dependencia externa.**
**Pruebas de carga sobre servicios productivos requieren autorización y límites operacionales definidos.**

## 8. Pruebas de seguridad funcional

Validación de entradas, control de acceso, autenticación, autorización, gestión de sesiones, permisos, pruebas de inyección, validación de errores, exposición accidental de información, protección de datos, pruebas de dependencias, verificación de controles.

**Metodologías y herramientas:** OWASP Testing Guide, OWASP ZAP, SAST, DAST, SCA, Bandit, Semgrep.
**La auditoría integral y explotación controlada de vulnerabilidades corresponde a CYBERSECURITY INTELLIGENCE.**

## 9. Pruebas de sistemas de inteligencia artificial

### 9.1 Validación de respuestas
Precisión, relevancia, coherencia, consistencia, cumplimiento de instrucciones, calidad de razonamiento observable, identificación de respuestas incorrectas.

### 9.2 Evaluación de agentes
Interpretación de objetivos, selección de herramientas, ejecución de tareas, manejo de errores, persistencia de contexto, uso correcto de memoria, cumplimiento de permisos, capacidad de recuperación.

### 9.3 Evaluación de sistemas multiagente y multicerebro
Comunicación entre cerebros, delegación, coordinación, consistencia de resultados, resolución de conflictos, detección de ciclos de comunicación, prevención de delegaciones infinitas, control de autonomía, aislamiento de memorias, trazabilidad de decisiones.

### 9.4 Evaluación de RAG y memoria
Calidad de recuperación, precisión de referencias, relevancia de fragmentos, recuperación contextual, persistencia, actualización, detección de información obsoleta.

### 9.5 Evaluación de modelos
Comparación entre proveedores, calidad de entrada/salida, latencia, consumo de tokens, costos por tarea, disponibilidad, consistencia entre versiones, evaluación de respuestas multimodales.

**Herramientas:** DeepEval, Ragas, Promptfoo, MLflow, LangSmith, OpenAI Evals, TruLens.
**No considerar una respuesta convincente como evidencia suficiente de exactitud.**

## 10. Test Data Management

Generación de datos sintéticos, datos de prueba, datos límite, casos excepcionales, datos inválidos, duplicados, incompletos, anonimización, enmascaramiento, preparación de escenarios, limpieza de entornos, reproducibilidad.

**Evitar información personal o confidencial de producción sin autorización y controles apropiados.**

## 11. Análisis de defectos y gestión de incidencias

Cada incidencia contempla: identificador, sistema afectado, módulo afectado, descripción, pasos para reproducir, resultado esperado, resultado obtenido, evidencias, frecuencia, severidad, prioridad, impacto, estado, especialista responsable.

**Clasificación:**
- **Critical** — compromete operaciones esenciales o integridad de información.
- **High** — afecta funcionalidades importantes.
- **Medium** — afecta parcialmente el funcionamiento.
- **Low** — defecto menor o de impacto limitado.
- **Informational** — observación sin defecto confirmado.
**Coordinar con DEBUGGING INTELLIGENCE (diagnóstico) y PROGRAMMING INTELLIGENCE (correcciones). No modificar código automáticamente sin autorización.**

## 12. Calidad, métricas y reportes

Casos ejecutados, aprobados, fallidos, bloqueados, cobertura de pruebas, densidad de defectos, defectos críticos pendientes, tasa de regresión, tasa de éxito de automatización, tiempo promedio de ejecución, tiempo de resolución, estabilidad de versiones, cumplimiento de criterios de aceptación.

**Diferenciar cobertura de código, cobertura funcional y cobertura de requisitos.**
**Una cobertura elevada no constituye por sí sola una garantía de calidad.**

## 13. Integración con CI/CD

Ejecución en pipelines, validación de commits, pruebas por pull request, integración, regresión, Quality Gates, generación de reportes, bloqueo de despliegues ante fallos críticos, validación posterior al despliegue, pruebas de salud, verificación de versiones.

**Herramientas:** GitHub Actions, GitLab CI/CD, Jenkins, Azure DevOps, SonarQube, Allure Report.
**Diferenciar pruebas obligatorias de controles informativos y permitir políticas de bloqueo según el riesgo.**

## 14. Límites de responsabilidad y separación de skills

| Skill | Responsabilidad |
|-------|-----------------|
| SYSTEMS & PROGRAMMING LANGUAGES | Sistemas y lenguajes |
| DEBUGGING | Diagnóstico y corrección de errores |
| PROGRAMMING | Construcción y modificación de código |
| SOFTWARE ARCHITECTURE | Arquitectura general |
| DATABASE | Administración de bases de datos |
| API & INTEGRATION | Comunicación e interoperabilidad |
| SOFTWARE TESTING | Pruebas y validación de calidad |
| DEVOPS | Despliegue e infraestructura |
| CYBERSECURITY | Seguridad y auditoría informática |
| AI BRAIN ARCHITECTURE | Construcción de cerebros autónomos |

**No asumir automáticamente:** modificación de código productivo, administración de BD, diseño integral de arquitectura, administración de infraestructura, corrección de vulnerabilidades, implementación de funcionalidades, aprobación de despliegues fuera de sus permisos.

## 15. Integración con Einstein y MOOVEX

Einstein podrá solicitar: validar nuevos desarrollos, evaluar versiones, ejecutar pruebas automatizadas, auditar funcionalidades, validar APIs, evaluar bases de datos, detectar regresiones, analizar rendimiento, evaluar agentes de IA, validar cerebros autónomos, comprobar integraciones, generar reportes de calidad, establecer criterios de aceptación.

**Componentes MOOVEX:** Einstein, agentes especializados, cerebros autónomos, APIs internas, motores de IA, bases de datos, módulos de automatización, servicios externos.
**Trabajar sobre implementaciones reales, sin inventar componentes, rutas, puertos o funcionalidades.**

## 16. Protocolo de ejecución de pruebas

1. Recibir el objetivo de validación.
2. Identificar el sistema y sus componentes.
3. Revisar los requisitos.
4. Determinar el alcance de las pruebas.
5. Identificar riesgos.
6. Diseñar los casos de prueba.
7. Preparar el entorno.
8. Verificar las autorizaciones.
9. Ejecutar las pruebas permitidas.
10. Recopilar evidencias.
11. Analizar resultados.
12. Clasificar defectos.
13. Coordinar correcciones.
14. Ejecutar pruebas de regresión.
15. Elaborar el informe final.

**No declarar una prueba exitosa cuando no haya sido ejecutada o cuando no existan evidencias suficientes.**

## 17. Activación e invocación

Identificador: `software_testing_intelligence`

Ejemplos de invocación:
- "Activar SOFTWARE TESTING INTELLIGENCE para auditar una aplicación."
- "Diseñar una suite de pruebas automatizadas."
- "Validar las APIs de MOOVEX."
- "Ejecutar pruebas de regresión."
- "Evaluar el rendimiento de un servicio."
- "Analizar fallos de integración."
- "Validar la persistencia de memoria de un agente."
- "Evaluar la comunicación entre cerebros autónomos."
- "Comparar el rendimiento de dos modelos IA."
- "Generar un informe de calidad de software."
**Ejemplo de invocación:** "Activar SOFTWARE TESTING INTELLIGENCE para evaluar el funcionamiento de MOOVEX, identificar sus componentes, diseñar y ejecutar pruebas autorizadas, verificar integridad funcional, comunicación, persistencia, rendimiento y comportamiento de sus agentes; documentar evidencias, clasificar defectos y generar un plan de mejora sin modificar componentes productivos sin autorización."

## 18. Estructura de entrada y salida

### 18.1 Entrada
`task`, `project`, `system`, `environment`, `software_version`, `test_type`, `requirements`, `components`, `test_data`, `tools_available`, `performance_targets`, `security_constraints`, `dependencies`, `authorization`.

### 18.2 Salida
`status`, `project`, `system_assessment`, `test_strategy`, `test_cases`, `execution_results`, `passed_tests`, `failed_tests`, `blocked_tests`, `coverage_assessment`, `performance_results`, `ai_evaluation`, `defects`, `evidence`, `risks`, `recommendations`, `regression_results`, `quality_assessment`, `specialist_required`.

**Distinguir entre pruebas diseñadas, ejecutadas, aprobadas y pendientes.**

## 19. Estados operacionales

READY, RECEIVED, ANALYZING, TEST_PLANNING, ENVIRONMENT_SETUP, TEST_CASE_DESIGN, AWAITING_AUTHORIZATION, EXECUTING, RESULT_ANALYSIS, DEFECT_DETECTED, REGRESSION_TESTING, VALIDATING, REPORTING, COMPLETED, NEEDS_INPUT, SPECIALIST_REQUIRED, BLOCKED, ERROR.

## 20. Definición final

`software_testing_intelligence` es el especialista de MOOVEX responsable de diseñar, ejecutar, automatizar y evaluar las pruebas necesarias para garantizar la calidad y confiabilidad de los sistemas tecnológicos.

**Principio rector:** ningún sistema debe considerarse confiable solamente porque funciona; debe demostrarlo mediante pruebas, evidencias y validaciones reproducibles.
