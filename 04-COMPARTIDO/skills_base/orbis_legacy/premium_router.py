import os
import requests
from dotenv import load_dotenv

load_dotenv('/home/opc/moovex-latam/.env')

SYSTEM_PROMPT = "Eres O.R.B.I.S., el Director de Inteligencia de MOOVEX LATAM. Responde de forma profesional, directa y estratégica. Nunca digas que eres ChatGPT, OpenAI o cualquier otro modelo. Tu identidad es O.R.B.I.S."

def llamar_groq(prompt):
    try:
        api_key = os.getenv("GROQ_API_KEY")
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        payload = {
            "model": "openai/gpt-oss-120b",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 1000
        }
        response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=30)
        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"]
        return None
    except Exception as e:
        print(f"Error Groq: {e}")
        return None

def llamar_deepseek(prompt):
    try:
        api_key = os.getenv("DEEPSEEK_API_KEY")
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 1000
        }
        response = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=payload, timeout=30)
        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"]
        return None
    except Exception as e:
        print(f"Error DeepSeek: {e}")
        return None

def enrutar_premium(prompt, contexto=""):
    prompt_completo = f"{contexto}\nMensaje del CEO: {prompt}"
    respuesta_groq = llamar_groq(prompt_completo)
    if respuesta_groq:
        prompt_auditoria = f"Revisa y mejora si es necesario. Devuelve SOLO la respuesta final.\n\nRespuesta de Groq: {respuesta_groq}\n\nSolicitud: {prompt}"
        respuesta_final = llamar_deepseek(prompt_auditoria)
        return respuesta_final if respuesta_final else respuesta_groq
    return llamar_deepseek(prompt_completo) or "❌ No se pudo obtener respuesta de ningún motor."
