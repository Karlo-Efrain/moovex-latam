"""Tools de Einstein - 18 poderes como schemas OpenAI function-calling.

API publica:
  listar_schemas() -> list[dict]       # 18 schemas OpenAI
  ejecutar(nombre, args) -> dict       # guardrail + invocar + sanitizar + RLHF
  nombres() -> list[str]               # 18 nombres sin prefijo "poder_"
"""

from __future__ import annotations

from typing import Any

from harness.guardrails import evaluar, sanitizar, registrar_rlhf
from poderes import invocar, listar as _listar_poderes

_PREFIJO = "poder_"


def _a_interno(nombre: str) -> str:
    return nombre if nombre.startswith(_PREFIJO) else _PREFIJO + nombre


def _a_externo(nombre: str) -> str:
    return nombre[len(_PREFIJO):] if nombre.startswith(_PREFIJO) else nombre


def nombres() -> list[str]:
    return [_a_externo(p) for p in _listar_poderes()]


def _fn(name: str, desc: str, props: dict, required: list[str] | None = None) -> dict:
    params: dict[str, Any] = {
        "type": "object",
        "properties": props,
        "additionalProperties": False,
    }
    if required:
        params["required"] = required
    return {"type": "function", "function": {
        "name": name, "description": desc, "parameters": params}}


SCHEMAS: dict[str, dict] = {
    "buscar_codigo": _fn(
        "buscar_codigo",
        "Busca un patron en el codigo de Einstein. modo 'referencias' o 'texto'.",
        {
            "modo": {"type": "string", "enum": ["referencias", "texto"], "description": "Modo de busqueda"},
            "patron": {"type": "string", "description": "Patron a buscar"},
            "raiz": {"type": "string", "description": "Raiz relativa (def '02-AGENTES/einstein')"},
            "extensiones": {"type": "array", "items": {"type": "string"}, "description": "Extensiones (ej ['py'])"},
            "max": {"type": "integer", "description": "Max resultados (def 50)"},
        },
        ["patron"],
    ),
    "crear_archivo": _fn(
        "crear_archivo",
        "Crea un archivo de texto dentro de BASE (einstein/).",
        {
            "ruta": {"type": "string", "description": "Ruta relativa a BASE"},
            "contenido": {"type": "string", "description": "Contenido del archivo"},
            "overwrite": {"type": "boolean", "description": "Si true, sobreescribe (def false)"},
            "crear_dirs": {"type": "boolean", "description": "Crear directorios intermedios (def false)"},
            "encoding": {"type": "string", "description": "Encoding (def utf-8)"},
        },
        ["ruta", "contenido"],
    ),
    "editar_archivo": _fn(
        "editar_archivo",
        "Edita un archivo de texto: reemplazo (viejo/nuevo) o insercion (ancla/texto).",
        {
            "ruta": {"type": "string", "description": "Ruta relativa a BASE"},
            "modo": {"type": "string", "description": "Modo de edicion"},
            "viejo": {"type": "string", "description": "Texto a reemplazar"},
            "nuevo": {"type": "string", "description": "Texto nuevo"},
            "ancla": {"type": "string", "description": "Ancla para insercion"},
            "texto": {"type": "string", "description": "Texto a insertar"},
        },
        ["ruta", "modo"],
    ),
    "guardrail_check": _fn(
        "guardrail_check",
        "Evalua una accion contra los guardrails (autonomo/confirmar/bloquear).",
        {
            "accion": {"type": "string", "description": "Nombre de la accion"},
            "args": {"type": "object", "description": "Argumentos de la accion"},
        },
        ["accion"],
    ),
    "leer_archivo": _fn(
        "leer_archivo",
        "Lee un archivo de texto dentro de BASE (einstein/).",
        {
            "ruta": {"type": "string", "description": "Ruta relativa a BASE"},
            "max_bytes": {"type": "integer", "description": "Max bytes a leer"},
            "desde_linea": {"type": "integer", "description": "Linea inicial (def 1)"},
            "hasta_linea": {"type": "integer", "description": "Linea final (opcional)"},
            "encoding": {"type": "string", "description": "Encoding (def utf-8)"},
        },
        ["ruta"],
    ),
    "notificar": _fn(
        "notificar",
        "Envia una notificacion local (logs/notificaciones.log).",
        {
            "mensaje": {"type": "string", "description": "Texto de la notificacion"},
            "nivel": {"type": "string", "description": "Nivel (info|warn|error, def info)"},
            "destino": {"type": "string", "description": "Destino (solo 'local', def local)"},
            "metadata": {"type": "object", "description": "Metadata opcional"},
        },
        ["mensaje"],
    ),
    "notificar_orbi": _fn(
        "notificar_orbi",
        "Envia una notificacion a Orbi via HTTP.",
        {
            "mensaje": {"type": "string", "description": "Texto de la notificacion"},
            "nivel": {"type": "string", "description": "Nivel (def info)"},
            "metadata": {"type": "object", "description": "Metadata opcional"},
            "timeout": {"type": "integer", "description": "Timeout en segundos (def 5, rango 1-60)"},
            "dry_run": {"type": "boolean", "description": "Si true, no envia (def false)"},
            "url": {"type": "string", "description": "URL destino (def env ORBI_URL)"},
        },
        ["mensaje"],
    ),
    "skill_registry": _fn(
        "skill_registry",
        "Gestiona el registry de skills (data/skills_registry.json).",
        {
            "modo": {"type": "string", "description": "Modo de operacion"},
            "cerebro": {"type": "string", "description": "Cerebro destino"},
            "skill": {"type": "string", "description": "Nombre de la skill"},
            "descripcion": {"type": "string", "description": "Descripcion"},
            "archivo": {"type": "string", "description": "Archivo asociado"},
        },
        ["modo"],
    ),
    "snapshot_o_rollback": _fn(
        "snapshot_o_rollback",
        "Crea un snapshot de un archivo/dir o hace rollback desde un snapshot.",
        {
            "modo": {"type": "string", "description": "snapshot|rollback|list"},
            "ruta": {"type": "string", "description": "Ruta relativa a BASE"},
            "descripcion": {"type": "string", "description": "Descripcion del snapshot"},
        },
        ["modo"],
    ),
    "trazabilidad": _fn(
        "trazabilidad",
        "Registra un evento de trazabilidad en logs/audit.jsonl.",
        {
            "accion": {"type": "string", "description": "Nombre de la accion"},
            "poder": {"type": "string", "description": "Poder involucrado"},
            "params_resumen": {"type": "object", "description": "Resumen de params"},
            "resultado_status": {"type": "string", "description": "Status del resultado"},
            "ruta_tocada": {"type": "string", "description": "Ruta tocada"},
            "comando": {"type": "string", "description": "Comando ejecutado"},
            "duracion_ms": {"type": "integer", "description": "Duracion en ms"},
            "iteracion_harness": {"type": "integer", "description": "Iteracion del harness"},
        },
        ["accion"],
    ),
    "validar_cerebro": _fn(
        "validar_cerebro",
        "Valida un cerebro: estructura, sintaxis, AGENTE.md, puerto, smoke test.",
        {
            "cerebro": {"type": "string", "description": "Nombre del cerebro"},
            "puerto": {"type": "integer", "description": "Puerto a verificar"},
            "smoke": {"type": "boolean", "description": "Correr smoke test"},
        },
        ["cerebro"],
    ),
    "verificar_puerto_y_colision": _fn(
        "verificar_puerto_y_colision",
        "Verifica que un puerto este libre y no colisione con otro cerebro.",
        {
            "puerto": {"type": "integer", "description": "Puerto a verificar"},
            "nombre": {"type": "string", "description": "Nombre del cerebro"},
        },
        ["puerto"],
    ),
    "ejecutar_comando": _fn(
        "ejecutar_comando",
        "Ejecuta un comando de la whitelist (python3, ls, git). shell=False, cwd=BASE, timeout 30s.",
        {
            "cmd": {"type": "string", "enum": ["python3", "ls", "git"], "description": "Comando"},
            "args": {"type": "array", "items": {"type": "string"}, "description": "Argumentos"},
            "timeout": {"type": "integer", "description": "Timeout en segundos (def 30, rango 1-120)"},
            "cwd": {"type": "string", "description": "Directorio (relativo a BASE, def BASE)"},
        },
        ["cmd"],
    ),
    "contexto_sesion": _fn(
        "contexto_sesion",
        "Devuelve resumen de uso de tokens/costo desde logs/usage.jsonl.",
        {
            "desde": {"type": "string", "description": "Fecha ISO desde (opcional)"},
            "hasta": {"type": "string", "description": "Fecha ISO hasta (opcional)"},
        },
        [],
    ),
    "lsp": _fn(
        "lsp",
        "Diagnostico via pyright CLI (o fallback py_compile+ast).",
        {
            "ruta": {"type": "string", "description": "Archivo .py relativo a BASE"},
            "modo": {"type": "string", "enum": ["diagnostico", "py_compile", "ast"], "description": "Modo (def diagnostico)"},
        },
        ["ruta"],
    ),
    "crear_cerebro": _fn(
        "crear_cerebro",
        "Scaffold completo de cerebro nuevo en 02-AGENTES/<nombre>/. No lo registra en el bus. BLOQUEO DURO.",
        {
            "nombre": {"type": "string", "description": "Nombre del cerebro ([a-z][a-z0-9_-]{1,30})"},
            "puerto": {"type": "integer", "description": "Puerto (1024-65535)"},
            "descripcion": {"type": "string", "description": "Descripcion (opcional)"},
        },
        ["nombre", "puerto"],
    ),
    "crear_comando": _fn(
        "crear_comando",
        "Genera script CLI (.py), shell (.sh) o web (.html) en comandos/. Valida sintaxis. BLOQUEO DURO.",
        {
            "nombre": {"type": "string", "description": "Nombre ([a-z][a-z0-9_-]{1,40})"},
            "tipo": {"type": "string", "enum": ["cli", "shell", "web"], "description": "Tipo"},
            "contenido": {"type": "string", "description": "Codigo fuente"},
        },
        ["nombre", "tipo", "contenido"],
    ),
    "corregir": _fn(
        "corregir",
        "Ciclo diagnostico -> fix -> re-diagnostico. Propone fix (no aplica automaticamente).",
        {
            "ruta": {"type": "string", "description": "Archivo .py relativo a BASE"},
            "tipo": {"type": "string", "description": "syntax (def) | imports"},
            "aplicar": {"type": "boolean", "description": "Si true, aplica (requiere confirmar)"},
        },
        ["ruta"],
    ),
}


def listar_schemas() -> list[dict]:
    return [SCHEMAS[n] for n in nombres() if n in SCHEMAS]


def _sanitizar_recursivo(x: Any) -> Any:
    if isinstance(x, str):
        return sanitizar(x, solo_redactar=True)
    if isinstance(x, dict):
        return {k: _sanitizar_recursivo(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_sanitizar_recursivo(v) for v in x]
    return x


def ejecutar(nombre: str, args: dict | None = None) -> dict:
    """Ejecuta un poder con guardrail + sanitizacion + RLHF.

    Returns:
      {"ok": True, "resultado": ..., "decision": "autonomo"}
      {"ok": False, "error": "...", "decision": "bloquear"}
      {"ok": False, "requiere_confirmacion": True, "decision": "confirmar"}
    """
    args = args or {}
    interno = _a_interno(nombre)
    if interno not in _listar_poderes():
        return {"ok": False, "error": f"poder desconocido: {nombre}", "decision": "bloquear"}

    ev = evaluar(interno, args)
    if ev["decision"] == "bloquear":
        registrar_rlhf({"objetivo": interno, "decision": "bloquear",
                        "feedback": ev.get("razon", ""), "actor": "harness"})
        return {"ok": False, "error": ev.get("razon", "bloqueado"), "decision": "bloquear"}
    if ev["decision"] == "confirmar":
        registrar_rlhf({"objetivo": interno, "decision": "confirmar",
                        "feedback": "requiere confirmacion", "actor": "harness"})
        return {"ok": False, "requiere_confirmacion": True, "decision": "confirmar"}

    try:
        res = invocar(interno, args)
    except Exception as e:
        registrar_rlhf({"objetivo": interno, "decision": "autonomo",
                        "feedback": f"ejecutado_error: {e}", "actor": "harness"})
        return {"ok": False, "error": str(e), "decision": "autonomo"}

    ok = not (isinstance(res, dict) and res.get("status") == "error")
    res_san = _sanitizar_recursivo(res)
    registrar_rlhf({"objetivo": interno, "decision": "autonomo",
                    "feedback": "ejecutado_ok" if ok else "ejecutado_error",
                    "actor": "harness"})
    return {"ok": ok, "resultado": res_san, "decision": "autonomo"}


if __name__ == "__main__":
    print("nombres:", nombres())
    print("schemas:", len(listar_schemas()))
