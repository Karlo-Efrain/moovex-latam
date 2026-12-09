"""O.R.B.I.E. — Agente técnico de MOOVEX LATAM v3."""
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Añadir PYTHONPATH para utilidades compartidas
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
sys.path.insert(0, "/home/opc/moovex-latam-v3/02-AGENTES/orbie/poderes")  # para import powers
import envelope
import logutil
import yamlutil
from skills import verify_book

# Cargar configuración
CONFIG_PATH = "/home/opc/moovex-latam-v3/02-AGENTES/orbie/config.yaml"
try:
    CONFIG = yamlutil.load(CONFIG_PATH)
except Exception as e:
    print("Error cargando config.yaml:", e)
    sys.exit(1)

AGENT = CONFIG.get("agent", {})
VERSION = AGENT.get("version", "0.1.0")
PORT = AGENT.get("port", 5101)
HOST = AGENT.get("bind", "127.0.0.1")
START_TIME = time.time()

# Logger
logger = logutil.get_logger("orbie")


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {
                "status": "ok",
                "agent": AGENT.get("name", "orbie"),
                "version": VERSION,
                "model": CONFIG["models"]["deepseek"]["model"],
                "uptime_s": int(time.time() - START_TIME),
                "skills": AGENT.get("skills", []),
                "poderes": AGENT.get("poderes", []),
            })
        elif self.path == "/config":
            self._send(200, CONFIG)
        elif self.path == "/metrics":
            import metrics_llm
            body, ct = metrics_llm.get_metrics_text()
            self.send_response(200)
            self.send_header("Content-Type", ct)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._send(404, {"error": "not_found"})

    def do_POST(self):
        if self.path == "/task":
            try:
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length).decode()
                data = json.loads(body)
            except Exception as e:
                self._send(400, {"error": "bad_request", "detail": str(e)})
                return

            skill = (data.get("payload") or {}).get("skill") or data.get("skill", "")
            texto = data.get("texto", "")

            if skill == "verify_book":
                try:
                    result = verify_book.run(texto, CONFIG)
                    self._send(200, {"status": "ok", "skill": skill, "data": result})
                except Exception as e:
                    self._send(500, {"status": "error", "skill": skill, "detail": str(e)})
            else:
                # Fallback: buscar en poderes (funciones poder_X(params))
                try:
                    import powers
                    poder_fn = getattr(powers, skill if skill.startswith("poder_") else "poder_" + skill, None)
                    if poder_fn is None:
                        self._send(404, {"status": "error", "detail": "skill no encontrado: " + skill})
                    else:
                        params = (data.get("payload") or {}).get("params") or data.get("params") or data
                        result = poder_fn(params)
                        if result.get("status") != "ok":
                            err = result.get("error", {})
                            self._send(200, {"status": "error", "skill": skill, "detail": err.get("detail", "unknown"), "code": err.get("code", "E_INTERNAL")})
                        else:
                            self._send(200, {"status": "ok", "skill": skill, "data": result.get("data", {})})
                except Exception as e2:
                    self._send(500, {"status": "error", "skill": skill, "detail": f"poder error: {e2}"})
        else:
            self._send(404, {"error": "not_found"})

    def log_message(self, format, *args):
        logger.info("%s - %s" % (self.address_string(), format % args))


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    logger.info("O.R.B.I.E. arrancando en %s:%d (v%s)" % (HOST, PORT, VERSION))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        logger.info("O.R.B.I.E. detenido")


if __name__ == "__main__":
    main()
