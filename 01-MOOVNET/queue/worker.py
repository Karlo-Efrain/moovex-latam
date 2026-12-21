#!/usr/bin/env python3
"""MOOVNET Queue Worker — drena jobs async de jobs.db y los ejecuta.

El bus encola jobs cuando una ruta tiene `type: async` (POST /task -> 202).
Este worker toma el siguiente job 'queued', lo enruta al agente segun
05-CONFIG/routes.yaml y guarda el resultado/error en la base.

Uso:
    python3 worker.py            # loop continuo (systemd)
    python3 worker.py --once     # procesa un job y sale (tests)
"""
from __future__ import annotations

import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
import uuid

ROOT = "/home/opc/moovex-latam-v3"
sys.path.insert(0, f"{ROOT}/01-MOOVNET/queue")
sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/bus")

import jobqueue as q
import yamlutil
import logutil

LOG = logutil.get_logger("worker")
ROUTES = (yamlutil.load(f"{ROOT}/05-CONFIG/routes.yaml") or {}).get("routes", {})
POLL_S = float(os.environ.get("MOOVNET_WORKER_POLL", "2"))
DEFAULT_TIMEOUT = 60.0


def _forward(skill: str, payload: dict):
    """Envia el job al agente de la ruta y devuelve (resultado, error)."""
    route = ROUTES.get(skill) or {}
    agent = route.get("agent")
    port = route.get("port")
    if not agent or not port:
        return None, {"code": "E_NO_ROUTE",
                      "detail": f"Sin ruta para skill '{skill}'"}
    timeout = float(route.get("timeout_s", DEFAULT_TIMEOUT))
    env = {
        "id": str(uuid.uuid4()),
        "ts": q.now_iso(),
        "from": "moovnet",
        "to": agent,
        "type": "task.request",
        "payload": payload or {},
    }
    body = json.dumps(env).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/task", data=body,
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
        return (json.loads(raw) if raw else {}), None
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        return None, {"code": "E_AGENT_HTTP",
                      "detail": f"HTTP {e.code} de {agent}: {detail}"}
    except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as e:
        return None, {"code": "E_AGENT_DOWN",
                      "detail": f"Agente {agent} no responde: {e}"}
    except Exception as e:  # pragma: no cover
        return None, {"code": "E_INTERNAL", "detail": f"{type(e).__name__}: {e}"}


def process_one() -> bool:
    """Toma un job queued y lo ejecuta. True si proceso algo."""
    job = q.claim_next_job()
    if not job:
        return False
    job_id = job["id"]
    skill = job.get("skill") or ""
    payload = job.get("input") or {}
    LOG.info("job %s skill=%s -> ejecutando", job_id, skill)
    t0 = time.time()
    result, error = _forward(skill, payload)
    lat = int((time.time() - t0) * 1000)
    if error:
        q.update_job(job_id, status="failed", error=error)
        q.log_event(type="job.failed", job_id=job_id, skill=skill,
                    status="error", code=error.get("code"),
                    detail=error.get("detail"), latency_ms=lat)
        LOG.warning("job %s failed: %s", job_id, error)
    else:
        q.update_job(job_id, status="done", result=result)
        q.log_event(type="job.done", job_id=job_id, skill=skill,
                    status="ok", latency_ms=lat)
        LOG.info("job %s done (%dms)", job_id, lat)
    return True


def run_once() -> int:
    q.init()
    return 1 if process_one() else 0


def main() -> None:
    q.init()
    LOG.info("MOOVNET Worker arrancando (poll=%.1fs)", POLL_S)
    while True:
        try:
            if not process_one():
                time.sleep(POLL_S)
        except KeyboardInterrupt:
            LOG.info("Worker detenido")
            break
        except Exception as e:
            LOG.exception("Worker error: %s", e)
            time.sleep(POLL_S)


if __name__ == "__main__":
    if "--once" in sys.argv:
        run_once()
        sys.exit(0)
    main()
