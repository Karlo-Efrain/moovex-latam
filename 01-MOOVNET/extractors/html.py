"""Extractor de HTML con bs4."""
from bs4 import BeautifulSoup

def extract(path: str) -> dict:
    with open(path, encoding="utf-8", errors="replace") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    text = soup.get_text(separator="\n")
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "html", "chars": len(text)},
    }
