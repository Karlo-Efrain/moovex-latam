import os

def mapear_sistema(base_path="/home/opc/moovex-latam"):
    """Recorre el sistema y devuelve un resumen de la estructura."""
    resumen = {
        "total_archivos": 0,
        "total_carpetas": 0,
        "archivos_por_carpeta": {},
        "carpetas_vacias": [],
        "handoffs": []
    }
    
    for raiz, dirs, archivos in os.walk(base_path):
        resumen["total_carpetas"] += len(dirs)
        resumen["total_archivos"] += len(archivos)
        
        # Detectar carpetas vacías
        if not archivos and not dirs:
            resumen["carpetas_vacias"].append(raiz.replace(base_path, ""))
        
        # Detectar Handoffs
        for archivo in archivos:
            if archivo.startswith("HANDOFF_"):
                resumen["handoffs"].append(os.path.join(raiz, archivo).replace(base_path, ""))
    
    return resumen

def listar_carpeta(ruta_relativa):
    """Lista el contenido de una carpeta específica."""
    ruta_completa = os.path.join("/home/opc/moovex-latam", ruta_relativa)
    if not os.path.exists(ruta_completa):
        return f"❌ La carpeta {ruta_relativa} no existe."
    
    contenido = os.listdir(ruta_completa)
    if not contenido:
        return f"📂 La carpeta {ruta_relativa} está vacía."
    
    return {
        "carpeta": ruta_relativa,
        "contenido": contenido,
        "total": len(contenido)
    }
