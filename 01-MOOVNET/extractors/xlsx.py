"""Extractor de XLSX con openpyxl."""
import openpyxl

def extract(path: str) -> dict:
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    lines = []
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        for row in ws.iter_rows(values_only=True):
            lines.append("\t".join("" if v is None else str(v) for v in row))
    sheets = len(wb.sheetnames)
    wb.close()
    text = "\n".join(lines)
    return {
        "text": text,
        "pages": None,
        "metadata": {"format": "xlsx", "sheets": sheets, "chars": len(text)},
    }
