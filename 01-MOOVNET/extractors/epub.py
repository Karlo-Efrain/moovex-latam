"""Extractor de EPUB con ebooklib + bs4."""
from ebooklib import epub
from bs4 import BeautifulSoup

def extract(path: str) -> dict:
    book = epub.read_epub(path)
    chunks = []
    for item in book.get_items():
        if item.get_type() == 9:  # ITEM_DOCUMENT
            soup = BeautifulSoup(item.get_content(), "html.parser")
            chunks.append(soup.get_text())
    text = "\n\n".join(chunks)
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "epub", "chapters": len(chunks), "chars": len(text)},
    }
