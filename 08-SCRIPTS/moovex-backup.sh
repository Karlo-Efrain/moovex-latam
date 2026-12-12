#!/bin/bash
# moovex-backup.sh — Backup consolidado MOOVEX LATAM v3
# Corre como root (necesita .env y pg_dump).
# LITE cada hora + DB cada 6h (SQLite + PostgreSQL) + age + offsite OCI.

set -euo pipefail
export PATH="/usr/local/bin:$PATH:/usr/bin"

BASE="/home/opc/moovex-latam-v3"
BACKUP_BASE="/home/opc/backups_hourly"
RUNTIME_BASE="/home/opc/moovex-runtime"
LOG="/home/opc/moovex-backup.log"
AGE_PUB_FILE="/etc/moovex/age.pub"
OCI_BUCKET="moovex-backups"

SQLITE_DIR="$RUNTIME_BASE/data/cerebros_orbis/workspace/db"
SQLITE_NAMES=("clientes" "clientes3")
PG_DB="moovex_memory"
PG_USER="moovex"
PG_HOST="127.0.0.1"

ROTATE_LITE=4
ROTATE_DB_DAILY=30
ROTATE_DB_WEEKLY=12
ROTATE_DB_MONTHLY=12

EXCLUDE_DIRS=("07-BACKUPS" "12-BASURERO" "13-SECRETS" "99-ARCHIVO" "backups" ".git")

TIMESTAMP=$(date +%Y-%m-%d_%H)
DAY=$(date +%Y-%m-%d)
HOUR=$(date +%H)

log() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"; }
cleanup() { [ -n "${TMP:-}" ] && rm -f "$TMP" 2>/dev/null || true; }

rotate_tiered() {
    local SRC="$1"
    local DAY_DIR="$BACKUP_BASE/db/daily"
    local WEEK_DIR="$BACKUP_BASE/db/weekly"
    local MONTH_DIR="$BACKUP_BASE/db/monthly"
    mkdir -p "$DAY_DIR" "$WEEK_DIR" "$MONTH_DIR"
    ls -t "$DAY_DIR"/*.age 2>/dev/null | tail -n +$((ROTATE_DB_DAILY + 1)) | xargs -r rm -f || true
    if [ "$(date +%u)" = "1" ]; then cp -n "$SRC" "$WEEK_DIR/" 2>/dev/null || true; fi
    ls -t "$WEEK_DIR"/*.age 2>/dev/null | tail -n +$((ROTATE_DB_WEEKLY + 1)) | xargs -r rm -f || true
    if [ "$(date +%d)" = "01" ]; then cp -n "$SRC" "$MONTH_DIR/" 2>/dev/null || true; fi
    ls -t "$MONTH_DIR"/*.age 2>/dev/null | tail -n +$((ROTATE_DB_MONTHLY + 1)) | xargs -r rm -f || true
}

trap cleanup EXIT
trap 'log "ERROR linea=$LINENO cmd=$BASH_COMMAND"' ERR

if ! command -v age >/dev/null 2>&1; then log "ERROR age_no_instalado"; exit 1; fi
if [ ! -r "$AGE_PUB_FILE" ]; then log "ERROR age_pub_no_disponible file=$AGE_PUB_FILE"; exit 1; fi
AGE_PUB=$(cat "$AGE_PUB_FILE")
if [ -z "$AGE_PUB" ]; then log "ERROR age_pub_vacia"; exit 1; fi

mkdir -p "$BACKUP_BASE/lite" "$BACKUP_BASE/db/daily" "$BACKUP_BASE/db/weekly" "$BACKUP_BASE/db/monthly"

# ===== 1. LITE cada hora =====
LITE_DIR="$BACKUP_BASE/lite/$TIMESTAMP"
mkdir -p "$LITE_DIR"

for dir in "$BASE"/*; do
    [ -d "$dir" ] || continue
    name=$(basename "$dir")
    skip=0
    for ex in "${EXCLUDE_DIRS[@]}"; do
        if [ "$name" = "$ex" ]; then skip=1; break; fi
    done
    if [ "$skip" = "1" ]; then continue; fi
    rsync -a --exclude=venv --exclude=__pycache__ --exclude="*.pyc" --exclude=node_modules "$dir" "$LITE_DIR/" 2>/dev/null || cp -r "$dir" "$LITE_DIR/" 2>/dev/null || true
done

for file in AGENTS.md reporte.html; do
    if [ -f "$BASE/$file" ]; then cp "$BASE/$file" "$LITE_DIR/" 2>/dev/null || true; fi
done

cd "$BACKUP_BASE/lite"
ls -dt */ 2>/dev/null | tail -n +$((ROTATE_LITE + 1)) | xargs rm -rf 2>/dev/null || true
cd - > /dev/null
log "LITE OK dir=$LITE_DIR"

# ===== 2. DB cada 6h =====
if [ "$HOUR" = "00" ] || [ "$HOUR" = "06" ] || [ "$HOUR" = "12" ] || [ "$HOUR" = "18" ]; then
    for DB_NAME in "${SQLITE_NAMES[@]}"; do
        DB_ORIGEN="$SQLITE_DIR/${DB_NAME}.sqlite"
        DB_FILE="$BACKUP_BASE/db/${DAY}_${HOUR}_${DB_NAME}.sqlite.gz.age"
        if [ ! -f "$DB_ORIGEN" ]; then log "WARN DB no existe file=$DB_ORIGEN"; continue; fi
        if [ -f "$DB_FILE" ]; then log "DB SKIP file=$DB_FILE ya_existe"; cp -n "$DB_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true; rm -f "$DB_FILE"; continue; fi
        TMP="/tmp/moovex_bk_${DB_NAME}_$$.sqlite"
        if ! sqlite3 "$DB_ORIGEN" "VACUUM INTO '$TMP'" 2>/dev/null; then log "ERROR vacuum file=$DB_ORIGEN"; rm -f "$TMP"; continue; fi
        RESULT=$(sqlite3 "$TMP" "PRAGMA integrity_check;")
        TABLES=$(sqlite3 "$TMP" "SELECT count(*) FROM sqlite_master WHERE type='table';")
        if [ "$RESULT" != "ok" ]; then log "ERROR integridad db=$DB_NAME result=$RESULT"; rm -f "$TMP"; continue; fi
        if ! gzip -c "$TMP" | age -r "$AGE_PUB" -o "$DB_FILE"; then rm -f "$DB_FILE" "$TMP"; log "ERROR cifrado db=$DB_NAME"; continue; fi
        rm -f "$TMP"
        cp -n "$DB_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true
        rotate_tiered "$DB_FILE" || log "WARN rotacion fallo pero respaldo OK"
        DB_SIZE=$(stat -c%s "$DB_FILE")
        log "DB OK db=$DB_NAME type=sqlite file=$DB_FILE size=$DB_SIZE tablas=$TABLES integrity=ok cifrado=age"
        rm -f "$DB_FILE"
    done

    PG_FILE="$BACKUP_BASE/db/${DAY}_${HOUR}_postgres_moovex_memory.dump.age"
    if [ -f "$PG_FILE" ]; then
        log "PG SKIP file=$PG_FILE ya_existe"
        cp -n "$PG_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true
        rm -f "$PG_FILE"
    else
        TMP="/tmp/moovex_bk_pg_$$.dump"
        if pg_dump -h "$PG_HOST" -U "$PG_USER" -d "$PG_DB" -Fc -f "$TMP" 2>/dev/null; then
            if gzip -c "$TMP" | age -r "$AGE_PUB" -o "$PG_FILE"; then
                PG_SIZE=$(stat -c%s "$PG_FILE")
                cp -n "$PG_FILE" "$BACKUP_BASE/db/daily/" 2>/dev/null || true
                rotate_tiered "$PG_FILE" || log "WARN rotacion fallo pero respaldo OK"
                log "DB OK db=$PG_DB type=postgres file=$PG_FILE size=$PG_SIZE cifrado=age"
                rm -f "$PG_FILE"
            else
                log "ERROR cifrado pg db=$PG_DB"
            fi
        else
            log "ERROR pg_dump db=$PG_DB"
        fi
        rm -f "$TMP"
    fi
fi

# ===== 3. Systemd units =====
UNITS_DIR="$BACKUP_BASE/lite/$TIMESTAMP/systemd"
mkdir -p "$UNITS_DIR"
for unit in /etc/systemd/system/moovex-*.service /etc/systemd/system/moovex-*.timer; do
    [ -f "$unit" ] && cp "$unit" "$UNITS_DIR/" 2>/dev/null || true
done
log "UNITS OK dir=$UNITS_DIR"

# ===== 4. Offsite OCI (solo cada 6h) =====
if [ "$HOUR" = "00" ] || [ "$HOUR" = "06" ] || [ "$HOUR" = "12" ] || [ "$HOUR" = "18" ]; then
    if command -v oci >/dev/null 2>&1; then
        for f in "$BACKUP_BASE/db/daily/"*.age; do
            [ -f "$f" ] || continue
            if env -u PYTHONPATH HOME=/root OCI_CLI_CONFIG_FILE=/root/.oci/config OCI_CLI_SUPPRESS_FILE_PERMISSIONS_WARNING=True oci os object put --auth instance_principal --bucket-name "$OCI_BUCKET" --file "$f" --name "db/$(basename "$f")" --force > /dev/null 2>&1; then
                log "OFFSITE OK file=$(basename "$f")"
            else
                log "ERROR offsite file=$(basename "$f")"
            fi
        done
    fi
fi

# ===== 5. Chown final =====
chown -R opc:opc "$BACKUP_BASE" 2>/dev/null || true
chown opc:opc "$LOG" 2>/dev/null || true

log "FIN backup consolidado"
