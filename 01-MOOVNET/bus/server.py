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
VERSION = "0.3.0"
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
AUDIT_LIMIT_MAX = int(os.environ.get("MOOVNET_AUDIT_LIMIT", "1000"))

# FIX OWASP A05: lista blanca de MIME types
ALLOWED_MIME = {
    "image/png", "image/jpeg", "image/gif", "image/webp",
    "application/pdf",
    "text/plain", "text/csv",
    "application/json",
    "application/zip",
}


MOOVNET_UI_HTML = r'''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>MOOVNET Bus</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
 body{font-family:system-ui,-apple-system,sans-serif;margin:0;background:#0f1419;color:#e6e6e6}
 header{padding:18px 24px;background:#161b22;border-bottom:1px solid #30363d}
 h1{margin:0;font-size:18px} .muted{color:#8b949e;font-size:12px}
 main{padding:20px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}
 .card{background:#161b22;border:1px solid #30363d;border-radius:10px;padding:16px}
 .card h2{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#8b949e;margin:0 0 12px}
 table{width:100%;border-collapse:collapse;font-size:13px}
 th,td{text-align:left;padding:6px 8px;border-bottom:1px solid #21262d}
 th{color:#8b949e;font-weight:500;font-size:11px;text-transform:uppercase}
 .ok{color:#3fb950} .down{color:#f85149} .pill{padding:2px 8px;border-radius:999px;font-size:11px;background:#21262d}
 code{background:#21262d;padding:1px 6px;border-radius:4px;font-size:12px}
</style></head><body>
<header><h1>MOOVNET Bus</h1>
<div class="muted">v0.3.0 &middot; <span id="up"></span></div></header>
<main>
 <div class="card"><h2>Cerebros</h2><table id="ag"><tr><th>Nombre</th><th>Rol</th><th>Puerto</th><th>Estado</th></tr></table></div>
 <div class="card"><h2>Rutas</h2><table id="rt"><tr><th>Skill</th><th>Agente</th><th>Puerto</th><th>Timeout</th></tr></table></div>
 <div class="card"><h2>Bus</h2><table id="bm"></table></div>
</main>
<script>
async function j(u,f){try{const r=await fetch(u);return await r.json()}catch(e){return {error:String(e)}}}
(async()=>{
 const d=j('/health/detalle');
 const h=await j('/health/detalle');
 document.getElementById('up').textContent='uptime '+Math.floor(h.uptime_s||0)+'s';
 const ag=document.getElementById('ag');
 for(const c of (h.cerebros||[])){
   const tr=document.createElement('tr');
   tr.innerHTML='<td>'+c.nombre+'</td><td>'+(c.rol||'-')+'</td><td>'+c.puerto+
     '</td><td class="'+(c.vivo?'ok':'down')+'">'+(c.vivo?'vivo':'caido')+'</td>';
   ag.appendChild(tr);
 }
 const rt=document.getElementById('rt');
 for(const [k,r] of Object.entries(h.rutas||{})){
   const tr=document.createElement('tr');
   tr.innerHTML='<td>'+k+'</td><td>'+r.agent+'</td><td>'+r.port+'</td><td>'+r.timeout_s+'s</td>';
   rt.appendChild(tr);
 }
 const bm=document.getElementById('bm');
 for(const [k,v] of Object.entries(h.bus||{})){
   const tr=document.createElement('tr');
   tr.innerHTML='<td>'+k+'</td><td><code>'+JSON.stringify(v)+'</code></td>';
   bm.appendChild(tr);
 }
})();
</script></body></html>'''


RATE_LIMIT_WINDOW_S = 60
# CORS: por defecto permitido (lo consumen la UI y clientes locales).
# En produccion se puede restringir con MOOVNET_CORS_ORIGINS (coma-separado).
CORS_ORIGINS = [o.strip() for o in os.environ.get(
    "MOOVNET_CORS_ORIGINS", "*").split(",") if o.strip()]


RATE_LIMIT_MAX = int(os.environ.get("MOOVNET_RATE_LIMIT", "240"))
_rate_buckets = {}


def _rate_allowed(handler):
    """Rate limit basico por IP (ventana fija). Devuelve True si pasa."""
    if RATE_LIMIT_MAX <= 0:
        return True
    ip = handler.client_address[0] if handler.client_address else "?"
    now = time.time()
    bucket = _rate_buckets.get(ip)
    if not bucket or now - bucket[0] > RATE_LIMIT_WINDOW_S:
        _rate_buckets[ip] = [now, 1]
        return True
    bucket[1] += 1
    if bucket[1] > RATE_LIMIT_MAX:
        handler._send(429, {"error": "E_RATE_LIMIT",
                            "detail": "demasiadas peticiones"})
        return False
    return True


DEFAULT_TENANT_ID = os.environ.get(
    "MOOVNET_DEFAULT_TENANT", "00000000-0000-0000-0000-000000000001")


def _tenant_id(handler):
    """Resuelve el tenant del request: header X-Tenant-Id > default.

    Antes era una constante hardcodeada en los dos handlers. Ahora el
    cliente puede mandar X-Tenant-Id y, si no, se usa el tenant default
    (configurable por MOOVNET_DEFAULT_TENANT).
    """
    tid = (handler.headers.get("X-Tenant-Id") or "").strip()
    if not tid:
        return DEFAULT_TENANT_ID
    # validar que el tenant existe (evita listas vacias silenciosas)
    try:
        with pg_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1 FROM tenants WHERE id = %s", (tid,))
                if cur.rowcount == 0:
                    return None
    except Exception:
        return tid
    return tid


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
        origin = self.headers.get("Origin", "")
        if CORS_ORIGINS and ("*" in CORS_ORIGINS or origin in CORS_ORIGINS):
            allow = "*" if "*" in CORS_ORIGINS else origin
            self.send_header("Access-Control-Allow-Origin", allow)
            self.send_header("Access-Control-Allow-Headers",
                             "Content-Type, X-Bus-Token, X-Tenant-Id")
            self.send_header("Access-Control-Allow-Methods",
                             "GET, POST, OPTIONS")
            self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()
        self.wfile.write(body)

    # ---------- GET ----------

    def do_GET(self):
        if not _rate_allowed(self):
            return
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

        elif path == "/health/detalle":
            self._send(200, self._health_detalle())

        elif path == "/metrics":
            self._send(200, self._metrics_txt(), "text/plain; version=0.0.4")

        elif path.startswith("/task/"):
            # Requiere token: el estado de un job puede contener datos
            if not _check_bus_token(self):
                return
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
            try:
                limit = int(params.get("limit", ["100"])[0])
            except (TypeError, ValueError):
                limit = 100
            limit = max(1, min(limit, AUDIT_LIMIT_MAX))  # tope
            events = q.query_events(job_id=job_id, status=status, limit=limit)
            self._send(200, events)

        else:
            self._send(404, {"error": "not_found"})

    # ---------- OPTIONS (CORS preflight) ----------

    def do_OPTIONS(self):
        self.send_response(204)
        origin = self.headers.get("Origin", "")
        if CORS_ORIGINS and ("*" in CORS_ORIGINS or origin in CORS_ORIGINS):
            allow = "*" if "*" in CORS_ORIGINS else origin
            self.send_header("Access-Control-Allow-Origin", allow)
            self.send_header("Access-Control-Allow-Headers",
                             "Content-Type, X-Bus-Token, X-Tenant-Id")
            self.send_header("Access-Control-Allow-Methods",
                             "GET, POST, OPTIONS")
            self.send_header("Access-Control-Max-Age", "600")
        self.send_header("Content-Length", "0")
        self.end_headers()

    # ---------- POST ----------

    def do_POST(self):
        if not _rate_allowed(self):
            return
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

    # ---------- observabilidad ----------

    def _cerebros_vivos(self):
        """Descubre cerebros (02-AGENTES/*) y consulta su /health."""
        import re as _r
        out = []
        base = f"{ROOT}/02-AGENTES"
        try:
            names = sorted(os.listdir(base))
        except OSError:
            return out
        for name in names:
            main = os.path.join(base, name, "main.py")
            if not os.path.isfile(main):
                continue
            try:
                txt = open(main, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            m = _r.search(r"^(?:PUERTO|PORT)\s*=\s*(\d{4,5})", txt, _r.MULTILINE)
            if not m:
                continue
            port = int(m.group(1))
            item = {"nombre": name, "puerto": port, "vivo": False}
            try:
                with urllib.request.urlopen(
                        f"http://127.0.0.1:{port}/health", timeout=2) as r:
                    h = json.loads(r.read() or b"{}")
                item["vivo"] = True
                item.update({k: h.get(k) for k in ("rol", "version") if h.get(k)})
            except Exception:
                pass
            out.append(item)
        return out

    def _health_detalle(self):
        return {
            "status": "ok", "service": "moovnet", "version": VERSION,
            "uptime_s": int(time.time() - START_TIME),
            "cerebros": self._cerebros_vivos(),
            "rutas": ROUTES,
            "bus": {"puerto": PORT, "bind": BIND,
                    "ultimo_error": getattr(self, "_ultimo_error", None)},
        }

    def _metrics_txt(self):
        up = int(time.time() - START_TIME)
        lines = [
            f"moovnet_uptime_seconds {up}",
            f'moovnet_version{{version="{VERSION}"}} 1',
        ]
        try:
            stats = q.stats() if hasattr(q, "stats") else None
        except Exception:
            stats = None
        if isinstance(stats, dict):
            for k, v in stats.items():
                if isinstance(v, (int, float)):
                    lines.append(f"moovnet_jobs_{k} {v}")
        for c in self._cerebros_vivos():
            lines.append(
                'moovnet_cerebro_vivo{nombre="%s",puerto="%d"} %d'
                % (c["nombre"], c["puerto"], 1 if c["vivo"] else 0))
        return "\n".join(lines) + "\n"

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

        # --- Pipeline: extraer texto y trocear (pipeline/ + extractors + chunking) ---
        # Antes solo se guardaba el archivo. Ahora se le pasa del pipeline
        # para que quede metadata del documento (texto_len, chunks, paginas).
        meta = {}
        try:
            import sys as _sys
            if f"{ROOT}/01-MOOVNET" not in _sys.path:
                _sys.path.insert(0, f"{ROOT}/01-MOOVNET")
            from pipeline import ingestar
            res = ingestar(target)
            chunks = res.get("chunks") or []
            meta = {
                "texto_len": res.get("texto_len", 0),
                "chunks": len(chunks),
                "paginas": res.get("paginas"),
                "extract_ok": True,
            }
            AUDIT.info("upload.pipeline file_id=%s texto_len=%s chunks=%s",
                       file_id, meta["texto_len"], meta["chunks"])
        except Exception as e:
            meta = {"extract_ok": False, "extract_error": str(e)[:300]}

        try:
            with pg_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "INSERT INTO documents (id, file_id, filename, mime, size_bytes, sha256, metadata) "
                        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                        (str(uuid.uuid4()), file_id, filename, item.type, len(data),
                         sha256, json.dumps(meta)),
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
            "pipeline": meta,
        })

    def _handle_clientes_post(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            tenant_id = _tenant_id(self)
            if tenant_id is None:
                self._send(400, {"status": "error",
                                 "detail": "tenant (X-Tenant-Id) no existe"})
                return
            res = business_api.crear_cliente(tenant_id, body)
            if res.get("status") == "ok":
                self._send(201, res)
            else:
                self._send(400, res)
        except Exception as e:
            self._send(500, {"status": "error", "detail": str(e)})

    def _handle_clientes_get(self):
        try:
            tenant_id = _tenant_id(self)
            if tenant_id is None:
                self._send(400, {"status": "error",
                                 "detail": "tenant (X-Tenant-Id) no existe"})
                return
            res = business_api.listar_clientes(tenant_id)
            self._send(200, res)
        except Exception as e:
            self._send(500, {"status": "error", "detail": str(e)})

    def _handle_ui(self):
        """Panel del bus (HTML propio; ya no depende de 00NACION-Z)."""
        body = MOOVNET_UI_HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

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
    # backlog configurable (default 5 de http.server es muy bajo)
    ThreadingHTTPServer.request_queue_size = int(
        os.environ.get("MOOVNET_BACKLOG", "64"))
    httpd = ThreadingHTTPServer((BIND, PORT), Handler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        LOG.info("MOOVNET Bus detenido")
        httpd.server_close()


if __name__ == "__main__":
    q.init()
    main()
