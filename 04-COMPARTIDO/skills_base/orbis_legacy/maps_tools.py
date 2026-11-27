import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/maps"
os.makedirs(BASE_DIR, exist_ok=True)

def generar_mapa(latitud, longitud, zoom=13):
    """Genera un mapa HTML con Leaflet y OpenStreetMap."""
    ruta = os.path.join(BASE_DIR, f"mapa_{latitud}_{longitud}.html")
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Mapa MOOVEX</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        body {{ margin: 0; padding: 0; }}
        #map {{ width: 100%; height: 100vh; }}
    </style>
</head>
<body>
    <div id="map"></div>
    <script>
        var map = L.map('map').setView([{latitud}, {longitud}], {zoom});
        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            attribution: '© OpenStreetMap'
        }}).addTo(map);
        L.marker([{latitud}, {longitud}]).addTo(map)
            .bindPopup('Ubicación MOOVEX').openPopup();
    </script>
</body>
</html>"""
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(html)
    return f"✅ Mapa generado en: {ruta}"
