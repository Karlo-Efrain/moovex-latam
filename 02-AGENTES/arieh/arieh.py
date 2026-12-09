"""A.R.I.E.H. — Agente de análisis cuantitativo e inversión."""
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = "/home/opc/moovex-latam-v3"
AGENT_DIR = f"{ROOT}/02-AGENTES/arieh"
sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
sys.path.insert(0, AGENT_DIR)
sys.path.insert(0, f"{AGENT_DIR}/poderes")
import envelope
import logutil
import yamlutil
from skills import quantitative_intelligence, investment_intelligence, design_svg, investigar, aprender, escuchar, matematicas, estadisticas, cuantitativo, mercados, investigacion_financiera, analisis_tecnico, salud_pockets, ciclos_mercado, sec_institucional, conocimiento_mercado, teorias_trading, estrategias, financial_intelligence, analista_llm

CONFIG = yamlutil.load(f"{AGENT_DIR}/config.yaml")
AGENT = CONFIG.get("agent", {})
LOG_CFG = CONFIG.get("logging", {})

LOG = logutil.get_logger(LOG_CFG.get("channel", "agentes"))
START_TIME = time.time()
VERSION = AGENT.get("version", "0.1.0")
PORT = int(os.environ.get("ARIEH_PORT", AGENT.get("port", 5102)))
BIND = os.environ.get("BIND_HOST", AGENT.get("bind", "127.0.0.1"))

# Mapa de skills disponibles (skills de negocio, con .analizar())
SKILLS = {
    "quantitative_intelligence": quantitative_intelligence,
    "investment_intelligence": investment_intelligence,
    "design_svg": design_svg,
    "investigar": investigar,
    "aprender": aprender,
    "escuchar": escuchar,
    "matematicas": matematicas,
    "estadisticas": estadisticas,
    "cuantitativo": cuantitativo,
    "mercados": mercados,
    "investigacion_financiera": investigacion_financiera,
    "analisis_tecnico": analisis_tecnico,
    "salud_pockets": salud_pockets,
    "ciclos_mercado": ciclos_mercado,
    "sec_institucional": sec_institucional,
    "conocimiento_mercado": conocimiento_mercado,
    "teorias_trading": teorias_trading,
    "estrategias": estrategias,
    "financial_intelligence": financial_intelligence,
    "analista_llm": analista_llm,
}


class Handler(BaseHTTPRequestHandler):
    server_version = f"ARIEH/{VERSION}"

    def log_message(self, fmt, *args):
        LOG.info("%s - %s", self.address_string(), fmt % args)

    def _send(self, code, body, ctype="application/json"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {
                "status": "ok", "agent": AGENT.get("name", "arieh"),
                "version": VERSION, "model": CONFIG["models"]["ollama"]["model"],
                "uptime_s": int(time.time() - START_TIME),
                "skills": list(SKILLS.keys()),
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
        if self.path != "/task":
            self._send(404, {"error": "not_found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            req = json.loads(raw)
            envelope.validate(req)
        except Exception as e:
            self._send(400, {"error": "E_BAD_REQUEST", "detail": str(e)})
            return

        payload = req.get("payload") or {}
        skill_name = payload.get("skill")
        if not skill_name:
            return self._send(400, {"ok": False, "error": "payload.skill requerido"})
        LOG.info("task id=%s skill=%s from=%s", req["id"], skill_name, req["from"])

        # 1) Buscar en SKILLS (skills de negocio, con .analizar())
        skill = SKILLS.get(skill_name)
        if skill is not None:
            try:
                skill_cfg = CONFIG.get("skills", {}).get(skill_name, {})
                effective_config = dict(CONFIG)
                effective_config["max_tokens"] = skill_cfg.get("max_tokens", 2000)
                effective_config["timeout_s"] = skill_cfg.get("timeout_s", 60)
                result = skill.analizar(payload, effective_config)
            except Exception as e:
                LOG.exception("task falló: %s", e)
                self._send(200, envelope.make(
                    "arieh", req["from"], "task.error",
                    {"task_id": req["id"], "code": "E_INTERNAL", "message": str(e)},
                ))
                return
            if not result.get("ok") and result.get("status") != "ok":
                self._send(200, envelope.make(
                    "arieh", req["from"], "task.error",
                    {"task_id": req["id"], "code": result.get("code", "E_INTERNAL"),
                     "message": result.get("detail", "unknown")},
                ))
                return
            self._send(200, envelope.make(
                "arieh", req["from"], "task.result",
                {"task_id": req["id"], **result["data"]},
            ))
            return

        # 2) Buscar en poderes (funciones poder_X(params))
        import powers
        poder_fn = getattr(powers, skill_name, None)
        if poder_fn is None:
            self._send(200, envelope.make(
                "arieh", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_BAD_REQUEST",
                 "message": f"skill desconocido: {skill_name}"},
            ))
            return
        try:
            params = payload.get("params") or {}
            result = poder_fn(params)
        except Exception as e:
            LOG.exception("poder falló: %s", e)
            self._send(200, envelope.make(
                "arieh", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_INTERNAL", "message": str(e)},
            ))
            return
        if result.get("status") != "ok":
            err = result.get("error", {})
            self._send(200, envelope.make(
                "arieh", req["from"], "task.error",
                {"task_id": req["id"],
                 "code": err.get("code", "E_INTERNAL"),
                 "message": err.get("detail", "unknown")},
            ))
            return
        self._send(200, envelope.make(
            "arieh", req["from"], "task.result",
            {"task_id": req["id"], **result.get("data", {})},
        ))


def main():
    LOG.info("A.R.I.E.H. arrancando en %s:%s (v%s) con skills: %s",
             BIND, PORT, VERSION, list(SKILLS.keys()))
    httpd = ThreadingHTTPServer((BIND, PORT), Handler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        LOG.info("A.R.I.E.H. detenido")
        httpd.server_close()


if __name__ == "__main__":
    main()
