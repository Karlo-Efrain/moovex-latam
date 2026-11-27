# Runbook de Operaciones — MOOVEX LATAM v3

**Propósito:** procedimientos operativos.
**Audiencia:** operador del sistema.
**Última actualización:** 2026-11-27

---

## 1. Servicios

| Servicio | Puerto | Python |
|---|---|---|
| moovex-moovnet | :5100 | — |
| moovex-orbie | :5101 | /usr/bin/python3.11 |
| moovex-arieh | :5102 | venv |
| moovex-sasha | :5103 | venv |
| moovex-neoh | :5104 | venv |
| postgresql | :5432 | — |
| ollama | :11434 | — |
| nginx | :8083 | — |

## 2. Diagnóstico rápido

**Servicios vivos:**
```bash
for svc in moovex-orbie moovex-arieh moovex-sasha moovex-neoh moovex-moovnet; do echo -n "$svc: "; systemctl is-active $svc; done
```

**Cerebros responden:**
```bash
for port in 5100 5101 5102 5103 5104; do echo -n ":$port -> "; curl -s --max-time 3 http://127.0.0.1:$port/health > /dev/null && echo OK || echo FALLA; done
```

**Postgres:**
```bash
sudo -u postgres psql -d moovex -c "SELECT extname FROM pg_extension WHERE extname='vector';"
```

## 3. Incidentes comunes

### 3.1 Un cerebro no responde

```bash
sudo journalctl -u moovex-<ag> -n 50 --no-pager
cd /home/opc/moovex-latam-v3/02-AGENTES/<ag>
./venv/bin/python -m py_compile poderes/powers.py
ls -lt poderes/powers.py.bak-* | head -3
cp -p poderes/powers.py.bak-<fecha> poderes/powers.py
./venv/bin/python -m py_compile poderes/powers.py && echo OK
sudo systemctl restart moovex-<ag>
```

### 3.2 Un poder falla pero /health OK

```bash
cd /home/opc/moovex-latam-v3/02-AGENTES/<ag>
export PGHOST=127.0.0.1 PGPORT=5432 PGDATABASE=moovex PGUSER=moovex
export PGPASSWORD="$(sudo grep '^PGPASSWORD=' /etc/moovex-<env> | cut -d= -f2-)"
./venv/bin/python -c "import sys; sys.path.insert(0,'.'); from poderes import powers; print(powers.<poder>({...}))"
./venv/bin/python -c "import psycopg2" || ./venv/bin/pip install psycopg2-binary
```

### 3.3 Postgres no responde

```bash
sudo systemctl restart postgresql
sleep 2
sudo -u postgres psql -d moovex -c "SELECT 1;"
```

### 3.4 CI bloquea commit

```bash
cd /home/opc/moovex-latam-v3/02-AGENTES/<ag> && ./venv/bin/python -m py_compile poderes/powers.py
cd /home/opc/moovex-latam-v3/04-COMPARTIDO/lib/sdd && python3 -m unittest discover -s tests -v
```

### 3.5 CD no reinicia

```bash
sudo -n systemctl restart moovex-orbie && echo NOPASSWD_OK
git diff-tree --no-commit-id --name-only -r HEAD | grep -E 'powers.py|config.yaml'
```

### 3.6 powers.py corrupto

```bash
cd /home/opc/moovex-latam-v3/02-AGENTES/<ag>/poderes
cp -p powers.py.bak-<fecha> powers.py
/usr/bin/python3.11 -m py_compile powers.py && echo OK
```

## 4. Operaciones rutinarias

**Reiniciar un cerebro:** `sudo systemctl restart moovex-<ag>`

**Reiniciar los 4:**
```bash
sudo systemctl restart moovex-orbie moovex-arieh moovex-sasha moovex-neoh
for port in 5101 5102 5103 5104; do curl -s --max-time 3 http://127.0.0.1:$port/health > /dev/null && echo ":$port OK" || echo ":$port FALLA"; done
```

**Backup manual:**
```bash
sudo tar -czf /home/opc/backup-manual-$(date +## 5. Escalación

Llamar a humano si: cerebro no arranca tras 3 intentos, postgres no responde, backup no restaura, acceso no autorizado, pérdida de datos.

**Snapshot antes de escalar:**
```bash
{ date; for svc in moovex-*; do echo -n "$svc: "; systemctl is-active $svc; done; for port in 5100 5101 5102 5103 5104; do curl -s http://127.0.0.1:$port/health; done; git log --oneline -3; } > /tmp/snapshot-$(date +)
```

Llamar a humano si: cerebro no arranca tras 3 intentos, postgres no responde, backup no restaura, acceso no autorizado, pérdida de datos.

## 6. Referencia rápida

**Puertos:** 5100 moovnet · 5101 orbie · 5102 arieh · 5103 sasha · 5104 neoh · 5432 postgres · 11434 ollama · 8083 nginx

**Env:** orbie=/etc/moovex-orbie.env · arieh=/etc/moovex/arieh.env · sasha/neoh=/etc/moovex-secrets/*.env

**NUNCA sin backup:** rm -rf 02-AGENTES/01-DOCS/04-COMPARTIDO · git reset --hard · DROP DATABASE · systemctl disable moovex-*

---

**Lecciones aplicadas:** #48/#49 (verificar backups) · #60 (no sed en Python) · #69 (bloques >40 líneas → printf) · #70 (ast, no index) · #71 (backup-sesion-final)
