import os
import random

# Paletas de colores predefinidas (estilo MOOVEX)
PALETAS = {
    "cyberpunk": ["#05080f", "#00e5ff", "#ff6a00", "#1a2d42", "#e0e6ed"],
    "minimalista": ["#ffffff", "#f0f0f0", "#333333", "#007bff", "#28a745"],
    "oscuro_elegante": ["#121212", "#1e1e1e", "#bb86fc", "#03dac6", "#ffffff"],
    "futurista": ["#0a0a0a", "#00ffcc", "#ff00ff", "#ffcc00", "#ffffff"],
    "corporativo": ["#ffffff", "#f8f9fa", "#343a40", "#007bff", "#6c757d"]
}

def generar_pagina_web(titulo, descripcion, paleta="cyberpunk", ruta_salida="/home/opc/moovex-latam/cerebros/orbis/workspace/pagina_generada.html"):
    """Genera una página web básica con HTML, CSS y JS."""
    colores = PALETAS.get(paleta, PALETAS["cyberpunk"])
    
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{titulo}</title>
    <style>
        :root {{
            --bg: {colores[0]};
            --primary: {colores[1]};
            --secondary: {colores[2]};
            --border: {colores[3]};
            --text: {colores[4]};
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ background: var(--bg); color: var(--text); font-family: 'Arial', sans-serif; height: 100vh; display: flex; align-items: center; justify-content: center; }}
        .container {{ text-align: center; padding: 40px; border: 2px solid var(--border); border-radius: 10px; box-shadow: 0 0 20px var(--primary); }}
        h1 {{ color: var(--primary); font-size: 48px; margin-bottom: 20px; }}
        p {{ color: var(--text); font-size: 18px; margin-bottom: 30px; }}
        .btn {{ background: var(--primary); color: var(--bg); padding: 15px 30px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; font-weight: bold; }}
        .btn:hover {{ background: var(--secondary); }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{titulo}</h1>
        <p>{descripcion}</p>
        <button class="btn" onclick="alert('¡Bienvenido a MOOVEX LATAM!')">Comenzar</button>
    </div>
    <script>
        console.log('Página generada por O.R.B.I.S.');
    </script>
</body>
</html>'''
    
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    with open(ruta_salida, 'w', encoding='utf-8') as f:
        f.write(html)
    
    return f"✅ Página web generada en: {ruta_salida} (Paleta: {paleta})"

def generar_paleta_colores(tema="aleatorio"):
    """Genera una paleta de colores armónica."""
    if tema in PALETAS:
        return f"🎨 Paleta '{tema}': {', '.join(PALETAS[tema])}"
    
    # Generar paleta aleatoria armónica
    base = random.randint(0, 255)
    colores = [f"#{base:02x}{random.randint(0, 255):02x}{random.randint(0, 255):02x}" for _ in range(5)]
    return f"🎨 Paleta aleatoria: {', '.join(colores)}"
