# Handoff de Cierre — MOOVEX LATAM v3 — Lote 1 + poder 111
Fecha: 2026-11-26 22:50 CST
Reemplaza: HANDOFF.md (11:45) y handoff-2026-11-26-lote1.md (copia 11:45)

## 1. Resumen ejecutivo

Lote 1 (poderes 1-10) CERRADO y poder 111 implementado y probado.
Todo verificado en vivo, con backup valido.

- 4 cerebros active, 4/4 health ok.
- 16/16 tests Lote 1 OK (orbie 6, arieh 4, sasha 3, neoh 3).
- 4 bugs de produccion corregidos (3 previos + 1 nuevo: _ok() mal llamada).
- Contrato de poderes v1.1 (01-DOCS/contrato_poderes.md).
- Matriz con columna estado_lote1 (110 filas; 1-10 = "probado").
- Poder 111: poder_verificar_hash (SHA-256/SHA-1/MD5) — 8/8 tests,
  registrado en PODERES_ASIGNADOS y en agent.poderes de config.yaml,
  /health de orbie ahora muestra 18 poderes.
- Backups validos:
  * backup-lote1-cierre-20261126-220706.tar.gz (42 MB)
  * backup-verificar-hash-20261126-224121.tar.gz (42 MB)

## 2. Servicios (verificado)

| Servicio | Puerto | ExecStart (Python real) | Estado |
|---|---|---|---|
| moovex-moovnet | :5100 | - | active |
| moovex-orbie | :5101 | /usr/bin/python3.11 (sistema) | active |
| moovex-arieh | :5102 | arieh/venv/bin/python | active |
| moovex-sasha | :5103 | sasha/venv/bin/python | active |
| moovex-neoh | :5104 | neoh/venv/bin/python | active |
| moovex-orchestrator | - | - | active |
| moovex-scheduler.timer | - | - | active |
| postgresql / ollama / nginx | :5432/:11434/:8083 | - | active |

psycopg2 2.9.13 en LOS CUATRO pythons (incluido /usr/bin/python3.11).

## 3. Poderes Lote 1

| # | Poder | orbie | arieh | sasha | neoh |
|---|---|---|---|---|---|
| 1 | poder_salud_cerebros | si | - | - | si |
| 2 | poder_trazabilidad | si | - | - | - |
| 3 | poder_memoria | si | si | si | si |
| 4 | poder_enrutar | si | - | - | - |
| 5 | poder_estado_sistema | si | - | - | - |
| 6 | poder_catalogo_habilidades | si | - | - | - |
| 7 | poder_listar_herramientas | si | - | - | - |
| 8 | poder_inspeccionar | si | si | - | - |
| 9 | poder_diagnostico_servicio | si | - | - | - |
| 10 | poder_buscar | (def.) | - | si | - |

orbie: 108 def poder_* en powers.py; 18 en PODERES_ASIGNADOS (17 + verificar_hash);
18 en agent.poderes de config.yaml (fuente del /health).
91 definidos NO registrados = Lotes 2-11 (backlog).

## 4. Poder 111 — poder_verificar_hash (NUEVO)

Firma: poder_verificar_hash(params: dict) -> dict
Params:
  ruta: str        (obligatorio; relativa a /home/opc/moovex-latam-v3 o absoluta dentro)
  algoritmo: str   (opcional: sha256|sha1|md5, default sha256)
  esperado: str    (opcional; si se pasa, devuelve coincide true/false)
  max_bytes: int   (opcional, default 2 GB)
Data ok:
  {ruta, algoritmo, <algoritmo>: hex, bytes, esperado, coincide}
Errores: E_INVALID, E_FORBIDDEN, E_NOT_FOUND, E_TOO_LARGE, E_INTERNAL
Implementacion: hashlib.new(algoritmo) + lectura por bloques de 65536.
Test: 02-AGENTES/orbie/tests/test_poder_verificar_hash.py (8/8 OK).
Prueba real: contrato_poderes.md -> sha256=fd4b3a73...9940, coincide=True.

## 5. Bugs corregidos (4)

1. EnvironmentFile incompletos en arieh/sasha/neoh (sesion previa).
2. psycopg2 ausente en /usr/bin/python3.11 de orbie (sesion previa).
3. Handoff desactualizado sobre versiones de Python (sesion previa).
4. NUEVO: _ok() mal llamada en arieh/powers.py:176 (poder_inspeccionar) y
   sasha/powers.py:212 (poder_buscar) - pasaban 4 args a funcion de 2.
   Corregido: se eliminaron los 2 strings intermedios de las llamadas.

## 6. Contrato de poderes (v1.1)

Firmas REALES verificadas:
- poder_memoria guardar: {"accion":"guardar","texto":str} -> {"id","chunk_id"}
- poder_memoria consultar: {"accion":"consultar","query":str,"limite":int}
                           -> {"query","resultados":[{"content","similitud"}]}
- poder_inspeccionar: {"texto":str} -> {"pii":[],"kpis":[],"api_keys":[],"local_only":true}
- poder_verificar_hash: ver seccion 4.
OJO: params son "texto" (NO "contenido" ni "ruta"). v1.0 estaba mal.

## 7. Arquitectura HTTP (aclarada)

Cerebros SOLO exponen: GET /health, GET /config, POST /task (tareas LLM).
NO existe /poder. MOOVNET bus/server.py: POST /upload, POST /task,
GET /task/<id>, GET /health, /metrics.
orchestrator.py llama a http://127.0.0.1:<puerto>/task de cada cerebro.
/health de cada cerebro sirve AGENT.get("poderes", []) del config.yaml
(NO lee PODERES_ASIGNADOS de powers.py). Por eso hay que registrar en AMBOS.
La invocacion de poderes por HTTP NO existe por diseno; solo por import.
DECISION PENDIENTE (fase de integracion): (1) /poder por cerebro,
(2) /poder en bus, (3) extender /task con {"tipo":"poder",...}.
No tocar hasta cerrar Lotes 2-11 o definir contrato del bus.

## 8. Deuda tecnica (NO bloquea)

- datetime.utcnow() deprecado en arieh/sasha/neoh (~linea 71).
  Reemplazar por datetime.now(timezone.utc) en sesion dedicada.
- Reconciliar 108 (definidos) vs 110 (catalogo): faltan 2 por identificar.
- orbie usa /usr/bin/python3.11 (no venv); migrar por simetria (opcional).
- Logger de orbie imprime "***" en vez del canal (cosmetico).

## 9. Proximo: Lotes 2-11 (poderes 11-110)

91 poderes definidos en orbie/powers.py, 0 registrados.
Estrategia: registrar + probar + test POR LOTE, nunca en masa.
Cada lote: registrar en PODERES_ASIGNADOS Y en config.yaml -> probar 1 a 1
con python del ExecStart -> test -> restart -> verificar /health -> backup.

## 10. Lecciones nuevas (#59-#63)

#59 - El contrato de poderes debe escribirse DESPUES de ejecutar el poder real.
#60 - No usar sed -i 'Ns/.*/.../' para parchear Python >50 lineas (leccion #40).
      Usar script Python que reemplace patron exacto y haga py_compile.
#61 - Los cerebros NO exponen /poder. Solo /health, /config, /task.
#62 - El codigo diverge entre cerebros (orbie/neoh tenian _ok correcta;
      arieh/sasha no). El contrato + tests por cerebro detectan la divergencia.
#63 - /health de cada cerebro lee AGENT.get("poderes") del config.yaml, NO de
      PODERES_ASIGNADOS en powers.py. Un poder nuevo hay que registrarlo en AMBOS.

## 11. Ampliacion post-cierre (2026-11-26 22:54 CST)

Se añadieron 2 poderes a orbie (poderes 112 y 113):

### Poder 112 — poder_spec_validate
Valida especificaciones SDD. Params: spec_path (obligatorio).
Data: {spec_path, valido, secciones, faltantes, criterios_count, ambiguedades, sha256}
Criterios: exige secciones proposito/criterios/restricciones y >=1 criterio
Dado/Cuando/Entonces. Marca TODO/TBD/POR DEFINIR como ambiguedades.
Estado: probado con spec de ejemplo (valido=True, criterios=1).

### Poder 113 — poder_guardrail_check
Guardarrail de entrada/salida. Params: texto (obligatorio), direccion
(entrada|salida), politicas (opcional).
Data: {bloqueado, motivos, texto_redactado, puntuacion_riesgo, direccion}
Detecta: secretos (sk-, AIza, gsk_, ghp_, AKIA, sk_live_), PII (email,
telefono), inyeccion de prompts (solo entrada), fuga de sistema (solo salida).
Umbral bloqueo: riesgo >= 0.8. PII solo redacta.
Estado: probado (secreto+PII+inyeccion -> bloqueado; fuga -> bloqueado).

Registrados en: PODERES_ASIGNADOS (powers.py) y agent.poderes (config.yaml).
/health de orbie debe mostrar 20 poderes.
Test: 02-AGENTES/orbie/tests/test_poderes_spec_guard.py (11 tests).

Lecciones nuevas:
#64 - Los poderes nuevos se registran en DOS sitios: PODERES_ASIGNADOS (powers.py)
      y agent.poderes (config.yaml). El /health lee del segundo.
#65 - Los guardarrailes por reglas tienen alta tasa de falsos positivos; el umbral
      0.8 bloquea secretos/inyeccion/fuga y solo redacta PII. Ajustar por politica.

## 16. Modulo SDD compartido + Constitucion + poder 115 (2026-11-27 00:00 CST)

### Modulo compartido SDD (04-COMPARTIDO/lib/sdd/)
- __init__.py, ears.py, spec.py, taxonomy.py, pipeline.py
- 21/21 tests OK (8 ears + 5 spec + 4 taxonomy + 4 pipeline)
- EARS valida/convertir; spec genera Requisito EARS + Criterio Gherkin;
  taxonomy lista/clasifica/grafo/validar_arbol; pipeline orquesta los 3.
- Tests en 04-COMPARTIDO/lib/sdd/tests/

### Constitucion (01-DOCS/constitucion/)
- README.md, principios.md (279 lineas, 10 principios), enmiendas.md
- 10 principios: simplicidad (HTML/CSS/JS sin build), logica separada de UI,
  test como puerta, datos del usuario sagrados, observable/auditable, codigo
  del sistema no de un cerebro, secretos inyectados no codeados, docs junto
  al codigo, reversibilidad, humano decide lo irreversible.
- Backup: backup-constitucion-20261126-233704.tar.gz (24K) VALIDO.

### Poder 115 — poder_sdd_pipeline
- Wrapper de 5 lineas en los 4 cerebros (delega a 04-COMPARTIDO/lib/sdd/pipeline.py)
- Registrado en PODERES_ASIGNADOS y agent.poderes de config.yaml (4 cerebros)
- /health orbie: 22 poderes. arieh/sasha/neoh: N+1.
- Pipeline: intencion -> EARS -> spec.md (Requisito EARS + Criterio Gherkin) ->
  validar -> taxonomia. Devuelve spec_path, sha256, patron_ears, criterios, estado.

### Bugs corregidos
- Script registrar_sdd_uno.py v1 usaba index("]") (rompio orbie/powers.py
  linea 18). Restaurado desde powers.py.bak-pre-spec-guard-20261126-225247
  (con 4/5 poderes) + re-añadido wrapper sdd_pipeline + re-registrado con
  script v2 (ast, seguro).

### Lecciones nuevas
#69 - Para bloques markdown > 40 lineas, escribir con python3 - <<'PYEOF'
      o en pedazos con >>. No confiar en un solo cat > <<'MDEOF' largo.
#70 - Para insertar en una lista Python, NO usar src.index("]"). Usar ast:
      parsear el modulo, encontrar el Assign de la lista, insertar antes del
      ] de cierre real (node.value.end_lineno), y reescribir.
#71 - El backup de la sesion (backup-sesion-final-20261126-231027.tar.gz) es
      la red de seguridad definitiva: tiene los 5 poderes nuevos.

## 16. Modulo SDD compartido + Constitucion + poder 115 (2026-11-27 00:00 CST)

### Modulo compartido SDD (04-COMPARTIDO/lib/sdd/)
- __init__.py, ears.py, spec.py, taxonomy.py, pipeline.py
- 21/21 tests OK (8 ears + 5 spec + 4 taxonomy + 4 pipeline)
- EARS valida/convertir; spec genera Requisito EARS + Criterio Gherkin;
  taxonomy lista/clasifica/grafo/validar_arbol; pipeline orquesta los 3.
- Tests en 04-COMPARTIDO/lib/sdd/tests/

### Constitucion (01-DOCS/constitucion/)
- README.md, principios.md (279 lineas, 10 principios), enmiendas.md
- 10 principios: simplicidad (HTML/CSS/JS sin build), logica separada de UI,
  test como puerta, datos del usuario sagrados, observable/auditable, codigo
  del sistema no de un cerebro, secretos inyectados no codeados, docs junto
  al codigo, reversibilidad, humano decide lo irreversible.
- Backup: backup-constitucion-20261126-233704.tar.gz (24K) VALIDO.

### Poder 115 — poder_sdd_pipeline
- Wrapper de 5 lineas en los 4 cerebros (delega a 04-COMPARTIDO/lib/sdd/pipeline.py)
- Registrado en PODERES_ASIGNADOS y agent.poderes de config.yaml (4 cerebros)
- /health orbie: 22 poderes. arieh/sasha/neoh: N+1.
- Pipeline: intencion -> EARS -> spec.md (Requisito EARS + Criterio Gherkin) ->
  validar -> taxonomia. Devuelve spec_path, sha256, patron_ears, criterios, estado.

### Bugs corregidos
- Script registrar_sdd_uno.py v1 usaba index("]") (rompio orbie/powers.py
  linea 18). Restaurado desde powers.py.bak-pre-spec-guard-20261126-225247
  (con 4/5 poderes) + re-añadido wrapper sdd_pipeline + re-registrado con
  script v2 (ast, seguro).

### Lecciones nuevas
#69 - Para bloques markdown > 40 lineas, escribir con python3 - <<'PYEOF'
      o en pedazos con >>. No confiar en un solo cat > <<'MDEOF' largo.
#70 - Para insertar en una lista Python, NO usar src.index("]"). Usar ast:
      parsear el modulo, encontrar el Assign de la lista, insertar antes del
      ] de cierre real (node.value.end_lineno), y reescribir.
#71 - El backup de la sesion (backup-sesion-final-20261126-231027.tar.gz) es
      la red de seguridad definitiva: tiene los 5 poderes nuevos.
