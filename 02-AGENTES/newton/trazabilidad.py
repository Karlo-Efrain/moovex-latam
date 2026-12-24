"""Correlacion de peticiones de Newton mediante request_id contextual."""
from __future__ import annotations

import uuid
from contextvars import ContextVar

_REQUEST_ID = ContextVar("newton_request_id", default=None)


def nuevo_id():
    return "ntn-" + uuid.uuid4().hex[:20]


def get_request_id():
    return _REQUEST_ID.get()


def set_request_id(valor=None):
    rid = str(valor).strip()[:128] if valor else nuevo_id()
    if not rid:
        rid = nuevo_id()
    token = _REQUEST_ID.set(rid)
    return rid, token


def reset(token):
    _REQUEST_ID.reset(token)
