"""MOOVNET Bus — servidor HTTP (:5100) con endpoints async.

Fase 1.5:
  - POST /upload         -> recibe archivo, guarda en 09-DATA/uploads, inserta en PostgreSQL
  - POST /task           -> async (encola) o sync (llama agente)
  - GET  /task/<job_id>  -> estado del job
  - GET  /audit          -> eventos del audit log
  - GET  /health, /metrics
"""
import json
import os
import sys
import time
import uuid
import hashlib
import cgi
import io
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = "/home/opc/moovex-latam-v3"
sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/queue")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/router")
import envelope
import logutil
import yamlutil
import jobqueue as q
import psycopg2

LOG = logutil.get_logger("moovnet")
AUDIT = logutil.get_logger("audit")
START_TIME = time.time()
VERSION = "0.2.0"
PORT = int(os.environ.get("MOOVNET_PORT", "5100"))
BIND = os.environ.get("BIND_HOST", "127.0.0.1")

ROUTES = yamlutil.load(f"{ROOT}/05-CONFIG/routes.yaml").get("routes", {})

# PostgreSQL
PG = {
    "host": os.environ.get("PG_HOST", "127.0.0.1"),
    "port": int(os.environ.get("PG_PORT", "5432")),
    "user": os.environ.get("PG_USER", "moovex"),
    "password": os.environ.get("PG_PASSWORD", ""),
    "dbname": os.environ.get("PG_DATABASE", "moovex"),
}

UPLOAD_DIR = f"{ROOT}/09-DATA/uploads"


def pg_conn():
    return psycopg2.connect(**PG)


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
        self.end_headers()
        self.wfile.write(body)

    # ---------- GET ----------

    def do_GET(self):
        path = self.path.split("?")[0]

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
        if path == "/upload":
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
        filename = item.filename or "upload.bin"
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

    def _handle_task(self):
        length = int(self.headers.get("Content-Length", "0"))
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

        # sync: no hay agentes aún -> E_AGENT_DOWN
        AUDIT.info("task.request id=%s from=%s skill=%s", req["id"], req["from"], skill)
        err = envelope.make(
            "moovnet", req["from"], "task.error",
            {"task_id": req["id"], "code": "E_AGENT_DOWN",
             "message": f"Agente {route.get('agent', '?')} no construido aún"},
        )
        AUDIT.info("task.error id=%s code=E_AGENT_DOWN", req["id"])
        self._send(200, err)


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
