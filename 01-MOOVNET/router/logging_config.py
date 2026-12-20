"""Logging estructurado para trazabilidad."""

import json
import sys
import time


def log(event: str, **kwargs):
    rec = {"ts": time.time(), "event": event}
    rec.update(kwargs)
    try:
        print(json.dumps(rec, ensure_ascii=False), file=sys.stderr, flush=True)
    except Exception:
        pass
