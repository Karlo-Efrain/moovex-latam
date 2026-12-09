"""Poder de memoria semantica con pgvector. Un schema por agente."""
import os
import json
import psycopg2
from pgvector.psycopg2 import register_vector
from .embeddings_client import embed_text

class PoderEmbeddings:
    def __init__(self, agent_id: str, db_url: str = None):
        self.agent_id = agent_id
        self.schema = "mem_" + agent_id
        self.db_url = db_url or os.environ.get("MOOVEX_MEMORY_DB_URL", "")
        if not self.db_url:
            raise RuntimeError("MOOVEX_MEMORY_DB_URL no configurada")
        valid = {"orbie", "arieh", "sasha", "neoh", "moovnet", "shared"}
        if agent_id not in valid:
            raise ValueError("agent_id debe ser uno de: " + str(valid))

    def _conn(self):
        conn = psycopg2.connect(self.db_url)
        register_vector(conn)
        return conn

    def remember(self, content: str, metadata: dict = None) -> int:
        vec = embed_text(content)
        meta_json = json.dumps(metadata or {})
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO " + self.schema + ".memories "
                    "(agent_id, content, embedding, metadata) "
                    "VALUES (%s, %s, %s::vector, %s::jsonb) RETURNING id",
                    (self.agent_id, content, vec, meta_json),
                )
                return cur.fetchone()[0]

    def recall(self, query: str, limit: int = 5, threshold: float = 0.5) -> list:
        qvec = embed_text(query)
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT content, metadata, 1 - (embedding <=> %s::vector) AS score "
                    "FROM " + self.schema + ".memories "
                    "WHERE 1 - (embedding <=> %s::vector) > %s "
                    "ORDER BY embedding <=> %s::vector LIMIT %s",
                    (qvec, qvec, threshold, qvec, limit),
                )
                return [
                    {"content": r[0], "metadata": r[1], "score": round(float(r[2]), 4)}
                    for r in cur.fetchall()
                ]
