# POLÍTICAS DE DATOS — Capa 6
Fecha: 2026-11-12

## 1. Política de retención

| Tipo | Retención | Implementación |
|---|---|---|
| LITE | 4 copias | moovex-backup-v5.sh (ROTATE_LITE=4) |
| DB diarias | 30 copias | moovex-backup-v5.sh (ROTATE_DB_DAILY=30) |
| DB semanales | 12 copias | moovex-backup-v5.sh (ROTATE_DB_WEEKLY=12) |
| DB mensuales | 12 copias | moovex-backup-v5.sh (ROTATE_DB_MONTHLY=12) |
| Logs de backup | 64 KB (crece lento) | Sin rotación automática (pendiente) |

**Frecuencia:** cada hora (LITE), cada 6 horas (DB: 00, 06, 12, 18)

**Cifrado:** age (X25519) + gzip

**Offsite:** OCI Object Storage (bucket moovex-backups)

## 2. Política de acceso

| Recurso | Quién puede acceder | Cómo |
|---|---|---|
| DBs de clientes (clientes.sqlite, clientes3.sqlite) | Solo `opc` | Permisos 600 |
| Backups cifrados (.sqlite.gz.age) | Solo `opc` (en el servidor) | Permisos 644 (lectura) |
| Clave privada de age | Nadie en el servidor (FUERA) | Equipo del responsable |
| Logs de backup | Solo `opc` | Permisos 644 |
| Inventario de datos | Solo `opc` | Permisos 644 |

**Regla:** solo `opc` puede leer/escribir las DBs de clientes. Nadie más.

## 3. Política de exportación

| Qué | Cómo | Quién autoriza |
|---|---|---|
| Datos de clientes | Vía NEXUS (aduana digital) | CEO |
| Backups cifrados | Vía scp/ssh con clave | CEO |
| Resultados de agentes | Vía NEXUS | CEO |
| Informes | Vía NEXUS | CEO |

**Principio de oro:** "No vendemos el cerebro, vendemos el resultado."

**NEXUS es la aduana:** lo que se produce en privado pasa por NEXUS, el CEO lo verifica, y solo entonces alimenta a las unidades públicas.

## 4. Política de eliminación

| Qué | Cómo | Quién autoriza |
|---|---|---|
| DBs de clientes | Manual, con backup previo | CEO |
| Backups viejos | Rotación automática (30/12/12) | Script |
| Logs viejos | Manual o rotación (pendiente) | CEO |
| freeapi.db (huérfano) | Eliminado 2026-11-11 | CEO |

**Regla:** nada se elimina sin backup previo. La rotación automática solo borra backups que ya cumplieron su retención.

## 5. Ubicación de datos

| Dato | Ubicación |
|---|---|
| DBs de clientes | /home/opc/moovex-latam/cerebros/orbis/workspace/db/ |
| Backups | /home/opc/backups_hourly/db/daily/ (y weekly/monthly) |
| Logs de backup | /home/opc/moovex-backup.log |
| Clave pública age | /etc/moovex/age.pub |
| Clave privada age | FUERA del servidor (equipo del responsable) |
| Inventario | /home/opc/moovex-latam-v3/00NACION-Z/02-MODELO_SEGURIDAD/capa6_datos/ |

## 6. Pendientes

- [ ] Rotación de logs de backup (64 KB, crece lento)
- [ ] Definir política de exportación para NEXUS (cuando se construya)
- [ ] Definir política de eliminación para logs viejos
- [ ] Documentar ubicación de datos de los 4 agentes (cuando se construyan)
