#!/bin/bash
AGENTS=("orbie:5101" "arieh:5102" "sasha:5103" "neoh:5104")
FAILED=0
for agent in "${AGENTS[@]}"; do
  name="${agent%%:*}"
  port="${agent##*:}"
  echo -n "$name: "
  RESPONSE=$(curl -s -X POST "http://127.0.0.1:$port/task" \
    -H 'Content-Type: application/json' \
    -d "{\"id\":\"smoke-$name\",\"ts\":\"$(date -Iseconds)\",\"from\":\"orbie\",\"to\":\"$name\",\"type\":\"task.request\",\"payload\":{\"skill\":\"poder_salud_cerebros\",\"params\":{}}}")
  if echo "$RESPONSE" | grep -q '"ok": true\|"status": "ok"'; then
    echo "OK"
  else
    echo "FAIL"
    FAILED=$((FAILED+1))
  fi
done
exit $FAILED
