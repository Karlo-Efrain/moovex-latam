#!/usr/bin/env bash
# Provisiona el token compartido entre cerebros (MOOVEX_AGENTS_TOKEN).
#
# Uso (con sudo):
#   sudo bash scripts/provisionar_token_cerebro.sh
#
# - Agrega MOOVEX_AGENTS_TOKEN a /etc/moovex-einstein.env (si no existe).
# - Reinicia moovex-newton.
# - Imprime instrucciones para cerebros nuevos.
# Es idempotente: si el token ya existe, no lo cambia.

set -euo pipefail
ENV_EINSTEIN="/etc/moovex-einstein.env"

if ! sudo -n true 2>/dev/null; then
  echo "ERROR: se necesita sudo." >&2; exit 1
fi
if [ ! -f "$ENV_EINSTEIN" ]; then
  echo "ERROR: no existe $ENV_EINSTEIN" >&2; exit 1
fi

sudo cp -p "$ENV_EINSTEIN" "${ENV_EINSTEIN}.bak-agents-$(date +%Y%m%d-%H%M%S)"

if sudo grep -q '^MOOVEX_AGENTS_TOKEN=' "$ENV_EINSTEIN"; then
  echo "MOOVEX_AGENTS_TOKEN ya existe; no se modifica."
else
  TOK="magt_$(python3 -c 'import secrets;print(secrets.token_hex(24))')"
  echo "MOOVEX_AGENTS_TOKEN=$TOK" | sudo tee -a "$ENV_EINSTEIN" >/dev/null
  sudo chmod 640 "$ENV_EINSTEIN"
  sudo chgrp opc "$ENV_EINSTEIN"
  echo "MOOVEX_AGENTS_TOKEN agregado a $ENV_EINSTEIN (640 root:opc)."
fi

sudo systemctl restart moovex-newton
sleep 2
curl -s -o /dev/null -w "newton /health: %{http_code}\n" http://127.0.0.1:5107/health

echo
echo "Para cerebros nuevos: leer MOOVEX_AGENTS_TOKEN (o NEWTON_TOKEN) del"
echo "EnvironmentFile y enviarlo en X-Newton-Token, X-Bus-Token,"
echo "Authorization: Bearer, ?token= o body.token."
