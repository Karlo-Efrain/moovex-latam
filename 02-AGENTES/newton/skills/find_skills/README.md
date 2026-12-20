# FIND SKILLS

Skill de **Newton** (cerebro orquestador de MOOVEX LATAM) para descubrir, investigar, evaluar, comparar y recomendar Skills disponibles en ecosistemas abiertos.

**No instala nada.** **No ejecuta codigo externo.** **No modifica permisos.** Solo recomienda; la instalacion requiere autorizacion humana.

## Contenido

- `SKILL.md` - documento de diseno completo (22 secciones, 35 reglas operativas, matriz de capacidades).
- `find_skills.py` - codigo ejecutable v3.1 (reglas/heuristicas + GitHub API + analisis de codigo, estructura, dependencias, licencia, duplicados, advisories).
- `README.md` - este archivo.

## Modos

| Modo | Que hace |
|---|---|
| `buscar` | Busca skills en GitHub (`query`, `--lenguaje`, `--min-stars`, `--max`, `--timeout`) |
| `investigar` | Investiga un repo concreto (`owner/repo`): metadata, README, estructura, codigo, dependencias, licencia, duplicados, advisories |
| `evaluar` | Evalua un repo: compatibilidad, seguridad, licencia, mantenimiento, reputacion |
| `comparar` | Compara 2+ repos (`owner/repo1 owner/repo2 ...`) |
| `recomendar` | Recomendacion final con justificacion (`owner/repo`, `--necesidad`) |
| `listar` | Lista busquedas previas (de `logs/find_skills.jsonl`) |
| `consultar` | Consulta una busqueda por `search_id` |
| `historico` | Analiza `find_skills.jsonl`: modos, repos mas consultados, recomendaciones |
| `oportunidades` | Busca skills por tema relevante para MOOVEX (`--tema agentes|llm|automatizacion|seguridad|datos`, `--max`) |
| `advisories` | Consulta GitHub Security Advisories para un repo (`owner/repo`). Requiere `GITHUB_TOKEN` (sin token: `E_GITHUB`) |

## Uso como script

```bash
cd /home/opc/moovex-latam-v3/02-AGENTES/newton

# Buscar
python3 skills/find_skills/find_skills.py buscar "skill cli" --max 5 --lenguaje Python

# Investigar
python3 skills/find_skills/find_skills.py investigar owner/repo

# Evaluar
python3 skills/find_skills/find_skills.py evaluar owner/repo

# Comparar
python3 skills/find_skills/find_skills.py comparar owner/repo1 owner/repo2

# Recomendar
python3 skills/find_skills/find_skills.py recomendar owner/repo --necesidad "buscar skills"

# Listar busquedas previas
python3 skills/find_skills/find_skills.py listar

# Consultar una busqueda
python3 skills/find_skills/find_skills.py consultar fs-xxxxxxxxxxxx

# Historico
python3 skills/find_skills/find_skills.py historico

# Oportunidades
python3 skills/find_skills/find_skills.py oportunidades --tema agentes --max 5

# Advisories (requiere GITHUB_TOKEN)
python3 skills/find_skills/find_skills.py advisories owner/repo
```

Salida: JSON en stdout. Exit code 0 si `status: ok`, 1 si error.

## Uso como modulo

```python
from skills.find_skills.find_skills import (
    buscar, investigar, evaluar, comparar, recomendar, listar, consultar, historico, oportunidades, advisories
)

r = buscar("skill cli", lenguaje="Python", max_results=5)
r = investigar("owner/repo")
r = evaluar("owner/repo")
r = comparar(["owner/repo1", "owner/repo2"])
r = recomendar("owner/repo", necesidad="buscar skills")
r = listar()
r = consultar("fs-xxxxxxxxxxxx")
r = historico()
r = oportunidades(tema="agentes", max_results=5)
r = advisories("owner/repo")
```

Cada funcion devuelve un dict con `{status, cerebro, data, mensaje}` o `{status, cerebro, error}`.

## Limites (v3.1)

- **Sin LLM.** Reglas/heuristicas + GitHub API + analisis de codigo, estructura, dependencias, licencia, duplicados, advisories.
- **GitHub API sin token:** 60 req/h. Si se agota, `E_GITHUB` con detalle. Con `GITHUB_TOKEN` en env var: 5000 req/h.
- **GitHub Security Advisories (GraphQL):** requiere `GITHUB_TOKEN` siempre (sin token: `E_GITHUB`, HTTP 403).
- **No instala skills.** No ejecuta codigo externo. No modifica permisos.
- **No borra nada.** Logs en `logs/find_skills.jsonl` (append). Registry en `data/find_skills_registry.json` (append/update).
- **Timeout configurable:** `--timeout <segundos>`, default 30.
- **Rate limit:** si GitHub devuelve 403/429, `E_GITHUB` claro.
- **Limites de analisis:** max 50 archivos de codigo por repo, max 50KB por archivo, max 50 dependencias.

## Mejoras v3.1 sobre v2

1. **Mas lenguajes:** `.rb`, `.go`, `.rs`, `.java`, `.php`, `.c`, `.cpp`, `.cs`, `.kt`, `.swift`, `.scala`, `.lua`, `.pl`, `.r`, `.sql`, `.html`, `.css`, `.vue`, `.jsx`, `.tsx`.
2. **Mas patrones de riesgo:** Java `Runtime.exec()`, PHP `shell_exec()`/`passthru()`, Ruby backticks, Rust `unsafe`, Go `exec.Command`, C/C++ `system()`/`popen()`/`strcpy()`/`sprintf()`, JS `new Function()`/`innerHTML`, SQL `DROP TABLE`/`UNION SELECT`, etc.
3. **GitHub Security Advisories:** modo `advisories` + integrado en `investigar`/`evaluar`/`recomendar` (requiere `GITHUB_TOKEN`).
4. **`MAX_ARCHIVOS_ANALIZAR`:** subido de 30 a 50.

## Mejoras v2 sobre v1

1. **Analisis de codigo** (no solo README): lee archivos `.py`, `.js`, `.ts`, `.sh`, etc. y busca patrones de riesgo.
2. **Mas patrones de riesgo**: `os.remove`, `shutil.rmtree`, `open(..., "w")`, `requests.post`, `urllib.request.urlopen`, `compile`, `marshal`, `shelve`, `tempfile.mktemp`, `input`, etc.
3. **Analisis de estructura**: arbol del repo, archivos inesperados (`.exe`, `.dll`, `.so`, etc.), scripts de instalacion, archivos de dependencias, codigo ofuscado.
4. **Analisis de dependencias**: `requirements.txt`, `package.json`, `pyproject.toml`, `setup.py`, `Gemfile`, `go.mod`, `Cargo.toml`.
5. **Analisis de licencia**: busca `LICENSE`, lee texto, detecta titular.
6. **Deteccion de duplicados**: contra `skills_registry` de `newton` y `find_skills.jsonl`.
7. **Comparacion con scores**: matriz comparativa con evaluaciones completas.
8. **Modo `historico`**: tendencias de `find_skills.jsonl` (modos, repos mas consultados, recomendaciones).
9. **Modo `oportunidades`**: busca skills por tema relevante para MOOVEX (agentes, llm, automatizacion, seguridad, datos).
10. **Timeout configurable**: `--timeout <segundos>`.

## Reglas

1. No recomendar Skills sin identificar su procedencia.
2. No inventar repositorios ni fuentes.
3. No asumir que un Skill esta actualizado.
4. No considerar las estrellas de GitHub como garantia de calidad.
5. No considerar la popularidad como garantia de seguridad.
6. No confundir descripcion con capacidad comprobada.
7. No asumir compatibilidad sin evidencia.
8. No omitir el analisis de dependencias.
9. No omitir la revision de licencias.
10. No ignorar los riesgos de seguridad.
11. No ejecutar codigo externo sin autorizacion.
12. No instalar Skills por iniciativa propia.
13. No modificar permisos.
14. No activar Skills automaticamente.
15. No crear agentes sin autorizacion.
16. No modificar las politicas de EINSTEIN.
17. No alterar la arquitectura MOOVEX.
18. No recomendar capacidades duplicadas sin justificar su utilidad.
19. No ocultar limitaciones.
20. No presentar resultados no verificados como hechos.
21. No utilizar fuentes de procedencia dudosa sin advertirlo.
22. No recomendar instalaciones con riesgos criticos sin resolver.
23. No asumir que un comando continua vigente.
24. No inventar instrucciones de instalacion.
25. Mantener trazabilidad de las fuentes.
26. Documentar los criterios de evaluacion.
27. Diferenciar resultados encontrados de resultados verificados.
28. Diferenciar compatibilidad teorica de compatibilidad probada.
29. Diferenciar recomendacion de autorizacion.
30. Respetar la gobernanza de MOOVEX LATAM.
31. Utilizar unicamente herramientas realmente disponibles.
32. Documentar las limitaciones tecnicas.
33. Escalar dudas de seguridad.
34. Respetar las condiciones de licencia.
35. Priorizar la integridad y seguridad del ecosistema.

## Referencia

- `SKILL.md` - documento de diseno completo.
- `02-AGENTES/newton/poderes/` - poderes de Newton (8 poderes: `delegar`, `leer_archivo`, `memoria_*`, `planificar`, `salud_cerebros`). **`find_skills` no es un poder** - es un skill.
- `02-AGENTES/newton/logs/find_skills.jsonl` - log de busquedas (append).
- `02-AGENTES/newton/data/find_skills_registry.json` - registry de busquedas (append/update).
- `GITHUB_TOKEN` - necesario para `advisories` (GraphQL). Variable de entorno.
