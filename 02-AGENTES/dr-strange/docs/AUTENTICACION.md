# Autenticación y roles — DR-STRANGE

**Estado:** desplegado 2026-12-23.  
**Alcance:** escrituras de `gestionar_aprendizaje` a través de `POST /invocar`.

## Tokens

Los tokens viven exclusivamente en `/etc/moovex-dr-strange.env`
(`root:opc 0640`). No se guardan en el repositorio, logs ni documentación.

| Variable | Rol derivado | Permisos |
|---|---|---|
| `DR_STRANGE_OPERATOR_TOKEN` | `operador` | Registrar tesis, evidencia, resultados, evaluaciones, incidentes, mandatos, lecciones propuestas y seguimientos |
| `DR_STRANGE_HUMAN_REVIEWER_TOKEN` | `revisor_humano` | Solo `revisar_evaluacion` y `revisar_leccion`; el revisor efectivo es `humano` |
| `DR_STRANGE_EINSTEIN_REVIEWER_TOKEN` | `revisor_einstein` | Solo revisiones; el revisor efectivo es `einstein` |

El rol se deriva del token mediante comparación en tiempo constante
(`hmac.compare_digest`). El campo `revisor` o `actor` enviado por el cliente no
decide la identidad en llamadas HTTP autenticadas.

## Uso

```bash
export DR_STRANGE_OPERATOR_TOKEN='...'   # tomar el valor del env del servidor
curl -sS -X POST http://127.0.0.1:5108/invocar \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $DR_STRANGE_OPERATOR_TOKEN" \
  -d '{"nombre":"gestionar_aprendizaje","args":{"accion":"registrar_tesis", "...":"..."}}'
```

Para revisiones usar el token humano o Einstein según corresponda. No usar el
token de operador para aprobar evaluaciones o lecciones.

## Respuestas

- Sin token o token inválido: HTTP **401** `E_AUTH`.
- Token válido con rol sin permiso para la acción: HTTP **403** `E_FORBIDDEN`.
- Token válido y rol permitido: sigue la validación normal del poder (puede
  devolver error de negocio dentro del sobre DR-STRANGE).

Las lecturas (`/health`, `/metrics`, `/alertas`, `consultar_memoria`) y las
consultas normales (`/objetivo`, `consultar_llm`, `ejecutar_skill`) no se
bloquearon con esta capa. Las llamadas internas en proceso están confiadas.

`gestionar_costos` (facturas y conciliación) también exige token; solo el rol
operador está autorizado. Revisores humano/Einstein no pueden escribir
facturas.

## Límites

- No hay login de usuario, sesiones ni OAuth; es autenticación Bearer por token
  con separación de roles para la API local.
- La rotación se hace cambiando la variable en el EnvironmentFile y
  reiniciando el servicio. No hay interfaz de rotación todavía.
- La revisión del piloto real se registró antes de esta capa, bajo instrucción
  explícita del usuario. Desde ahora las revisiones por HTTP requieren token de
  revisor.
- El servicio debe permanecer expuesto solo a red local/loopback; esto no
  reemplaza TLS ni una política de red perimetral.
