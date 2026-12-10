import json
import subprocess

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
    except:
        return "N/A"

# 1. Recursos del sistema
cpu = run_cmd("top -bn1 | grep 'Cpu(s)' | sed 's/.*, *\\([0-9.]*\\)%* id.*/\\1/' | awk '{print 100 - $1}'")
ram = run_cmd("free | grep Mem | awk '{print $3/$2 * 100.0}'")
disk = run_cmd("df / | tail -1 | awk '{print $5}' | sed 's/%//'")
uptime = run_cmd("uptime -p | sed 's/up //'")

# 2. Último acceso (Usamos 'who' que da el formato "usuario terminal fecha hora")
last_access = run_cmd("who | tail -n 1 | awk '{print $3, $4}'")
if last_access == "" or last_access == "N/A":
    last_access = "Reciente"

# 3. Estado de los motores
api_status = "ONLINE" if run_cmd("curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000/health") == "200" else "OFFLINE"

# Estructura de datos
data = {
    "cpu": f"{int(float(cpu))}%" if cpu != "N/A" else "0%",
    "ram": f"{int(float(ram))}%" if ram != "N/A" else "0%",
    "disk": f"{disk}%",
    "uptime": uptime,
    "last_access": last_access,
    "api_status": api_status
}

stats_path = "/home/opc/moovex-v2/public/forge/orbis_stats.json"
with open(stats_path, "w") as f:
    json.dump(data, f)

print("✅ Stats actualizados:", data)
