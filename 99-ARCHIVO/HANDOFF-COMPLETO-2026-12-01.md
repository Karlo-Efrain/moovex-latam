# HANDOFF COMPLETO - MOOVEX LATAM v3 - 2026-12-01

## 1. COMO CONECTARSE

Servidor: red-principal (Oracle Cloud / OCI)
IP estatica: 157.137.188.108 (sobrevive reinicios)
Usuario: opc
Llave: C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key

Opcion A - comando directo (Windows PowerShell):
  ssh -i "C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key" opc@157.137.188.108

Opcion B - alias (recomendado, ya configurado en .ssh/config):
  ssh moovex

Nota: el handoff no incluye fingerprint de la llave ni el bloque Host moovex del config.
Si se reconstruye en otra maquina, consultar el servidor o el config local.

## 2. ESTRUCTURA DEL SERVIDOR

Raiz del proyecto: /home/opc/moovex-latam-v3/
Arbol viejo (cuarentena): /home/opc/moovex-latam.OLD-20261130/ (borrar 2026-12-07)
Rescate del arbol viejo: /home/opc/rescate-moovex-latam-viejo-20261130.tar.gz (62 KB)

Directorios principales de -v3:
  00NACION-Z/       auditorias, modelo de seguridad, inventario de datos
  01-MOOVNET/       bus (server.py), queue (jobqueue.py), orchestrator
  02-AGENTES/       orbie, arieh, sasha, neoh (cerebros)
  04-COMPARTIDO/    lib comun (httputil, logutil, llm_client)
  05-CONFIG/        routes.yaml (15 rutas), configuracion
  07-BACKUPS/       daily/, monthly/ (backups .tar.gz.age cifrados)
  08-SCRIPTS/       moovex-backup-v6.sh, etc.
  09-DATA/          jobs/jobs.db (SQLite), backups-deploy/
  21-API/           openapi/moovnet.yaml (documentacion)

## 3. SERVICIOS SYSTEMD Y PUERTOS

5 servicios activos (todos active):
  moovex-moovnet   puerto 5100  bus principal, valida X-Bus-Token
  moovex-orbie     puerto 5101  cerebro orquestador (poder_task, max_hops)
  moovex-arieh     puerto 5102  cerebro financiero/design (design_svg H2)
  moovex-sasha     puerto 5103  cerebro
  moovex-neoh      puerto 5104  cerebro

Servicios auxiliares:
  ollama            puerto 11434 (LLM local)
  nginx             puerto 8083

Verificar: sudo systemctl is-active moovex-orbie moovex-arieh moovex-sasha moovex-neoh moovex-moovnet

Variables de entorno (7 archivos, todos 600 root:root):
  /etc/moovex-moovnet.env
  /etc/moovex-orbie.env
  /etc/moovex-orchestrator.env
  /etc/moovex/arieh.env
  /etc/moovex-secrets/neoh.env
  /etc/moovex-secrets/sasha.env
  (nota: /etc/moovex-orbie-bus.env fue destruido con shred el 2026-12-01 por huerfano)

Base de datos:
  PostgreSQL: base moovex, usuario moovex, password Moovex2026Segura (en env)
  SQLite jobqueue: /home/opc/moovex-latam-v3/09-DATA/jobs/jobs.db

## 4. QUE ESTA COMPLETO (verificado 2026-12-01)

Fixes de codigo cerrados:
  A - semantic_search.py: carpeta_base a -v3 (buscar solo devuelve -v3)
  B - semantic_search.py: excluye _private + dedup por archivo
  C - powers.py:124: DISTINCT ON en memoria (sin duplicados)
  _ok (3 args), D1 (guardia arieh), D2 (contrato orbie), H1 (params orbie), getattr dual
  diagnostico_servicio: bug _ok() con 4 args -> fix 1 linea en orbie/poderes/powers.py:412

Skills verificadas end-to-end (5 rutas que el handoff previo llamaba fantasma):
  diagnostico_servicio  OK (tras fix)
  inspeccionar          OK (valida texto)
  backup                OK (crea .tar.gz.age real)
  notificar             OK (valida channel/body)
  sdd_pipeline          OK (valida intencion)

Orquestacion:
  poder_task en orbie/poderes/powers.py:1955
  max_hops=3 + E_MAX_HOPS_EXCEEDED en powers.py:1972-1974
  design_svg (H2) en arieh/skills/design_svg.py + arieh.py:16,37 + orbie powers.py:1957
  bus hace forward simple (01-MOOVNET/bus/server.py:216), no cuenta hops (correcto)

Seguridad:
  BUS_TOKEN rotado + X-Bus-Token validado en bus (server.py:188-194)
  X-Bus-Token propagado a orbie (systemd drop-in)
  X-Bus-Token documentado en 21-API/openapi/moovnet.yaml (securitySchemes + security en /task)
  2 .bak con secretos + 1 orbie-bus.env huerfano destruidos con shred -u
  7 env files en 600 root:root
  psql funciona con PGPASSWORD del env (ya no requiere sudo -u postgres)

Infraestructura:
  Jobqueue: SQLite 09-DATA/jobs/jobs.db, done=17 failed=7 queued=0
  Backup full: 36 MB (2026-12-01_000001.tar.gz.age) + 57 KB test (08:11)
  deploy.sh con validacion de imports en venv (positivo y negativo probado)

Limpieza y rescate:
  34 modulos backend/orbis/skills/*.py rescatados (5 criticos: command_executor, file_manager, premium_router, semantic_search, script_runner)
  2 SQLite de clientes, .env (600), historial, backend_orbis.py, jobs.db
  grep de referencias a /home/opc/moovex-latam/ en codigo productivo: vacio

## 5. QUE ESTA INCOMPLETO (ninguno urgente)

1. Borrado de moovex-latam.OLD-20261130/ -> 2026-12-07 (esperar 1 semana)
   Comando: sudo rm -rf /home/opc/moovex-latam.OLD-20261130

2. deploy.sh solo sirve para .py (valida con py_compile)
   Mejora futura: deteccion por extension (.py -> py_compile, .yaml -> yaml.safe_load)
   Workaround actual: para YAML/JSON usar cp + validacion especifica

3. Formacion de cerebros: logica de aprendizaje/memoria a largo plazo (hoy estaticos)

4. Monitoreo: evaluar dashboard externo (Prometheus/Grafana) para max_hops y logs del bus

5. Infraestructura pendiente: logrotate, Backup Policy OCI, CPU/MemoryAccounting en .service

6. Skills no implementadas en routes.yaml: ninguna (las 5 "fantasma" quedaron cerradas el 2026-12-01)

7. Orquestacion multi-cerebro (H3, max_hops en bus): decision tomada, cerebro limita, bus forwardea

## 6. REGLAS DE ORO (no repetir fallos)

PROHIBIDO:
  - nano (propenso a error humano, bloquea automatizacion)
  - heredoc << EOF (se trunca en SSH/terminal web)
  - sed en caliente
  - Python o Markdown sueltos en bash (bash los rechaza con syntax error; ensucian la salida)

FLUJO OBLIGATORIO para cambios de codigo:
  1. Generar archivo nuevo en /tmp con python3 -c o printf
  2. Validar: wc -l, grep -n "def ", ast.parse (Python), yaml.safe_load (YAML)
  3. deploy.sh <ruta_destino> <ruta_temporal> <nombre_servicio>
  4. deploy.sh hace backup -> reemplazo -> validacion -> restart -> rollback automatico si falla

ADVERTENCIAS:
  - py_compile engana: basura sintacticamente valida da PY_OK. Validar con wc -l y grep -n "def ".
  - deploy.sh solo para .py. Para YAML/JSON: cp + validacion especifica.

## 7. COMANDOS DE VERIFICACION RAPIDA

Servicios:
  sudo systemctl is-active moovex-orbie moovex-arieh moovex-sasha moovex-neoh moovex-moovnet

Buscar (con token):
  curl -s -X POST http://localhost:5100/task -H "Content-Type: application/json" -H "X-Bus-Token: $(sudo grep ^BUS_TOKEN= /etc/moovex-moovnet.env | cut -d= -f2)" -d "{\"id\":\"v\",\"ts\":\"2026-12-01T12:00:00-06:00\",\"from\":\"orbie\",\"to\":\"orbie\",\"type\":\"task.request\",\"payload\":{\"skill\":\"buscar\",\"params\":{\"query\":\"ORBIS\"}}}" | head -c 300

Jobqueue:
  sqlite3 /home/opc/moovex-latam-v3/09-DATA/jobs/jobs.db "SELECT status, count(*) FROM jobs GROUP BY status;"

psql:
  PGPASSWORD=Moovex2026Segura psql -h 127.0.0.1 -U moovex -d moovex -c "SELECT 1;"

## 8. COMO CONTINUAR

Siguiente paso inmediato: 2026-12-07 borrar moovex-latam.OLD-20261130/ si todo sigue sano.
Despues: elegir entre (a) mejora deploy.sh por extension, (b) formacion de cerebros,
(c) monitoreo Prometheus/Grafana, (d) infraestructura (logrotate, backup policy, CPU/MemoryAccounting).

El sistema esta estable y documentado. Cualquier cambio de codigo: /tmp + deploy.sh + validacion + rollback.

## 9. CORRECCIONES POST-VERIFICACION (2026-12-01, evidencia real)

Puertos (verificados con curl, no inferidos):
  5100 moovnet  200 /health
  5101 orbie    200 /health
  5102 arieh    200 /health
  5103 sasha    200 /health
  5104 neoh     200 /health
  11434 ollama  200 en /api/tags (NO en /health; /health da 404)
  8083 nginx    200 en / (NO en /health; /health da 404)

routes.yaml: son 16 rutas, no 15. La 16 es design_svg (L109).
Lista: memoria, buscar, leer_archivo, crear_archivo, traducir_texto, analizar_codigo,
salud_cerebros, diagnostico_servicio, inspeccionar, backup, notificar, sdd_pipeline,
verify_book, analyze_dataset, os, design_svg.

Drop-in orbie: /etc/systemd/system/moovex-orbie.service.d/bus-token.conf (52 B)
usa EnvironmentFile= (confirmado). Inyecta env adicional a orbie.

BUS_TOKEN actual sha256: 8c285be56937e8d5d1eb7868d3de7b5966cb8017347c10cf769847ffe84fbad1
No hay con que comparar (el .bak viejo se destruyo con shred). Solo confirma que hay token activo.

Alias ssh moovex: NO verificado en esta sesion (type es de PowerShell, no de bash).
Verificar en Windows: type C:\Users\Karlo_Velasquez.OADOMAIN\.ssh\config

Comandos de verificacion corregidos:
  Puertos:  for p in 5100 5101 5102 5103 5104; do echo -n "$p: "; curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:$p/health; done
  Ollama:   curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:11434/api/tags
  Nginx:    curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8083/
  Rutas:    grep -c "^  [a-z_]*:" /home/opc/moovex-latam-v3/05-CONFIG/routes.yaml   # debe dar 16
