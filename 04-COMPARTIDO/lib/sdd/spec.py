"""Generar y validar especificaciones SDD en Markdown."""
import hashlib

def generar(intencion, texto_ears, dominio, nombre, depende_de=None):
    deps_md = "\n".join(f"- {d}" for d in (depende_de or []))
    gherkin = (f"Dado que se cumple la condicion, cuando se invoca el sistema, "
               f"entonces {texto_ears.rstrip('.')}.")
    contenido = (
        f"# Especificacion: {nombre}\n\n"
        f"## Proposito\n{intencion}\n\n"
        f"## Requisito EARS\n{texto_ears}\n\n"
        f"## Restricciones\n- (por definir)\n\n"
        f"## Criterios de aceptacion\n- {gherkin}\n"
    )
    if deps_md:
        contenido += f"\n## Depende de\n{deps_md}\n"
    return contenido, hashlib.sha256(contenido.encode()).hexdigest()

def validar(contenido):
    texto = contenido.lower()
    requeridas = {
        "proposito": ["proposito", "purpose", "objetivo"],
        "criterios": ["criterio", "acceptance", "aceptacion"],
        "restricciones": ["restriccion", "constraint", "limite"],
    }
    secciones, faltantes = [], []
    for nombre, claves in requeridas.items():
        (secciones if any(k in texto for k in claves) else faltantes).append(nombre)
    criterios = 0
    for linea in contenido.splitlines():
        l = linea.lower()
        if ("given" in l and "when" in l and "then" in l) or \
           ("dado" in l and "cuando" in l and "entonces" in l) or \
           ("the system shall" in l) or ("el sistema debera" in l):
            criterios += 1
    ambiguedades = []
    for i, linea in enumerate(contenido.splitlines(), 1):
        if any(m in linea.upper() for m in ("TODO", "TBD", "???", "POR DEFINIR")):
            ambiguedades.append(f"L{i}: {linea.strip()[:80]}")
    return {"valido": (not faltantes) and (criterios >= 1),
            "secciones": secciones, "faltantes": faltantes,
            "criterios_count": criterios, "ambiguedades": ambiguedades,
            "sha256": hashlib.sha256(contenido.encode()).hexdigest()}
