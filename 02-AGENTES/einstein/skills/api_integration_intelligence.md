# api_integration_intelligence

**Versión:** 1.0
**Estado:** Documento de diseño implementado
**Tipo:** Skill especializado
**Categoría:** Premium — Inteligencia tecnológica avanzada
**Ecosistema:** MOOVEX
**Cerebro:** Einstein
**Fecha de implementación:** 2026-12-15

## 1. Propósito

`api_integration_intelligence` es una capacidad especializada de Einstein destinada al diseño, implementación autorizada, administración, evaluación y mantenimiento de interfaces de programación e integraciones tecnológicas.

Su finalidad es permitir que los diferentes componentes de una solución tecnológica puedan comunicarse, intercambiar información, consumir funcionalidades y colaborar mediante mecanismos estandarizados y controlados.

**Objetivo central:** proporcionar a Einstein inteligencia especializada para conectar aplicaciones, servicios, agentes y plataformas, garantizando intercambios de información confiables, seguros, eficientes y trazables.

## 2. Dominios de conocimiento

API Engineering, API Management, REST APIs, GraphQL, gRPC, WebSockets, Webhooks, integración de sistemas, middleware, mensajería, autenticación, autorización, serialización, interoperabilidad, observabilidad, gestión de errores.

## 3. Arquitecturas y estilos de integración

**3.1 REST** — servicios basados en recursos y métodos HTTP.
**3.2 GraphQL** — esquemas y consultas flexibles.
**3.3 RPC** — invocación remota de procedimientos.
**3.4 gRPC** — contratos RPC de alto rendimiento.
**3.5 Eventos** — publicación y consumo de eventos.
**3.6 Mensajería** — colas y sistemas de mensajería.
**3.7 Webhooks** — notificaciones automáticas.
**3.8 Archivos** — archivos estructurados, transferencias, procesos programados.
**3.9 Híbrida** — combinación de mecanismos.
**Evaluar:** complejidad, latencia, volumen, frecuencia, seguridad, disponibilidad, escalabilidad, compatibilidad, costos, mantenimiento.
**No asumir que todas las integraciones necesitan REST ni comunicación en tiempo real.**

## 4. Diseño y desarrollo de APIs

Endpoints, recursos, métodos HTTP, parámetros, headers, bodies, códigos de estado, validación, contratos, nomenclatura, paginación, filtrado, ordenamiento, versionamiento, errores, documentación.

**Métodos HTTP:** GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS.
**Cada API: finalidad identificable, responsabilidades delimitadas, contratos documentados.**

## 5. Protocolos y tecnologías de comunicación

| Tecnología | Especialización |
|------------|-----------------|
| HTTP | Comunicación cliente-servidor |
| HTTPS | HTTP protegido con TLS |
| HTTP/2 | HTTP multiplexado |
| HTTP/3 | HTTP sobre QUIC |
| WebSocket | Comunicación bidireccional persistente |
| TCP | Transporte confiable |
| UDP | Transporte de datagramas |
| TLS | Protección criptográfica |
| MQTT | Mensajería ligera |
| AMQP | Mensajería entre aplicaciones |
| gRPC | Comunicación remota entre servicios |
| DNS | Resolución de nombres |
| SFTP | Transferencia segura de archivos |

**Seleccionar según necesidades funcionales, operacionales y de seguridad. Identificar incompatibilidades y proponer adaptación.**

## 6. Autenticación y autorización de integraciones

API Keys, OAuth 2.0, OpenID Connect, JWT, Bearer Tokens, Client Credentials, certificados, mTLS, sesiones, expiración, rotación de secretos, permisos, scopes, roles, restricción de acceso.

**Diferenciar autenticación de autorización.**
**No almacenar credenciales en código fuente, documentación pública, registros o respuestas.**
**La evaluación integral de vulnerabilidades corresponde a CYBERSECURITY INTELLIGENCE.**

## 7. Integración entre agentes de inteligencia artificial

Comunicación entre agentes, contratos de mensajes, envío de tareas, recepción de resultados, delegación, identificación de agentes, solicitudes, respuestas, correlación, conversaciones, contexto, sync/async, errores, validación, trazabilidad, permisos.

**Modelos:** directa, intermediario, eventos, orquestador, híbrida.
**Para MOOVEX:** relación entre Einstein, agentes especializados, servicios y herramientas.
**No inventar protocolos, endpoints, estructuras de mensajes ni capacidades no verificadas.**

## 8. Integración con servicios y plataformas externas

APIs de terceros, SaaS, plataformas empresariales, servicios financieros, servicios de datos, proveedores IA, almacenamiento, autenticación, notificaciones, productividad, automatización, cloud.

**Evaluar:** documentación, auth, límites de consumo, cuotas, tarifas, disponibilidad, restricciones, versiones, compatibilidad, condiciones de uso, dependencias.
**Identificar cuándo requiere suscripción, credencial, autorización o configuración adicional.**
**No afirmar que una integración funciona sin evidencia de ejecución o validación.**

## 9. Mensajería, colas y eventos

Message Queues, Message Brokers, Event Brokers, publicación, suscripción, productores, consumidores, colas, confirmaciones, reintentos, Dead Letter Queues, ordenamiento, idempotencia, entrega, procesamiento asíncrono, eventos de dominio, eventos de integración.

**Tecnologías:** RabbitMQ, Apache Kafka, Redis Streams, NATS, MQTT, Amazon SQS, Google Pub/Sub.
**Modelos de entrega:** at-most-once, at-least-once, exactly-once (cuando el sistema y alcance lo permitan).
**No presentar exactly-once como garantía universal de sistemas distribuidos.**
**Diseñar para evitar duplicaciones, controlar reintentos, gestionar mensajes fallidos.**

## 10. Webhooks y automatización de comunicaciones

Registro de endpoints, suscripciones, eventos, payloads, firmas digitales, validación de origen, reintentos, timeouts, confirmaciones, idempotencia, control de duplicados, registro de entregas, gestión de fallos, seguridad de endpoints.

**Verificar autenticidad de notificaciones. Evitar eventos no autorizados.**
**Diferenciar webhook de consulta directa a API.**

## 11. Transformación y normalización de información

JSON, XML, YAML, CSV, Protocol Buffers, serialización, deserialización, validación de esquemas, mapeo de campos, conversión de tipos, normalización, enriquecimiento, transformación de payloads, compatibilidad, versiones.

**Esquemas y herramientas:** JSON Schema, OpenAPI, Protocol Buffers, Avro, AsyncAPI.
**No modificar silenciosamente campos, unidades, identificadores o estructuras que afecten a consumidores.**

## 12. Gestión de errores y resiliencia de integraciones

Timeouts, reintentos, backoff exponencial, Circuit Breaker, rate limiting, concurrencia, idempotencia, validación de respuestas, excepciones, errores de auth/authz, conexión, proveedor, degradación controlada, recuperación.

**Diferenciar errores temporales y permanentes.**
**Evitar reintentos ilimitados o estrategias que generen duplicación.**
**Cuando una integración falle, identificar:**
1. Sistema de origen
2. Sistema de destino
3. Operación solicitada
4. Identificador de correlación
5. Condición del error
6. Evidencia disponible
7. Impacto
8. Alternativa de recuperación

**Coordinar con DEBUGGING INTELLIGENCE o PROGRAMMING INTELLIGENCE cuando corresponda.**

## 13. Versionamiento y ciclo de vida de APIs

Versionamiento de APIs, contratos, compatibilidad backward/forward, deprecación, retirada de endpoints, cambios de esquemas, consumidores, documentación, control de versiones, migraciones, políticas de actualización.

**Documentar cada modificación:** versión anterior, versión propuesta, cambios, compatibilidad, consumidores afectados, plan de transición, fecha de deprecación.
**No eliminar ni modificar contratos existentes sin evaluar dependencias y obtener autorización.**

## 14. Gestión, documentación y gobernanza de APIs

Catálogo de APIs, registro de endpoints, documentación técnica, contratos, esquemas, políticas de acceso, límites de consumo, versiones, propietarios, dependencias, estado operacional, registro de cambios, ciclo de vida, gestión de consumidores.

**Herramientas:** OpenAPI Specification, Swagger, Swagger UI, Postman, Insomnia, Stoplight, AsyncAPI, Kong, Apigee, Tyk.
**Documentación: qué hace cada API, cómo se consume, requisitos, limitaciones.**

## 15. Monitoreo, observabilidad y trazabilidad

Logs, métricas, trazas distribuidas, identificadores de correlación, latencia, tasa de errores, disponibilidad, volumen de solicitudes, consumo.

## Definición final

`api_integration_intelligence` es el especialista de MOOVEX responsable del diseño, implementación, administración, evaluación y mantenimiento de APIs e integraciones tecnológicas.

**Principio rector:** conectar sistemas con contratos claros, comunicación confiable y trazabilidad completa.
