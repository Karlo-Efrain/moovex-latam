import os
import json
import requests
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv('/home/opc/moovex-latam/.env')

# Glosario técnico (términos que NO se traducen)
GLOSARIO = {
    "api": "API",
    "framework": "framework",
    "commit": "commit",
    "deploy": "deploy",
    "backend": "backend",
    "frontend": "frontend",
    "database": "base de datos",
    "server": "servidor",
    "client": "cliente",
    "request": "petición",
    "response": "respuesta",
    "endpoint": "endpoint",
    "token": "token",
    "script": "script",
    "bug": "bug",
    "feature": "característica",
    "release": "lanzamiento",
    "repository": "repositorio",
    "branch": "rama",
    "merge": "fusionar",
    "pull request": "pull request",
    "issue": "issue",
    "log": "log",
    "debug": "depurar",
    "testing": "pruebas",
    "production": "producción",
    "staging": "staging",
    "cloud": "nube",
    "container": "contenedor",
    "docker": "Docker",
    "kubernetes": "Kubernetes",
    "microservice": "microservicio",
    "load balancer": "balanceador de carga",
    "cache": "caché",
    "queue": "cola",
    "worker": "worker",
    "cron": "cron",
    "backup": "respaldo",
    "rollback": "reversión",
}

def traducir_texto(texto, idioma_destino="es"):
    """
    Traduce un texto usando DeepSeek, manteniendo términos técnicos.
    idioma_destino: 'es' (español) o 'en' (inglés).
    """
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return "❌ Error: No se encontró la API Key en el archivo .env"
    
    idioma_nombre = "español" if idioma_destino == "es" else "inglés"
    
    prompt = f"""Traduce el siguiente texto al {idioma_nombre}, manteniendo los términos técnicos sin traducir (API, framework, commit, deploy, backend, frontend, etc.). Preserva el formato original (negritas, listas, bloques de código).

Texto a traducir:
{texto}

Traducción:"""
    
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Eres un traductor técnico especializado. Traduce con precisión y mantén los términos técnicos en su idioma original cuando no tengan una traducción estándar."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 1000
    }
    
    try:
        response = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=payload, timeout=30)
        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"]
        else:
            return f"⚠️ Error en la respuesta de DeepSeek: {data}"
    except Exception as e:
        return f"❌ Error de conexión con DeepSeek: {str(e)}"

def traducir_archivo(ruta_relativa, idioma_destino="es"):
    """
    Traduce un archivo completo y guarda la versión traducida.
    """
    from skills.file_reader import leer_archivo
    
    ruta_completa = os.path.join("/home/opc/moovex-latam/cerebros/orbis", ruta_relativa)
    if not os.path.exists(ruta_completa):
        return f"❌ El archivo no existe: {ruta_relativa}"
    
    contenido = leer_archivo(ruta_completa)
    if contenido.startswith("❌"):
        return contenido
    
    traduccion = traducir_texto(contenido, idioma_destino)
    
    # Guardar la traducción
    nombre_base = os.path.splitext(ruta_relativa)[0]
    extension = os.path.splitext(ruta_relativa)[1]
    sufijo = "_es" if idioma_destino == "es" else "_en"
    ruta_salida = os.path.join("/home/opc/moovex-latam/cerebros/orbis", f"{nombre_base}{sufijo}{extension}")
    
    with open(ruta_salida, 'w', encoding='utf-8') as f:
        f.write(traduccion)
    
    return f"✅ Archivo traducido y guardado en: {ruta_salida}\n\n{traduccion[:500]}..."

def consultar_glosario(termino):
    """Consulta el glosario técnico."""
    termino_lower = termino.lower()
    if termino_lower in GLOSARIO:
        return f"📚 '{termino}' → '{GLOSARIO[termino_lower]}'"
    else:
        return f"📚 '{termino}' no está en el glosario. Se mantendrá en su idioma original."
