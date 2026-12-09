#!/bin/bash
# CI de integración para poder_memoria (A.R.I.E.H.)
# Uso: ./ci-poder-memoria.sh
# Sale 0 si OK, 1 si falla.

set -e
URL="http://127.0.0.1:5102/task"
TS=$(date -Iseconds)
FAIL=0

echo "=== CI poder_memoria $(date) ==="

# 1. Healthcheck del proceso
if ! curl -s --max-time 3 http://127.0.0.1:5102/health | grep -q '"status".*"ok"'; then
    echo "FAIL: ARIEH no responde en /health"; exit 1
fi
echo "OK: ARIEH /health"

# 2. Consultar (no debe fallar)
RESP=$(curl -s --max-time 5 -X POST "$URL" -H 'Content-Type: application/json' \
  -d '{"id":"ci-consultar","ts":"'"$TS"'","from":"moovnet","to":"arieh","type":"task.request","payload":{"skill":"poder_memoria","params":{"accion":"consultar","query":"MOOVEX","limite":2}}}')
if echo "$RESP" | grep -q '"type": "task.result"'; then
    echo "OK: consultar (task.result)"
else
    echo "FAIL: consultar -> $RESP"; FAIL=1
fi

# 3. Guardar (no debe fallar)
RESP=$(curl -s --max-time 5 -X POST "$URL" -H 'Content-Type: application/json' \
  -d '{"id":"ci-guardar","ts":"'"$TS"'","from":"moovnet","to":"arieh","type":"task.request","payload":{"skill":"poder_memoria","params":{"accion":"guardar","texto":"CI smoke test '"$TS"'"}}}')
if echo "$RESP" | grep -q '"type": "task.result"'; then
    echo "OK: guardar (task.result)"
else
    echo "FAIL: guardar -> $RESP"; FAIL=1
fi

# 4. Consultar lo guardado (debe aparecer)
RESP=$(curl -s --max-time 5 -X POST "$URL" -H 'Content-Type: application/json' \
  -d '{"id":"ci-verificar","ts":"'"$TS"'","from":"moovnet","to":"arieh","type":"task.request","payload":{"skill":"poder_memoria","params":{"accion":"consultar","query":"CI smoke test","limite":1}}}')
if echo "$RESP" | grep -q 'CI smoke test'; then
    echo "OK: persistencia (encontrado)"
else
    echo "FAIL: persistencia -> $RESP"; FAIL=1
fi

# 5. Limpiar el registro de CI (opcional)
sudo -u postgres psql -d moovex -c "DELETE FROM documents WHERE metadata->>'tipo'='memoria' AND id IN (SELECT document_id FROM chunks WHERE content LIKE 'CI smoke test%');" > /dev/null 2>&1 || true

if [ "$FAIL" -eq 0 ]; then
    echo "=== CI OK ==="
    exit 0
else
    echo "=== CI FAIL ==="
    exit 1
fi
