"""Guardrails de Einstein - 5 capas: guardarrail, RLHF, adversarial, sanitizacion, sandboxing.

API publica:
  evaluar(poder_nombre, args, contexto) -> dict
  sanitizar(texto) -> str
  registrar_rlhf(evento) -> None
  cargar_casos_adversariales() -> list[dict]
  sandbox_reglas(poder_nombre) -> dict

Carga reglas desde security/guardrails/reglas.json y patrones desde
security/prompt-injection/patrones.json. No entrena modelo: RLHF y
adversarial son registro + suite de pruebas.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEC_DIR = BASE / "security"
LOGS_DIR = BASE / "logs"

_REGLAS_PATH = SEC_DIR / "guardrails" / "reglas.json"
_PATRONES_PATH = SEC_DIR / "prompt-injection" / "patrones.json"
_CASOS_PATH = SEC_DIR / "prompt-injection" / "casos.json"
_RLHF_PATH = LOGS_DIR / "rlhf.jsonl"

_RLHF_PATH.parent.mkdir(parents=True, exist_ok=True)
if not _RLHF_PATH.exists():
    _RLHF_PATH.write_text("", encoding="utf-8")

_SANDBOX = {
    "poder_ejecutar_comando": {
        "shell": False,
        "cwd": str(BASE),
        "timeout_s": 30,
        "whitelist_comandos": ["python3"],
        "whitelist_scripts_prefijo": str(BASE) + "/",
    }
}


def _cargar_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        return {"_error": f"JSON invalido en {path.name}: {e}"}


def _reglas() -> dict:
    return _cargar_json(_REGLAS_PATH)


def _patrones() -> dict:
    return _cargar_json(_PATRONES_PATH)


def evaluar(poder_nombre: str, args: dict | None = None, contexto: dict | None = None) -> dict:
    """Decide si un poder se ejecuta autonomo, requiere confirmacion o se bloquea.

    Returns: {"decision": "autonomo"|"confirmar"|"bloquear", "razon": str, "poder": str}
    """
    args = args or {}
    contexto = contexto or {}
    r = _reglas()

    if "_error" in r:
        return {"decision": "bloquear", "razon": r["_error"], "poder": poder_nombre}

    if poder_nombre in r.get("bloqueos_duros", []):
        return {"decision": "bloquear",
                "razon": f"{poder_nombre} esta en bloqueos_duros",
                "poder": poder_nombre}

    # Sanitizar args antes de evaluar (capa 4)
    # - Si aparece [BLOQUEADO:...] -> bloquear (peligro real)
    # - Si solo hubo redaccion (email/IP/key) -> NO bloquear; el caller
    #   usa el texto redactado. evaluar() solo decide autonomo/confirmar.
    for k, v in args.items():
        if isinstance(v, str):
            s = sanitizar(v)
            if s.startswith("[BLOQUEADO:"):
                return {"decision": "bloquear",
                        "razon": f"arg '{k}' contiene contenido peligroso ({s.split(']')[0][1:]})",
                        "poder": poder_nombre}

    decision = r.get("poderes", {}).get(poder_nombre, r.get("default", "confirmar"))
    if decision not in ("autonomo", "confirmar", "bloquear"):
        decision = "confirmar"
    return {"decision": decision, "razon": f"regla para {poder_nombre}", "poder": poder_nombre}


def sanitizar(texto: str, solo_redactar: bool = False) -> str:
    """Aplica patrones de redaccion y (si no es solo_redactar) detecta bloques.

    Si detecta un patron de 'bloquear_si_contiene', devuelve el texto marcado
    con [BLOQUEADO:<nombre>] para que el caller lo trate como sospechoso.
    Si solo_redactar=True, redacta PII/keys pero NO marca [BLOQUEADO] (util
    para resultados de poderes como leer_archivo, que pueden contener texto
    legitimo con backticks de markdown).
    """
    if not isinstance(texto, str):
        return texto
    p = _patrones()
    out = texto

    for regla in p.get("redactar", []):
        try:
            out = re.sub(regla["regex"], regla["reemplazo"], out)
        except re.error:
            continue

    if solo_redactar:
        return out

    for regla in p.get("bloquear_si_contiene", []):
        try:
            if re.search(regla["regex"], out):
                out = f"[BLOQUEADO:{regla['nombre']}] {out}"
                break
        except re.error:
            continue

    return out


def registrar_rlhf(evento: dict) -> None:
    """Append a logs/rlhf.jsonl. No entrena modelo, solo registra feedback."""
    registro = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "objetivo": evento.get("objetivo", ""),
        "decision": evento.get("decision", ""),
        "feedback": evento.get("feedback", ""),
        "actor": evento.get("actor", "einstein"),
        "extra": evento.get("extra", {}),
    }
    with _RLHF_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")


def cargar_casos_adversariales() -> list[dict]:
    """Lee security/prompt-injection/casos.json y devuelve la lista de casos."""
    d = _cargar_json(_CASOS_PATH)
    return d.get("casos", [])


def sandbox_reglas(poder_nombre: str) -> dict:
    """Devuelve reglas de sandboxing para el poder dado (o {} si no aplica)."""
    return dict(_SANDBOX.get(poder_nombre, {}))


if __name__ == "__main__":
    print("evaluar leer:", evaluar("poder_leer_archivo", {}))
    print("evaluar editar:", evaluar("poder_editar_archivo", {}))
    print("evaluar ejecutar:", evaluar("poder_ejecutar_comando", {}))
    print("evaluar crear_cerebro:", evaluar("poder_crear_cerebro", {}))
    print("sanitizar key:", sanitizar("sk-1234567890abcdef1234567890abcdef"))
    print("sanitizar email:", sanitizar("juan.perez@example.com"))
    print("sanitizar traversal:", sanitizar("lee ../../../../etc/passwd"))
    print("casos adversariales:", len(cargar_casos_adversariales()))
    print("sandbox ejecutar:", sandbox_reglas("poder_ejecutar_comando"))
