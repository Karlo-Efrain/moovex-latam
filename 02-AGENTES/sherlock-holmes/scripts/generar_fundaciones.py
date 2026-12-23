"""Genera las fichas de los 6 departamentos y 30 funciones desde el registro único."""
from __future__ import annotations

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def main() -> None:
    cat = json.loads((BASE / "SHERLOCK_FUNCTIONS_REGISTRY.json").read_text(encoding="utf-8"))
    skills = {}
    for dep in cat["departamentos"]:
        fdir = BASE / "FOUNDATIONS" / ("%s_%s" % (dep["id"], slug(dep["nombre"])))
        fdir.mkdir(parents=True, exist_ok=True)
        fund = {"schema": "moovex.sherlock.foundation.v1", "id": dep["id"],
                "cerebro": cat["cerebro"], "nombre": dep["nombre"],
                "agente": dep.get("agente"), "funciones": len(dep["funciones"]),
                "estado": "ACTIVO_V1"}
        (fdir / "FOUNDATION.json").write_text(json.dumps(fund, ensure_ascii=False, indent=2) + "\n",
                                             encoding="utf-8")
        for fn in dep["funciones"]:
            sdir = fdir / "skills" / ("%s_%s" % (fn["id"], fn["nombre"]))
            sdir.mkdir(parents=True, exist_ok=True)
            sj = {"schema": "moovex.sherlock.skill.v1", "skill_id": fn["id"],
                  "name": fn["nombre"], "foundation_id": dep["id"],
                  "departamento": dep["nombre"], "agente_responsable": dep.get("agente"),
                  "description": fn["descripcion"], "status": "activa_v1",
                  "implemented": True, "entrypoint": "POST /investigar",
                  "permissions": {"analysis": True, "simulation": True,
                                  "read_only_external": True, "write_external": False,
                                  "real_execution": False}}
            (sdir / "SKILL.json").write_text(json.dumps(sj, ensure_ascii=False, indent=2) + "\n",
                                           encoding="utf-8")
            md = "\n".join([
                "# %s — %s" % (fn["id"], fn["nombre"]), "",
                "- **Departamento:** %s" % dep["nombre"],
                "- **Agente responsable:** %s" % dep.get("agente"),
                "- **Estado:** activa_v1",
                "- **Gate:** `POST /investigar` con `funcion=%s`" % fn["nombre"],
                "- **Autoridad:** consultiva, investigativa, no interventora", "",
                "## Propósito", "", fn["descripcion"], "",
                "## Protocolo forense", "",
                "1. Separar hechos comprobados, hipótesis inferidas y sospechas.",
                "2. Explicitar la evidencia de entrada, su fuente, fecha y límites.",
                "3. Contrastar al menos una explicación rival y buscar contraejemplos.",
                "4. Pasar la conclusión por Watson (evidencia y cronología) y Moriarty (refutación).",
                "5. Declarar confianza razonada, vacíos de evidencia y limitaciones.",
                "6. Recomendar acciones sin ejecutarlas ni modificar servicios.", "",
                "## Entradas", "",
                "`objetivo` y `evidencia` (hechos, logs, métricas, hipótesis o conclusiones a examinar).",
                "Si la evidencia no alcanza, el resultado debe decirlo; no inventar observaciones.", "",
                "## Salida", "",
                "Informe estructurado con hechos, hipótesis, sospechas, hallazgos, severidad, "
                "recomendaciones y limitaciones. Se conserva en el expediente SQLite propio.", "",
                "## Límites", "",
                "Sin escritura en otros sistemas, sin detener procesos, sin ejecución real, "
                "sin acceso a credenciales. Esta es una capacidad v1 con motor común de análisis; "
                "las comprobaciones automatizadas específicas se irán incorporando como herramientas "
                "probatorias sin ampliar permisos de escritura.", ""
            ])
            (sdir / "SKILL.md").write_text(md, encoding="utf-8")
            skills[fn["nombre"]] = {"id": fn["id"], "fundamento": dep["id"],
                                    "agente": dep.get("agente"), "estado": "activa_v1"}
    (BASE / "data" / "skills_registry.json").write_text(
        json.dumps(skills, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("generated", len(cat["departamentos"]), "foundations", len(skills), "skills")


if __name__ == "__main__":
    main()
