# Uso de SHERLOCK HOLMES

## Verificación

```bash
curl -sS http://127.0.0.1:5109/health
curl -sS http://127.0.0.1:5109/health/detalle
curl -sS http://127.0.0.1:5109/funciones
curl -sS http://127.0.0.1:5109/agentes
```

## Investigar

`POST /investigar` acepta:

- `objetivo` obligatorio;
- `funcion`: nombre o ID de una de las 30 funciones (por defecto `digital_forensics_engine`);
- `evidencia`: texto, lista u objeto con hechos/logs/métricas;
- `caso_id`: opcional, para anexar a un expediente existente;
- `max_tokens`: opcional, entre 512 y 6000.

El resultado crea o reutiliza un caso, registra la evidencia con hash, llama a la cadena
LLM y guarda el informe. Devuelve `caso_id`, `informe_id`, proveedor, modelo y uso.
Siempre `real_execution=false`.

## Expedientes

```bash
curl -sS http://127.0.0.1:5109/casos
curl -sS http://127.0.0.1:5109/casos/SHR-CASE-...
```

## Forense de solo lectura

```json
{"nombre":"forense","args":{"accion":"inventario"}}
{"nombre":"forense","args":{"accion":"logs","cerebro":"dr-strange","archivo":"poderes.jsonl","limite":10,"contiene":"error"}}
{"nombre":"forense","args":{"accion":"servicio","servicio":"moovex-dr-strange.service"}}
```

No existe ningún poder que inicie, detenga, reinicie, modifique ni ejecute
correcciones sobre otros componentes. El único almacenamiento que SHERLOCK
escribe es su propio expediente y sus propios logs.
