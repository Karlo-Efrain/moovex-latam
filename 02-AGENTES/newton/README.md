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
curl http://127.0.0.1:5107/health
curl http://127.0.0.1:5107/cerebros
curl -X POST http://127.0.0.1:5107/orden -H 'Content-Type: application/json' \
  -d '{"objetivo":"hola","tareas":[{"cerebro":"einstein","payload":{"objetivo":"hola"}}]}'
```
