"""Chunking por tokens (aproximado: 1 token ≈ 4 chars)."""
CHARS_PER_TOKEN = 4

def chunk(text: str, tokens_per_chunk: int = 50000) -> list[dict]:
    chunk_chars = tokens_per_chunk * CHARS_PER_TOKEN
    chunks = []
    for i in range(0, len(text), chunk_chars):
        content = text[i:i + chunk_chars]
        idx = i // chunk_chars
        chunks.append({
            "index": idx,
            "content": content,
            "desc": f"tokens {idx * tokens_per_chunk + 1}-{(idx + 1) * tokens_per_chunk}",
            "tokens": len(content) // CHARS_PER_TOKEN,
        })
    return chunks
