#!/bin/bash
set -e

echo "=== CI: py_compile powers.py de los 4 ==="
for ag in orbie arieh sasha neoh; do
  D=/home/opc/moovex-latam-v3/02-AGENTES/$ag
  if [ -x "$D/venv/bin/python" ]; then P="$D/venv/bin/python"; else P="/usr/bin/python3.11"; fi
  "$P" -m py_compile "$D/poderes/powers.py" || { echo "FAIL py_compile $ag"; exit 1; }
done

echo "=== CI: unittest modulo SDD ==="
cd /home/opc/moovex-latam-v3/04-COMPARTIDO/lib/sdd
python3 -m unittest discover -s tests > /tmp/sdd_tests.log 2>&1 || { echo "FAIL SDD"; cat /tmp/sdd_tests.log; exit 1; }

echo "=== CI: pytest unit tests ==="
cd /home/opc/moovex-latam-v3/10-TESTS
if ! /home/opc/moovex-latam-v3/02-AGENTES/orbie/venv/bin/pytest unit/ -q --tb=no > /tmp/pytest.log 2>&1; then
    echo "FAIL: pytest unit tests"
    cat /tmp/pytest.log
    exit 1
fi
echo "=== CI: pytest OK ==="

echo "=== CI: YAML valido en 05-CONFIG ==="
for yml in /home/opc/moovex-latam-v3/05-CONFIG/*.yaml; do
    [ -f "$yml" ] || continue
    python3 -c "import sys; sys.path.insert(0, '/home/opc/moovex-latam-v3/04-COMPARTIDO/lib'); import yamlutil; yamlutil.load('$yml')" || { echo "FAIL: YAML invalido: $yml"; exit 1; }
done
echo "=== CI: YAML OK ==="

echo "=== CI OK ==="
