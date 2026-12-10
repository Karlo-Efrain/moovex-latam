#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 3 ]; then
    echo "ERROR: Faltan argumentos."
    echo "Uso: $0 <ruta_destino> <ruta_archivo_nuevo> <nombre_servicio>"
    exit 1
fi

TARGET="$1"
NEW_FILE="$2"
SERVICE="$3"
BACKUP_DIR="/home/opc/moovex-latam-v3/09-DATA/backups-deploy"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
BACKUP_FILE="${BACKUP_DIR}/$(basename "$TARGET").${TIMESTAMP}.bak"

echo "=========================================="
echo "Iniciando despliegue seguro"
echo "Destino: $TARGET"
echo "Servicio: $SERVICE"
echo "=========================================="

if [ ! -f "$NEW_FILE" ]; then
    echo "ERROR: El archivo origen $NEW_FILE no existe."
    exit 1
fi

mkdir -p "$BACKUP_DIR"
cp "$TARGET" "$BACKUP_FILE"
echo "[1/4] Backup guardado en: $BACKUP_FILE"

cp "$NEW_FILE" "$TARGET"
echo "[2/4] Archivo reemplazado."

EXT="${TARGET##*.}"
case "$EXT" in
  py)
    if ! python3 -m py_compile "$TARGET"; then
        echo "ERROR CRITICO: Fallo de sintaxis Python en $TARGET."
        echo "Haciendo rollback al backup..."
        cp "$BACKUP_FILE" "$TARGET"
        exit 1
    fi
    echo "[3/4] Sintaxis Python validada."
    AGENT_DIR="$(dirname "$TARGET")"
    VENV_PY="$AGENT_DIR/venv/bin/python"
    if [ -x "$VENV_PY" ]; then
        if ! (cd "$AGENT_DIR" && "$VENV_PY" -c 'import sys; sys.path.insert(0, "."); exec(open(sys.argv[1]).read().split("if __name__")[0])' "$TARGET") 2>/tmp/deploy_validate.err; then
            echo "Validacion de imports en venv fallo. Rollback..."
            cat /tmp/deploy_validate.err
            cp "$BACKUP_FILE" "$TARGET"
            exit 1
        fi
        echo "[3.5/4] Imports OK en venv."
    fi
    ;;
  yaml|yml)
    if ! python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" "$TARGET" 2>/tmp/deploy_validate.err; then
        echo "ERROR CRITICO: YAML invalido en $TARGET."
        cat /tmp/deploy_validate.err
        cp "$BACKUP_FILE" "$TARGET"
        exit 1
    fi
    echo "[3/4] YAML validado."
    ;;
  json)
    if ! jq empty "$TARGET" 2>/tmp/deploy_validate.err; then
        echo "ERROR CRITICO: JSON invalido en $TARGET."
        cat /tmp/deploy_validate.err
        cp "$BACKUP_FILE" "$TARGET"
        exit 1
    fi
    echo "[3/4] JSON validado."
    ;;
  *)
    echo "[3/4] Extension .$EXT sin validador especifico (solo backup + copia)."
    ;;
esac

if [ "$EXT" = "py" ] || [ "$EXT" = "service" ]; then
    echo "Reiniciando $SERVICE..."
    if ! sudo systemctl restart "$SERVICE"; then
        echo "ERROR CRITICO: restart fallo. Haciendo rollback..."
        cp "$BACKUP_FILE" "$TARGET"
        sudo systemctl restart "$SERVICE" || true
        exit 1
    fi
    sleep 3
    if ! sudo systemctl is-active --quiet "$SERVICE"; then
        echo "ERROR CRITICO: El servicio $SERVICE no arranco."
        echo "Haciendo rollback..."
        cp "$BACKUP_FILE" "$TARGET"
        sudo systemctl restart "$SERVICE"
        exit 1
    fi
    echo "[4/4] Servicio $SERVICE activo y estable."
else
    echo "[4/4] Archivo no ejecutable (.$EXT): sin restart. Backup y validacion OK."
fi

echo "DESPLIEGUE COMPLETADO CON EXITO."
