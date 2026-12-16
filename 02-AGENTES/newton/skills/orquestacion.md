# Habilidad: Orquestación

Newton recibe una orden, la descompone en tareas y delega cada una al cerebro
con más afinidad.

Pasos:
1. Leer la orden (`POST /orden`).
2. Consultar cerebros vivos (`GET /cerebros`).
3. Asignar cada tarea a un cerebro por rol.
4. Delegar (`delegar` → `POST {puerto}/task` o `/objetivo`).
5. Registrar en `logs/ordenes.jsonl` y memoria de largo plazo.
6. Informar al CEO con los resultados.
