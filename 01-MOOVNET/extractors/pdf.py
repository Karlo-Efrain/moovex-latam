"""Extractor de PDF con pdfplumber."""
import pdfplumber

def extract(path: str) -> dict:
    pages_text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            pages_text.append(page.extract_text() or "")
    full = "\n\n".join(pages_text)
    return {
        "text": full,
        "pages": len(pages_text),
        "metadata": {"format": "pdf", "pages": len(pages_text), "chars": len(full)},
    }
