# Principios de Gobernanza — MOOVEX LATAM v3

Versión: 1.0 — 2026-11-26
Estado: vigente
Aplicación: obligatoria para todo el código, datos, documentación y operación.

---

## 1. Simplicidad primero: HTML, CSS y JS. Sin dependencias, sin build.

**Qué significa.** Toda interfaz web que MOOVEX genere o sirva debe ser
HTML, CSS y JavaScript estándar. Sin frameworks (React, Vue, Svelte), sin
bundlers (webpack, vite, esbuild), sin dependencias npm, sin build step.

**Por qué.**
- Un archivo `.html` abre en cualquier navegador de los últimos 10 años.
- No se rompe cuando una dependencia desaparece o cambia de licencia.
- Cualquiera del equipo puede leerlo y modificarlo sin instalar tooling.
- El coste de mantenimiento a 5 años es mínimo.

**Cómo se aplica.**
- Si una página necesita interactividad, se escribe JS vanilla.
- Si necesita estilos, se escribe CSS plano (o variables CSS).
- Si necesita datos, se usa `fetch` a la API interna.
- Si necesita componentes, se usan templates HTML + `<template>`.
- Excepciones: un documento explícito en `enmiendas.md` con justificación
  y fecha de caducidad. Sin excepción, no hay framework.

**Antipatrón.**
- "Solo un `npm install` para el datepicker" → no.
- "Es más rápido con React" → no. La velocidad de escritura no compensa
  el coste de mantenimiento.

---

## 2. Lógica separada de la interfaz.

**Qué significa.** La lógica de negocio no vive en el HTML, ni en el CSS,
ni en el JS de presentación. Vive en Python (los cerebros, el bus, los
poderes). La interfaz solo orquesta llamadas y muestra resultados.

**Por qué.**
- La lógica se puede testear sin navegador.
- La misma lógica sirve para CLI, web, API, o el bus.
- Un cambio de UI no puede romper una regla de negocio.
- Un cambio de regla de negocio no puede romper la UI.

**Cómo se aplica.**
- Los poderes (`powers.py`) no saben de HTTP. Reciben un `dict`, devuelven un `dict`.
- La capa HTTP (`.py` de cada cerebro) traduce HTTP ↔ dict.
- El HTML/JS no calcula reglas; llama a la API y muestra.
- El JS no valida reglas de negocio; valida forma (tipos, longitudes) y delega.

**Antipatrón.**
- Validar un saldo en JS → no. El saldo se valida en Python.
- Calcular un total en el HTML → no. Se calcula en el backend.

---

## 3. Test como puerta.

**Qué significa.** Ningún poder, ninguna función, ningún cambio se considera
"hecho" hasta que tiene un test que pasa. El test es la puerta de entrada al
sistema. Sin test, no hay merge. Sin test, no hay deploy.

**Por qué.**
- El sistema tiene 4 cerebros, 110+ poderes, y crece. Sin tests, el
  mantenimiento se vuelve imposible.
- Los tests son la documentación ejecutable de lo que el sistema hace.
- Un bug corregido sin test vuelve a aparecer.
- Un test que falla es la única alarma fiable.

**Cómo se aplica.**
- Cada poder nuevo: al menos 1 test en `02-AGENTES/<cerebro>/tests/`.
- Cada bug corregido: 1 test que reproduzca el bug y verifique el fix.
- Los tests se ejecutan con el Python exacto del `ExecStart` del service.
- Los tests del módulo compartido viven en `04-COMPARTIDO/lib/<modulo>/tests/`.
- El CI (cuando exista) bloquea el merge si un test falla.

**Antipatrón.**
- "Lo pruebo a mano" → no. Se escribe el test.
- "Es un cambio trivial" → no. Se escribe el test.

---

## 4. Los datos del usuario son sagrados.

**Qué significa.** Los datos personales, secretos, credenciales y cualquier
información sensible del usuario **no se loguean, no se exponen, no se
transmiten sin cifrar, no se comparten entre cerebros sin autorización
explícita, y no se almacenan más tiempo del necesario**.

**Por qué.**
- Es un requisito legal (GDPR, LFPDPPP en México, etc.).
- Es un requisito ético: el usuario confía en el sistema.
- Una filtración destruye la confianza y la reputación.
- El coste de una filtración es mayor que el coste de proteger.

**Cómo se aplica.**
- Los logs nunca contienen secretos, PII ni credenciales (ver `logutil`).
- Los secretos viven en `/etc/moovex*.env` (600 root:root), nunca en código.
- Los poderes que tocan PII tienen `local_only: True` (ver `poder_inspeccionar`).
- Los datos se cifran en tránsito (HTTPS, TLS) y en reposo (pgcrypto, age).
- Los backups se cifran (age) antes de salir del host.
- El `poder_guardrail_check` bloquea PII/secretos en entrada y salida.
- Los datos se borran cuando el usuario lo pide (derecho al olvido).
- Los datos no se comparten entre cerebros sin un contrato explícito.

**Antipatrón.**
- Loguear el `PGPASSWORD` para debug → no.
- Devolver el email completo en un `/health` → no.
- Guardar tarjetas de crédito en texto plano → no.

---

## 5. El sistema es observable y auditable.

**Qué significa.** Cada acción del sistema deja rastro. Cada poder invocado,
cada decisión, cada error, cada cambio de estado es registrable y consultable.

**Por qué.**
- Sin observabilidad, no hay diagnóstico.
- Sin auditoría, no hay confianza.
- Sin trazabilidad, no hay rendición de cuentas.

**Cómo se aplica.**
- Cada cerebro expone `/health` con su estado real (no maquillado).
- Cada poder loguea su invocación (input resumido, output resumido, latencia).
- Las operaciones sensibles (borrar, escribir, cambiar config) van a un log
  de auditoría separado (`AUDIT`).
- Los backups se verifican (`tar -tzf`) y se registran.
- Los errores van a un log de errores, no se silencian.

**Antipatrón.**
- `except: pass` → no. Al menos `logger.error(...)`.
- `/health` que siempre devuelve `ok` → no. Debe reflejar el estado real.

---

## 6. El código es del sistema, no de un cerebro.

**Qué significa.** La lógica compartida vive en `04-COMPARTIDO/lib/`. Los
cerebros son **wrappers** de 5 líneas, no copias divergentes. Si un cerebro
necesita una variante, se hace con parámetros, no con código duplicado.

**Por qué.**
- El código duplicado diverge. La divergencia es la fuente de bugs.
- Un bug se corrige una vez, no 4 veces.
- Un test cubre una vez, no 4 veces.
- Un cerebro nuevo (si algún día hay 5) hereda todo sin reescribir.

**Cómo se aplica.**
- Módulos compartidos en `04-COMPARTIDO/lib/<modulo>/`.
- Wrappers por cerebro: `def poder_X(params): import modulo; return modulo.run(params)`.
- Contrato de poderes en `01-DOCS/contrato_poderes.md` para los compartidos.
- Si un cerebro necesita comportamiento distinto, se pasa por parámetro.
- Si la variante es estructural, se crea un módulo nuevo, no se duplica.

**Antipatrón.**
- Copiar `powers.py` de orbie a arieh → no.
- "Es solo un cambio pequeño" → no. Se hace en el módulo compartido.

---

## 7. Los secretos no se codean, se inyectan.

**Qué significa.** Ninguna API key, contraseña, token o credencial vive en
el código, en el repositorio, en `config.yaml`, ni en los logs. Vive en
`/etc/moovex*.env` (600 root:root) y se inyecta como variable de entorno.

**Por qué.**
- Un secreto en el código es un secreto comprometido.
- El código se comparte, se copia, se sube a repos. Los secretos no.
- La rotación de un secreto no debe requerir cambiar el código.

**Cómo se aplica.**
- `EnvironmentFile` en el service systemd.
- `os.getenv("DEEPSEEK_API_KEY")` en el código.
- Nunca `"sk-abc123..."` hardcodeado.
- El `poder_secretos` lee nombres, no valores (lección #43).
- Los logs usan `grep -oE '^[A-Z_]+='` para listar nombres sin exponer valores.
- Los backups de `/etc/moovex*.env` se cifran.

**Antipatrón.**
- `API_KEY = "sk-..."` en `powers.py` → no.
- `print(f"key={key}")` en un log → no.

---

## 8. La documentación vive junto al código.

**Qué significa.** Cada módulo, cada poder, cada decisión de diseño tiene
su documentación en el mismo lugar que el código o en `01-DOCS/`, versionada
junto con él.

**Por qué.**
- La documentación separada del código se desactualiza.
- La documentación en el código (docstrings) se lee al editar.
- El handoff es la documentación de continuidad.

**Cómo se aplica.**
- Docstrings en cada poder (`"""Poder N: ..."""`).
- `01-DOCS/contrato_poderes.md` para los compartidos.
- `01-DOCS/handoffs/handoff-YYYY-MM-DD-*.md` para continuidad.
- `01-DOCS/constitucion/` para los principios (este documento).
- `01-DOCS/matriz_distribucion.md` para el estado de los poderes.
- Un README por módulo compartido.

**Antipatrón.**
- Documentación en un Google Doc externo → no. Vive en `01-DOCS/`.
- "Ya lo explico en el chat" → no. Se escribe en el handoff.

---

## 9. La reversibilidad es un requisito, no un lujo.

**Qué significa.** Toda operación destructiva (borrar, sobrescribir, migrar,
cambiar config, reiniciar) debe poder deshacerse. Si no se puede deshacer,
requiere aprobación humana explícita.

**Por qué.**
- Los errores existen. Sin reversibilidad, un error es una pérdida.
- La confianza del usuario se gana con "puedo deshacerlo".
- El sistema debe poder volver a un estado conocido.

**Cómo se aplica.**
- Antes de tocar un archivo: `cp -p archivo archivo.bak-$(date +...)`.
- Antes de tocar un service: backup del `.py` + `systemctl restart` verificable.
- Antes de una migración: backup + `tar -tzf` verificado.
- Los `poder_backup` y `poder_rollback` existen para esto.
- Las operaciones irreversibles (p. ej. borrar un backup antiguo) requieren
  aprobación humana documentada en `enmiendas.md` o en el handoff.

**Antipatrón.**
- `rm -rf` sin backup → no.
- `UPDATE tabla SET col = ...` sin `WHERE` → no.

---

## 10. El humano decide lo irreversible; la máquina ejecuta lo reversible.

**Qué significa.** La máquina puede ejecutar sin preguntar todo lo que sea
reversible (leer, calcular, proponer, generar un borrador, escribir en un
tmp). Lo irreversible (borrar datos, cambiar config de producción, enviar
un email, hacer un pago, reiniciar un service) requiere aprobación humana.

**Por qué.**
- La máquina es rápida pero no tiene contexto ético/legal.
- El humano es lento pero tiene contexto.
- La asimetría de errores: un error reversible se corrige; uno irreversible
  se lamenta.

**Cómo se aplica.**
- `poder_guardrail_check` marca lo irreversible para aprobación.
- `poder_autorizacion` y `poder_gobernanza` (cuando existan) implementan
  el flujo de aprobación.
- El bus MOOVNET puede pausar una tarea irreversible hasta aprobación.
- El log de auditoría registra quién aprobó qué y cuándo.

**Antipatrón.**
- "La IA borró la base de datos" → no. La IA propone, el humano aprueba.
- "La IA envió el email sola" → no. La IA redacta, el humano envía.

---

## Cómo se hace cumplir esta constitución

1. **Revisión de código**: un PR que contradice un principio se rechaza.
2. **Tests**: los principios se traducen en tests cuando es posible
   (p. ej. `test_guardrail.py` verifica que no se filtren secretos).
3. **Auditoría**: el log de auditoría registra las operaciones sensibles.
4. **Enmienda**: si un principio ya no aplica, se enmienda (ver `enmiendas.md`),
   no se ignora.

## Vigencia

Esta constitución entra en vigor el 2026-11-26 y reemplaza cualquier práctica
anterior que la contradiga. Las prácticas anteriores que no la contradicen
siguen vigentes.
