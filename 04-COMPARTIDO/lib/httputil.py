"""Cliente HTTP común para llamar a agentes y APIs."""
import json
import socket
import urllib.request
import urllib.error

def post_json(url, payload, timeout=30, headers=None):
    """POST JSON. Devuelve (respuesta_dict, None) o (None, error_dict)."""
    body = json.dumps(payload).encode()
    hdrs = {"Content-Type": "application/json", "User-Agent": "MOOVEX/1.0"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=body, headers=hdrs, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read()), None
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read())
        except Exception:
            err = {"error": str(e)}
        return None, err
    except urllib.error.URLError as e:
        reason = getattr(e, "reason", e)
        if isinstance(reason, ConnectionRefusedError):
            return None, {"code": "E_AGENT_DOWN", "detail": f"connection refused {url}"}
        return None, {"code": "E_AGENT_DOWN", "detail": str(reason)}
    except socket.timeout:
        return None, {"code": "E_TIMEOUT", "detail": f"timeout {timeout}s {url}"}
    except Exception as e:
        return None, {"code": "E_INTERNAL", "detail": str(e)}
