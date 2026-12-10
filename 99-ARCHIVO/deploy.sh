#!/bin/bash
# deploy.sh - Validacion + restart + healthcheck para MOOVEX
# Uso: ./deploy.sh [archivo1.py archivo2.py ...]
# Sin argumentos: valida routes.yaml, reinicia bus y verifica health.
set -e

ROOT="/home/opc/moovex-latam-v3"
BUS="$ROOT/01-MOOVNET/bus/server.py"
ROUTES="$ROOT/05-CONFIG/routes.yaml"
STAMP=$(date +%Y%m%d-%H%M%S)

echo "=== deploy.sh $STAMP ==="

# 1. Validar routes.yaml (YAML + esquema basico)
echo "[1/5] Validando routes.yaml..."
python3 -c "
import yaml, sys
r = yaml.safe_load(open('$ROUTES')).get('routes', {})
if not isinstance(r, dict) or not r:
    sys.exit('routes.yaml invalido: routes vacio')
valid_agents = {'orbie','arieh','sasha','neoh','nexus'}
valid_ports = {5101,5102,5103,5104,5105}
for name, cfg in r.items():
    if not isinstance(cfg, dict):
        sys.exit(f'ruta {name} no es dict')
    for k in ('agent','port','timeout_s'):
        if k not in cfg:
            sys.exit(f'ruta {name} sin {k}')
    if cfg['agent'] not in valid_agents:
        sys.exit(f'ruta {name} agent desconocido: {cfg[\"agent\"]}')
    if cfg['port'] not in valid_ports:
        sys.exit(f'ruta {name} port fuera de rango: {cfg[\"port\"]}')
print(f'  OK - {len(r)} rutas validas')
"
echo "  OK"

# 2. Backup + py_compile de cada archivo .py pasado como argumento
FILES="$@"
if [ -n "$FILES" ]; then
    echo "[2/5] Backup + py_compile de $FILES..."
    for f in $FILES; do
        if [ ! -f "$f" ]; then
            echo "  ERROR: $f no existe"; exit 1
        fi
        cp "$f" "${f}.bak-deploy-${STAMP}"
        python3 -m py_compile "$f" || { echo "  ERROR: py_compile fallo en $f"; exit 1; }
        echo "  OK - $f (backup: .bak-deploy-${STAMP})"
    done
else
    echo "[2/5] Sin archivos .py que compilar (solo validacion + restart bus)"
fi

# 3. Validar server.py siempre (aunque no se pase)
echo "[3/5] py_compile server.py (bus)..."
python3 -m py_compile "$BUS" || { echo "  ERROR: bus no compila"; exit 1; }
echo "  OK"


# 4b. Verificar que el env tiene PGPASSWORD antes de reiniciar
if ! sudo grep -q '^PGPASSWORD=' /etc/moovex/arieh.env; then
    echo "  ERROR: /etc/moovex/arieh.env no tiene PGPASSWORD"
    exit 1
fi

# 4. Restart de servicios afectados
echo "[4/5] Restart de servicios..."
if [ -n "$FILES" ]; then
    # Si se toco algun cerebro, reiniciar todos los cerebros por seguridad
    sudo systemctl restart moovex-orbie moovex-arieh moovex-sasha moovex-neoh moovex-moovnet
else
    sudo systemctl restart moovex-moovnet
fi
sleep 2
echo "  Servicios reiniciados"

# 5. Healthcheck
echo "[5/5] Healthcheck..."
for port in 5100 5101 5102 5103 5104; do
    resp=$(curl -s --max-time 3 http://localhost:$port/health 2>/dev/null || echo "FAIL")
    if echo "$resp" | grep -q '"status".*"ok"'; then
        echo "  :$port OK"
    else
        echo "  :$port FAIL -> $resp"
    fi
done


# 5b. Healthcheck funcional de poder_memoria (si arieh esta vivo)
if curl -s --max-time 3 http://localhost:5102/health | grep -q '"status".*"ok"'; then
    echo "  Verificando poder_memoria..."
    PM_RESP=$(curl -s --max-time 5 -X POST http://127.0.0.1:5102/task \
      -H 'Content-Type: application/json' \
      -d '{"id":"deploy-check","ts":"'$(date -Iseconds)'","from":"moovnet","to":"arieh","type":"task.request","payload":{"skill":"poder_memoria","params":{"accion":"consultar","query":"deploy check","limite":1}}}')
    if echo "$PM_RESP" | grep -q '"type": "task.result"'; then
        echo "  poder_memoria OK"
    else
        echo "  poder_memoria FAIL -> $PM_RESP"
        echo "  ATENCION: el servicio responde pero el poder no funciona (¿falta PGPASSWORD?)"
    fi
fi


# 5c. CI de integracion de poder_memoria (si existe)
if [ -x /home/opc/moovex-latam-v3/08-SCRIPTS/ci-poder-memoria.sh ]; then
    /home/opc/moovex-latam-v3/08-SCRIPTS/ci-poder-memoria.sh || echo "  ATENCION: CI poder_memoria FAIL"
fi

echo "=== deploy.sh completado ==="
