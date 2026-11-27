"""EARS (Easy Approach to Requirements Syntax) — validar y convertir."""
import re

PATRONES = {
    "ubiquitous": r'^The\s+.+?\s+shall\s+.+$',
    "event":      r'^When\s+.+?,\s*the\s+.+?\s+shall\s+.+$',
    "state":      r'^While\s+.+?,\s*the\s+.+?\s+shall\s+.+$',
    "optional":   r'^Where\s+.+?,\s*the\s+.+?\s+shall\s+.+$',
    "unwanted":   r'^If\s+.+?,\s*then\s+the\s+.+?\s+shall\s+.+$',
}

def validar(texto):
    for nombre, pat in PATRONES.items():
        if re.match(pat, texto, re.IGNORECASE):
            return {"valido": True, "patron": nombre, "texto": texto}
    return {"valido": False, "patron": None, "texto": texto,
            "problema": "no cumple patron EARS (falta When/While/Where/If o shall)"}

def convertir(texto, patron_forzado=None):
    if patron_forzado and patron_forzado in PATRONES:
        return {"convertido": True, "patron": patron_forzado,
                "texto_ears": f"The system shall {texto.rstrip('.')}."}
    for nombre, pat in PATRONES.items():
        if re.match(pat, texto, re.IGNORECASE):
            return {"convertido": True, "patron": nombre, "texto_ears": texto}
    if re.search(r'\b(cuando|si|when|if)\b', texto, re.IGNORECASE):
        return {"convertido": False, "error": "E_NO_CONVERTIBLE",
                "detalle": "contiene disparador pero no se pudo extraer; reescribir"}
    return {"convertido": True, "patron": "ubiquitous",
            "texto_ears": f"The system shall {texto.rstrip('.')}."}
