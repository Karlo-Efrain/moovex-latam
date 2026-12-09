#!/bin/bash
set -a
source /etc/moovex-secrets/sasha.env
source /etc/moovex/arieh.env
set +a
cd /home/opc/moovex-latam-v3/02-AGENTES/sasha
exec ./venv/bin/python ./scripts/digest_noticias.py "$@"
