import os

def buscar_en_documentos(palabra, carpeta_base="/home/opc/moovex-latam-v3"):
    """
    Busca una palabra o frase en todos los archivos .md y .txt dentro de la carpeta base.
    Devuelve una lista de fragmentos donde aparece.
    """
    resultados = []
    palabra = palabra.lower()
    
    for raiz, dirs, archivos in os.walk(carpeta_base):
        dirs[:] = [d for d in dirs if d != "_private"]
        for archivo in archivos:
            if archivo.endswith(('.md', '.txt')):
                ruta = os.path.join(raiz, archivo)
                try:
                    with open(ruta, 'r', encoding='utf-8') as f:
                        lineas = f.readlines()
                        for i, linea in enumerate(lineas):
                            if palabra in linea.lower():
                                # Extraer un fragmento de contexto (2 líneas antes y 2 después)
                                inicio = max(0, i - 2)
                                fin = min(len(lineas), i + 3)
                                fragmento = "".join(lineas[inicio:fin])
                                resultados.append({
                                    "archivo": ruta,
                                    "linea": i + 1,
                                    "fragmento": fragmento.strip()
                                })
                                break  # 1 resultado por archivo
                except Exception as e:
                    print(f"Error leyendo {ruta}: {e}")
    
    return resultados
