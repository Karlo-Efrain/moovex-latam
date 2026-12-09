#!/usr/bin/env python3.12
"""S.A.S.H.A. — backend HTTP (:5103). Patrón A.R.I.E.H."""

import json
import sys
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
sys.path.insert(0, str(BASE))
sys.path.insert(0, str(BASE / "poderes"))  # para import powers

CONFIG = yaml.safe_load((BASE / "config.yaml").read_text(encoding="utf-8"))
AGENT = CONFIG["agent"]
PORT = int(AGENT.get("port", 5103))
BIND = AGENT.get("bind", "127.0.0.1")

VALID_ACTORS = {"moovnet", "orbie", "arieh", "sasha", "neoh", "nexus"}
REQUIRED_ENVELOPE = ("id", "from", "to", "ts", "type")


def load_skill(name: str):
    mod_path = BASE / "skills" / f"{name}.py"
    if not mod_path.exists():
        raise FileNotFoundError(f"skill no encontrado: {name}")
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"sasha_skill_{name}", mod_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "run"):
        raise AttributeError(f"skill {name} no expone run(payload, effective_config)")
    return mod


def validate_envelope(env: dict):
    for k in REQUIRED_ENVELOPE:
        if k not in env:
            return f"envelope inválido: falta '{k}'"
    if env["from"] not in VALID_ACTORS:
        return f"actor 'from' no válido: {env['from']}"
    if env["to"] not in VALID_ACTORS:
        return f"actor 'to' no válido: {env['to']}"
    if env["to"] != "sasha":
        return f"envelope destinado a '{env['to']}', no a sasha"
    return None


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: dict):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def do_GET(self):
        if self.path == "/health":
            skills = [p.stem for p in (BASE / "skills").glob("*.py") if p.stem != "__init__"]
            return self._send(200, {"status": "ok", "agent": AGENT["name"], "version": AGENT.get("version"), "skills": skills, "poderes": AGENT.get("poderes", [])})
        if self.path == "/config":
            return self._send(200, CONFIG)
        if self.path == "/metrics":
            import metrics_llm
            body, ct = metrics_llm.get_metrics_text()
            self.send_response(200)
            self.send_header("Content-Type", ct)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/task":
            return self._send(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            env = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except Exception as e:
            return self._send(400, {"ok": False, "error": f"JSON inválido: {e}"})

        err = validate_envelope(env)
        if err:
            return self._send(400, {"ok": False, "error": err})

        payload = env.get("payload") or {}
        skill_name = payload.get("skill")
        if not skill_name:
            return self._send(400, {"ok": False, "error": "payload.skill requerido"})

        try:
            mod = load_skill(skill_name)
        except Exception as e:
            # Fallback: buscar en poderes (funciones poder_X(params))
            try:
                import powers
                poder_fn = getattr(powers, skill_name, None)
                if poder_fn is None:
                    return self._send(404, {"ok": False, "error": str(e)})
                params = payload.get("params") or {}
                result = poder_fn(params)
                if result.get("status") != "ok":
                    err = result.get("error", {})
                    return self._send(200, {"ok": False, "error": err.get("detail", "unknown"), "code": err.get("code", "E_INTERNAL")})
                return self._send(200, {"ok": True, "envelope_id": env["id"], "result": result.get("data", {})})
            except Exception as e2:
                traceback.print_exc()
                return self._send(500, {"ok": False, "error": f"poder error: {e2}"})


        effective_config = {**CONFIG, **(CONFIG.get("skills", {}).get(skill_name, {}) or {})}
        try:
            result = mod.run(payload, effective_config)
        except Exception as e:
            traceback.print_exc()
            return self._send(500, {"ok": False, "error": f"skill error: {e}"})

        return self._send(200, {"ok": True, "envelope_id": env["id"], "result": result})


def main():
    server = ThreadingHTTPServer((BIND, PORT), Handler)
    print(f"S.A.S.H.A. escuchando en http://{BIND}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    main()
