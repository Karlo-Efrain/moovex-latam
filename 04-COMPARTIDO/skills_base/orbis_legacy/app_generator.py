import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/apps"
os.makedirs(BASE_DIR, exist_ok=True)

def generar_app(nombre_app, tipo="web"):
    """Genera el esqueleto de una app web o móvil."""
    if tipo == "web":
        ruta = os.path.join(BASE_DIR, f"{nombre_app}.html")
        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nombre_app}</title>
    <style>
        body {{ font-family: Arial; background: #05080f; color: #fff; display: flex; align-items: center; justify-content: center; height: 100vh; margin: 0; }}
        h1 {{ color: #00e5ff; }}
    </style>
</head>
<body>
    <h1>Bienvenido a {nombre_app}</h1>
    <p>App generada por O.R.B.I.S.</p>
</body>
</html>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(html)
        return f"✅ App web generada en: {ruta}"
    else:
        return f"⚠️ Tipo de app no soportado: {tipo}. Usa 'web'."
