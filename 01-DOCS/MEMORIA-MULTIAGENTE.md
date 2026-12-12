# Memoria multiagente MOOVEX

## Arquitectura real (verificada 2026-12-12)

### DB: moovex_memory (pgvector)
- mem_orbie.memories   -> memoria aislada de ORBIE (1 registro)
- mem_neoh.memories    -> memoria aislada de NEOH (2 registros)
- mem_sasha.memories   -> memoria aislada de SASHA (10 registros)
- mem_arieh.memories   -> memoria aislada de ARIEH (4 registros)
- mem_moovnet.memories -> reservado para el bus (vacio)
- mem_shared.memories  -> reservado para memoria compartida (vacio)

### DB: moovex (documentos)
- public.documents/chunks/chunk_embeddings -> documentos compartidos (SASHA/ARIEH)

### Codigo
- PoderEmbeddings(agent_id) -> INSERT/SELECT en {schema}.memories
- MOOVEX_MEMORY_DB_URL -> /etc/moovex-{agente}.env -> apunta a moovex_memory
- Cada agente tiene su propio schema. NO comparten memoria por defecto.

## Diferencias entre agentes
- ORBIE y NEOH: usan PoderEmbeddings("orbie")/("neoh") -> schema propio
- SASHA y ARIEH: usan SQL directo a public.documents/chunks en DB moovex
- SASHA/ARIEH tienen DOS memorias: schema propio + public

## Operaciones
- Guardar: PoderEmbeddings.remember(texto, metadata)
- Consultar: PoderEmbeddings.recall(query, limit, threshold)
- Test: curl a POST /task con payload.params.accion = guardar|consultar

## Deuda
- mem_moovnet y mem_shared vacios (reservados)
- SASHA/ARIEH con doble memoria (schema + public)
- Sin unificacion: los 4 NO comparten memoria entre si
