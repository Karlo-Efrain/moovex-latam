#!/usr/bin/env python3.11
"""MOOVNET Bus — servidor HTTP del bus de mensajes (:5100)."""
import cgi
import hashlib
import io
import json
import os
import sys
import time
import uuid
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = "/home/opc/moovex-latam-v3"
sys.path.insert(0, f"{ROOT}/01-MOOVNET")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/queue")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/router")
sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/bus")
import envelope
import logutil
import yamlutil
import jobqueue as q
import business_api
import psycopg2

LOG = logutil.get_logger("moovnet")
AUDIT = logutil.get_logger("audit")
START_TIME = time.time()
VERSION = "0.2.0"
PORT = int(os.environ.get("MOOVNET_PORT", "5100"))
BIND = os.environ.get("BIND_HOST", "127.0.0.1")

ROUTES = yamlutil.load(f"{ROOT}/05-CONFIG/routes.yaml").get("routes", {})
# --- Validación de routes.yaml (Fase 2) ---
# Los cerebros son extensibles: se descubren en 02-AGENTES/<nombre>/main.py
# (variables PUERTO o PORT) en lugar de hardcodearlos.
import re as _re
_VALID_AGENTS = set()
_VALID_PORTS = set()
_AGENTES_DIR = f"{ROOT}/02-AGENTES"
if os.path.isdir(_AGENTES_DIR):
    for _d in sorted(os.listdir(_AGENTES_DIR)):
        _main = os.path.join(_AGENTES_DIR, _d, "main.py")
        if _d in ("shared", "harness") or not os.path.isfile(_main):
            continue
        try:
            with open(_main, encoding="utf-8", errors="ignore") as _f:
                _txt = _f.read()
        except OSError:
            continue
        _m = _re.search(r"^(?:PUERTO|PORT)\s*=\s*(\d{4,5})", _txt, _re.MULTILINE)
        if _m:
            _VALID_AGENTS.add(_d)
            _VALID_PORTS.add(int(_m.group(1)))
if not isinstance(ROUTES, dict):
    ROUTES = {}
for _name, _r in ROUTES.items():
    if not isinstance(_r, dict):
        sys.exit(f"routes.yaml invalido: ruta {_name} no es dict")
    for _k in ("agent", "port", "timeout_s"):
        if _k not in _r:
            sys.exit(f"routes.yaml invalido: ruta {_name} sin {_k}")
    if _r["agent"] not in _VALID_AGENTS:
        sys.exit(f"routes.yaml invalido: ruta {_name} agent desconocido")
    if _r["port"] not in _VALID_PORTS:
        sys.exit(f"routes.yaml invalido: ruta {_name} port fuera de rango")
# --- fin validacion ---


# PostgreSQL
PG = {
    "host": os.environ.get("PG_HOST", "127.0.0.1"),
    "port": int(os.environ.get("PG_PORT", "5432")),
    "user": os.environ.get("PG_USER", "moovex"),
    "password": os.environ.get("PG_PASSWORD", ""),
    "dbname": os.environ.get("PG_DATABASE", "moovex"),
}

UPLOAD_DIR = f"{ROOT}/../moovex-runtime/data/uploads"

# FIX OWASP A04: limite de tamano de upload
MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB

# FIX OWASP A05: lista blanca de MIME types
ALLOWED_MIME = {
    "image/png", "image/jpeg", "image/gif", "image/webp",
    "application/pdf",
    "text/plain", "text/csv",
    "application/json",
    "application/zip",
}


def pg_conn():
    return psycopg2.connect(**PG)


def _check_bus_token(handler):
    """FIX OWASP A01: valida X-Bus-Token si BUS_TOKEN esta configurado.
    Devuelve True si el request esta autorizado, False si no (y ya respondio 403)."""
    _bt = os.environ.get("BUS_TOKEN", "").strip()
    if not _bt:
        return True
    _ct = handler.headers.get("X-Bus-Token", "").strip()
    if _ct != _bt:
        handler._send(403, {"ok": False, "error": "X-Bus-Token invalido o ausente"})
        return False
    return True


class Handler(BaseHTTPRequestHandler):
    server_version = f"MOOVNET/{VERSION}"

    def log_message(self, fmt, *args):
        LOG.info("%s - %s", self.address_string(), fmt % args)

    def _send(self, code, body, ctype="application/json"):
        if isinstance(body, dict) or isinstance(body, list):
            body = json.dumps(body, ensure_ascii=False).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        # FIX OWASP A05: security headers
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(body)

    # ---------- GET ----------

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/clientes":
            if not _check_bus_token(self):
                return
            self._handle_clientes_get()
            return
        if path == "/ui" or path == "/":
            self._handle_ui()
            return

        if path == "/health":
            self._send(200, {
                "status": "ok", "service": "moovnet",
                "version": VERSION, "uptime_s": int(time.time() - START_TIME),
            })

        elif path == "/metrics":
            txt = (
                f"moovnet_uptime_seconds {int(time.time() - START_TIME)}\n"
                f'moovnet_version{{version="{VERSION}"}} 1\n'
            )
            self._send(200, txt, "text/plain; version=0.0.4")

        elif path.startswith("/task/"):
            job_id = path[len("/task/"):]
            job = q.get_job(job_id)
            if not job:
                self._send(404, {"error": "not_found", "job_id": job_id})
            else:
                self._send(200, job)

        elif path == "/audit":
            if not _check_bus_token(self):
                return
            from urllib.parse import parse_qs, urlparse
            params = parse_qs(urlparse(self.path).query)
            job_id = params.get("job_id", [None])[0]
            status = params.get("status", [None])[0]
            limit = int(params.get("limit", ["100"])[0])
            events = q.query_events(job_id=job_id, status=status, limit=limit)
            self._send(200, events)

        else:
            self._send(404, {"error": "not_found"})

    # ---------- POST ----------

    def do_POST(self):
        path = self.path.split("?")[0]
        if path == "/api/clientes":
            if not _check_bus_token(self):
                return
            self._handle_clientes_post()
        elif path == "/upload":
            if not _check_bus_token(self):
                return
            self._handle_upload()
        elif path == "/task":
            self._handle_task()
        else:
            self._send(404, {"error": "not_found"})

    def _handle_upload(self):
        ctype = self.headers.get("Content-Type", "")
        if "multipart/form-data" not in ctype:
            self._send(400, {"error": "E_BAD_REQUEST", "detail": "se espera multipart/form-data"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        # FIX OWASP A04: limite de tamano de upload
        if length > MAX_UPLOAD_BYTES:
            self._send(413, {"error": "E_PAYLOAD_TOO_LARGE", "detail": f"max {MAX_UPLOAD_BYTES} bytes"})
            return
        body = self.rfile.read(length)
        fs = cgi.FieldStorage(
            fp=io.BytesIO(body),
            headers=self.headers,
            environ={"REQUEST_METHOD": "POST", "CONTENT_TYPE": ctype},
        )
        if "file" not in fs:
            self._send(400, {"error": "E_BAD_REQUEST", "detail": "falta campo 'file'"})
            return
        item = fs["file"]
        data = item.file.read()
        raw_filename = item.filename or "upload.bin"
        # FIX OWASP A01: path traversal (rechaza .. y / en el original, luego sanitiza)
        if ".." in raw_filename or "/" in raw_filename or "\\" in raw_filename:
            self._send(400, {"error": "E_BAD_REQUEST", "detail": "filename invalido"})
            return
        filename = os.path.basename(raw_filename)
        if not filename or filename in (".", ".."):
            self._send(400, {"error": "E_BAD_REQUEST", "detail": "filename invalido"})
            return
        # FIX OWASP A05: validacion de MIME type (lista blanca)
        if item.type and item.type not in ALLOWED_MIME:
            self._send(415, {"error": "E_UNSUPPORTED_MEDIA_TYPE", "detail": f"mime no permitido: {item.type}"})
            return
        file_id = str(uuid.uuid4())
        sha256 = hashlib.sha256(data).hexdigest()

        target_dir = f"{UPLOAD_DIR}/{file_id}"
        os.makedirs(target_dir, exist_ok=True)
        target = f"{target_dir}/{filename}"
        with open(target, "wb") as f:
            f.write(data)

        try:
            with pg_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "INSERT INTO documents (id, file_id, filename, mime, size_bytes, sha256, metadata) "
                        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                        (str(uuid.uuid4()), file_id, filename, item.type, len(data), sha256, "{}"),
                    )
        except Exception as e:
            LOG.exception("upload: error insertando en PostgreSQL: %s", e)

        AUDIT.info("upload file_id=%s filename=%s size=%d", file_id, filename, len(data))
        self._send(201, {
            "file_id": file_id,
            "filename": filename,
            "size_bytes": len(data),
            "sha256": sha256,
            "stored_at": target,
        })

    def _handle_clientes_post(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            tenant_id = "00000000-0000-0000-0000-000000000001"
            res = business_api.crear_cliente(tenant_id, body)
            if res.get("status") == "ok":
                self._send(201, res)
            else:
                self._send(400, res)
        except Exception as e:
            self._send(500, {"status": "error", "detail": str(e)})

    def _handle_clientes_get(self):
        try:
            tenant_id = "00000000-0000-0000-0000-000000000001"
            res = business_api.listar_clientes(tenant_id)
            self._send(200, res)
        except Exception as e:
            self._send(500, {"status": "error", "detail": str(e)})

    def _handle_ui(self):
        try:
            with open("/home/opc/moovex-latam-v3/00NACION-Z/ui-clientes.html", "rb") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except Exception as e:
            self._send(500, {"error": "ui_no_encontrada", "detail": str(e)})

    def _handle_task(self):
        # --- Verificacion X-Bus-Token (Fase 2.4) ---
        _bus_token = os.environ.get("BUS_TOKEN", "").strip()
        if _bus_token:
            _client_token = self.headers.get("X-Bus-Token", "").strip()
            if _client_token != _bus_token:
                self._send(403, {"ok": False, "error": "X-Bus-Token invalido o ausente"})
                return
        # --- fin verificacion ---
        length = int(self.headers.get("Content-Length", "0"))
        # Limite de body en /task (antes no tenia limite: un body gigante
        # agotaba memoria). Mismo tope que /upload.
        if length > MAX_UPLOAD_BYTES:
            self._send(413, {"error": "E_PAYLOAD_TOO_LARGE",
                             "detail": f"max {MAX_UPLOAD_BYTES} bytes"})
            return
        raw = self.rfile.read(length) if length else b"{}"
        try:
            req = json.loads(raw)
            envelope.validate(req)
        except Exception as e:
            AUDIT.warning("task invalid: %s", e)
            self._send(400, {"error": "E_BAD_REQUEST", "detail": str(e)})
            return

        skill = (req.get("payload") or {}).get("skill")
        route = ROUTES.get(skill, {})

        if route.get("type") == "async":
            job_id = q.enqueue(skill, req["payload"])
            q.log_event(type="job.queued", job_id=job_id, skill=skill, status="ok")
            AUDIT.info("task async id=%s job_id=%s skill=%s", req["id"], job_id, skill)
            self._send(202, {"job_id": job_id, "status": "queued", "skill": skill})
            return

        # sync: forward real al cerebro (Fase 3 - H3)
        _agent = route.get("agent")
        _port = route.get("port")
        _timeout = float(route.get("timeout_s", 30))
        _corr_id = str(uuid.uuid4())
        AUDIT.info("task.sync id=%s corr=%s from=%s agent=%s skill=%s",
                   req["id"], _corr_id, req["from"], _agent, skill)

        if not _agent or not _port:
            _err = envelope.make(
                "moovnet", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_NO_ROUTE",
                 "message": f"Sin ruta para skill '{skill}'"},
            )
            AUDIT.warning("task.error id=%s code=E_NO_ROUTE skill=%s", req["id"], skill)
            self._send(200, _err)
            return

        # Construir el forward: mismo payload, from reescrito a moovnet
        _fwd = {
            "id": req["id"],
            "ts": req.get("ts"),
            "from": "moovnet",
            "to": _agent,
            "type": req.get("type", "task.request"),
            "payload": req.get("payload") or {},
        }
        # Preservar from original para trazabilidad
        _orig_from = req.get("from")
        if _orig_from and _orig_from != "moovnet":
            _fwd["payload"] = dict(_fwd["payload"])
            _fwd["payload"]["original_from"] = _orig_from
        _fwd["correlation_id"] = _corr_id

        _url = f"http://127.0.0.1:{_port}/task"
        try:
            _body = json.dumps(_fwd).encode("utf-8")
            _r = urllib.request.Request(
                _url, data=_body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(_r, timeout=_timeout) as _resp:
                _raw = _resp.read()
            _res = json.loads(_raw) if _raw else {}
            AUDIT.info("task.sync.ok id=%s corr=%s agent=%s http=200",
                       req["id"], _corr_id, _agent)
            self._send(200, _res)
        except urllib.error.HTTPError as _he:
            _detail = _he.read().decode("utf-8", "replace")[:500]
            _err = envelope.make(
                "moovnet", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_AGENT_HTTP",
                 "message": f"HTTP {_he.code} de {_agent}: {_detail}"},
            )
            AUDIT.warning("task.error id=%s corr=%s code=E_AGENT_HTTP agent=%s http=%s",
                          req["id"], _corr_id, _agent, _he.code)
            self._send(200, _err)
        except (urllib.error.URLError, TimeoutError, OSError) as _ce:
            _err = envelope.make(
                "moovnet", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_AGENT_DOWN",
                 "message": f"Agente {_agent} no responde: {_ce}"},
            )
            AUDIT.warning("task.error id=%s corr=%s code=E_AGENT_DOWN agent=%s detail=%s",
                          req["id"], _corr_id, _agent, _ce)
            self._send(200, _err)
        except Exception as _e:
            _err = envelope.make(
                "moovnet", req["from"], "task.error",
                {"task_id": req["id"], "code": "E_INTERNAL",
                 "message": f"Error en forward: {_e}"},
            )
            AUDIT.warning("task.error id=%s corr=%s code=E_INTERNAL detail=%s",
                          req["id"], _corr_id, _e)
            self._send(200, _err)


def main():
    LOG.info("MOOVNET Bus arrancando en %s:%s (v%s)", BIND, PORT, VERSION)
    httpd = ThreadingHTTPServer((BIND, PORT), Handler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        LOG.info("MOOVNET Bus detenido")
        httpd.server_close()


if __name__ == "__main__":
    q.init()
    main()
