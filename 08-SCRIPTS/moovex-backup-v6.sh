#!/bin/bash
# MOOVEX LATAM v3 — Backup del sistema nuevo
# Fecha: 2026-11-12
set -euo pipefail

ROOT="/home/opc/moovex-latam-v3"
BACKUP_DIR="${ROOT}/07-BACKUPS"
DATE=$(date +%Y-%m-%d_%H%M%S)
DAY_OF_WEEK=$(date +%u)
DAY_OF_MONTH=$(date +%d)

# Destino según rotación
if [ "$DAY_OF_MONTH" = "01" ]; then
    DEST="${BACKUP_DIR}/monthly/${DATE}"
elif [ "$DAY_OF_WEEK" = "1" ]; then
    DEST="${BACKUP_DIR}/weekly/${DATE}"
else
    DEST="${BACKUP_DIR}/daily/${DATE}"
fi
mkdir -p "$DEST"

echo "[$(date)] Iniciando backup en $DEST"

# 1. SQLite (jobs.db)
if [ -f "${ROOT}/../moovex-runtime/data/jobs/jobs.db" ]; then
    cp "${ROOT}/../moovex-runtime/data/jobs/jobs.db" "${DEST}/jobs.db"
    echo "  ✓ jobs.db"
fi

# 2. PostgreSQL (pg_dump)
export PGPASSWORD="${PG_PASSWORD:?PG_PASSWORD no definida}"
pg_dump -h 127.0.0.1 -U moovex -d moovex -Fc -f "${DEST}/moovex.dump" 2>/dev/null && echo "  ✓ moovex.dump" || echo "  ✗ pg_dump falló"

# 3. Uploads + Reports (solo archivos, no carpetas vacías)
if [ -d "${ROOT}/../moovex-runtime/data/uploads" ]; then
    tar -czf "${DEST}/uploads.tar.gz" -C "${ROOT}/../moovex-runtime/data" uploads 2>/dev/null && echo "  ✓ uploads.tar.gz"
fi
if [ -d "${ROOT}/../moovex-runtime/data/reports" ]; then
    tar -czf "${DEST}/reports.tar.gz" -C "${ROOT}/../moovex-runtime/data" reports 2>/dev/null && echo "  ✓ reports.tar.gz"
fi

# 4. Config + Seguridad
tar -czf "${DEST}/config.tar.gz" -C "${ROOT}" 05-CONFIG 14-SEGURIDAD 2>/dev/null && echo "  ✓ config.tar.gz"

# 5. systemd units
tar -czf "${DEST}/systemd.tar.gz" -C /etc/systemd/system moovex-moovnet.service moovex-orchestrator.service 2>/dev/null && echo "  ✓ systemd.tar.gz"

# 6. Logs (últimos 7 días)
find "${ROOT}/../moovex-runtime/logs" -name "*.log" -mtime -7 -print0 2>/dev/null | tar -czf "${DEST}/logs.tar.gz" --null -T - 2>/dev/null && echo "  ✓ logs.tar.gz"

# 7. Cifrar todo con age
AGE_PUB="/etc/moovex/age.pub"
if [ -f "$AGE_PUB" ]; then
    tar -czf "${DEST}.tar.gz" -C "$(dirname "$DEST")" "$(basename "$DEST")"
    age -r "$(cat "$AGE_PUB")" -o "${DEST}.tar.gz.age" "${DEST}.tar.gz"
    rm -f "${DEST}.tar.gz"
    echo "  ✓ cifrado con age: ${DEST}.tar.gz.age"
else
    echo "  ✗ age.pub no encontrado, backup sin cifrar"
fi

# 8. Rotación: 7 diarios, 4 semanales, 12 mensuales
find "${BACKUP_DIR}/daily" -maxdepth 1 -type d -mtime +7 -exec rm -rf {} \; 2>/dev/null || true
find "${BACKUP_DIR}/weekly" -maxdepth 1 -type d -mtime +28 -exec rm -rf {} \; 2>/dev/null || true
find "${BACKUP_DIR}/monthly" -maxdepth 1 -type d -mtime +365 -exec rm -rf {} \; 2>/dev/null || true

echo "[$(date)] Backup completado: ${DEST}.tar.gz.age"
