"""Chunking por páginas (aproximado: 1 página ≈ 500 palabras ≈ 3000 chars)."""
CHARS_PER_PAGE = 3000

def chunk(text: str, pages_per_chunk: int = 50) -> list[dict]:
    chunk_chars = pages_per_chunk * CHARS_PER_PAGE
    chunks = []
    for i in range(0, len(text), chunk_chars):
        content = text[i:i + chunk_chars]
        idx = i // chunk_chars
        pages_start = idx * pages_per_chunk + 1
        pages_end = (idx + 1) * pages_per_chunk
        chunks.append({
            "index": idx,
            "content": content,
            "desc": f"pages {pages_start}-{pages_end}",
            "tokens": len(content) // 4,
        })
    return chunks
