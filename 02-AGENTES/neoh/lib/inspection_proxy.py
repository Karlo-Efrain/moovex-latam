"""Proxy de inspección para N.E.O.H. — bloquea textos con datos sensibles antes de Groq."""

import re

SENSITIVE_PATTERNS = [
    (r'[\w\.-]+@moovex\.com', 'email interno de MOOVEX'),
    (r'\b(?:\d[ -]*?){13,16}\b', 'posible número de tarjeta'),
    (r'\b(?:confidencial|secreto|privado|interno)\b', 'palabra marcada como confidencial'),
    (r'\b(?:factura|facturación|nómina|salario)\b', 'dato financiero'),
    (r'\b(?:cliente|clientes)\b', 'referencia a clientes'),
    (r'\b\d{3}-\d{2}-\d{4}\b', 'posible SSN/número de identificación'),
]

def inspect_prompt(prompt: str) -> tuple[bool, str]:
    if not prompt:
        return True, ""
    for pattern, label in SENSITIVE_PATTERNS:
        if re.search(pattern, prompt, flags=re.IGNORECASE):
            return False, f"Texto bloqueado: contiene {label}"
    return True, ""
