import json
import subprocess

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
    except:
        return "N/A"

# Hardware
cpu = run_cmd("top -bn1 | grep 'Cpu(s)' | sed 's/.*, *\\([0-9.]*\\)%* id.*/\\1/' | awk '{print 100 - $1}'")
ram = run_cmd("free | grep Mem | awk '{print $3/$2 * 100.0}'")
disk = run_cmd("df / | tail -1 | awk '{print $5}' | sed 's/%//'")
net_state = run_cmd("cat /sys/class/net/$(ip route show default | awk '{print $5}')/operstate")

# Sistema
uptime = run_cmd("uptime -p | sed 's/up //'")
nginx = run_cmd("systemctl is-active nginx")
fastapi = "ONLINE" if run_cmd("curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000/health || echo 'OFFLINE'") == "200" else "OFFLINE"

# Seguridad
firewall = run_cmd("systemctl is-active firewalld")
if firewall == "inactive":
    firewall = "INACTIVO"
elif firewall == "active":
    firewall = "ACTIVO"
else:
    firewall = "NO INSTALADO"

# Puertos escuchando (excluyendo los locales si se quiere, pero contamos todos)
open_ports = run_cmd("ss -tln | grep LISTEN | wc -l")
# Último acceso (obtenemos el usuario y la IP de la sesión actual)
last_login = run_cmd("who | head -1 | awk '{print $1}'")
last_ip = run_cmd("echo $SSH_CLIENT | awk '{print $1}'")
if not last_ip:
    last_ip = "Local/Desconocida"

data = {
    "cpu": f"{int(float(cpu))}%" if cpu != "N/A" else "0%",
    "ram": f"{int(float(ram))}%" if ram != "N/A" else "0%",
    "disk": f"{int(float(disk))}%" if disk != "N/A" else "0%",
    "net": "OK" if net_state == "up" else "FALLO",
    "uptime": uptime,
    "os": "Oracle Linux",
    "nginx": "ACTIVO" if nginx == "active" else "APAGADO",
    "fastapi": fastapi,
    "firewall": firewall,
    "open_ports": open_ports,
    "last_user": last_login,
    "last_ip": last_ip
}

with open('/home/opc/moovex-v2/public/forge/stats.json', 'w') as f:
    json.dump(data, f)
