import os
import requests
from dotenv import load_dotenv

load_dotenv('/home/opc/moovex-latam/.env')

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace"

def generar_codigo(descripcion, lenguaje="python", nombre_archivo=None):
    """
    Genera código a partir de una descripción usando DeepSeek.
    lenguaje: python, javascript, html, css, sql, bash
    """
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return "❌ Error: No se encontró la API Key en el archivo .env"
    
    prompt = f"""Genera código {lenguaje} completo y funcional para la siguiente tarea:

{descripcion}

El código debe ser limpio, comentado y listo para ejecutar. No incluyas explicaciones fuera del bloque de código."""

    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": f"Eres un programador experto en {lenguaje}. Genera solo el código, sin explicaciones adicionales."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 2000
    }
    
    try:
        response = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=payload, timeout=60)
        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            codigo = data["choices"][0]["message"]["content"]
            # Limpiar bloques de markdown
            for lang in ["python", "javascript", "html", "css", "sql", "bash"]:
                codigo = codigo.replace(f"```{lang}", "").replace("```", "")
            codigo = codigo.strip()
            
            # Guardar archivo
            if not nombre_archivo:
                extensiones = {"python": ".py", "javascript": ".js", "html": ".html", "css": ".css", "sql": ".sql", "bash": ".sh"}
                nombre_archivo = f"codigo_generado{extensiones.get(lenguaje, '.txt')}"
            
            ruta = os.path.join(BASE_DIR, nombre_archivo)
            os.makedirs(BASE_DIR, exist_ok=True)
            with open(ruta, 'w', encoding='utf-8') as f:
                f.write(codigo)
            
            return f"✅ Código {lenguaje} generado en: {ruta}\n\n**Código:**\n```{lenguaje}\n{codigo[:1500]}\n```"
        else:
            return f"⚠️ Error en la respuesta de DeepSeek: {data}"
    except Exception as e:
        return f"❌ Error de conexión con DeepSeek: {str(e)}"
