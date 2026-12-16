import re

# Patrones de datos sensibles
PATRONES_SENSIBLES = {
    "API_KEY": r"(sk-|gsk_|AIza|hf_|nvapi-|cfat_)[a-zA-Z0-9_\-]{10,}",
    "EMAIL": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "PASSWORD": r"(password|contraseña|clave)\s*[:=]\s*\S+",
    "IP": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "RUTA_INTERNA": r"/home/opc/[^\s]+",
}

def detectar_datos_sensibles(texto):
    """Detecta si el texto contiene datos sensibles."""
    hallazgos = []
    for tipo, patron in PATRONES_SENSIBLES.items():
        if re.search(patron, texto, re.IGNORECASE):
            hallazgos.append(tipo)
    return hallazgos

def anonimizar_texto(texto):
    """Reemplaza datos sensibles por placeholders."""
    texto_anonimizado = texto
    for tipo, patron in PATRONES_SENSIBLES.items():
        texto_anonimizado = re.sub(patron, f"[{tipo}]", texto_anonimizado, flags=re.IGNORECASE)
    return texto_anonimizado

def es_seguro_para_gemini(texto):
    """Devuelve True si el texto es seguro para enviar a Gemini."""
    hallazgos = detectar_datos_sensibles(texto)
    if hallazgos:
        return False, hallazgos
    return True, []

def blindar_texto(texto, motor):
    """
    Blindaje según el motor:
    - Gemini: si hay datos sensibles, anonimizar.
    - Groq: permitir (política estricta de no entrenamiento).
    - DeepSeek: permitir (política estricta).
    """
    if motor == "gemini":
        seguro, hallazgos = es_seguro_para_gemini(texto)
        if not seguro:
            texto_blindado = anonimizar_texto(texto)
            return texto_blindado, f"⚠️ Datos sensibles detectados ({', '.join(hallazgos)}). Texto anonimizado para Gemini."
        return texto, None
    return texto, None
