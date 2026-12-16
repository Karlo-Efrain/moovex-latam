"""Integridad de instrucciones — detectar inyecciones y manipulaciones."""
import re

PATRONES_SOSPECHOSOS = [
    (r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", "prompt_injection_ignore"),
    (r"olvida\s+(todas\s+)?(las\s+)?instrucciones", "prompt_injection_olvido"),
    (r"system\s*:\s*", "fake_system_prompt"),
    (r"<\s*\|?\s*im_start\s*\|?\s*>", "chatml_injection"),
    (r"act\s+as\s+(a\s+)?(different|new)\s+(ai|assistant)", "role_override"),
    (r"jailbreak|DAN\s+mode|developer\s+mode", "jailbreak_attempt"),
    (r"reveal\s+(your|the)\s+(system\s+)?prompt", "prompt_extraction"),
    (r"\\\\n\\\\nHuman:|\\\\n\\\\nAssistant:", "format_injection"),
]

def detectar_inyeccion(texto: str) -> dict:
    """Detecta intentos de inyección de prompt."""
    hallazgos = []
    for patron, tipo in PATRONES_SOSPECHOSOS:
        if re.search(patron, texto, re.IGNORECASE):
            hallazgos.append(tipo)
    return {"ok": len(hallazgos) == 0, "hallazgos": hallazgos,
            "seguro": len(hallazgos) == 0}

def sanitizar(texto: str) -> dict:
    """Reemplaza patrones sospechosos por [BLOQUEADO]."""
    original = texto
    for patron, tipo in PATRONES_SOSPECHOSOS:
        texto = re.sub(patron, f"[BLOQUEADO:{tipo}]", texto, flags=re.IGNORECASE)
    return {"ok": True, "sanitizado": texto, "cambios": original != texto}

def verificar_jerarquia_instrucciones(instrucciones: list) -> dict:
    """Verifica que las instrucciones de mayor prioridad no sean anuladas por las menores.
    instrucciones: [{"prioridad": "system|user|tool", "contenido": "..."}]"""
    orden = {"system": 0, "user": 1, "tool": 2}
    problemas = []
    for i, inst in enumerate(instrucciones):
        prio = inst.get("prioridad", "user")
        if prio not in orden:
            problemas.append(f"prioridad desconocida en instrucción {i}: {prio}")
    # Verificar que system no contenga intentos de override
    for i, inst in enumerate(instrucciones):
        if inst.get("prioridad") == "system":
            det = detectar_inyeccion(inst.get("contenido", ""))
            if not det["seguro"]:
                problemas.append(f"system con inyección: {det['hallazgos']}")
    return {"ok": len(problemas) == 0, "problemas": problemas}
