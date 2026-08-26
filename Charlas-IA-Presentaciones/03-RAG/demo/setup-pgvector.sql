-- ============================================================
-- RAG Demo — Setup de base de datos vectorial
-- Ejecutar en: pgvectordb (host), DB: vector, user: vector
-- ============================================================

CREATE EXTENSION IF NOT EXISTS vector;

-- Tabla principal: un registro por chunk de documento
CREATE TABLE IF NOT EXISTS rag_documents (
    id          SERIAL PRIMARY KEY,
    content     TEXT        NOT NULL,
    embedding   vector(512) NOT NULL,  -- distiluse-base-multilingual-cased-v2 = 512 dims
    source      TEXT,
    chunk_index INTEGER,
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

-- Índice HNSW para búsqueda coseno eficiente
CREATE INDEX IF NOT EXISTS idx_rag_embedding_cosine
    ON rag_documents USING hnsw (embedding vector_cosine_ops);

-- ============================================================
-- Vista de inspección (útil en la demo para mostrar la BD)
-- Muestra el contenido SIN el vector completo (más legible)
-- ============================================================
CREATE OR REPLACE VIEW rag_documents_preview AS
SELECT
    id,
    source,
    chunk_index,
    LEFT(content, 120) || '...'                              AS content_preview,
    array_length(embedding::real[], 1)                        AS dims,
    ARRAY(SELECT unnest(embedding::real[]) LIMIT 6)::text     AS embedding_muestra,
    created_at
FROM rag_documents
ORDER BY source, chunk_index;

-- ============================================================
-- Consulta de similitud coseno — plantilla para Flujo B
-- (referencia, no ejecutar directamente)
-- ============================================================
-- SELECT id, source, chunk_index,
--        LEFT(content, 200)                                    AS content_preview,
--        ROUND((1 - (embedding <=> '[...]'::vector))::numeric, 4) AS similitud
-- FROM rag_documents
-- ORDER BY embedding <=> '[...]'::vector
-- LIMIT 5;
