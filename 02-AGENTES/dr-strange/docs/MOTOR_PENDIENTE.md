# Motor de DR-STRANGE — PENDIENTE DE DEFINICIÓN

**Estado:** el motor NO se ha implementado. Queda pendiente de verificar cuál se utilizará.

## Qué existe ahora

- Estructura completa del cerebro (carpetas, subcarpetas, contratos).
- Registries: fundamentos (14), skills (152), core (12 servicios).
- Guardarraíles: gobernanza, permisos, límites de riesgo, validador.

## Qué NO existe (pendiente)

- Motor de razonamiento/ejecución de los 14 fundamentos.
- Integración con fuentes de datos reales.
- Ejecución de skills.
- Persistencia de memoria financiera.
- Informes automáticos.

## Servicio

`moovex-dr-strange.service` queda detenido y deshabilitado hasta que se
decida el motor. El `main.py` existe como esqueleto (solo health y consulta
de registries) y no ejecuta lógica de negocio.

## Validador de guardarraíles

```
python3 TESTS/VALIDATION/validar_guardarrailes.py
```

Comprueba: 14 fundamentos, 152 skills con SKILL.json/SKILL.md,
`real_execution: false` en todos, estructura de la sección VII,
gobernanza con Einstein como autoridad superior y permisos seguros.
