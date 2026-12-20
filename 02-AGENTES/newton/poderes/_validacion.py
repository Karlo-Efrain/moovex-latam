"""Validaciones compartidas de Newton.

Fuente unica de verdad para validaciones de identificadores y planes que
usan varios poderes (routing_orchestration, workflow_management,
task_assignment, orchestrate). Evita definiciones duplicadas o ausentes
(la causa de un NameError cuando un modulo usaba una constante que solo
existia en otro modulo).
"""

from __future__ import annotations

import re

# Identificador valido de tarea: empieza alfanumerico, hasta 64 caracteres.
# Acepta letras, digitos, '_', '.', '-'.
RE_TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$")

# Identificador de workflow: igual forma que task_id.
RE_WORKFLOW_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,79}$")


def parece_task_id(x):
    """True si x tiene forma de task_id valido."""
    return isinstance(x, str) and bool(RE_TASK_ID.match(x.strip()))


def parece_workflow_id(x):
    """True si x tiene forma de workflow_id valido."""
    return isinstance(x, str) and bool(RE_WORKFLOW_ID.match(x.strip()))
