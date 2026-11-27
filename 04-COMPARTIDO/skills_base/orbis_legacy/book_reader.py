import os
import PyPDF2

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/books"
os.makedirs(BASE_DIR, exist_ok=True)

def leer_libro(ruta_relativa, max_paginas=10):
    """Lee un libro PDF y devuelve el texto de las primeras páginas."""
    ruta = os.path.join(BASE_DIR, ruta_relativa)
    if not os.path.exists(ruta):
        return f"❌ El libro no existe: {ruta_relativa}"
    try:
        with open(ruta, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            texto = ""
            for i, pagina in enumerate(reader.pages[:max_paginas]):
                texto += pagina.extract_text() + "\n"
            return f"📖 Contenido de {ruta_relativa} (primeras {max_paginas} páginas):\n\n{texto[:3000]}"
    except Exception as e:
        return f"❌ Error al leer el libro: {str(e)}"
