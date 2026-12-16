# Manual de uso — Newton

## Arranque

```
cd /home/opc/moovex-latam-v3/02-AGENTES/newton
python3 main.py
```

Servicio: `sudo systemctl start moovex-newton` (`:5107`)

## Endpoints

| Método | Ruta | Uso |
|---|---|---|
| GET | `/health` | estado |
| GET | `/cerebros` | cerebros vivos + health |
| GET | `/poderes` | poderes registrados |
| GET | `/ordenes?limite=N` | últimas órdenes |
| POST | `/invocar` | `{"nombre":..,"args":{..}}` |
| POST | `/orden` | `{"objetivo":..,"tareas":[{"cerebro":..,"payload":{..}}]}` |
| POST | `/task` | envelope MOOVNET |

## Ejemplo de orden

```
curl -X POST http://127.0.0.1:5107/orden -H 'Content-Type: application/json' \
  -d '{"objetivo":"saludar","tareas":[{"cerebro":"einstein","payload":{"objetivo":"hola"}}]}'
```

## Memoria

```
curl -X POST http://127.0.0.1:5107/invocar -H 'Content-Type: application/json' \
  -d '{"nombre":"memoria_guardar","args":{"tipo":"largo","clave":"clave1","valor":{"x":1}}}'
```
