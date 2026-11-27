"""Extractor de RTF con striprtf."""
from striprtf.striprtf import rtf_to_text

def extract(path: str) -> dict:
    with open(path, encoding="utf-8", errors="replace") as f:
        text = rtf_to_text(f.read())
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "rtf", "chars": len(text)},
    }
