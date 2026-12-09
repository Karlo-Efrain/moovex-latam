# Handoff completo — MOOVEX LATAM v3 — Actualizado 26-nov-2026

Documento de continuidad. Versión original: 25-nov-2026. Actualizado: 26-nov-2026 (cierre formal del Lote 1).

## 1. Conexión al servidor

IP: 139.177.98.105
Usuario: opc
Prompt esperado: [opc@red-principal ~]$

### Claves SSH

| Origen | Ruta | Estado |
|---|---|---|
| Casa | C:\Users\Karlo\Desktop\moovex.key | ✅ funciona |
| Oficina | C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key | ✅ VERIFICADA 26-nov-2026 |

### Comando de conexión (PowerShell, Windows)

ssh -i "C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key" opc@139.177.98.105

### Al entrar

tm
## 1. Conexión al servidor

IP: 139.177.98.105
Usuario: opc
Prompt esperado: [opc@red-principal ~]$

### Claves SSH

| Origen | Ruta | Estado |
|---|---|---|
| Casa | C:\Users\Karlo\Desktop\moovex.key | ✅ funciona |
| Oficina | C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key | ✅ VERIFICADA 26-nov-2026 |

### Comando de conexión (PowerShell, Windows)

ssh -i "C:\Users\Karlo_Velasquez.OADOMAIN\moovex.key" opc@139.177.98.105

### Al entrar

tmux new -s moovex

Si la SSH se cae: tmux attach -t moovex. La sesión sobrevive a la desconexión.

## 2. Estructura del proyecto

/home/opc/moovex-latam-v3/
├── 01-DOCS/                    # matriz_distribucion.md, HANDOFF.md
├── 02-AGENTES/
│   ├── orbie/                  # powers.py, config.yaml, orbie.py, venv/
│   ├── arieh/                  # powers.py, config.yaml, arieh.py, venv/
│   ├── sasha/                  # powers.py, config.yaml, sasha.py, venv/, lib/inspection_proxy.py
│   └── neoh/                   # powers.py, config.yaml, neoh.py, venv/
├── 04-COMPARTIDO/lib/          # httputil, logutil, llm_client, envelope
└── 10-DOCS/                    # docs del scheduler

### Servicios systemd

| Servicio | Puerto | Estado |
|---|---|---|
| moovex-orbie | 5101 | ✅ active |
| moovex-arieh | 5102 | ✅ active |
| moovex-sasha | 5103 | ✅ active |
| moovex-neoh | 5104 | ✅ active |
| moovex-moovnet | 5100 | ✅ active (bus) |
| moovex-orchestrator | — | ✅ active |
| moovex-scheduler | — | ⚠️ one-shot, inactive normal (lo dispara moovex-scheduler.timer, activo) |

Nota: el bus se llama moovex-moovnet, NO moovnet.

## 3. Estado del Lote 1 (poderes 1–10) — CERRADO FORMALMENTE el 26-nov-2026

### Poderes implementados por cerebro

| Cerebro | Poderes | PODERES_ASIGNADOS | Health reporta |
|---|---|---|---|
| orbie | 1–9 | ✅ 9 nombres | ✅ 9 |
| arieh | 3, 8 | ✅ 2 nombres | ✅ 2 |
| sasha | 3, 10 | ✅ 2 nombres | ✅ 2 |
| neoh | 1, 3 | ✅ 2 nombres | ✅ 2 |

Total: 15 poderes implementados, probados a mano y reportados en el health.

### Reparto del Lote 1

| # | Poder | Implementa en |
|---|---|---|
| 1 | poder_salud_cerebros | orbie, neoh |
| 2 | poder_trazabilidad | orbie |
| 3 | poder_memoria | orbie, arieh, sasha, neoh |
| 4 | poder_enrutar | orbie |
| 5 | poder_estado_sistema | orbie |
| 6 | poder_catalogo_habilidades | orbie |
| 7 | poder_listar_herramientas | orbie |
| 8 | poder_inspeccionar | orbie, arieh |
| 9 | poder_diagnostico_servicio | orbie |
| 10 | poder_buscar | sasha |

## 4. Health de los 4 cerebros (verificado 25-nov)

- orbie (:5101): 9 poderes
- arieh (:5102): 2 poderes (poder_memoria, poder_inspeccionar)
- sasha (:5103): 2 poderes (poder_memoria, poder_buscar)
- neoh (:5104): 2 poderes (poder_salud_cerebros, poder_memoria)

## 5. EnvironmentFiles (verificados)

| Cerebro | Ruta | Permisos | PGPASSWORD |
|---|---|---|---|
| orbie | /etc/moovex-orbie.env | 640 root:opc | ✅ |
| arieh | /etc/moovex/arieh.env | 600 root:root | ✅ |
| sasha | /etc/moovex-secrets/sasha.env | 600 root:root | ✅ |
| neoh | /etc/moovex-secrets/neoh.env | 600 root:root | ✅ |

Las rutas NO son uniformes. Verificar con systemctl cat <svc> | grep -i environmentfile.

## 6. Cierre formal del Lote 1 — COMPLETADO 26-nov-2026

### 6.1. Backup

- Archivo: /home/opc/backup-lote1-20261126-113153.tar.gz
- Tamaño: 42 MB
- Integridad: tar -tzf → VÁLIDO
- Contenido: 02-AGENTES + 01-DOCS

### 6.2. Nota de cierre en matriz

01-DOCS/matriz_distribucion.md (12507 bytes, 26-nov 11:35) tiene al final la sección "Notas de cierre" con el resumen del Lote 1.

Verificado: grep -c '^|' → 112 (110 filas de datos + 2 cabecera/separador). Tabla intacta.

### 6.3. Handoff actualizado (este documento)

## 7. Lecciones (#48–#71)

### Del 25-nov (#48–#69)

- **#48** — El health reporta skills y poderes por separado.
- **#49** — logutil solo tiene get_logger(channel, level).
- **#50** — SELinux etiqueta archivos creados con tee como user_tmp_t. Usar restorecon -v.
- **#51** — Python >50 líneas: truncate -s 0 + pegar bloque completo.
- **#52** — Regex de secretos: prefijos conocidos, no {32,} genérico.
- **#53** — EnvironmentFile=-/ruta es opcional. Fallo silencioso.
- **#54** — Cada cerebro tiene su propio EnvironmentFile.
- **#55** — No usar sudo para ejecutar el python del venv.
- **#56** — Al probar poderes a mano, exportar variables del EnvironmentFile.
- **#57** — cat > trunca; cat >> hace append. Verificar tamaño antes/después.
- **#58** — Rutas de EnvironmentFile no uniformes.
- **#59** — Pegar varios comandos con sudo produce ejecuciones parciales. Un comando por mensaje.
- **#60** — Verificar contenido del env file, no solo existencia.
- **#61** — for v in ...; do grep -q ... || grep ... >> ...; done para añadir variables.
- **#62** — sudo python3 -m pip install instala en el Python del sistema.
- **#63** — El health lee poderes de config.yaml.
- **#64** — Fragmentos YAML no se pegan sueltos.
- **#65** — poderes: va DENTRO de agent:.
- **#66** — CONFIG["agent"] vs CONFIG.get("agent", {}).
- **#67** — No pegar fragmentos de código sueltos.
- **#68** — Verificar yaml.safe_load que d['agent'].get('poderes') no es None.
- **#69** — Reescribir config.yaml con cat > es más seguro que sed.

### Nuevas del 26-nov

- **#70** — tar -xzf ... <archivo> extrae y sobrescribe; NO verifica. Para verificar usar tar -tzf. El tar -xzf solo para restaurar de verdad tras corrupción confirmada. En esta sesión se ejecutó dos veces como "verificación" y borró la nota de cierre recién escrita.
- **#71** — El terminal corta pegados largos (>80-90 líneas). Para documentos largos usar nano o scp, o pegar en bloques de <40 líneas. No pegar bloques de 180 líneas.

## 8. Punto de retoma exacto (26-nov-2026)

El Lote 1 está CERRADO FORMALMENTE. Backup hecho, matriz con nota, handoff actualizado.

### Siguiente paso: Lote 2 (poderes 11–20)

Verificar qué está realmente implementado vs. solo asignado en matriz:

grep -rn 'def poder_' /home/opc/moovex-latam-v3/02-AGENTES/*/poderes/powers.py

Comparar con la matriz (poderes 11–20: leer_archivo, crear_archivo, crear_tarea, backup, notificar, secretos, mapear_sistema, conectar_cerebros, analizar_financiero, matematicas).

### Auditoría pendiente de Sasha (no bloqueante)

inspection_proxy.py existe y se usa, pero no se han revisado los SENSITIVE_PATTERNS. ProtectHome=no + InaccessiblePaths= vacío permiten leer todo /home/opc. Endurecer si procede.

## 9. Lo que NO hay que tocar

- Los 4 cerebros: activos, health correcto.
- Env files: 600 root:root (orbie 640 root:opc), con PGPASSWORD.
- Servicios: activos. No reiniciar sin motivo.
- Backup backup-lote1-20261126-113153.tar.gz: no borrar hasta cierre del Lote 2.

## 10. Verificación rápida

systemctl is-active moovex-orbie moovex-arieh moovex-sasha moovex-neoh moovex-moovnet moovex-orchestrator
systemctl list-timers moovex-scheduler.timer
for p in 5101 5102 5103 5104; do curl -s http://localhost:$p/health | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['agent'], len(d.get('poderes',[])))"; done
tar -tzf /home/opc/backup-lote1-20261126-113153.tar.gz > /dev/null 2>&1 && echo "VÁLIDO" || echo "CORRUPTO"
