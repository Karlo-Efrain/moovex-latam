# Arquitectura de Newton — Cerebro Orquestador

## Posición en el sistema

```
CEO
 └── Newton (:5107)  ← orquestador: recibe la orden, decide, delega
       ├── Einstein (:5106)  ← constructor: escribe código, corre herramientas
       └── <futuros cerebros> (:5108+)  ← descubiertos automáticamente
```

## Principio

- **Newton piensa y delega; no ejecuta.** La ejecución la hace el cerebro
  destinatario (p. ej. Einstein, constructor).
- **Extensible por descubrimiento.** Cualquier carpeta en
  `02-AGENTES/<nombre>/main.py` con `PUERTO`/`PORT` definido queda
  disponible automáticamente vía `GET /cerebros` y el bus MOOVNET.

## Flujo de una orden

1. Llega la orden (`POST /orden` con `objetivo` + `tareas`).
2. Newton descubre los cerebros vivos (`salud_cerebros`).
3. Por cada tarea, delega (`delegar`): `POST {puerto}/task` o `/objetivo`.
4. Registra la orden en `logs/ordenes.jsonl` y en memoria de largo plazo.
5. Devuelve los resultados por cerebro.

## Componentes

| Componente | Ubicación | Rol |
|---|---|---|
| HTTP server | `main.py` | Endpoints :5107 |
| Poderes | `poderes/` | `salud_cerebros`, `delegar`, `planificar`, memoria, `leer_archivo` |
| Memoria | `memoria.py` + `memoria/` | corto/largo plazo (JSON por clave) |
| Logs | `logs.py` + `logs/` | órdenes y auditoría (JSON Lines) |
| Config | `config.yaml` | nombre, rol, puerto, descubrimiento, memoria, logs |
| Prompt sistema | `prompts/system/orquestador.md` | identidad y reglas |
