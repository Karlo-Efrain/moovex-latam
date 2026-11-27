import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace"

def generar_logo_svg(texto, color_principal="#00e5ff", color_fondo="#05080f"):
    """Genera un logo SVG con texto y un borde brillante."""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200" width="400" height="200">
    <rect width="400" height="200" fill="{color_fondo}" rx="10"/>
    <rect x="10" y="10" width="380" height="180" fill="none" stroke="{color_principal}" stroke-width="2" rx="8"/>
    <text x="200" y="100" font-family="Arial, sans-serif" font-size="36" font-weight="bold" fill="{color_principal}" text-anchor="middle" dominant-baseline="middle">{texto}</text>
    <text x="200" y="140" font-family="Arial, sans-serif" font-size="14" fill="#7a8ea6" text-anchor="middle" dominant-baseline="middle">MOOVEX LATAM</text>
</svg>'''
    ruta = os.path.join(BASE_DIR, f"logo_{texto.lower().replace(' ', '_')}.svg")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(svg)
    return f"✅ Logo SVG generado en: {ruta}"

def generar_icono_svg(tipo, color="#00e5ff"):
    """Genera un ícono SVG predefinido (flecha, estrella, engranaje, etc.)."""
    iconos = {
        "flecha": f'<path d="M 10 50 L 40 20 L 40 40 L 90 40 L 90 60 L 40 60 L 40 80 Z" fill="{color}"/>',
        "estrella": f'<polygon points="50,10 61,40 95,40 68,60 78,90 50,72 22,90 32,60 5,40 39,40" fill="{color}"/>',
        "engranaje": f'<circle cx="50" cy="50" r="20" fill="none" stroke="{color}" stroke-width="5"/><circle cx="50" cy="50" r="8" fill="{color}"/>',
        "circulo": f'<circle cx="50" cy="50" r="40" fill="none" stroke="{color}" stroke-width="5"/>',
        "cuadrado": f'<rect x="10" y="10" width="80" height="80" fill="none" stroke="{color}" stroke-width="5"/>'
    }
    if tipo not in iconos:
        return f"⚠️ Ícono no válido: {tipo}. Disponibles: {', '.join(iconos.keys())}"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
    {iconos[tipo]}
</svg>'''
    ruta = os.path.join(BASE_DIR, f"icono_{tipo}.svg")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(svg)
    return f"✅ Ícono SVG generado en: {ruta}"

def generar_grafico_barras_svg(datos, color="#00e5ff"):
    """Genera un gráfico de barras SVG a partir de una lista de números."""
    if not datos:
        return "⚠️ No se proporcionaron datos para el gráfico."
    max_val = max(datos) if max(datos) > 0 else 1
    ancho_barra = 30
    espacio = 10
    ancho_total = len(datos) * (ancho_barra + espacio) + espacio
    alto_total = 200
    barras = ""
    for i, val in enumerate(datos):
        altura = (val / max_val) * (alto_total - 40)
        x = espacio + i * (ancho_barra + espacio)
        y = alto_total - altura - 20
        barras += f'<rect x="{x}" y="{y}" width="{ancho_barra}" height="{altura}" fill="{color}" rx="3"/>'
        barras += f'<text x="{x + ancho_barra/2}" y="{alto_total - 5}" font-size="12" fill="#7a8ea6" text-anchor="middle">{val}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho_total} {alto_total}" width="{ancho_total}" height="{alto_total}">
    <rect width="{ancho_total}" height="{alto_total}" fill="#05080f" rx="5"/>
    {barras}
</svg>'''
    ruta = os.path.join(BASE_DIR, "grafico_barras.svg")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(svg)
    return f"✅ Gráfico de barras SVG generado en: {ruta}"
