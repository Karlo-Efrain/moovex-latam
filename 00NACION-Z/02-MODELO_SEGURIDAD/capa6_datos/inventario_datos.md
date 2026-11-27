# INVENTARIO DE DATOS — Capa 6

## SQLite (activas)

| DB | Ruta | Tamano | Dueno | Permisos | Integridad | Proposito |
|---|---|---|---|---|---|---|
| clientes.sqlite | cerebros/orbis/workspace/db/clientes.sqlite | 8.0 KB | opc:opc | 600 | ok | Datos de clientes O.R.B.I.S. |
| clientes3.sqlite | cerebros/orbis/workspace/db/clientes3.sqlite | 8.0 KB | opc:opc | 600 | ok | Datos de clientes O.R.B.I.S. |

## SQLite (eliminadas)

| DB | Ruta | Motivo |
|---|---|---|
| freeapi.db | /home/opc/freeapi.db | 0 tablas, sin procesos, root:root, huerfano |

## PostgreSQL

| DB | Dueno | Proposito |
|---|---|---|
| postgres | postgres | Sistema |
| template0 | postgres | Sistema |
| template1 | postgres | Sistema |

No hay DBs de aplicacion en PostgreSQL.

## Politicas

- Retencion: backups diarios (30), semanales (12), mensuales (12) via moovex-backup-v5.sh
- Acceso: solo opc (permisos 600) para DBs de clientes
- Exportacion: por definir (NEXUS como aduana)
- Eliminacion: manual, con backup previo

## Acciones tomadas (2026-11-11)

- [x] Cambiar permisos de DBs de clientes a 600
- [x] Verificar integridad (ambas ok)
- [x] Verificar proposito de freeapi.db (vacio, huerfano)
- [x] Eliminar freeapi.db
- [x] Documentar inventario
