"""Gestión de fallbacks — alternativas cuando falla un motor o servicio."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import yamlutil

FAILURE_POLICY_PATH = "/home/opc/moovex-latam-v3/05-CONFIG/failure_policy.yaml"

def _load_failure_policy():
    try:
        return yamlutil.load(FAILURE_POLICY_PATH) or {}
    except Exception:
        return {}

def decidir(code: str, agente_actual: str, intentos: int = 0) -> dict:
    """Decide fallback según el código de error y el agente actual."""
    policy = _load_failure_policy()
    policies = policy.get("policies", {})
    p = policies.get(code)
    if not p:
        return {"ok": True, "accion": "ninguna", "razon": f"sin política para {code}"}

    if intentos >= p.get("retry", 0):
        fb = p.get("fallback", "none")
        if fb == "other_agent_same_skill":
            alt = p.get("alt_agents", {}).get(agente_actual, [])
            if alt:
                return {"ok": True, "accion": "fallback_agente", "nuevo_agente": alt[0],
                        "razon": f"{agente_actual} caído, probar {alt[0]}"}
            return {"ok": True, "accion": "ninguna", "razon": "sin agentes alternativos"}
        if fb == "ollama_local":
            ollama = policy.get("ollama_local", {})
            return {"ok": True, "accion": "fallback_ollama", "modelo": ollama.get("model", "qwen3.5:9b"),
                    "url": ollama.get("url", "http://127.0.0.1:11434")}
        return {"ok": True, "accion": "ninguna", "razon": f"fallback {fb}"}

    wait = p.get("wait_s", 0)
    return {"ok": True, "accion": "reintentar", "esperar_s": wait,
            "intentos_restantes": p.get("retry", 0) - intentos}

def listar_politicas() -> dict:
    """Lista las políticas de fallback configuradas."""
    policy = _load_failure_policy()
    return {"ok": True, "policies": policy.get("policies", {}), "ollama": policy.get("ollama_local", {})}
