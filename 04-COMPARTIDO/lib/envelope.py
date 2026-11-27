"""Envelope común del protocolo MOOVNET ↔ agentes.
Ver 00NACION-Z/08-ARQUITECTURA_MOOVNET/protocolo.md
"""
import json
import uuid
from datetime import datetime, timezone

VALID_ACTORS = {"moovnet", "orbie", "arieh", "sasha", "neoh", "nexus"}
VALID_TYPES = {
    "task.request", "task.result", "task.error",
    "health.ping", "health.pong",
    "audit.event", "audit.ack",
}

def now_iso():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def make(frm, to, mtype, payload=None):
    if frm not in VALID_ACTORS:
        raise ValueError(f"from inválido: {frm}")
    if to not in VALID_ACTORS:
        raise ValueError(f"to inválido: {to}")
    if mtype not in VALID_TYPES:
        raise ValueError(f"type inválido: {mtype}")
    return {
        "id": str(uuid.uuid4()),
        "ts": now_iso(),
        "from": frm,
        "to": to,
        "type": mtype,
        "payload": payload or {},
        "signature": None,
    }

def to_json(env):
    return json.dumps(env, ensure_ascii=False)

def from_json(s):
    return json.loads(s)

def validate(env):
    for k in ("id", "ts", "from", "to", "type"):
        if k not in env:
            raise ValueError(f"falta campo: {k}")
    if env["from"] not in VALID_ACTORS:
        raise ValueError(f"from inválido: {env['from']}")
    if env["to"] not in VALID_ACTORS:
        raise ValueError(f"to inválido: {env['to']}")
    if env["type"] not in VALID_TYPES:
        raise ValueError(f"type inválido: {env['type']}")
    return True
