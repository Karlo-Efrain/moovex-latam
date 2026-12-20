# Newton — cerebro orquestador

Cerebro orquestador de MOOVEX LATAM: descubre los cerebros vivos, planifica y delega.

## Arranque

```
cd /home/opc/moovex-latam-v3/02-AGENTES/newton
python3 main.py
# Newton :5107 escuchando en 127.0.0.1
```

Servicio systemd: `moovex-newton.service`

## Probar

```
# /health NO requiere token
curl http://127.0.0.1:5107/health

# El resto requiere token si NEWTON_TOKEN esta configurado:
# export NEWTON_TOKEN=<token>   (esta en /etc/moovex-einstein.env)
curl -H "X-Newton-Token: $NEWTON_TOKEN" http://127.0.0.1:5107/cerebros
curl -X POST http://127.0.0.1:5107/orden \
  -H 'Content-Type: application/json' \
  -H "X-Newton-Token: $NEWTON_TOKEN" \
  -d '{"objetivo":"hola","tareas":[{"cerebro":"einstein","payload":{"objetivo":"hola"}}]}'
```
