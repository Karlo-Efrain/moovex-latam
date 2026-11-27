"""Extractor de archivos comprimidos (ZIP, TAR, 7z)."""
import os
import tarfile
import tempfile
import zipfile

def extract(path: str) -> dict:
    ext = os.path.splitext(path)[1].lower()
    texts = []
    if ext == ".zip":
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if not name.endswith("/"):
                    try:
                        texts.append(f"=== {name} ===\n" + z.read(name).decode("utf-8", errors="replace"))
                    except Exception:
                        pass
    elif ext in (".tar", ".gz"):
        with tarfile.open(path) as t:
            for member in t.getmembers():
                if member.isfile():
                    try:
                        f = t.extractfile(member)
                        if f:
                            texts.append(f"=== {member.name} ===\n" + f.read().decode("utf-8", errors="replace"))
                    except Exception:
                        pass
    elif ext == ".7z":
        import py7zr
        with py7zr.SevenZipFile(path, mode="r") as z:
            z.extractall(path=tempfile.gettempdir())
        texts.append(f"(7z extraído a {tempfile.gettempdir()})")
    return {
        "text": "\n\n".join(texts),
        "pages": None,
        "metadata": {"format": "archive", "files": len(texts), "chars": sum(len(t) for t in texts)},
    }
