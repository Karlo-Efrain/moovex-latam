import os
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

def consultar_clima(ciudad):
    """Consulta el clima actual de una ciudad."""
    if not API_KEY:
        return "⚠️ No hay API Key de OpenWeatherMap configurada en el .env"
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
        response = requests.get(url, timeout=10)
        data = response.json()
        if data.get("cod") == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            return f"🌤️ Clima en {ciudad}: {temp}°C, {desc}"
        return f"❌ No se pudo obtener el clima de {ciudad}: {data}"
    except Exception as e:
        return f"❌ Error al consultar el clima: {str(e)}"
