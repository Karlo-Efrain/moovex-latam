"""Router de extractores: dado un archivo, elige el extractor correcto."""
from pathlib import Path

EXTRACTORS = {
    ".txt": "txt", ".md": "txt", ".csv": "txt", ".json": "txt",
    ".pdf": "pdf",
    ".docx": "docx",
    ".epub": "epub",
    ".html": "html", ".htm": "html",
    ".rtf": "rtf",
    ".odt": "odt",
    ".xlsx": "xlsx",
    ".zip": "archive", ".tar": "archive", ".gz": "archive", ".7z": "archive",
}

def extract(path: str) -> dict:
    """Extrae texto de un archivo. Devuelve {text, pages, metadata}."""
    ext = Path(path).suffix.lower()
    kind = EXTRACTORS.get(ext)
    if not kind:
        raise ValueError(f"Formato no soportado: {ext}")
    mod = __import__(f"extractors.{kind}", fromlist=["extract"])
    return mod.extract(path)
