#!/bin/bash
# moovex-backup-v5.sh — Script NUEVO desde cero
# Corrige: DB real = cerebros/orbis/workspace/db/{clientes,clientes3}.sqlite
# Respaldas ambas DBs, cifrado age, rotación 30/12/12, offsite OCI

set -euo pipefail
export PATH="/usr/local/bin:$PATH:/usr/bin"

# ===== CONFIG =====
BASE="/home/opc/moovex-latam-v3"
BACKUP_BASE="/home/opc/backups_hourly"
LOG="/home/opc/moovex-backup.log"
AGE_PUB_FILE="/etc/moovex/age.pub"
OCI_BUCKET="moovex-backups"

# DBs reales (las 2)
DB_DIR="/home/opc/moovex-runtime/data/cerebros_orbis/workspace/db"
DB_NAMES=("clientes" "clientes3")

# Rotación
ROTATE_LITE=4
ROTATE_DB_DAILY=30
ROTATE_DB_WEEKLY=12
ROTATE_DB_MONTHLY=12

# Fechas
TIMESTAMP=$(date +%Y-%m-%d_%H)
DAY=$(date +%Y-%m-%d)
HOUR=$(date +%H)

# ===== FUNCIONES =====
log() {
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"
}

cleanup() {
    [ -n "${TMP:-}" ] && rm -f "$TMP" 2>/dev/null || true
}

rotate_tiered() {
    local SRC="$1"
    local DAY_DIR="$BACKUP_BASE/db/daily"
    local WEEK_DIR="$BACKUP_BASE/db/weekly"
    local MONTH_DIR="$BACKUP_BASE/db/monthly"

    mkdir -p "$DAY_DIR" "$WEEK_DIR" "$MONTH_DIR"

    # Diarias: mantener últimas ROTATE_DB_DAILY
    ls -t "$DAY_DIR"/*.sqlite.gz.age 2>/dev/null | tail -n +$((ROTATE_DB_DAILY + 1)) | xargs -r rm -f || true

    # Semanales: lunes
    if [ "$(date +%u)" = "1" ]; then
        cp -n "$SRC" "$WEEK_DIR/" 2>/dev/null || true
    fi
    ls -t "$WEEK_DIR"/*.sqlite.gz.age 2>/dev/null | tail -n +$((ROTATE_DB_WEEKLY + 1)) | xargs -r rm -f || true

    # Mensuales: día 01
    if [ "$(date +%d)" = "01" ]; then
        cp -n "$SRC" "$MONTH_DIR/" 2>/dev/null || true
    fi
    ls -t "$MONTH_DIR"/*.sqlite.gz.age 2>/dev/null | tail -n +$((ROTATE_DB_MONTHLY + 1)) | xargs -r rm -f || true
}

trap cleanup EXIT
trap 'log "ERROR linea=$LINENO cmd=$BASH_COMMAND"' ERR

# ===== VALIDACIONES =====
if ! command -v age >/dev/null 2>&1; then
    log "ERROR age_no_instalado"
    exit 1
fi

if [ ! -r "$AGE_PUB_FILE" ]; then
    log "ERROR age_pub_no_disponible file=$AGE_PUB_FILE"
    exit 1
fi

AGE_PUB=$(cat "$AGE_PUB_FILE")
if [ -z "$AGE_PUB" ]; then
    log "ERROR age_pub_vacia file=$AGE_PUB_FILE"
    exit 1
fi

mkdir -p "$BACKUP_BASE/lite" "$BACKUP_BASE/db/daily" "$BACKUP_BASE/db/weekly" "$BACKUP_BASE/db/monthly"

# ===== 1. LITE cada hora =====
LITE_DIR="$BACKUP_BASE/lite/$TIMESTAMP"
mkdir -p "$LITE_DIR"

for dir in 01-MOOVNET 02-AGENTES 04-COMPARTIDO 05-CONFIG 08-SCRIPTS 21-API; do
    if [ -d "$BASE/$dir" ]; then
        rsync -a --exclude=venv --exclude=__pycache__ --exclude="*.pyc" "$BASE/$dir" "$LITE_DIR/" 2>/dev/null || cp -r "$BASE/$dir" "$LITE_DIR/" 2>/dev/null || true
    fi
done

for file in AGENTS.md reporte.html; do
    if [ -f "$BASE/$file" ]; then
        cp "$BASE/$file" "$LITE_DIR/" 2>/dev/null || true
    fi
done

# .env NO se copia
rm -rf "$LITE_DIR/docs/bases_educativas" 2>/dev/null || true
rm -rf "$LITE_DIR/docs/bases_educativas_texto" 2>/dev/null || true

cd "$BACKUP_BASE/lite"
ls -dt */ 2>/dev/null | tail -n +$((ROTATE_LITE + 1)) | xargs rm -rf 2>/dev/null || true
cd - > /dev/null

log "LITE OK dir=$LITE_DIR"

# ===== 2. DB cada 6h (cifrado + offsite) =====
if [ "$HOUR" = "00" ] || [ "$HOUR" = "06" ] || [ "$HOUR" = "12" ] || [ "$HOUR" = "18" ]; then
    for DB_NAME in "${DB_NAMES[@]}"; do
        DB_ORIGEN="$DB_DIR/${DB_NAME}.sqlite"
        DB_FILE="$BACKUP_BASE/db/${DAY}_${HOUR}_${DB_NAME}.sqlite.gz.age"

        if [ ! -f "$DB_ORIGEN" ]; then
            log "WARN DB no existe file=$DB_ORIGEN"
            continue
        fi

        if [ -f "$DB_FILE" ]; then
            log "DB SKIP file=$DB_FILE ya_existe"
            cp -n "$DB_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true
            rm -f "$DB_FILE"
            continue
        fi

        TMP="/tmp/moovex_bk_${DB_NAME}_$$.sqlite"

        # 1) VACUUM INTO
        if ! sqlite3 "$DB_ORIGEN" "VACUUM INTO '$TMP'" 2>/dev/null; then
            log "ERROR vacuum file=$DB_ORIGEN"
            rm -f "$TMP"
            continue
        fi

        # 2) Integridad ANTES de cifrar
        RESULT=$(sqlite3 "$TMP" "PRAGMA integrity_check;")
        TABLES=$(sqlite3 "$TMP" "SELECT count(*) FROM sqlite_master WHERE type='table';")

        if [ "$RESULT" != "ok" ]; then
            log "ERROR integridad db=$DB_NAME result=$RESULT"
            rm -f "$TMP"
            continue
        fi

        # 3) gzip | age
        if ! gzip -c "$TMP" | age -r "$AGE_PUB" -o "$DB_FILE"; then
            rm -f "$DB_FILE" "$TMP"
            log "ERROR cifrado fallo db=$DB_NAME file=$DB_FILE"
            continue
        fi
        rm -f "$TMP"

        # 4) Copia diaria
        cp -n "$DB_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true

        # 5) Rotación
        rotate_tiered "$DB_FILE" || log "WARN rotacion fallo pero respaldo OK"

        # 6) Offsite OCI
        if command -v oci >/dev/null 2>&1; then
            if oci os object put --auth instance_principal --bucket-name "$OCI_BUCKET" --file "$DB_FILE" --name "db/$(basename "$DB_FILE")" --force > /dev/null 2>&1; then
                log "OFFSITE OK db=$DB_NAME file=$(basename "$DB_FILE")"
            else
                log "ERROR offsite db=$DB_NAME file=$(basename "$DB_FILE")"
            fi
        else
            log "ERROR offsite oci_cli_no_instalado"
        fi

        DB_SIZE=$(stat -c%s "$DB_FILE")
        log "DB OK db=$DB_NAME file=$DB_FILE size=$DB_SIZE tablas=$TABLES integrity=ok cifrado=age"
        rm -f "$DB_FILE"
    done
fi

log "FIN backup v5"
