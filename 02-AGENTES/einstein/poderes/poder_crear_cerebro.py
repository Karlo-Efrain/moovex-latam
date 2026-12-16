"""Poder crear_cerebro - scaffold completo de cerebro nuevo.

Crea 02-AGENTES/<nombre>/ con main.py, _comun.py, __init__.py, AGENTE.md,
README.md, poderes/ stub. NO lo registra en el bus (eso es registrar_en_bus).

Guardrail: bloquear (bloqueos_duros en reglas.json).

params:
  nombre: str - nombre del cerebro (solo [a-z0-9_-]) - requerido
  puerto: int - puerto del cerebro - requerido
  descripcion: str - opcional
"""

from __future__ import annotations

import re
from pathlib import Path






BASE = "/home/opc/moovex-latam-v3"
TMP = "/tmp"


def _ok(data):
    return {"status": "ok", "data": data}


def _error(code, detail):
    return {"status": "error", "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    for base in (BASE, TMP):
        if ruta_abs == base or ruta_abs.startswith(base + os.sep):
            return True
    return False

BASE_PATH = Path(BASE)
NOMBRE_RE = re.compile(r"^[a-z][a-z0-9_-]{1,30}$")


def _plantilla_main(nombre: str, puerto: int) -> str:
    return f'''"""HTTP server de {nombre} en :{puerto} (FastAPI)."""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(title="{nombre}", version="0.1.0")
PUERTO = {puerto}


@app.get("/health")
def health():
    return {{"status": "ok", "cerebro": "{nombre}", "puerto": PUERTO, "version": "0.1.0"}}


def main() -> None:
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=PUERTO)


if __name__ == "__main__":
    main()
'''


def _plantilla_comun(nombre: str) -> str:
    return f'''"""Helper comun de {nombre}."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
NOMBRE = "{nombre}"


def _ok(data: dict | None = None, mensaje: str = "") -> dict:
    return {{"status": "ok", "cerebro": NOMBRE, "data": data or {{}}, "mensaje": mensaje}}


def _error(code: str, detail: str) -> dict:
    return {{"status": "error", "cerebro": NOMBRE, "error": {{"code": code, "detail": detail}}}}
'''


def _plantilla_init() -> str:
    return '''"""Registro de poderes."""

_REGISTRO = {{}}


def _registrar(nombre, fn):
    _REGISTRO[nombre] = fn


def listar():
    return sorted(_REGISTRO.keys())


def invocar(nombre, params=None):
    if params is None:
        params = {{}}
    fn = _REGISTRO.get(nombre)
    if fn is None:
        return {{"status": "error", "error": {{"code": "E_NOT_IMPLEMENTED", "detail": str(nombre)}}}}
    try:
        return fn(params)
    except Exception as e:
        return {{"status": "error", "error": {{"code": "E_INTERNAL", "detail": str(e)}}}}
'''


def _plantilla_leer(nombre: str) -> str:
    return f'''"""Poder leer_archivo stub de {nombre}."""

from __future__ import annotations




def poder_leer_archivo(params):
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")
    ruta = params.get("ruta")
    if not isinstance(ruta, str) or not ruta.strip():
        return _error("E_INVALID", "falta ruta")
    return _error("E_NOT_IMPLEMENTED", f"{nombre} stub: leer_archivo no implementado")
'''


def _plantilla_agente(nombre: str, puerto: int, descripcion: str) -> str:
    return f'''# {nombre} — Agente Autónomo

## Identidad

| Campo | Valor |
|-------|-------|
| Nombre | {nombre} |
| Puerto | {puerto} |
| Versión | 0.1.0 |
| Descripción | {descripcion or "(sin descripcion)"} |

## Endpoints

- `GET /health` — `{{"status":"ok","cerebro":"{nombre}","puerto":{puerto}}}`

## Poderes

- stub: `poder_leer_archivo` (no implementado)
'''


def _plantilla_readme(nombre: str, puerto: int, descripcion: str) -> str:
    return f'''# {nombre}

{descripcion or "Agente del ecosistema Moovex."}

## Arranque

~~
cd /home/opc/moovex-latam-v3/02-AGENTES/{nombre}
python3 main.py
# {nombre} :{puerto} escuchando en 127.0.0.1
~~

## Endpoints

~~
curl http://127.0.0.1:{puerto}/health
~~
'''


def poder_crear_cerebro(params):
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    nombre = params.get("nombre")
    if not isinstance(nombre, str) or not NOMBRE_RE.match(nombre):
        return _error("E_INVALID",
                      f"'nombre' invalido: {nombre!r}. Debe matchear {NOMBRE_RE.pattern}")

    puerto = params.get("puerto")
    if not isinstance(puerto, int) or not (1024 <= puerto <= 65535):
        return _error("E_INVALID", f"'puerto' invalido: {puerto!r} (1024-65535)")

    descripcion = params.get("descripcion", "")
    if not isinstance(descripcion, str):
        descripcion = ""

    cerebro_dir = (BASE_PATH / "02-AGENTES" / nombre).resolve()
    agentes_dir = (BASE_PATH / "02-AGENTES").resolve()
    try:
        cerebro_dir.relative_to(agentes_dir)
    except ValueError:
        return _error("E_INVALID", f"nombre produce ruta fuera de 02-AGENTES/: {cerebro_dir}")
    if cerebro_dir.exists():
        return _error("E_EXISTS", f"ya existe: {cerebro_dir}")

    try:
        cerebro_dir.mkdir(parents=True, exist_ok=False)
        (cerebro_dir / "main.py").write_text(_plantilla_main(nombre, puerto), encoding="utf-8")
        (cerebro_dir / "_comun.py").write_text(_plantilla_comun(nombre), encoding="utf-8")
        (cerebro_dir / "AGENTE.md").write_text(
            _plantilla_agente(nombre, puerto, descripcion), encoding="utf-8")
        (cerebro_dir / "README.md").write_text(
            _plantilla_readme(nombre, puerto, descripcion), encoding="utf-8")
        poderes_dir = cerebro_dir / "poderes"
        poderes_dir.mkdir()
        (poderes_dir / "__init__.py").write_text(_plantilla_init(), encoding="utf-8")
        (poderes_dir / "_comun.py").write_text(_plantilla_comun(nombre), encoding="utf-8")
        (poderes_dir / "poder_leer_archivo.py").write_text(
            _plantilla_leer(nombre), encoding="utf-8")
    except OSError as e:
        return _error("E_IO", f"error creando scaffold: {e}")

    return _ok({
        "cerebro": nombre,
        "puerto": puerto,
        "ruta": str(cerebro_dir),
        "archivos": ["main.py", "_comun.py", "AGENTE.md", "README.md",
                     "poderes/__init__.py", "poderes/_comun.py",
                     "poderes/poder_leer_archivo.py"],
        "nota": "NO registrado en bus. Usar poder_registrar_en_bus despues.",
    })
