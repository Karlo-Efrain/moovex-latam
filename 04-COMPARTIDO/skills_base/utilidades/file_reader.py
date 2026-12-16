import os
import json
import sqlite3

def leer_archivo(ruta):
    """
    Lee un archivo y devuelve su contenido como texto.
    Soporta .md, .txt, .json, .py, .html, .css, .js
    """
    if not os.path.exists(ruta):
        return f"❌ Error: El archivo no existe en la ruta: {ruta}"

    # Leer archivos de texto plano
    if ruta.endswith(('.md', '.txt', '.py', '.html', '.css', '.js', '.json', '.csv')):
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"❌ Error al leer el archivo: {str(e)}"

    # Leer PDF (requiere PyPDF2, lo instalaremos después)
    elif ruta.endswith('.pdf'):
        try:
            import PyPDF2
            with open(ruta, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                texto = ""
                for pagina in reader.pages:
                    texto += pagina.extract_text() + "\n"
                return texto
        except ImportError:
            return "❌ Error: La librería PyPDF2 no está instalada. Ejecuta: pip install PyPDF2"
        except Exception as e:
            return f"❌ Error al leer el PDF: {str(e)}"

    # Leer SQLite (bases de datos)
    elif ruta.endswith('.sqlite') or ruta.endswith('.db'):
        try:
            conn = sqlite3.connect(ruta)
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tablas = cursor.fetchall()
            resultado = "Tablas encontradas:\n"
            for tabla in tablas:
                resultado += f"- {tabla[0]}\n"
            conn.close()
            return resultado
        except Exception as e:
            return f"❌ Error al leer la base de datos: {str(e)}"

    else:
        return f"⚠️ Formato no soportado: {ruta}. Solo se aceptan .md, .txt, .json, .py, .html, .css, .js, .pdf, .sqlite"
