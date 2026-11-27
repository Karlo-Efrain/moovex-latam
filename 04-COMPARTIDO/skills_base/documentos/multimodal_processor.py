"""Procesamiento multimodal — imágenes, PDF, OCR, QR."""
import os
import sys

WORKSPACE = "/home/opc/moovex-latam-v3/09-DATA/workspace"

def _ensure():
    os.makedirs(WORKSPACE, exist_ok=True)

def extraer_texto_pdf(path: str) -> dict:
    """Extrae texto de un PDF con pypdf."""
    if not os.path.exists(path):
        return {"ok": False, "error": f"no existe: {path}"}
    try:
        import pypdf
        reader = pypdf.PdfReader(path)
        texto = "\n".join((p.extract_text() or "") for p in reader.pages)
        return {"ok": True, "text": texto, "pages": len(reader.pages)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def ocr_imagen(path: str, lang: str = "spa") -> dict:
    """OCR de una imagen con pytesseract (si está instalado)."""
    if not os.path.exists(path):
        return {"ok": False, "error": f"no existe: {path}"}
    try:
        import pytesseract
        from PIL import Image
        img = Image.open(path)
        texto = pytesseract.image_to_string(img, lang=lang)
        return {"ok": True, "text": texto}
    except ImportError:
        return {"ok": False, "error": "pytesseract no instalado"}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def redimensionar_imagen(path: str, ancho: int, alto: int) -> dict:
    """Redimensiona una imagen con Pillow."""
    if not os.path.exists(path):
        return {"ok": False, "error": f"no existe: {path}"}
    try:
        from PIL import Image
        img = Image.open(path)
        img = img.resize((ancho, alto))
        out = path.rsplit(".", 1)[0] + f"_{ancho}x{alto}.png"
        img.save(out)
        return {"ok": True, "path": out}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def generar_qr(texto: str, nombre: str = "qr") -> dict:
    """Genera un QR con qrcode."""
    try:
        import qrcode
        _ensure()
        out = os.path.join(WORKSPACE, f"{nombre}.png")
        qrcode.make(texto).save(out)
        return {"ok": True, "path": out}
    except Exception as e:
        return {"ok": False, "error": str(e)}
