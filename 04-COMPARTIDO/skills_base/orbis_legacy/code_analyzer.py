import ast
import os

def analizar_codigo(ruta):
    """Analiza un archivo de código y devuelve una lista de errores/sugerencias."""
    if not os.path.exists(ruta):
        return [f"❌ El archivo no existe: {ruta}"]
    
    errores = []
    extension = os.path.splitext(ruta)[1].lower()
    
    # Si el archivo está vacío
    if os.path.getsize(ruta) == 0:
        return [f"⚠️ El archivo {ruta} está vacío."]
    
    # Análisis para Python
    if extension == '.py':
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                codigo = f.read()
            ast.parse(codigo)  # Verifica sintaxis
            # Detectar variables no usadas (básico)
            arbol = ast.parse(codigo)
            asignaciones = [n for n in ast.walk(arbol) if isinstance(n, ast.Assign)]
            for asignacion in asignaciones:
                for target in asignacion.targets:
                    if isinstance(target, ast.Name):
                        nombre = target.id
                        if codigo.count(nombre) == 1:
                            errores.append(f"⚠️ Variable '{nombre}' asignada pero nunca usada (línea {asignacion.lineno}).")
        except SyntaxError as e:
            errores.append(f"❌ Error de sintaxis en Python: {e}")
        except Exception as e:
            errores.append(f"❌ Error inesperado: {str(e)}")
    
    # Análisis para JavaScript (básico)
    elif extension == '.js':
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                lineas = f.readlines()
            for i, linea in enumerate(lineas):
                if linea.count('{') != linea.count('}'):
                    errores.append(f"⚠️ Llaves desbalanceadas en la línea {i+1}.")
                if linea.count('(') != linea.count(')'):
                    errores.append(f"⚠️ Paréntesis desbalanceados en la línea {i+1}.")
        except Exception as e:
            errores.append(f"❌ Error leyendo JS: {str(e)}")
    
    # Análisis para HTML (básico)
    elif extension == '.html':
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                contenido = f.read()
            if '<html' in contenido and '</html>' not in contenido:
                errores.append("⚠️ Falta la etiqueta de cierre </html>.")
            if '<body' in contenido and '</body>' not in contenido:
                errores.append("⚠️ Falta la etiqueta de cierre </body>.")
        except Exception as e:
            errores.append(f"❌ Error leyendo HTML: {str(e)}")
    
    # Análisis para CSS (básico)
    elif extension == '.css':
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                contenido = f.read()
            if contenido.count('{') != contenido.count('}'):
                errores.append("⚠️ Llaves desbalanceadas en el CSS.")
        except Exception as e:
            errores.append(f"❌ Error leyendo CSS: {str(e)}")
    
    else:
        return [f"⚠️ Formato no soportado: {extension}. Solo se analizan .py, .js, .html, .css"]
    
    if not errores:
        errores.append("✅ El código está limpio. No se encontraron errores.")
    
    return errores
