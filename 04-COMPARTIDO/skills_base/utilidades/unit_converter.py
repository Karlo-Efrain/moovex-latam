"""Conversión de unidades — longitud, masa, temperatura, tiempo, datos."""

CONVERSIONS = {
    # Longitud (base: metro)
    "length": {
        "m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001,
        "mi": 1609.344, "yd": 0.9144, "ft": 0.3048, "in": 0.0254,
    },
    # Masa (base: kilogramo)
    "mass": {
        "kg": 1.0, "g": 0.001, "mg": 0.000001, "t": 1000.0,
        "lb": 0.453592, "oz": 0.0283495,
    },
    # Volumen (base: litro)
    "volume": {
        "l": 1.0, "ml": 0.001, "m3": 1000.0, "gal": 3.78541, "floz": 0.0295735,
    },
    # Datos (base: byte)
    "data": {
        "B": 1.0, "KB": 1024.0, "MB": 1048576.0, "GB": 1073741824.0, "TB": 1099511627776.0,
    },
    # Tiempo (base: segundo)
    "time": {
        "s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0, "wk": 604800.0,
    },
}

def convertir(valor: float, unidad_origen: str, unidad_destino: str) -> dict:
    """Convierte entre unidades de la misma categoría."""
    try:
        valor = float(valor)
    except (TypeError, ValueError):
        return {"ok": False, "error": f"valor no numérico: {valor}"}

    # Buscar la categoría
    categoria = None
    for cat, units in CONVERSIONS.items():
        if unidad_origen in units and unidad_destino in units:
            categoria = cat
            break

    if not categoria:
        return {"ok": False, "error": f"unidades incompatibles o desconocidas: {unidad_origen} → {unidad_destino}"}

    factor_origen = CONVERSIONS[categoria][unidad_origen]
    factor_destino = CONVERSIONS[categoria][unidad_destino]
    resultado = valor * factor_origen / factor_destino
    return {"ok": True, "categoria": categoria, "valor": resultado,
            "unidad": unidad_destino, "original": f"{valor} {unidad_origen}"}

def convertir_temperatura(valor: float, origen: str, destino: str) -> dict:
    """Temperatura: C, F, K."""
    try:
        v = float(valor)
    except (TypeError, ValueError):
        return {"ok": False, "error": f"valor no numérico: {valor}"}
    # Convertir a Celsius primero
    if origen == "C":
        c = v
    elif origen == "F":
        c = (v - 32) * 5 / 9
    elif origen == "K":
        c = v - 273.15
    else:
        return {"ok": False, "error": f"unidad origen desconocida: {origen}"}
    # Convertir de Celsius a destino
    if destino == "C":
        r = c
    elif destino == "F":
        r = c * 9 / 5 + 32
    elif destino == "K":
        r = c + 273.15
    else:
        return {"ok": False, "error": f"unidad destino desconocida: {destino}"}
    return {"ok": True, "valor": r, "unidad": destino, "original": f"{v} {origen}"}

def listar_unidades() -> dict:
    """Lista todas las unidades disponibles."""
    return {"ok": True, "unidades": {cat: list(units.keys()) for cat, units in CONVERSIONS.items()},
            "temperatura": ["C", "F", "K"]}
