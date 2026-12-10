cat > /home/opc/moovex-latam-v3/00NACION-Z/08-ARQUITECTURA_MOOVNET/mcp_evaluacion_futura.md <<'MDEOF'
# MCP (Model Context Protocol) — Evaluación futura

Fecha: 2026-11-13
Estado: No implementado. Documentado para evaluar en el futuro.
Decisión: Postergar hasta que los 4 agentes + NEXUS estén construidos.

---

## 1. Qué es MCP

MCP (Model Context Protocol) es un protocolo abierto, creado por Anthropic, que estandariza cómo las aplicaciones de IA (LLMs) se conectan a herramientas, datos y prompts externos.

Arquitectura Host -> Client -> Server:

| Rol | Qué es |
|---|---|
| Host | La app de IA que coordina (ej. O.R.B.I.E., MOOVNET) |
| Client | El conector dentro del host que habla con un server MCP |
| Server | El servicio que expone herramientas/datos (ej. PostgreSQL, filesystem) |

Primitivos de MCP:

| Primitivo | Qué hace |
|---|---|
| Tools | Funciones que el LLM puede ejecutar |
| Resources | Datos de solo lectura adjuntos al contexto |
| Prompts | Plantillas de prompts reutilizables |

## 2. Cómo encajaría en MOOVEX LATAM v3

### 2.1 O.R.B.I.E. como Host

O.R.B.I.E. se conecta a servidores MCP externos:

- MCP Server PostgreSQL -> consultar chunks, jobs, eventos.
- MCP Server Filesystem -> leer uploads, escribir reports.
- MCP Server DeepSeek -> como tool opcional.

Ventaja: O.R.B.I.E. deja de tener código hardcodeado por integración. Solo conecta el MCP server.

### 2.2 O.R.B.I.E. como Server

O.R.B.I.E. expone sus skills (verify_book, code_analyzer, etc.) como tools MCP para que MOOVNET y otros agentes las consuman.

Ventaja: comunicación estandarizada (JSON-RPC 2.0) en lugar de HTTP custom.

### 2.3 MCP Gateway (futuro)

Capa centralizada en 30-INTEGRACIONES/mcp/ para:
- Auth (un solo token para todos los servers).
- Rate limiting.
- Audit log de herramientas usadas.

## 3. Por qué NO se implementa ahora

| Razón | Detalle |
|---|---|
| No está en el Roadmap | El Roadmap dice MOOVNET + 4 agentes + 7 divisiones. MCP no aparece. |
| O.R.B.I.E. no está completo | Le faltan 3 skills de código, handoff, docs, tests. |
| Complejidad extra | MCP añade: servidores MCP, clientes, discovery, auth, JSON-RPC 2.0. |
| Ya funciona sin MCP | El flujo end-to-end está verificado. MCP no resuelve un problema actual. |

## 4. Cuándo considerarlo

Después de que los 4 agentes + NEXUS estén construidos y funcionando.

Ahí sí:
- Los agentes necesitan comunicarse entre sí -> MCP estandariza eso.
- O.R.B.I.E. necesita consultar PostgreSQL y filesystem -> MCP servers ya hechos.
- Herramientas externas (email, Telegram) se conectan a los agentes -> MCP.

## 5. Carpetas a crear cuando se implemente

02-AGENTES/orbie/mcp/
- client/       -> conector MCP dentro de O.R.B.I.E.
- server/       -> O.R.B.I.E. como servidor MCP (expone skills)
- servers/      -> servidores MCP externos que O.R.B.I.E. consume
- tools/        -> herramientas expuestas vía MCP

30-INTEGRACIONES/mcp/
- gateway/      -> auth, rate limiting, audit centralizado
- servers/      -> configuración de servidores MCP

## 6. Diferencias con Function Calling (lo que ya usamos)

| Aspecto | Function Calling | MCP |
|---|---|---|
| Portabilidad | Cada app define tools en cada request | Escribes un server MCP una vez |
| Descubrimiento | Tú decides qué tools inyectar | El cliente pregunta tools/list |
| Alcance | Solo funciones | Tools + Resources + Prompts |
| Escalabilidad | 50+ tools = prompt gigante | Discovery dinámico |

MCP no reemplaza a Function Calling. Lo estandariza. O.R.B.I.E. sigue usando DeepSeek (que hace tool calling internamente), pero MCP es la capa de descubrimiento y conexión.

## 7. Referencias

- MCP oficial: https://modelcontextprotocol.io
- SDK Python: pip install mcp
- SDK TypeScript: npm install @modelcontextprotocol/sdk
- Especificación: https://spec.modelcontextprotocol.io

## 8. Decisión

Postergar. No implementar hasta que:
1. O.R.B.I.E. esté completo (4 skills, handoff, docs, tests).
2. A.R.I.E.H., S.A.S.H.A., N.E.O.H., NEXUS estén construidos.
3. Las 7 divisiones estén construidas.
4. El flujo completo esté verificado con curl.

Entonces: evaluar MCP para comunicación entre agentes y herramientas externas.

---

Fin del documento. MCP es una tecnología prometedora, pero no es urgente para MOOVEX LATAM v3 en este momento.
