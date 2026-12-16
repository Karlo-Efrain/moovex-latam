"""Extractor de DOCX con python-docx."""
from docx import Document

def extract(path: str) -> dict:
    doc = Document(path)
    text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "docx", "paragraphs": len(doc.paragraphs), "chars": len(text)},
    }
