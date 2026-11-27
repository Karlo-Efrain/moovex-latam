"""Router de chunking: dado un texto, lo trocea según la estrategia."""
from .by_pages import chunk as chunk_by_pages
from .by_tokens import chunk as chunk_by_tokens
from .by_chapter import chunk as chunk_by_chapter

STRATEGIES = {
    "by_pages": chunk_by_pages,
    "by_tokens": chunk_by_tokens,
    "by_chapter": chunk_by_chapter,
}

def chunk(text: str, strategy: str = "by_pages", **kwargs) -> list[dict]:
    """Trocea un texto. Devuelve lista de {index, content, desc, tokens}."""
    fn = STRATEGIES.get(strategy)
    if not fn:
        raise ValueError(f"Estrategia desconocida: {strategy}")
    return fn(text, **kwargs)
