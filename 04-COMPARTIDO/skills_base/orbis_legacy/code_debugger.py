import os
import requests
from dotenv import load_dotenv

load_dotenv('/home/opc/moovex-latam/.env')

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace"

def depurar_codigo(ruta_relativa, lenguaje="python"):
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return "❌ Error: No se encontró la API Key en el archivo .env"
    
    ruta_completa = os.path.join(BASE_DIR, ruta_relativa)
    if not os.path.exists(ruta_completa):
        return f"❌ El archivo no existe: {ruta_relativa}"
    
    try:
        with open(ruta_completa, 'r', encoding='utf-8') as f:
            codigo_original = f.read()
    except Exception as e:
        return f"❌ Error al leer el archivo: {str(e)}"
    
    prompt = f"""Analiza el siguiente codigo {lenguaje} y corrige todos los errores que encuentres. Devuelve el codigo corregido completo."""
    
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
    payload = {"model": "deepseek-chat", "messages": [{"role": "system", "content": f"Eres un experto en {lenguaje}."}, {"role": "user", "content": prompt}], "max_tokens": 2000}
    
    try:
        response = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=payload, timeout=60)
        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            codigo_corregido = data["choices"][0]["message"]["content"]
            nombre_base = os.path.splitext(ruta_relativa)[0]
            extension = os.path.splitext(ruta_relativa)[1]
            ruta_corregida = os.path.join(BASE_DIR, f"{nombre_base}_corregido{extension}")
            with open(ruta_corregida, "w", encoding="utf-8") as f:
                f.write(codigo_corregido)
            return f"✅ Código corregido guardado en: {ruta_corregida}"
        else:
            return f"⚠️ Error en la respuesta de DeepSeek: {data}"
    except Exception as e:
        return f"❌ Error de conexión con DeepSeek: {str(e)}"
