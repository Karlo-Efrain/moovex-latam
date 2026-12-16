"""Comunicación entre agentes — intercambio de tareas, resultados, colaboración."""
import sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import envelope
import httputil

def enviar_tarea(destino: str, puerto: int, skill: str, payload: dict,
                 timeout: int = 60) -> dict:
    """Envía un task.request a otro agente vía HTTP."""
    env = envelope.make("moovnet", destino, "task.request",
                        {"skill": skill, **payload})
    url = f"http://127.0.0.1:{puerto}/task"
    resp, err = httputil.post_json(url, env, timeout=timeout)
    if err:
        return {"ok": False, "error": err}
    return {"ok": True, "response": resp}

def solicitar_colaboracion(destino: str, puerto: int, contexto: dict,
                           timeout: int = 60) -> dict:
    """Solicita colaboración (segunda opinión) a otro agente."""
    return enviar_tarea(destino, puerto, "collaborate", contexto, timeout=timeout)

def health_check(destino: str, puerto: int) -> dict:
    """Verifica que un agente esté vivo."""
    import urllib.request
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{puerto}/health", timeout=5) as r:
            import json
            return {"ok": True, "health": json.loads(r.read())}
    except Exception as e:
        return {"ok": False, "error": str(e)}
