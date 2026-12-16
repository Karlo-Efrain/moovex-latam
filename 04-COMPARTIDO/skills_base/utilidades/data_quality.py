"""Evaluación de calidad de datos — integridad, consistencia, duplicados."""
from collections import Counter

def detectar_duplicados(items: list, key: str = None) -> dict:
    """Detecta duplicados en una lista de dicts por campo clave."""
    if not items:
        return {"ok": True, "duplicados": [], "total": 0}
    if key:
        valores = [str(item.get(key)) for item in items if isinstance(item, dict)]
    else:
        valores = [str(item) for item in items]
    contador = Counter(valores)
    dupes = {v: c for v, c in contador.items() if c > 1}
    return {"ok": True, "total": len(valores), "unicos": len(contador),
            "duplicados": dupes, "tasa_duplicados": round(len(dupes) / max(len(valores), 1), 3)}

def evaluar_integridad(registros: list, campos_requeridos: list) -> dict:
    """Verifica que cada registro tenga todos los campos requeridos no vacíos."""
    if not registros:
        return {"ok": True, "total": 0, "completos": 0, "incompletos": 0, "tasa": 1.0}
    incompletos = 0
    detalles = []
    for i, reg in enumerate(registros):
        faltantes = [c for c in campos_requeridos if not reg.get(c)]
        if faltantes:
            incompletos += 1
            detalles.append({"indice": i, "faltantes": faltantes})
    total = len(registros)
    return {"ok": True, "total": total, "completos": total - incompletos,
            "incompletos": incompletos, "tasa": round((total - incompletos) / total, 3),
            "detalles": detalles[:10]}

def evaluar_consistencia(valores: list, tipo: str = "numero") -> dict:
    """Evalúa consistencia básica: tipos, nulos, outliers."""
    if not valores:
        return {"ok": True, "total": 0}
    nulos = sum(1 for v in valores if v is None)
    if tipo == "numero":
        try:
            numericos = [float(v) for v in valores if v is not None]
            if not numericos:
                return {"ok": True, "total": len(valores), "nulos": nulos}
            media = sum(numericos) / len(numericos)
            desv = (sum((x - media) ** 2 for x in numericos) / len(numericos)) ** 0.5
            outliers = [x for x in numericos if desv > 0 and abs(x - media) / desv > 3]
            return {"ok": True, "total": len(valores), "nulos": nulos,
                    "media": round(media, 3), "desviacion": round(desv, 3),
                    "outliers": outliers, "tasa_nulos": round(nulos / len(valores), 3)}
        except (TypeError, ValueError):
            return {"ok": False, "error": "valores no numéricos"}
    return {"ok": True, "total": len(valores), "nulos": nulos,
            "tasa_nulos": round(nulos / len(valores), 3)}

def reporte_calidad(registros: list, campos_requeridos: list, campo_clave: str = None) -> dict:
    """Reporte completo de calidad: integridad + duplicados."""
    integridad = evaluar_integridad(registros, campos_requeridos)
    duplicados = detectar_duplicados(registros, key=campo_clave) if campo_clave else {"total": 0, "duplicados": {}}
    return {"ok": True, "integridad": integridad, "duplicados": duplicados,
            "calidad_global": round((integridad.get("tasa", 0) * 0.7) + (1 - min(duplicados.get("tasa_duplicados", 0), 1)) * 0.3, 3)}
