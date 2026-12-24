# Cierre E_NOT_ALLOWED — 24/12/2026

## Resultado

**Caller identificado:** la propia suite de tests de DR-STRANGE llamando
`poderes.invocar("gestionar_aprendizaje", ...)` in-process con rol por defecto
`operador` para probar que las acciones de revisión se rechazan correctamente.

No era Newton, no era un atacante y no era tráfico HTTP de producción.

## Evidencia

- E_NOT_ALLOWED total: **136**, último a **2026-12-24T01:10:04Z**.
- Desde entonces hasta la verificación final no hubo nuevos E_NOT_ALLOWED.
- En la ventana del incidente hay **138 eventos in-process** en `poderes.jsonl`:
  consultar_llm, gestionar_aprendizaje, consultar_investigacion, listar_skills,
  gestionar_costos, etc. Ese patrón coincide con una corrida completa de tests.
- No hay POSTs correspondientes en `solicitudes.jsonl` en esa ventana: los tests usan
  FastAPI `TestClient`/`poderes.invocar` y no atraviesan el servidor HTTP real.
- `test_aprendizaje.py` prueba explícitamente que:
  - `proponer_leccion` sin evaluación validada → `E_NOT_ALLOWED`;
  - `revisar_evaluacion` con revisor no autorizado → `E_NOT_ALLOWED`;
  - acciones equivalentes en memoria estructurada → `E_NOT_ALLOWED`.
- Ejecutando la suite completa una vez con el logger aún de producción, el log
  temporal recibió **69 registros y 6 E_NOT_ALLOWED**. El `poderes.jsonl` de prod
  antes/después de la suite pasó de 2044 líneas / 136 E_NOT_ALLOWED a lo mismo.
- La prueba aislada de `test_auth_roles.py` usa HTTP por `TestClient` y el gate
  corta con 401/403; sus 5 tests no generan esos E_NOT_ALLOWED. La huella viene de
  los tests de aprendizaje que invocan el poder directamente.
- El incremento de 124→136 corresponde a nuevas corridas de la suite durante
  iteraciones de desarrollo; no a un caller externo activo.

## Corrección

`motor/registro.py` ahora respeta `DR_STRANGE_LOG_DIR`.

`TESTS/VALIDATION/conftest.py` fija `DR_STRANGE_LOG_DIR` a un directorio temporal
**antes de importar main/motor.registro** en los módulos de test:

```python
os.environ["DR_STRANGE_LOG_DIR"] = tempfile.mkdtemp(prefix="dr-strange-tests-logs-")
```

Los tests seguirán generando E_NOT_ALLOWED donde corresponde (validando el rechazo),
pero en un log temporal, no en la auditoría de producción.

Prueba de regresión añadida: `test_logs_de_tests_no_apuntan_a_produccion`.

## Verificación final

- Suite DR-STRANGE: **96 passed**.
- Antes: `poderes.jsonl` 2044 líneas, E_NOT_ALLOWED 136.
- Después de la suite: `poderes.jsonl` **2044 líneas, E_NOT_ALLOWED 136**.
- El log temporal de la suite contiene los rechazos intencionales; el de producción
  no crece.
- El error histórico 136 permanece para auditoría; no se borra evidencia.

## Decisión de arquitectura de revisión (T-03)

No se debe entregar a Newton un token de revisor humano/Einstein solo para silenciar
el síntoma. La separación de funciones es intencional:

- operador: registra/propone/programa;
- revisor humano/Einstein: valida evaluación y lección;
- una revisión debe ser acto humano/independiente, no autoaprobación por el
  orquestador.

Si en el futuro se autoriza a Newton a coordinar revisiones, debe ser mediante un
flujo explícito de solicitud a un revisor y trazabilidad, no dándole un token que
le permita aprobar sus propios análisis.

## Estado de los T-01..T-05

| Tarea | Estado |
|---|---|
| T-01 identificar caller | ✅ suite de tests de aprendizaje de DR-STRANGE, llamada in-process |
| T-02 revisar solicitudes | ✅ ventana sin HTTP real; eventos in-process confirman TestClient/pytest |
| T-04 aplicar fix | ✅ aislamiento de log temporal por env, prueba de regresión |
| T-05 verificar cese | ✅ 136→136 tras suite aislada; sin nuevos desde 01:10Z |
| T-03 arquitectura | ✅ mantener separación de funciones; no dar token revisor a Newton por defecto |
