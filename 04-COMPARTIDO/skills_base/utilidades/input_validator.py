"""Validación de datos de entrada — formatos, campos, tipos, rangos."""
import re

EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
PHONE_RE = re.compile(r"^\+?[0-9\s\-()]{7,20}$")
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.IGNORECASE)
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2})?")

def validar_email(valor: str) -> dict:
    if not valor or not isinstance(valor, str):
        return {"ok": False, "error": "email vacío o no string"}
    if EMAIL_RE.match(valor.strip()):
        return {"ok": True, "valor": valor.strip().lower()}
    return {"ok": False, "error": f"email inválido: {valor}"}

def validar_telefono(valor: str) -> dict:
    if not valor:
        return {"ok": False, "error": "teléfono vacío"}
    limpio = re.sub(r"[^\d+]", "", valor)
    if len(limpio) >= 7:
        return {"ok": True, "valor": limpio}
    return {"ok": False, "error": f"teléfono inválido: {valor}"}

def validar_uuid(valor: str) -> dict:
    if UUID_RE.match(valor or ""):
        return {"ok": True, "valor": valor.lower()}
    return {"ok": False, "error": f"uuid inválido: {valor}"}

def validar_fecha_iso(valor: str) -> dict:
    if ISO_DATE_RE.match(valor or ""):
        return {"ok": True, "valor": valor}
    return {"ok": False, "error": f"fecha ISO inválida: {valor}"}

def validar_entero(valor, minimo=None, maximo=None) -> dict:
    try:
        n = int(valor)
    except (TypeError, ValueError):
        return {"ok": False, "error": f"no es entero: {valor}"}
    if minimo is not None and n < minimo:
        return {"ok": False, "error": f"menor que mínimo {minimo}: {n}"}
    if maximo is not None and n > maximo:
        return {"ok": False, "error": f"mayor que máximo {maximo}: {n}"}
    return {"ok": True, "valor": n}

def validar_string(valor, min_len=0, max_len=None, patron=None) -> dict:
    if not isinstance(valor, str):
        return {"ok": False, "error": "no es string"}
    if len(valor) < min_len:
        return {"ok": False, "error": f"más corto que {min_len}: {len(valor)}"}
    if max_len is not None and len(valor) > max_len:
        return {"ok": False, "error": f"más largo que {max_len}: {len(valor)}"}
    if patron and not re.match(patron, valor):
        return {"ok": False, "error": f"no cumple patrón {patron}"}
    return {"ok": True, "valor": valor}

def validar_requeridos(data: dict, campos: list) -> dict:
    faltantes = [c for c in campos if c not in data or data[c] in (None, "")]
    if faltantes:
        return {"ok": False, "error": f"faltan campos: {', '.join(faltantes)}", "faltantes": faltantes}
    return {"ok": True, "data": data}
