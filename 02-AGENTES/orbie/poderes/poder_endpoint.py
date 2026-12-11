"""Poder: poder_endpoint — Gestión de puntos de conexión (APIs externas).

Spec: 00-DOCS/specs/poder_endpoint.md v1.0.0
Responsable: ORBIE
"""
import json
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

ROOT = Path("/home/opc/moovex-latam-v3")
CATALOG_PATH = ROOT / "05-CONFIG" / "endpoints.yaml"
LOG_PATH = ROOT.parent / "moovex-runtime" / "logs" / "endpoint_calls.jsonl"


def _ok(data):
    return {"status": "ok", "poder": "poder_endpoint", "data": data}


def _error(code, detail, retryable=False):
    return {
        "status": "error",
        "poder": "poder_endpoint",
        "error": {"code": code, "detail": detail, "retryable": retryable},
    }


def _cargar_catalogo():
    if not CATALOG_PATH.exists():
        return {}
    try:
        sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
        import yamlutil
        cfg = yamlutil.load(str(CATALOG_PATH))
        return cfg.get("endpoints", {}) or {}
    except Exception as e:
        print("WARN poder_endpoint: catalogo no cargado: " + str(e), file=sys.stderr)
        return {}


def _log_call(record):
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        record["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _http_request(url, metodo, payload, headers, timeout):
    try:
        data = json.dumps(payload).encode() if payload else None
        req = urllib.request.Request(url, data=data, method=metodo, headers=headers or {})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            try:
                return resp.status, json.loads(body), None
            except json.JSONDecodeError:
                return resp.status, {"raw": body}, None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(body), "HTTP " + str(e.code)
        except json.JSONDecodeError:
            return e.code, {"raw": body}, "HTTP " + str(e.code)
    except urllib.error.URLError as e:
        return 0, {}, "URLError: " + str(e.reason)
    except Exception as e:
        return 0, {}, type(e).__name__ + ": " + str(e)


def _accion_discover(params):
    catalogo = _cargar_catalogo()
    filtro = params.get("filtro", "todos")
    result = []
    for nombre, cfg in catalogo.items():
        proto = cfg.get("protocolo", "rest")
        if filtro != "todos" and proto != filtro:
            continue
        result.append({
            "id": nombre,
            "protocolo": proto,
            "url": cfg.get("url", ""),
            "critico": cfg.get("critico", False),
            "estado": "activo",
        })
    _log_call({"accion": "discover", "sistema_origen": params.get("sistema_origen"), "total": len(result)})
    return _ok({"endpoints": result, "total": len(result)})


def _accion_register(params):
    nombre = params.get("sistema_destino")
    if not nombre:
        return _error("E_BAD_REQUEST", "falta 'sistema_destino'")
    url = params.get("endpoint")
    if not url:
        return _error("E_BAD_REQUEST", "falta 'endpoint' (URL)")
    _log_call({"accion": "register", "sistema_origen": params.get("sistema_origen"), "sistema_destino": nombre})
    return _ok({
        "sistema_destino": nombre,
        "registrado": False,
        "nota": "v1.0.0 no persiste cambios. Edita 05-CONFIG/endpoints.yaml manualmente.",
    })


def _accion_validate(params):
    nombre = params.get("sistema_destino")
    if not nombre or nombre == "*":
        return _error("E_BAD_REQUEST", "falta 'sistema_destino' especifico para validate")
    catalogo = _cargar_catalogo()
    if nombre not in catalogo:
        return _error("E_NOT_FOUND", "endpoint '" + nombre + "' no registrado en el catalogo")
    cfg = catalogo[nombre]
    url = cfg.get("url", "")
    if not url:
        return _error("E_BAD_REQUEST", "endpoint '" + nombre + "' sin URL en el catalogo")
    auth = cfg.get("auth", {})
    headers = {}
    if auth.get("tipo") == "bearer" and auth.get("token_env"):
        token = os.environ.get(auth["token_env"], "")
        if token:
            headers["Authorization"] = "Bearer " + token
    validacion = params.get("validacion", {})
    timeout = validacion.get("timeout_s", 10)
    status, body, err = _http_request(url, "GET", None, headers, timeout)
    conectividad = err is None and 200 <= status < 400
    _log_call({
        "accion": "validate", "sistema_origen": params.get("sistema_origen"),
        "sistema_destino": nombre, "status_http": status, "ok": conectividad,
    })
    return _ok({
        "sistema_destino": nombre,
        "conectividad": conectividad,
        "auth_valida": bool(headers.get("Authorization")) or auth.get("tipo") == "none",
        "codigo_http": status,
        "error": err,
    })


def _accion_connect(params):
    nombre = params.get("sistema_destino")
    if not nombre:
        return _error("E_BAD_REQUEST", "falta 'sistema_destino'")
    catalogo = _cargar_catalogo()
    if nombre not in catalogo:
        return _error("E_NOT_FOUND", "endpoint '" + nombre + "' no registrado")
    cfg = catalogo[nombre]
    url = cfg.get("url", "")
    if not url:
        return _error("E_BAD_REQUEST", "endpoint '" + nombre + "' sin URL")
    metodo = params.get("metodo") or cfg.get("metodo", "POST")
    payload = params.get("payload")
    auth = cfg.get("auth", {})
    headers = {"Content-Type": "application/json"}
    if auth.get("tipo") == "bearer" and auth.get("token_env"):
        token = os.environ.get(auth["token_env"], "")
        if not token:
            return _error("E_AUTH", "falta " + auth["token_env"] + " en el entorno", retryable=False)
        headers["Authorization"] = "Bearer " + token
    validacion = params.get("validacion", {})
    timeout = validacion.get("timeout_s", 60)
    reintentos = validacion.get("reintentos", 0)
    backoff = validacion.get("backoff", "none")

    intento = 0
    while True:
        t0 = time.time()
        status, body, err = _http_request(url, metodo, payload, headers, timeout)
        latencia_ms = round((time.time() - t0) * 1000, 2)
        ok = err is None and 200 <= status < 400
        _log_call({
            "accion": "connect", "sistema_origen": params.get("sistema_origen"),
            "sistema_destino": nombre, "metodo": metodo, "status_http": status,
            "latencia_ms": latencia_ms, "ok": ok, "error": err, "intento": intento,
        })
        if ok or intento >= reintentos:
            if ok:
                return _ok({
                    "sistema_destino": nombre, "codigo_http": status,
                    "resultado": body, "latencia_ms": latencia_ms,
                    "reintentos_usados": intento,
                })
            if err and "URLError" in err:
                return _error("E_UNREACHABLE", err, retryable=True)
            if status == 429:
                return _error("E_RATE_LIMIT", "rate limit del endpoint", retryable=True)
            if status == 401 or status == 403:
                return _error("E_AUTH" if status == 401 else "E_FORBIDDEN", "HTTP " + str(status), retryable=False)
            return _error("E_BAD_RESPONSE", "HTTP " + str(status) + ": " + str(body), retryable=False)
        intento += 1
        if backoff == "exponential":
            time.sleep(2 ** intento)
        elif backoff == "linear":
            time.sleep(intento)


def _accion_monitor(params):
    nombre = params.get("sistema_destino")
    if not nombre or nombre == "*":
        return _error("E_BAD_REQUEST", "falta 'sistema_destino' especifico")
    return _ok({
        "sistema_destino": nombre,
        "nota": "v1.0.0: monitor es stub. Lee 06-LOGS/endpoint_calls.jsonl manualmente.",
    })


def _accion_diagnostic(params):
    nombre = params.get("sistema_destino")
    if not nombre:
        return _error("E_BAD_REQUEST", "falta 'sistema_destino'")
    return _ok({
        "sistema_destino": nombre,
        "diagnostico": "v1.0.0: diagnostic es stub. Implementar en v1.1.0.",
    })


def _accion_secure(params):
    nombre = params.get("sistema_destino")
    if not nombre:
        return _error("E_BAD_REQUEST", "falta 'sistema_destino'")
    catalogo = _cargar_catalogo()
    if nombre not in catalogo:
        return _error("E_NOT_FOUND", "endpoint '" + nombre + "' no registrado")
    auth = catalogo[nombre].get("auth", {})
    token_presente = False
    if auth.get("tipo") == "bearer" and auth.get("token_env"):
        token_presente = bool(os.environ.get(auth["token_env"]))
    return _ok({
        "sistema_destino": nombre,
        "auth_tipo": auth.get("tipo", "none"),
        "token_presente": token_presente,
        "nota": "v1.0.0: secure no hace request real, solo valida presencia de credenciales.",
    })


def _accion_disconnect(params):
    return _ok({
        "sistema_destino": params.get("sistema_destino"),
        "desconectado": True,
        "nota": "v1.0.0: no hay conexiones persistentes. Stub.",
    })


ACCIONES = {
    "discover": _accion_discover,
    "register": _accion_register,
    "validate": _accion_validate,
    "connect": _accion_connect,
    "monitor": _accion_monitor,
    "diagnostic": _accion_diagnostic,
    "secure": _accion_secure,
    "disconnect": _accion_disconnect,
}


def poder_endpoint(params: dict) -> dict:
    """Dispatcher principal. Ver spec 00-DOCS/specs/poder_endpoint.md."""
    if not isinstance(params, dict):
        return _error("E_BAD_REQUEST", "params debe ser dict")
    accion = params.get("accion")
    if not accion:
        return _error("E_BAD_REQUEST", "falta 'accion'")
    if accion not in ACCIONES:
        return _error("E_BAD_REQUEST", "accion desconocida: " + str(accion) + ". Validas: " + str(list(ACCIONES)))
    if not params.get("sistema_origen"):
        return _error("E_BAD_REQUEST", "falta 'sistema_origen'")
    try:
        return ACCIONES[accion](params)
    except Exception as e:
        return _error("E_INTERNAL", type(e).__name__ + ": " + str(e))
