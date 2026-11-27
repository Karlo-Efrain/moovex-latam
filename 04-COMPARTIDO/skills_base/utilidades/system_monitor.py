import psutil

def estado_sistema():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disco = psutil.disk_usage('/')
    nginx_activo = False
    for proc in psutil.process_iter(['name']):
        if 'nginx' in proc.info['name']:
            nginx_activo = True
            break
    return {
        "cpu": f"{cpu}%",
        "ram": f"{ram.percent}% ({ram.used // (1024**3)} GB de {ram.total // (1024**3)} GB)",
        "disco": f"{disco.percent}% ({disco.used // (1024**3)} GB de {disco.total // (1024**3)} GB)",
        "nginx": "Activo" if nginx_activo else "Inactivo"
    }
