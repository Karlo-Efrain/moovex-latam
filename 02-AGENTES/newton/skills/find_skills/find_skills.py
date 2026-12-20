"""find_skills.py - Skill FIND SKILLS de Newton (MOOVEX LATAM) - v3.2.

v3.2: LLM (OpenAI/DeepSeek/Groq), Snyk (stub E_CONFIG), Socket (stub E_CONFIG).
v3.1: mas lenguajes, mas patrones, GitHub Security Advisories.
v2: analisis de codigo, estructura, dependencias, licencia, duplicados, historico, oportunidades.
v1: buscar, investigar, evaluar, comparar, recomendar, listar, consultar.

NO instala nada. NO ejecuta codigo externo. NO modifica permisos.
Solo recomienda; la instalacion requiere autorizacion humana.

Uso como script:
    python3 find_skills.py buscar "skill cli" --max 5
    python3 find_skills.py investigar owner/repo
    python3 find_skills.py evaluar owner/repo
    python3 find_skills.py comparar owner/repo1 owner/repo2
    python3 find_skills.py recomendar owner/repo --necesidad "buscar skills"
    python3 find_skills.py listar
    python3 find_skills.py consultar <search_id>
    python3 find_skills.py historico
    python3 find_skills.py oportunidades --tema agentes --max 5
    python3 find_skills.py advisories owner/repo
    python3 find_skills.py llm "pregunta"
    python3 find_skills.py snyk <purl>
    python3 find_skills.py socket <purl>

Uso como modulo:
    from find_skills import buscar, investigar, evaluar, comparar, recomendar, listar, consultar, historico, oportunidades, advisories, llm_analizar, snyk_consultar, socket_consultar
"""

from __future__ import annotations

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[4]
NEWTON_DIR = BASE / "02-AGENTES" / "newton"
LOGS_DIR = NEWTON_DIR / "logs"
DATA_DIR = NEWTON_DIR / "data"
FIND_SKILLS_LOG = LOGS_DIR / "find_skills.jsonl"
FIND_SKILLS_REGISTRY = DATA_DIR / "find_skills_registry.json"
SKILLS_REGISTRY = DATA_DIR / "skills_registry.json"

GITHUB_API = "https://api.github.com"
GITHUB_TOKEN_ENV = "GITHUB_TOKEN"
DEFAULT_TIMEOUT_S = 30

# LLM (OpenAI primario, DeepSeek fallback, Groq opcional)
OPENAI_API_KEY_ENV = "OPENAI_API_KEY"
OPENAI_MODEL = "gpt-6-luna"
OPENAI_URL = "https://api.openai.com/v1/chat/completions"
DEEPSEEK_API_KEY_ENV = "DEEPSEEK_API_KEY"
DEEPSEEK_MODEL = "deepseek-flash"
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"
GROQ_API_KEY_ENV = "GROQ_API_KEY"
GROQ_MODEL = "openai/gpt-oss-120b"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

# Snyk (stub - requiere SNYK_TOKEN)
SNYK_TOKEN_ENV = "SNYK_TOKEN"
SNYK_ORG_ID_ENV = "SNYK_ORG_ID"
SNYK_API = "https://api.snyk.io"

# Socket (stub - requiere SOCKET_API_KEY)
SOCKET_API_KEY_ENV = "SOCKET_API_KEY"
SOCKET_ORG_SLUG_ENV = "SOCKET_ORG_SLUG"
SOCKET_API = "https://api.socket.dev"

PATRONES_RIESGO = [
    (r"curl\s+[^|]*\|\s*(sh|bash)", "critical", "pipe a shell (curl | sh)"),
    (r"wget\s+[^|]*\|\s*(sh|bash)", "critical", "pipe a shell (wget | sh)"),
    (r"rm\s+-rf\s+/", "critical", "rm -rf /"),
    (r"eval\s*\(", "high", "uso de eval()"),
    (r"exec\s*\(", "high", "uso de exec()"),
    (r"os\.system\s*\(", "high", "os.system()"),
    (r"subprocess\.(Popen|call|run)\s*\([^)]*shell\s*=\s*True", "high", "subprocess con shell=True"),
    (r"base64\.b64decode\s*\(", "medium", "base64 decode (posible ofuscacion)"),
    (r"pickle\.loads?\s*\(", "high", "pickle (deserializacion insegura)"),
    (r"__import__\s*\(", "medium", "import dinamico"),
    (r"sudo\s+", "medium", "uso de sudo"),
    (r"chmod\s+777", "medium", "chmod 777"),
    (r"ssh-rsa|BEGIN.*PRIVATE KEY", "critical", "clave privada embebida"),
    (r"sk-[A-Za-z0-9]{20,}", "critical", "API key embebida"),
    (r"os\.remove\s*\(", "medium", "os.remove()"),
    (r"shutil\.rmtree\s*\(", "high", "shutil.rmtree()"),
    (r'open\s*\([^)]*["\']w["\']', "medium", "open() en modo escritura"),
    (r"requests\.(post|put|delete)\s*\(", "medium", "requests POST/PUT/DELETE"),
    (r"urllib\.request\.urlopen\s*\(", "low", "urllib.request.urlopen()"),
    (r"compile\s*\(", "medium", "compile()"),
    (r"marshal\.", "high", "marshal (serializacion insegura)"),
    (r"shelve\.", "medium", "shelve"),
    (r"tempfile\.mktemp\s*\(", "medium", "tempfile.mktemp() inseguro"),
    (r"input\s*\(", "low", "input() (interaccion)"),
    (r"Runtime\.getRuntime\(\)\.exec", "high", "Java Runtime.exec()"),
    (r"ProcessBuilder", "high", "Java ProcessBuilder"),
    (r"ObjectInputStream", "medium", "Java deserializacion"),
    (r"shell_exec\s*\(", "high", "PHP shell_exec()"),
    (r"passthru\s*\(", "high", "PHP passthru()"),
    (r"system\s*\(", "high", "system() (PHP/C/C++)"),
    (r"popen\s*\(", "high", "popen() (C/C++)"),
    (r"strcpy\s*\(", "medium", "strcpy() (buffer overflow)"),
    (r"sprintf\s*\(", "medium", "sprintf() (buffer overflow)"),
    (r"unsafe\s*\{", "medium", "Rust unsafe block"),
    (r"std::process::Command", "medium", "Rust Command"),
    (r"exec\.Command", "medium", "Go exec.Command"),
    (r"%x\{", "high", "Ruby backticks"),
    (r"`[^`]+`", "low", "backticks (shell)"),
    (r"new\s+Function\s*\(", "high", "JS new Function()"),
    (r"innerHTML\s*=", "medium", "JS innerHTML (XSS)"),
    (r"document\.write\s*\(", "medium", "JS document.write()"),
    (r"DROP\s+TABLE", "high", "SQL DROP TABLE"),
    (r"DELETE\s+FROM\s+\w+\s*;", "medium", "SQL DELETE sin WHERE"),
    (r"UNION\s+SELECT", "high", "SQL UNION SELECT (inyeccion)"),
]

LICENCIAS_PERMISIVAS = {"mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc", "unlicense", "0bsd"}
LICENCIAS_COPYLEFT = {"gpl-2.0", "gpl-3.0", "lgpl-2.1", "lgpl-3.0", "agpl-3.0", "mpl-2.0"}

EXT_CODIGO = (
    ".py", ".js", ".jsx", ".ts", ".tsx", ".sh", ".bash", ".zsh",
    ".rb", ".go", ".rs", ".java", ".php", ".c", ".cpp", ".cs",
    ".kt", ".swift", ".scala", ".lua", ".pl", ".r", ".sql",
    ".html", ".css", ".vue",
)
EXT_DEPENDENCIAS = {"requirements.txt", "package.json", "pyproject.toml", "setup.py", "setup.cfg", "Pipfile", "Gemfile", "go.mod", "Cargo.toml", "composer.json"}
EXT_INESPERADAS = (".exe", ".dll", ".so", ".dylib", ".bin", ".msi", ".dmg", ".jar")

MAX_ARCHIVOS_ANALIZAR = 50
MAX_BYTES_POR_ARCHIVO = 50000


def _ok(data=None, mensaje=""):
    return {"status": "ok", "cerebro": "newton", "data": data or {}, "mensaje": mensaje}


def _error(code, detail):
    return {"status": "error", "cerebro": "newton",
            "error": {"code": code, "detail": detail}}


def _ts():
    return datetime.now(timezone.utc).isoformat()


def _search_id():
    return "fs-" + uuid.uuid4().hex[:12]


def _github_headers():
    h = {"Accept": "application/vnd.github+json", "User-Agent": "moovex-newton-find-skills/3.2"}
    token = os.environ.get(GITHUB_TOKEN_ENV)
    if token:
        h["Authorization"] = "Bearer " + token
    return h


def _github_get(url, timeout_s=DEFAULT_TIMEOUT_S):
    req = urllib.request.Request(url, headers=_github_headers())
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(body)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        if e.code == 403 and "rate limit" in body.lower():
            return 429, {"error": "rate limit de GitHub API agotado (sin token: 60 req/h)"}
        return e.code, {"error": "HTTP " + str(e.code) + ": " + body[:200]}
    except urllib.error.URLError as e:
        return 0, {"error": "URLError: " + str(e.reason)}
    except Exception as e:
        return 0, {"error": type(e).__name__ + ": " + str(e)}


def _github_graphql(query, variables, timeout_s=DEFAULT_TIMEOUT_S):
    url = GITHUB_API + "/graphql"
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    h = _github_headers()
    h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=payload, headers=h, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(body)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        return e.code, {"error": "HTTP " + str(e.code) + ": " + body[:200]}
    except urllib.error.URLError as e:
        return 0, {"error": "URLError: " + str(e.reason)}
    except Exception as e:
        return 0, {"error": type(e).__name__ + ": " + str(e)}


def _log_append(registro):
    try:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        with open(FIND_SKILLS_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(registro, ensure_ascii=False, default=str) + "\n")
    except Exception:
        pass


def _registry_update(search_id, registro):
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        reg = {}
        if FIND_SKILLS_REGISTRY.is_file():
            try:
                reg = json.loads(FIND_SKILLS_REGISTRY.read_text(encoding="utf-8"))
                if not isinstance(reg, dict):
                    reg = {}
            except Exception:
                reg = {}
        reg[search_id] = registro
        FIND_SKILLS_REGISTRY.write_text(
            json.dumps(reg, ensure_ascii=False, indent=2, default=str),
            encoding="utf-8")
    except Exception:
        pass


def _sanitizar(texto, max_len=500):
    if not isinstance(texto, str):
        return texto
    return texto[:max_len]


def _analizar_riesgo(texto):
    hallazgos = []
    if not texto:
        return hallazgos
    for patron, nivel, desc in PATRONES_RIESGO:
        try:
            if re.search(patron, texto, re.IGNORECASE):
                hallazgos.append({"nivel": nivel, "descripcion": desc})
        except re.error:
            continue
    return hallazgos


def _clasificar_licencia(spdx):
    if not spdx:
        return {"spdx": None, "categoria": "desconocida", "compatible_comercial": None}
    s = spdx.lower()
    if s in LICENCIAS_PERMISIVAS:
        return {"spdx": spdx, "categoria": "permisiva", "compatible_comercial": True}
    if s in LICENCIAS_COPyleft:
        return {"spdx": spdx, "categoria": "copyleft", "compatible_comercial": False}
    return {"spdx": spdx, "categoria": "otra", "compatible_comercial": None}


def _leer_archivo_github(repo, path, timeout_s=DEFAULT_TIMEOUT_S):
    status, data = _github_get(GITHUB_API + "/repos/" + repo + "/contents/" + path, timeout_s)
    if status != 200 or not isinstance(data, dict):
        return ""
    content = data.get("content")
    if not content:
        return ""
    try:
        return base64.b64decode(content).decode("utf-8", errors="replace")[:MAX_BYTES_POR_ARCHIVO]
    except Exception:
        return ""


def _analizar_estructura(repo, timeout_s=DEFAULT_TIMEOUT_S):
    status, data = _github_get(GITHUB_API + "/repos/" + repo + "/git/trees/HEAD?recursive=1", timeout_s)
    if status != 200 or not isinstance(data, dict):
        return {"error": "no se pudo leer el arbol del repo"}
    tree = data.get("tree", [])
    archivos = []
    inesperados = []
    scripts_instalacion = []
    dependencias = []
    ofuscados = []
    for item in tree:
        if item.get("type") != "blob":
            continue
        p = item.get("path", "")
        archivos.append(p)
        low = p.lower()
        if any(low.endswith(ext) for ext in EXT_INESPERADAS):
            inesperados.append(p)
        if os.path.basename(low) in ("setup.py", "setup.cfg", "install.sh", "makefile", "dockerfile"):
            scripts_instalacion.append(p)
        if os.path.basename(low) in EXT_DEPENDENCIAS:
            dependencias.append(p)
        if ".min." in low or low.endswith(".bundle.js"):
            ofuscados.append(p)
    return {"total_archivos": len(archivos), "inesperados": inesperados[:20],
            "scripts_instalacion": scripts_instalacion[:20],
            "dependencias": dependencias[:20], "ofuscados": ofuscados[:20]}


def _analizar_codigo(repo, timeout_s=DEFAULT_TIMEOUT_S):
    status, data = _github_get(GITHUB_API + "/repos/" + repo + "/git/trees/HEAD?recursive=1", timeout_s)
    if status != 200 or not isinstance(data, dict):
        return {"error": "no se pudo leer el arbol del repo", "hallazgos": []}
    tree = data.get("tree", [])
    candidatos = []
    for item in tree:
        if item.get("type") != "blob":
            continue
        p = item.get("path", "")
        if any(p.lower().endswith(ext) for ext in EXT_CODIGO):
            candidatos.append(p)
        if len(candidatos) >= MAX_ARCHIVOS_ANALIZAR:
            break
    hallazgos = []
    for p in candidatos:
        texto = _leer_archivo_github(repo, p, timeout_s)
        if not texto:
            continue
        for h in _analizar_riesgo(texto):
            h["archivo"] = p
            hallazgos.append(h)
    return {"archivos_analizados": len(candidatos), "hallazgos": hallazgos}


def _analizar_dependencias(repo, archivos_deps, timeout_s=DEFAULT_TIMEOUT_S):
    deps = []
    for p in archivos_deps:
        texto = _leer_archivo_github(repo, p, timeout_s)
        if not texto:
            continue
        if p.endswith("requirements.txt"):
            for line in texto.splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    deps.append({"archivo": p, "dependencia": line})
        elif p.endswith("package.json"):
            try:
                j = json.loads(texto)
                for k in (j.get("dependencies") or {}):
                    deps.append({"archivo": p, "dependencia": k + "@" + str((j.get("dependencies") or {})[k])})
                for k in (j.get("devDependencies") or {}):
                    deps.append({"archivo": p, "dependencia": k + "@" + str((j.get("devDependencies") or {})[k])})
            except Exception:
                pass
    return deps[:50]


def _analizar_licencia(repo, lic_spdx, timeout_s=DEFAULT_TIMEOUT_S):
    texto = _leer_archivo_github(repo, "LICENSE", timeout_s)
    if not texto:
        texto = _leer_archivo_github(repo, "LICENSE.md", timeout_s)
    titular = None
    if texto:
        m = re.search(r"Copyright\s+(?:\(c\)\s*)?\d{4}(?:\s*-\s*\d{4})?\s+(.+)", texto, re.IGNORECASE)
        if m:
            titular = _sanitizar(m.group(1).strip(), 120)
    return {"spdx": lic_spdx, "titular": titular, "texto_presente": bool(texto)}


def _detectar_duplicados(repo):
    duplicados = []
    if SKILLS_REGISTRY.is_file():
        try:
            reg = json.loads(SKILLS_REGISTRY.read_text(encoding="utf-8"))
            if isinstance(reg, dict):
                for cerebro, skills in reg.items():
                    if isinstance(skills, dict):
                        for sk, info in skills.items():
                            if isinstance(info, dict) and repo in str(info.get("archivo", "")):
                                duplicados.append({"tipo": "skills_registry", "cerebro": cerebro, "skill": sk})
        except Exception:
            pass
    if FIND_SKILLS_LOG.is_file():
        try:
            with open(FIND_SKILLS_LOG, "r", encoding="utf-8") as f:
                for line in f:
                    try:
                        r = json.loads(line)
                        if r.get("repo") == repo or r.get("query") == repo:
                            duplicados.append({"tipo": "find_skills_log", "search_id": r.get("search_id"), "modo": r.get("modo")})
                    except Exception:
                        continue
        except Exception:
            pass
    return duplicados[:20]


def advisories(repo, timeout_s=DEFAULT_TIMEOUT_S):
    """Consulta GitHub Security Advisories para un repo."""
    if not repo or not isinstance(repo, str) or "/" not in repo:
        return _error("E_INVALID", "repo (str, formato owner/name) es requerido")
    query = """
    query($owner: String!, $name: String!) {
      repository(owner: $owner, name: $name) {
        nameWithOwner
        securityAdvisories(first: 20) {
          nodes {
            ghsaId
            summary
            severity
            publishedAt
            cvss { score }
            identifiers { type value }
          }
        }
      }
    }
    """
    owner, name = repo.split("/", 1)
    status, data = _github_graphql(query, {"owner": owner, "name": name}, timeout_s)
    if status != 200:
        return _error("E_GITHUB", str(data.get("error", "HTTP " + str(status))))
    try:
        repo_data = (data.get("data") or {}).get("repository") or {}
        advisories_list = ((repo_data.get("securityAdvisories") or {}).get("nodes") or [])
    except Exception as e:
        return _error("E_PARSE", "no se pudo parsear advisories: " + str(e))
    return _ok({"repo": repo, "total": len(advisories_list), "advisories": advisories_list})


def _llm_call(url, api_key, model, prompt, timeout_s=DEFAULT_TIMEOUT_S):
    """Llamada generica a un LLM (chat completions). Devuelve (ok, texto_o_error)."""
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_completion_tokens" if "api.openai.com" in url else "max_tokens": 500,
    }).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + api_key,
        "User-Agent": "moovex-newton-find-skills/3.2",
    }
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            data = json.loads(body)
            choices = data.get("choices") or []
            if not choices:
                return False, "respuesta sin choices"
            texto = (choices[0].get("message") or {}).get("content") or ""
            return True, texto
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        return False, "HTTP " + str(e.code) + ": " + body[:200]
    except urllib.error.URLError as e:
        return False, "URLError: " + str(e.reason)
    except Exception as e:
        return False, type(e).__name__ + ": " + str(e)


def llm_analizar(prompt, timeout_s=DEFAULT_TIMEOUT_S):
    """Analiza un prompt con LLM. OpenAI primario, DeepSeek fallback, Groq opcional."""
    if not prompt or not isinstance(prompt, str):
        return _error("E_INVALID", "prompt (str) es requerido")
    intentos = []
    openai_key = os.environ.get(OPENAI_API_KEY_ENV)
    if openai_key:
        ok, r = _llm_call(OPENAI_URL, openai_key, OPENAI_MODEL, prompt, timeout_s)
        if ok:
            return _ok({"proveedor": "openai", "modelo": OPENAI_MODEL, "texto": r, "intentos": intentos})
        intentos.append({"proveedor": "openai", "error": r})
    deepseek_key = os.environ.get(DEEPSEEK_API_KEY_ENV)
    if deepseek_key:
        ok, r = _llm_call(DEEPSEEK_URL, deepseek_key, DEEPSEEK_MODEL, prompt, timeout_s)
        if ok:
            return _ok({"proveedor": "deepseek", "modelo": DEEPSEEK_MODEL, "texto": r, "intentos": intentos})
        intentos.append({"proveedor": "deepseek", "error": r})
    groq_key = os.environ.get(GROQ_API_KEY_ENV)
    if groq_key:
        ok, r = _llm_call(GROQ_URL, groq_key, GROQ_MODEL, prompt, timeout_s)
        if ok:
            return _ok({"proveedor": "groq", "modelo": GROQ_MODEL, "texto": r, "intentos": intentos})
        intentos.append({"proveedor": "groq", "error": r})
    if not intentos:
        return _error("E_CONFIG", "no hay OPENAI_API_KEY, DEEPSEEK_API_KEY ni GROQ_API_KEY en el entorno")
    return _error("E_LLM", "todos los proveedores fallaron: " + json.dumps(intentos))


def snyk_consultar(purl, timeout_s=DEFAULT_TIMEOUT_S):
    """Consulta Snyk para un paquete (PURL). Stub si no hay SNYK_TOKEN."""
    if not purl or not isinstance(purl, str):
        return _error("E_INVALID", "purl (str) es requerido")
    token = os.environ.get(SNYK_TOKEN_ENV)
    org_id = os.environ.get(SNYK_ORG_ID_ENV)
    if not token:
        return _error("E_CONFIG", "falta SNYK_TOKEN (requiere plan Enterprise para API REST)")
    if not org_id:
        return _error("E_CONFIG", "falta SNYK_ORG_ID")
    url = SNYK_API + "/rest/orgs/" + org_id + "/packages/" + urllib.parse.quote(purl, safe="") + "/issues?version=2024-10-15"
    headers = {"Authorization": "token " + token, "User-Agent": "moovex-newton-find-skills/3.2"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return _ok({"purl": purl, "snyk": json.loads(body)})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        return _error("E_SNYK", "HTTP " + str(e.code) + ": " + body[:200])
    except Exception as e:
        return _error("E_SNYK", type(e).__name__ + ": " + str(e))


def socket_consultar(purl, timeout_s=DEFAULT_TIMEOUT_S):
    """Consulta Socket para un paquete (PURL). Stub si no hay SOCKET_API_KEY."""
    if not purl or not isinstance(purl, str):
        return _error("E_INVALID", "purl (str) es requerido")
    key = os.environ.get(SOCKET_API_KEY_ENV)
    org_slug = os.environ.get(SOCKET_ORG_SLUG_ENV)
    if not key:
        return _error("E_CONFIG", "falta SOCKET_API_KEY")
    if not org_slug:
        return _error("E_CONFIG", "falta SOCKET_ORG_SLUG")
    url = SOCKET_API + "/v0/orgs/" + org_slug + "/purl"
    payload = json.dumps({"components": [{"purl": purl}]}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json",
               "User-Agent": "moovex-newton-find-skills/3.2"}
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return _ok({"purl": purl, "socket": json.loads(body)})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        return _error("E_SOCKET", "HTTP " + str(e.code) + ": " + body[:200])
    except Exception as e:
        return _error("E_SOCKET", type(e).__name__ + ": " + str(e))


def _evaluar_repo(repo_data, readme_text="", estructura=None, codigo=None, deps=None, licencia=None, duplicados=None, advisories_data=None, llm_data=None, snyk_data=None, socket_data=None):
    full_name = repo_data.get("full_name", "")
    desc = repo_data.get("description") or ""
    lic = (repo_data.get("license") or {}).get("spdx_id")
    stars = repo_data.get("stargazers_count", 0)
    forks = repo_data.get("forks_count", 0)
    issues = repo_data.get("open_issues_count", 0)
    pushed = repo_data.get("pushed_at") or ""
    created = repo_data.get("created_at") or ""
    archived = repo_data.get("archived", False)
    language = repo_data.get("language")
    topics = repo_data.get("topics") or []

    mantenimiento = "activo"
    if archived:
        mantenimiento = "archivado"
    elif pushed:
        try:
            p = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
            dias = (datetime.now(timezone.utc) - p).days
            if dias > 730:
                mantenimiento = "abandonado"
            elif dias > 365:
                mantenimiento = "poco_activo"
        except Exception:
            pass

    riesgos = _analizar_riesgo(readme_text)
    if estructura and estructura.get("inesperados"):
        riesgos.append({"nivel": "medium", "descripcion": "archivos inesperados: " + ", ".join(estructura["inesperados"][:5])})
    if estructura and estructura.get("ofuscados"):
        riesgos.append({"nivel": "medium", "descripcion": "archivos ofuscados: " + ", ".join(estructura["ofuscados"][:5])})
    if codigo and codigo.get("hallazgos"):
        for h in codigo["hallazgos"][:10]:
            riesgos.append({"nivel": h.get("nivel", "medium"),
                            "descripcion": "codigo: " + h.get("descripcion", "") + " (" + h.get("archivo", "") + ")"})
    if advisories_data and advisories_data.get("advisories"):
        for adv in advisories_data["advisories"][:10]:
            sev = (adv.get("severity") or "unknown").lower()
            nivel = {"critical": "critical", "high": "high", "moderate": "medium", "low": "low"}.get(sev, "medium")
            riesgos.append({"nivel": nivel,
                            "descripcion": "advisory " + str(adv.get("ghsaId")) + ": " + str(adv.get("summary", ""))[:120]})
    if archived:
        riesgos.append({"nivel": "medium", "descripcion": "repositorio archivado"})
    if not lic:
        riesgos.append({"nivel": "medium", "descripcion": "sin licencia declarada"})

    niveles = [r["nivel"] for r in riesgos]
    if "critical" in niveles:
        seguridad = "critical"
    elif "high" in niveles:
        seguridad = "high"
    elif "medium" in niveles:
        seguridad = "medium"
    elif niveles:
        seguridad = "low"
    else:
        seguridad = "unverified"

    reputacion = "baja"
    if stars >= 1000 and mantenimiento == "activo":
        reputacion = "alta"
    elif stars >= 100 and mantenimiento in ("activo", "poco_activo"):
        reputacion = "media"

    compat = "not_verified"
    if language in ("Python", "JavaScript", "TypeScript", "Shell") and mantenimiento != "archivado":
        compat = "conditionally_compatible"

    lic_info = licencia or _clasificar_licencia(lic)

    return {
        "full_name": full_name,
        "description": _sanitizar(desc, 300),
        "language": language,
        "topics": topics[:10],
        "license": lic_info,
        "stars": stars,
        "forks": forks,
        "open_issues": issues,
        "created_at": created,
        "pushed_at": pushed,
        "archived": archived,
        "maintenance_status": mantenimiento,
        "security_status": seguridad,
        "reputation_assessment": reputacion,
        "compatibility_status": compat,
        "identified_risks": riesgos,
        "limitations": [],
        "evidence_references": ["https://api.github.com/repos/" + full_name],
        "estructura": estructura,
        "codigo_analizado": codigo,
        "dependencias": deps,
        "duplicados": duplicados,
        "advisories": advisories_data,
        "llm": llm_data,
        "snyk": snyk_data,
        "socket": socket_data,
    }


def buscar(query, lenguaje=None, min_stars=0, max_results=10, timeout_s=DEFAULT_TIMEOUT_S, request_id=None):
    if not query or not isinstance(query, str):
        return _error("E_INVALID", "query (str) es requerida")
    q = query
    if lenguaje:
        q += " language:" + str(lenguaje)
    if min_stars:
        q += " stars:>=" + str(int(min_stars))
    max_results = max(1, min(int(max_results), 50))
    url = (GITHUB_API + "/search/repositories?q=" + urllib.parse.quote(q) +
           "&sort=stars&order=desc&per_page=" + str(max_results))
    status, data = _github_get(url, timeout_s)
    if status != 200:
        return _error("E_GITHUB", str(data.get("error", "HTTP " + str(status))))
    resultados = []
    for it in data.get("items", [])[:max_results]:
        resultados.append({
            "skill_name": it.get("name"),
            "skill_id": it.get("full_name"),
            "author": (it.get("owner") or {}).get("login"),
            "organization": (it.get("owner") or {}).get("type"),
            "repository_url": it.get("html_url"),
            "official_source": it.get("html_url"),
            "description": _sanitizar(it.get("description") or "", 300),
            "version": None,
            "language": it.get("language"),
            "stars": it.get("stargazers_count", 0),
            "forks": it.get("forks_count", 0),
            "pushed_at": it.get("pushed_at"),
            "archived": it.get("archived", False),
            "license": ((it.get("license") or {}).get("spdx_id")),
            "topics": (it.get("topics") or [])[:10],
        })
    search_id = _search_id()
    registro = {"search_id": search_id, "request_id": request_id, "ts": _ts(),
                "modo": "buscar", "query": query, "lenguaje": lenguaje,
                "min_stars": min_stars, "total": len(resultados), "resultados": resultados}
    _log_append(registro)
    _registry_update(search_id, registro)
    return _ok({"search_id": search_id, "query": query,
                "total": len(resultados), "resultados": resultados})


def investigar(repo, timeout_s=DEFAULT_TIMEOUT_S, request_id=None):
    if not repo or not isinstance(repo, str) or "/" not in repo:
        return _error("E_INVALID", "repo (str, formato owner/name) es requerido")
    status, data = _github_get(GITHUB_API + "/repos/" + repo, timeout_s)
    if status != 200:
        return _error("E_GITHUB", str(data.get("error", "HTTP " + str(status))))
    readme_text = _leer_archivo_github(repo, "README.md", timeout_s)
    if not readme_text:
        readme_text = _leer_archivo_github(repo, "README", timeout_s)
    estructura = _analizar_estructura(repo, timeout_s)
    codigo = _analizar_codigo(repo, timeout_s)
    deps = _analizar_dependencias(repo, estructura.get("dependencias", []) if isinstance(estructura, dict) else [], timeout_s)
    lic = _analizar_licencia(repo, (data.get("license") or {}).get("spdx_id"), timeout_s)
    duplicados = _detectar_duplicados(repo)
    adv = advisories(repo, timeout_s)
    advisories_data = adv.get("data") if adv.get("status") == "ok" else None
    llm_res = llm_analizar("Resume en 3 lineas el proposito del repo " + repo + " segun su README: " + _sanitizar(readme_text, 2000), timeout_s)
    llm_data = llm_res.get("data") if llm_res.get("status") == "ok" else None
    snyk_res = snyk_consultar("pkg:github/" + repo, timeout_s)
    snyk_data = snyk_res.get("data") if snyk_res.get("status") == "ok" else None
    socket_res = socket_consultar("pkg:github/" + repo, timeout_s)
    socket_data = socket_res.get("data") if socket_res.get("status") == "ok" else None
    evaluacion = _evaluar_repo(data, readme_text, estructura, codigo, deps, lic, duplicados, advisories_data, llm_data, snyk_data, socket_data)
    search_id = _search_id()
    registro = {"search_id": search_id, "request_id": request_id, "ts": _ts(),
                "modo": "investigar", "repo": repo, "evaluacion": evaluacion}
    _log_append(registro)
    _registry_update(search_id, registro)
    return _ok({"search_id": search_id, "repo": repo, "evaluacion": evaluacion})


def evaluar(repo, timeout_s=DEFAULT_TIMEOUT_S):
    if not repo or not isinstance(repo, str) or "/" not in repo:
        return _error("E_INVALID", "repo (str, formato owner/name) es requerido")
    status, data = _github_get(GITHUB_API + "/repos/" + repo, timeout_s)
    if status != 200:
        return _error("E_GITHUB", str(data.get("error", "HTTP " + str(status))))
    readme_text = _leer_archivo_github(repo, "README.md", timeout_s)
    if not readme_text:
        readme_text = _leer_archivo_github(repo, "README", timeout_s)
    estructura = _analizar_estructura(repo, timeout_s)
    codigo = _analizar_codigo(repo, timeout_s)
    deps = _analizar_dependencias(repo, estructura.get("dependencias", []) if isinstance(estructura, dict) else [], timeout_s)
    lic = _analizar_licencia(repo, (data.get("license") or {}).get("spdx_id"), timeout_s)
    duplicados = _detectar_duplicados(repo)
    adv = advisories(repo, timeout_s)
    advisories_data = adv.get("data") if adv.get("status") == "ok" else None
    llm_res = llm_analizar("Resume en 3 lineas el proposito del repo " + repo + " segun su README: " + _sanitizar(readme_text, 2000), timeout_s)
    llm_data = llm_res.get("data") if llm_res.get("status") == "ok" else None
    return _ok({"repo": repo, "evaluacion": _evaluar_repo(data, readme_text, estructura, codigo, deps, lic, duplicados, advisories_data, llm_data, None, None)})


def comparar(repos, timeout_s=DEFAULT_TIMEOUT_S):
    if not repos or not isinstance(repos, list) or len(repos) < 2:
        return _error("E_INVALID", "repos (list de 2+ owner/name) es requerido")
    evaluaciones = []
    for repo in repos:
        if not isinstance(repo, str) or "/" not in repo:
            evaluaciones.append({"repo": repo, "error": "formato invalido (owner/name)"})
            continue
        status, data = _github_get(GITHUB_API + "/repos/" + repo, timeout_s)
        if status != 200:
            evaluaciones.append({"repo": repo, "error": str(data.get("error", "HTTP " + str(status)))})
            continue
        readme_text = _leer_archivo_github(repo, "README.md", timeout_s)
        if not readme_text:
            readme_text = _leer_archivo_github(repo, "README", timeout_s)
        estructura = _analizar_estructura(repo, timeout_s)
        codigo = _analizar_codigo(repo, timeout_s)
        deps = _analizar_dependencias(repo, estructura.get("dependencias", []) if isinstance(estructura, dict) else [], timeout_s)
        lic = _analizar_licencia(repo, (data.get("license") or {}).get("spdx_id"), timeout_s)
        ev = _evaluar_repo(data, readme_text, estructura, codigo, deps, lic, [], None, None, None, None)
        evaluaciones.append({"repo": repo, "evaluacion": ev})
    search_id = _search_id()
    registro = {"search_id": search_id, "ts": _ts(), "modo": "comparar",
                "repos": repos, "evaluaciones": evaluaciones}
    _log_append(registro)
    _registry_update(search_id, registro)
    return _ok({"search_id": search_id, "total": len(evaluaciones), "evaluaciones": evaluaciones})


def recomendar(repo, necesidad="", timeout_s=DEFAULT_TIMEOUT_S):
    if not repo or not isinstance(repo, str) or "/" not in repo:
        return _error("E_INVALID", "repo (str, formato owner/name) es requerido")
    status, data = _github_get(GITHUB_API + "/repos/" + repo, timeout_s)
    if status != 200:
        return _error("E_GITHUB", str(data.get("error", "HTTP " + str(status))))
    readme_text = _leer_archivo_github(repo, "README.md", timeout_s)
    if not readme_text:
        readme_text = _leer_archivo_github(repo, "README", timeout_s)
    estructura = _analizar_estructura(repo, timeout_s)
    codigo = _analizar_codigo(repo, timeout_s)
    deps = _analizar_dependencias(repo, estructura.get("dependencias", []) if isinstance(estructura, dict) else [], timeout_s)
    lic = _analizar_licencia(repo, (data.get("license") or {}).get("spdx_id"), timeout_s)
    duplicados = _detectar_duplicados(repo)
    adv = advisories(repo, timeout_s)
    advisories_data = adv.get("data") if adv.get("status") == "ok" else None
    llm_res = llm_analizar("Resume en 3 lineas el proposito del repo " + repo + " segun su README: " + _sanitizar(readme_text, 2000), timeout_s)
    llm_data = llm_res.get("data") if llm_res.get("status") == "ok" else None
    ev = _evaluar_repo(data, readme_text, estructura, codigo, deps, lic, duplicados, advisories_data, llm_data, None, None)
    if ev["security_status"] == "critical":
        recomendacion = "no_recomendable"
        motivo = "riesgo de seguridad critico identificado"
    elif ev["security_status"] == "high":
        recomendacion = "requiere_investigacion"
        motivo = "riesgo de seguridad alto; requiere revision manual"
    elif ev["maintenance_status"] == "archivado":
        recomendacion = "no_recomendable"
        motivo = "repositorio archivado"
    elif ev["license"].get("compatible_comercial") is False:
        recomendacion = "recomendable_con_condiciones"
        motivo = "licencia copyleft; revisar cumplimiento antes de uso comercial"
    elif ev["license"].get("compatible_comercial") is None:
        recomendacion = "requiere_investigacion"
        motivo = "licencia no declarada o desconocida"
    elif ev["maintenance_status"] in ("activo", "poco_activo"):
        recomendacion = "recomendable"
        motivo = "mantenimiento aceptable, sin riesgos criticos identificados"
    else:
        recomendacion = "requiere_investigacion"
        motivo = "mantenimiento dudoso; requiere revision"
    justificacion = {
        "necesidad": _sanitizar(necesidad, 300),
        "funciones_relevantes": ev.get("topics", []),
        "procedencia": ev.get("evidence_references", []),
        "compatibilidad": ev["compatibility_status"],
        "ventajas": ["licencia " + str(ev["license"].get("categoria"))] if ev["license"].get("compatible_comercial") else [],
        "limitaciones": ev.get("limitations", []),
        "riesgos": ev.get("identified_risks", []),
        "dependencias": ev.get("dependencias", []),
        "licencia": ev["license"],
        "requisitos_instalacion": [],
        "motivo": motivo,
    }
    search_id = _search_id()
    registro = {"search_id": search_id, "ts": _ts(), "modo": "recomendar",
                "repo": repo, "recomendacion": recomendacion,
                "justificacion": justificacion, "evaluacion": ev}
    _log_append(registro)
    _registry_update(search_id, registro)
    return _ok({"search_id": search_id, "repo": repo,
                "recomendacion": recomendacion, "justificacion": justificacion,
                "evaluacion": ev, "approval_status": "pendiente_autorizacion_humana"})


def listar():
    if not FIND_SKILLS_LOG.is_file():
        return _ok({"total": 0, "busquedas": []})
    busquedas = []
    try:
        with open(FIND_SKILLS_LOG, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                    busquedas.append({"search_id": r.get("search_id"), "ts": r.get("ts"),
                                      "modo": r.get("modo"), "query": r.get("query") or r.get("repo"),
                                      "total": r.get("total")})
                except Exception:
                    continue
    except Exception as e:
        return _error("E_IO", "no se pudo leer find_skills.jsonl: " + str(e))
    return _ok({"total": len(busquedas), "busquedas": busquedas})


def consultar(search_id):
    if not search_id or not isinstance(search_id, str):
        return _error("E_INVALID", "search_id (str) es requerido")
    if not FIND_SKILLS_REGISTRY.is_file():
        return _error("E_NOT_FOUND", "no hay registry de find_skills")
    try:
        reg = json.loads(FIND_SKILLS_REGISTRY.read_text(encoding="utf-8"))
        if not isinstance(reg, dict):
            return _error("E_IO", "registry corrupto")
        if search_id not in reg:
            return _error("E_NOT_FOUND", "search_id no encontrado: " + search_id)
        return _ok({"search_id": search_id, "registro": reg[search_id]})
    except Exception as e:
        return _error("E_IO", "no se pudo leer registry: " + str(e))


def historico():
    if not FIND_SKILLS_LOG.is_file():
        return _ok({"total": 0, "tendencias": {}})
    modos = {}
    repos = {}
    recomendaciones = {}
    try:
        with open(FIND_SKILLS_LOG, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                    m = r.get("modo", "?")
                    modos[m] = modos.get(m, 0) + 1
                    rp = r.get("repo")
                    if rp:
                        repos[rp] = repos.get(rp, 0) + 1
                    rec = r.get("recomendacion")
                    if rec:
                        recomendaciones[rec] = recomendaciones.get(rec, 0) + 1
                except Exception:
                    continue
    except Exception as e:
        return _error("E_IO", "no se pudo leer find_skills.jsonl: " + str(e))
    top_repos = sorted(repos.items(), key=lambda x: x[1], reverse=True)[:10]
    return _ok({"modos": modos, "repos_mas_consultados": top_repos,
                "recomendaciones": recomendaciones})


def oportunidades(tema="agentes", max_results=10, timeout_s=DEFAULT_TIMEOUT_S):
    temas = {"agentes": "agent skills OR agentic", "llm": "llm framework OR llm tool",
             "automatizacion": "automation workflow OR automation cli",
             "seguridad": "security scanner OR security tool", "datos": "data pipeline OR etl"}
    query = temas.get(tema, tema)
    return buscar(query, max_results=max_results, timeout_s=timeout_s)


def _cli():
    args = sys.argv[1:]
    if not args:
        print(json.dumps(_error("E_INVALID", "uso: find_skills.py buscar|investigar|evaluar|comparar|recomendar|listar|consultar|historico|oportunidades|advisories|llm|snyk|socket ..."), ensure_ascii=False, indent=2))
        return 1
    modo = args[0]
    timeout_s = DEFAULT_TIMEOUT_S
    if "--timeout" in args:
        i = args.index("--timeout")
        if i + 1 < len(args):
            try:
                timeout_s = int(args[i + 1])
            except Exception:
                pass
    if modo == "buscar" and len(args) >= 2:
        query = args[1]
        max_results = 10
        lenguaje = None
        min_stars = 0
        i = 2
        while i < len(args):
            if args[i] == "--max" and i + 1 < len(args):
                max_results = int(args[i + 1]); i += 2
            elif args[i] == "--lenguaje" and i + 1 < len(args):
                lenguaje = args[i + 1]; i += 2
            elif args[i] == "--min-stars" and i + 1 < len(args):
                min_stars = int(args[i + 1]); i += 2
            else:
                i += 1
        r = buscar(query, lenguaje, min_stars, max_results, timeout_s)
    elif modo == "investigar" and len(args) >= 2:
        r = investigar(args[1], timeout_s)
    elif modo == "evaluar" and len(args) >= 2:
        r = evaluar(args[1], timeout_s)
    elif modo == "comparar" and len(args) >= 3:
        r = comparar(args[1:], timeout_s)
    elif modo == "recomendar" and len(args) >= 2:
        necesidad = ""
        if "--necesidad" in args:
            idx = args.index("--necesidad")
            if idx + 1 < len(args):
                necesidad = args[idx + 1]
        r = recomendar(args[1], necesidad, timeout_s)
    elif modo == "listar":
        r = listar()
    elif modo == "consultar" and len(args) >= 2:
        r = consultar(args[1])
    elif modo == "historico":
        r = historico()
    elif modo == "oportunidades":
        tema = "agentes"
        max_results = 10
        i = 1
        while i < len(args):
            if args[i] == "--tema" and i + 1 < len(args):
                tema = args[i + 1]; i += 2
            elif args[i] == "--max" and i + 1 < len(args):
                max_results = int(args[i + 1]); i += 2
            else:
                i += 1
        r = oportunidades(tema, max_results, timeout_s)
    elif modo == "advisories" and len(args) >= 2:
        r = advisories(args[1], timeout_s)
    elif modo == "llm" and len(args) >= 2:
        r = llm_analizar(" ".join(args[1:]), timeout_s)
    elif modo == "snyk" and len(args) >= 2:
        r = snyk_consultar(args[1], timeout_s)
    elif modo == "socket" and len(args) >= 2:
        r = socket_consultar(args[1], timeout_s)
    else:
        print(json.dumps(_error("E_INVALID", "argumentos invalidos"), ensure_ascii=False, indent=2))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=2, default=str))
    return 0 if r.get("status") == "ok" else 1


if __name__ == "__main__":
    sys.exit(_cli())
