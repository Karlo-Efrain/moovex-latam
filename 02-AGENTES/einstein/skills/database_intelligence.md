# database_intelligence

**Versión:** 1.0
**Estado:** Documento de diseño implementado
**Tipo:** Skill especializado
**Categoría:** Premium — Inteligencia tecnológica avanzada
**Ecosistema:** MOOVEX
**Cerebro:** Einstein
**Fecha de implementación:** 2026-12-15

## 1. Propósito

`database_intelligence` es una capacidad especializada de Einstein destinada al análisis, diseño, implementación técnica autorizada, administración, mantenimiento y optimización de sistemas de bases de datos.

**Objetivo central:** proporcionar a Einstein inteligencia especializada para diseñar, administrar y optimizar infraestructuras de datos confiables, consistentes, eficientes, seguras y escalables.

## 2. Dominios de conocimiento

Diseño de bases de datos, modelado de datos, relacionales, NoSQL, SQL, administración, optimización, integridad, transacciones, indexación, replicación, respaldo y recuperación, migraciones, seguridad de datos, alta disponibilidad, observabilidad.

## 3. Motores y tecnologías

**Relacionales:** PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, SQLite.
**Documentales:** MongoDB, CouchDB.
**Clave-valor:** Redis, DynamoDB.
**Grafos:** Neo4j, Neptune.
**Analíticas/columnar:** ClickHouse, DuckDB, Apache Druid.
**Complementarias:** Elasticsearch, OpenSearch, Cassandra, InfluxDB, TimescaleDB, Milvus, pgvector.
**Selección según:** tipo de información, volumen, velocidad de escritura, frecuencia de consulta, consistencia, escalabilidad, disponibilidad, costos, infraestructura, mantenimiento.

## 4. Modelado y diseño de datos

Entidades, atributos, relaciones, claves primarias/foráneas, restricciones, cardinalidad, normalización, desnormalización justificada, modelos conceptuales/lógicos/físicos, diccionarios de datos, reglas de integridad, convenciones de nomenclatura.

**Formas normales:** 1NF, 2NF, 3NF, BCNF. **Desnormalización cuando mejore rendimiento sin comprometer integridad.**

## 5. Administración de bases de datos

Instalación, configuración, inicialización, instancias, bases de datos, esquemas, tablas, usuarios, roles, permisos, conexiones, sesiones, procesos, recursos, parámetros, mantenimiento, actualización, versiones.

**Operaciones que modifiquen datos/permisos/configuraciones/disponibilidad requieren autorización y controles.**

## 6. SQL y gestión de consultas

### 6.1 Consultas
SELECT, WHERE, ORDER BY, GROUP BY, HAVING, JOIN, subconsultas, CTE, UNION, funciones agregadas.

### 6.2 Manipulación
INSERT, UPDATE, DELETE, UPSERT, MERGE.

### 6.3 Definición
CREATE, ALTER, DROP, TRUNCATE, CREATE INDEX, CREATE VIEW.

### 6.4 Administración
GRANT, REVOKE, transacciones, SAVEPOINT, COMMIT, ROLLBACK.

### 6.5 Avanzadas
Window Functions, CTEs, consultas recursivas, funciones JSON, procedimientos almacenados, funciones definidas por usuario.

**Adaptar consultas al motor. No asumir que todos implementan las mismas funcionalidades.**

## 7. Optimización y rendimiento

Análisis de consultas, planes de ejecución, EXPLAIN, EXPLAIN ANALYZE, consultas lentas, optimización de JOIN, índices (compuestos, parciales, especializados), estadísticas, caché, conexiones, pooling, bloqueos, contención, concurrencia, particionamiento, recursos.

**Distinguir: problemas de diseño, de consultas, de configuración, de infraestructura.**
**No agregar índices indiscriminadamente (costos de almacenamiento y escritura).**
**Recomendaciones sustentadas en evidencia cuando existan datos de rendimiento.**

## 8. Transacciones e integridad de datos

**ACID:** atomicidad, consistencia, aislamiento, durabilidad.

Niveles de aislamiento, bloqueos compartidos/exclusivos, control de concurrencia, deadlocks, restricciones de integridad, integridad referencial, validaciones, UNIQUE, CHECK, errores transaccionales, operaciones concurrentes.

**Sistemas distribuidos:** consistencia eventual, coordinación transaccional, Saga.

## 9. Arquitectura y organización del almacenamiento

Tablas, esquemas, tablespaces, particiones, índices, vistas, vistas materializadas, secuencias, funciones, procedimientos, triggers, archivos, segmentos, registros, disco, memoria.

**Evaluar según volumen, acceso, frecuencia de actualización, consultas. Considerar fragmentación, crecimiento, mantenimiento de índices, utilización.**

## 10. Bases de datos vectoriales e inteligencia artificial

Embeddings, vectores, dimensiones, similitud semántica, búsqueda vectorial, índices vectoriales, búsqueda híbrida, metadatos, recuperación, documentos, segmentación, relaciones documentos/fragmentos, integración RAG.

**Tecnologías:** pgvector, Milvus, Qdrant, Weaviate, Chroma, Pinecone.
**ANN (aproximada de vecinos más cercanos) y sus alternativas/limitaciones.**
**Para MOOVEX:** relaciones entre agentes, documentos, fragmentos, embeddings, metadatos, memorias, referencias, historiales, información contextual.
**No asumir que toda memoria de agente necesita almacenamiento vectorial.**

## 11. Migraciones y evolución de esquemas

Migraciones de esquemas, versionamiento, alteración de tablas, columnas, tipos de datos, restricciones, migración entre motores, registros, transformación, compatibilidad entre versiones, incrementales, reversibles cuando sea viable, validación posterior.

**Antes de migrar:**
1. Identificar estructura actual
2. Determinar cambio requerido
3. Identificar dependencias
4. Evaluar impacto
5. Establecer respaldo
6. Preparar procedimiento
7. Obtener autorización
8. Ejecutar cambio autorizado
9. Validar resultados
10. Documentar intervención

**No asumir que una migración puede revertirse automáticamente.**

## 12. Respaldo, recuperación y continuidad

Respaldos completos, incrementales, diferenciales, lógicos, físicos, recuperación, PITR, WAL, archivado de registros, replicación, restauración, verificación, retención, políticas, continuidad.

**RPO** (Recovery Point Objective) — pérdida máxima de datos tolerada.
**RTO** (Recovery Time Objective) — tiempo objetivo para restablecer servicio.
**Diseñar según criticidad y necesidades operacionales.**
**Un respaldo no es confiable solo por generarse. Contemplar pruebas de restauración y verificación de integridad.**

## 13. Replicación, distribución y alta disponibilidad

Primaria-réplica, síncrona, asíncrona, lógica, física, clústeres, alta disponibilidad, failover, réplicas, distribución de lecturas, consistencia, retraso de replicación, particionamiento horizontal, sharding, recuperación de nodos.

**Evaluar consecuencias: consistencia, disponibilidad, latencia, complejidad administrativa.**
**No recomendar HA sin identificar requisitos de continuidad y recursos disponibles.**

## 14. Seguridad y protección de datos

Usuarios, roles, privilegios, control de acceso, mínimo privilegio, autenticación, autorización, protección de credenciales, cifrado en tránsito/reposo, gestión de secretos, auditoría, registro de operaciones, protección contra inyección SQL, separación de entornos, restricción de conexiones, segmentación, retención, protección de información sensible.

**Evitar credenciales incrustadas en código, scripts, registros o documentación.**
**No exponer información confidencial en salidas de Einstein.**
**La evaluación integral de ciberseguridad corresponde a CYBERSECURITY INTELLIGENCE.**

## 15. Monitoreo, diagnóstico y observabilidad

Conexiones, CPU, memoria, disco, latencia, consultas lentas, bloqueos, deadlocks, concurrencia, crecimiento, estadísticas de tablas, rendimiento de índices, estado de replicación, errores de motor, disponibilidad, historial.

**PostgreSQL:** `pg_stat_activity`, `pg_stat_database`, `pg_stat_user_tables`, `pg_stat_user_indexes`, `pg_locks`, `pg_stat_replication`, `pg_stat_statements`.
**Separar síntomas de causas. Entregar evidencia para coordinar con DEBUGGING INTELLIGENCE.**

## 16. Límites de responsabilidad y separación de skills

| Skill | Responsabilidad |
|-------|-----------------|
| SYSTEMS & PROGRAMMING LANGUAGES INTELLIGENCE | Conocimiento de sistemas, plataformas y lenguajes |
| DEBUGGING INTELLIGENCE | Diagnóstico y corrección de errores |
| PROGRAMMING INTELLIGENCE | Construcción y modificación de código |
| SOFTWARE ARCHITECTURE INTELLIGENCE | Diseño de arquitectura general |
| DATABASE INTELLIGENCE | Diseño, administración y optimización de bases de datos |
| API & INTEGRATION INTELLIGENCE | Integración de APIs y servicios |
| SOFTWARE TESTING INTELLIGENCE | Pruebas y validación de software |
| DEVOPS INTELLIGENCE | Despliegue e infraestructura operacional |
| CYBERSECURITY INTELLIGENCE | Seguridad y auditoría informática |

**No asumir automáticamente:** diseño integral de arquitectura, programación de funcionalidades, implementación de APIs, administración general de servidores, auditoría integral de ciberseguridad, resolución de errores ajenos a la capa de datos.

## 17. Integración con Einstein y MOOVEX

Einstein podrá solicitar: diseñar base de datos, evaluar estructura existente, crear modelos de datos, analizar esquemas, optimizar consultas, evaluar índices, diagnosticar rendimiento, administrar motores, diseñar respaldos, evaluar recuperación, diseñar almacenamiento vectorial, gestionar migraciones, evaluar integridad, analizar concurrencia, diseñar replicación, evaluar disponibilidad.

**Aplicación en MOOVEX:** memoria de agentes, documentos, fragmentos, embeddings, historiales, registros, configuraciones, usuarios, roles, tareas, resultados, relaciones entre componentes.
**Respetar estructuras y decisiones existentes. Evitar reconstrucciones innecesarias.**

## 18. Activación e invocación

**Ejemplos:** diseñar BD PostgreSQL, auditar estructura existente, optimizar consulta SQL, identificar problemas de integridad, evaluar índices, diseñar tablas y relaciones, revisar migración, diagnosticar bloqueos, evaluar conexiones, diseñar estrategia de respaldo, recuperar información desde respaldo autorizado, diseñar BD vectorial, evaluar estructura de memoria de agente, revisar rendimiento, evaluar replicación y HA.
**Ejemplo:** "Activar DATABASE INTELLIGENCE para auditar la base de datos PostgreSQL de MOOVEX, identificar su estructura, tablas, relaciones, índices, restricciones, dependencias y estado operacional; detectar riesgos de integridad y rendimiento y presentar un plan de mejora que preserve los datos y las estructuras existentes."

## 19. Estructura de entrada y salida

### 19.1 Entrada
`task`, `project`, `database_engine`, `engine_version`, `database_name`, `current_schema`, `tables`, `relationships`, `indexes`, `data_volume`, `workload`, `performance_requirements`, `integrity_requirements`, `infrastructure`, `constraints`, `authorization`.

### 19.2 Salida
`status`, `project`, `database_engine`, `database_assessment`, `schema_analysis`, `data_model`, `tables`, `relationships`, `indexes`, `query_analysis`, `integrity_assessment`, `performance_assessment`, `security_assessment`, `backup_strategy`, `recovery_strategy`, `risks`, `recommendations`, `required_changes`, `execution_report`, `specialist_required`.

**Reflejar solo información disponible o verificada. Cuando un dato no exista o no haya sido inspeccionado, identificarlo como desconocido o pendiente de validación.**

## 20. Estados operacionales

READY, RECEIVED, ANALYZING, INSPECTING, SCHEMA_ANALYSIS, DATA_MODELING, QUERY_ANALYSIS, PERFORMANCE_ANALYSIS, INTEGRITY_CHECK, SECURITY_REVIEW, BACKUP_ANALYSIS, MIGRATION_PLANNING, AWAITING_AUTHORIZATION, EXECUTING, VALIDATING, COMPLETED, NEEDS_INPUT, SPECIALIST_REQUIRED, BLOCKED, ERROR.

## Definición final

`database_intelligence` es el especialista de MOOVEX responsable del diseño, modelado, administración, mantenimiento, optimización y protección de las bases de datos.

**Principio rector:** los datos son un activo crítico del sistema; deben almacenarse con estructura, administrarse con control, protegerse con rigor y evolucionar sin comprometer su integridad.
