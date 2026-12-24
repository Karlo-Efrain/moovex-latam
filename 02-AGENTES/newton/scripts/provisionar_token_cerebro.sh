#!/usr/bin/env bash
# Provisiona credenciales de servicio de Newton sin tocar Einstein.
#
# - NEWTON_TOKEN: credencial propia de acceso a la API de Newton.
# - MOOVEX_AGENTS_TOKEN: credencial de agente rotada que comparten solo
#   Newton y MOOVNET (bus/worker) para llamar a la API de Newton.
# - Einstein NO recibe ninguna de las dos: no usa autenticacion entrante.
#
# Uso: sudo bash scripts/provisionar_token_cerebro.sh [--rotate]
set -euo pipefail
ENV_NEWTON="/etc/moovex-newton.env"
ENV_MOOVNET="/etc/moovex-moovnet.env"

if ! sudo -n true 2>/dev/null; then echo "ERROR: se necesita sudo." >&2; exit 1; fi
for f in "$ENV_NEWTON" "$ENV_MOOVNET"; do
  if [ ! -f "$f" ]; then echo "ERROR: no existe $f" >&2; exit 1; fi
done

MODE="${1:-}"
for f in "$ENV_NEWTON" "$ENV_MOOVNET"; do
  sudo cp -a "$f" "$f.bak-token-$(date +%Y%m%d-%H%M%S)"
  sudo chmod 600 "$f.bak-token-"*
done

NEW="$(python3 -c 'import secrets; print("ntk_" + secrets.token_urlsafe(32))')"
BUS="$(python3 -c 'import secrets; print("agt_" + secrets.token_urlsafe(32))')"

sudo NEW_TOKEN="$NEW" BUS_TOKEN="$BUS" MODE="$MODE" python3 - <<'PY'
import os
from pathlib import Path

def set_key(path, key, value=None, create=True):
    p = Path(path)
    lines = p.read_text().splitlines()
    out, seen = [], False
    for line in lines:
        if line.startswith(key + "="):
            seen = True
            if value is not None:
                out.append(key + "=" + value)
            else:
                out.append(line)
        else:
            out.append(line)
    if not seen and create and value is not None:
        out.append(key + "=" + value)
    p.write_text("\n".join(out) + "\n")
    os.chmod(p, 0o640)
    return seen

newton = "/etc/moovex-newton.env"
moovnet = "/etc/moovex-moovnet.env"
rotate = os.environ.get("MODE") == "--rotate"

def current(path, key):
    for l in Path(path).read_text().splitlines():
        if l.startswith(key + "="):
            return l.split("=", 1)[1]
    return ""

if rotate or not current(newton, "NEWTON_TOKEN"):
    set_key(newton, "NEWTON_TOKEN", os.environ["NEW_TOKEN"])
bus_existing = current(newton, "MOOVEX_AGENTS_TOKEN")
bus_target = current(moovnet, "MOOVEX_AGENTS_TOKEN")
if rotate or not bus_existing or bus_existing != bus_target:
    val = os.environ["BUS_TOKEN"]
    set_key(newton, "MOOVEX_AGENTS_TOKEN", val)
    set_key(moovnet, "MOOVEX_AGENTS_TOKEN", val)

# Defensa: Einstein no debe recibir credenciales que no usa.
ein = Path("/etc/moovex-einstein.env")
if ein.exists():
    kept = [l for l in ein.read_text().splitlines()
            if not l.startswith("NEWTON_TOKEN=") and not l.startswith("MOOVEX_AGENTS_TOKEN=")]
    ein.write_text("\n".join(kept) + "\n")
    os.chmod(ein, 0o640)
PY

sudo chown root:opc "$ENV_NEWTON" "$ENV_MOOVNET"
sudo chmod 640 "$ENV_NEWTON" "$ENV_MOOVNET"
sudo systemctl daemon-reload
sudo systemctl restart moovex-moovnet.service moovex-moovnet-worker.service moovex-newton.service moovex-einstein.service
sleep 3
echo "Newton /health: $(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:5107/health)"
echo "Credenciales rotadas y separadas. Einstein no contiene tokens de Newton."
echo "No imprimir secretos; verificar con hashes si se necesita auditoria."
