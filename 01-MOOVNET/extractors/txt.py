"""Extractor de texto plano (TXT, MD, CSV, JSON)."""
from pathlib import Path

def extract(path: str) -> dict:
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "txt", "chars": len(text)},
    }
