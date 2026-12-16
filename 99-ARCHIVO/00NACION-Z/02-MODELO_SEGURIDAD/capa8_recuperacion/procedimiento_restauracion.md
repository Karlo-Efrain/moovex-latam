# PROCEDIMIENTO DE RESTAURACIÓN — Capa 8

## Requisitos

- Clave privada de age (FUERA del servidor, en el equipo del responsable)
- Acceso SSH al servidor
- `age`, `gzip`, `sqlite3` instalados

## Pasos

### 1. Descargar el backup cifrado del servidor

```bash
scp -i <clave-ssh> opc@139.177.98.105:/home/opc/backups_hourly/db/daily/2026-11-12_00_clientes.sqlite.gz.age ./
```

### 2. Descifrar con age (en el equipo del responsable)

```bash
age -d -i <clave-privada-age> 2026-11-12_00_clientes.sqlite.gz.age > clientes.sqlite.gz
```

### 3. Descomprimir

```bash
gunzip clientes.sqlite.gz
```

### 4. Verificar integridad

```bash
sqlite3 clientes.sqlite "PRAGMA integrity_check;"
# Debe devolver: ok
```

### 5. Contar tablas

```bash
sqlite3 clientes.sqlite "SELECT COUNT(*) FROM sqlite_master WHERE type='table';"
```

### 6. Comparar con el original (si está disponible)

```bash
sqlite3 clientes.sqlite ".tables"
```

## Notas

- La clave privada de age NUNCA debe estar en el servidor
- Los backups se generan cada 6 horas (00:00, 06:00, 12:00, 18:00)
- Rotación: 30 diarias, 12 semanales, 12 mensuales
- Los archivos se cifran con age (X25519) + gzip
- El offsite está en OCI Object Storage (bucket moovex-backups)
