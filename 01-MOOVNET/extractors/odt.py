"""Extractor de ODT con odfpy."""
from odf.opendocument import load
from odf import text as odftext

def extract(path: str) -> dict:
    doc = load(path)
    paragraphs = doc.getElementsByType(odftext.P)
    text = "\n".join(str(p) for p in paragraphs)
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "odt", "paragraphs": len(paragraphs), "chars": len(text)},
    }
