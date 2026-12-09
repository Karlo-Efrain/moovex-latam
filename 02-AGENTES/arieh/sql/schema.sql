-- MOOVEX LATAM v3 — Esquema de memoria vectorial (pgvector)
-- Reconstruye: documents, chunks, chunk_embeddings + índice HNSW
-- Requiere: PostgreSQL 16 + pgvector 0.6.2+
-- Idempotente: se puede ejecutar múltiples veces sin error.

BEGIN;

-- 1) Extensión pgvector
CREATE EXTENSION IF NOT EXISTS vector;

-- 2) documents
CREATE TABLE IF NOT EXISTS public.documents (
    id uuid PRIMARY KEY,
    file_id text NOT NULL UNIQUE,
    filename text NOT NULL,
    mime text,
    size_bytes bigint,
    sha256 text,
    pages integer,
    uploaded_at timestamptz DEFAULT now(),
    metadata jsonb
);

-- 3) chunks
CREATE TABLE IF NOT EXISTS public.chunks (
    id uuid PRIMARY KEY,
    document_id uuid REFERENCES public.documents(id) ON DELETE CASCADE,
    chunk_index integer NOT NULL,
    content text NOT NULL,
    pages text,
    token_count integer,
    created_at timestamptz DEFAULT now()
);

-- 4) chunk_embeddings (768 dims para nomic-embed-text)
CREATE TABLE IF NOT EXISTS public.chunk_embeddings (
    chunk_id uuid PRIMARY KEY REFERENCES public.chunks(id) ON DELETE CASCADE,
    embedding vector(768),
    model text NOT NULL,
    created_at timestamptz DEFAULT now()
);

-- 5) Índice HNSW para búsqueda cosine
CREATE INDEX IF NOT EXISTS idx_chunk_embeddings_hnsw
    ON public.chunk_embeddings
    USING hnsw (embedding vector_cosine_ops);

COMMIT;
