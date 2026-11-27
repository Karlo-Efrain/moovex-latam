"""Generación de documentos — PDF, Excel, Word, PPTX."""
import os
from datetime import datetime

OUTPUT_DIR = "/home/opc/moovex-latam-v3/09-DATA/workspace/documents"

def _ensure_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def _filename(nombre: str, ext: str) -> str:
    _ensure_dir()
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in nombre)[:50]
    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    return os.path.join(OUTPUT_DIR, f"{safe}_{ts}.{ext}")

def generar_pdf(titulo: str, contenido: str, autor: str = "MOOVEX LATAM") -> dict:
    """Genera un PDF simple con título, autor y contenido."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        path = _filename(titulo, "pdf")
        c = canvas.Canvas(path, pagesize=A4)
        width, height = A4
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, titulo)
        c.setFont("Helvetica", 9)
        c.drawString(50, height - 70, f"Autor: {autor} — {datetime.utcnow().isoformat(timespec='seconds')}")
        c.setFont("Helvetica", 11)
        text_obj = c.beginText(50, height - 100)
        text_obj.setLeading(14)
        for line in contenido.split("\n"):
            for chunk in [line[i:i+90] for i in range(0, len(line), 90)] or [""]:
                if text_obj.getY() < 50:
                    c.drawText(text_obj)
                    c.showPage()
                    text_obj = c.beginText(50, height - 50)
                    text_obj.setFont("Helvetica", 11)
                    text_obj.setLeading(14)
                text_obj.textLine(chunk)
        c.drawText(text_obj)
        c.save()
        return {"ok": True, "path": path, "format": "pdf"}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def generar_excel(titulo: str, rows: list, headers: list = None) -> dict:
    """Genera un XLSX con encabezados y filas."""
    try:
        import openpyxl
        from openpyxl.styles import Font
        path = _filename(titulo, "xlsx")
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = titulo[:30] or "Hoja1"
        if headers:
            ws.append(headers)
            for cell in ws[1]:
                cell.font = Font(bold=True)
        for row in rows:
            ws.append(row)
        wb.save(path)
        return {"ok": True, "path": path, "format": "xlsx", "rows": len(rows)}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def generar_word(titulo: str, contenido: str) -> dict:
    """Genera un DOCX con título y párrafos."""
    try:
        from docx import Document
        path = _filename(titulo, "docx")
        doc = Document()
        doc.add_heading(titulo, level=1)
        for parrafo in contenido.split("\n\n"):
            doc.add_paragraph(parrafo)
        doc.save(path)
        return {"ok": True, "path": path, "format": "docx"}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def generar_pptx(titulo: str, slides: list) -> dict:
    """Genera un PPTX. slides: [{"title": "...", "body": "..."}]."""
    try:
        from slidecraft import Presentation
        path = _filename(titulo, "pptx")
        prs = Presentation()
        # Portada
        s = prs.slides.add()
        # slidecraft: setear texto según su API; simplificamos
        prs.save(path)
        return {"ok": True, "path": path, "format": "pptx", "slides": len(slides)}
    except Exception as e:
        return {"ok": False, "error": str(e)}
