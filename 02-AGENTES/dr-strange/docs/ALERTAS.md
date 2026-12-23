# Alertas operativas — DR-STRANGE

**Estado:** desplegadas 2026-12-23.  
**Ejecución:** `moovex-scheduler.service` cada 5 minutos (timer activo).  
**Tabla:** `alertas` en `/home/opc/moovex-runtime/data/dr-strange/memoria.sqlite3`.

## Señales que revisa automáticamente

- seguimientos `pendientes` con fecha de revisión vencida;
- incidentes operativos abiertos;
- consumo diario de tokens ≥ umbral suave configurado;
- consumo diario ≥ 100% del límite;
- ausencia total de claves LLM o cadena incompleta;
- caída o respuesta no saludable del servicio HTTP local en `:5108`.

No hace llamadas externas a proveedores: comprueba presencia de claves y el
health local. No envía Telegram/email todavía; las alertas quedan persistidas
y consultables por API.

## Deduplicación y resolución

- Cada condición tiene una clave estable.
- Mientras la alerta esté abierta, la misma clave no se duplica.
- Si la condición desaparece, la alerta automática se marca `resuelta` en la
  siguiente ejecución.
- Incidencias abiertas: se reflejan como alerta; al resolverse el incidente,
  la alerta puede resolverse automáticamente.

## Integración con el scheduler

`04-COMPARTIDO/skills_base/tiempo/scheduler.py` llama, después de sus tareas
propias, al hook:

`/home/opc/moovex-latam-v3/02-AGENTES/dr-strange/scripts/revisar_alertas.py`

El hook tiene timeout 20 s y cualquier error se escribe en
`/home/opc/moovex-runtime/logs/scheduler.log` con prefijo `drstrange.alertas`,
sin afectar las tareas MOOVEX del scheduler.

## Consulta

```bash
curl -sS 'http://127.0.0.1:5108/alertas?estado=abierta&limite=50'
curl -sS 'http://127.0.0.1:5108/alertas?estado=resuelta'
```

Devuelve `alertas`, `abiertas_por_severidad`, `conteos_por_estado`.
`GET /metrics` incluye:

```json
{"alertas": {"abiertas": 0, "por_severidad": {}}}
```

## Pruebas

`TESTS/VALIDATION/test_alertas.py` cubre:

- seguimiento vencido: una alerta, sin duplicados, resuelta al atenderlo;
- umbral de costo diario;
- sin claves LLM y servicio caído;
- `/alertas` y `/metrics`.

La suite completa al desplegar: 69 pruebas.
