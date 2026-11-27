# Matriz de Distribución de Poderes — MOOVEX LATAM v3

Total: 110 poderes

| Número | Poder | ORBIE | ARIEH | SASHA | NEOH | MOOVNET | Infraestructura | Observaciones | estado_lote1 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `poder_salud_cerebros` | Asignado | No asignado | No asignado | Asignado | Coordinación | systemd, Ollama, nginx |  | probado |
| 2 | `poder_trazabilidad` | Asignado | No asignado | No asignado | No asignado | Coordinación | Postgres, Orchestrator |  | probado |
| 3 | `poder_memoria` | Asignado | Asignado | Asignado | Asignado | Coordinación | Postgres, pgvector | Compartido: 5 implementaciones | probado |
| 4 | `poder_enrutar` | Asignado | No asignado | No asignado | No asignado | Coordinación | Orchestrator |  | probado |
| 5 | `poder_estado_sistema` | Asignado | No asignado | No asignado | No asignado | No aplica | psutil |  | probado |
| 6 | `poder_catalogo_habilidades` | Asignado | No asignado | No asignado | No asignado | No aplica | skills_catalog.yaml |  | probado |
| 7 | `poder_listar_herramientas` | Asignado | No asignado | No asignado | No asignado | Coordinación | Orchestrator |  | probado |
| 8 | `poder_inspeccionar` | Asignado | Asignado | No asignado | No asignado | No aplica | Postgres |  | probado |
| 9 | `poder_diagnostico_servicio` | Asignado | No asignado | No asignado | No asignado | No aplica | systemd |  | probado |
| 10 | `poder_buscar` | No asignado | No asignado | Asignado | No asignado | No aplica |  |  | probado |
| 11 | `poder_leer_archivo` | Asignado | Asignado | Asignado | Asignado | Coordinación |  | Compartido: 5 implementaciones | pendiente |
| 12 | `poder_crear_archivo` | Asignado | Asignado | Asignado | Asignado | Coordinación |  | Compartido: 5 implementaciones | pendiente |
| 13 | `poder_crear_tarea` | Asignado | No asignado | No asignado | No asignado | Coordinación | Postgres, Scheduler |  | pendiente |
| 14 | `poder_backup` | Asignado | Asignado | No asignado | No asignado | No aplica | Backup v6, age |  | pendiente |
| 15 | `poder_notificar` | Asignado | Asignado | No asignado | No asignado | No aplica | SMTP, Telegram |  | pendiente |
| 16 | `poder_secretos` | Asignado | No asignado | No asignado | No asignado | No aplica | /etc/moovex*.env |  | pendiente |
| 17 | `poder_mapear_sistema` | Asignado | No asignado | No asignado | No asignado | Coordinación | systemd, puertos |  | pendiente |
| 18 | `poder_conectar_cerebros` | Asignado | No asignado | No asignado | No asignado | Coordinación | MOOVNET bus |  | pendiente |
| 19 | `poder_analizar_financiero` | No asignado | Asignado | No asignado | Asignado | No aplica | Qwen, Groq |  | pendiente |
| 20 | `poder_matematicas` | Asignado | Asignado | No asignado | Asignado | No aplica | Qwen, Groq, DeepSeek | VERIFICA: ORBIE incluido | pendiente |
| 21 | `poder_analizar_codigo` | Asignado | Asignado | No asignado | No asignado | No aplica | DeepSeek, Qwen |  | pendiente |
| 22 | `poder_bdatos` | Asignado | Asignado | No asignado | No asignado | No aplica | Postgres |  | pendiente |
| 23 | `poder_analisis_mercado` | No asignado | Asignado | Asignado | Asignado | No aplica | Qwen, Groq, Gemini | VERIFICA | pendiente |
| 24 | `poder_buscar_web` | No asignado | Asignado | Asignado | Asignado | No aplica | Qwen, Groq, Gemini | VERIFICA | pendiente |
| 25 | `poder_imagenes` | No asignado | Asignado | Asignado | No asignado | No aplica | Qwen, Gemini |  | pendiente |
| 26 | `poder_traducir_texto` | Asignado | Asignado | Asignado | Asignado | Coordinación |  | Compartido | pendiente |
| 27 | `poder_verificar_skill` | Asignado | No asignado | No asignado | No asignado | No aplica | 11-TESTS |  | pendiente |
| 28 | `poder_desplegar_skill` | No asignado | No asignado | No asignado | Asignado | Coordinación | Orchestrator, skills_catalog.yaml |  | pendiente |
| 29 | `poder_programar_sistema` | Asignado | Asignado | Asignado | Asignado | Coordinación |  | Compartido | pendiente |
| 30 | `poder_registro_usuario` | Asignado | No asignado | No asignado | No asignado | Coordinación | Postgres, Orchestrator |  | pendiente |
| 31 | `poder_integraciones` | Asignado | No asignado | No asignado | No asignado | Coordinación | Postgres, Orchestrator |  | pendiente |
| 32 | `poder_generar_pagina` | Asignado | Asignado | Asignado | Asignado | No aplica |  | VERIFICA | pendiente |
| 33 | `poder_ejecutar_comando` | No asignado | No asignado | No asignado | Asignado | No aplica | shell |  | pendiente |
| 34 | `poder_embeddings` | Asignado | Asignado | Asignado | Asignado | Coordinación | Postgres, pgvector | Compartido | pendiente |
| 35 | `poder_deep_research_multicerebro` | Asignado | No asignado | No asignado | No asignado | Coordinación | MOOVNET bus |  | pendiente |
| 36 | `poder_autorizacion` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 37 | `poder_gobernanza` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 38 | `poder_aprobacion_humana` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 39 | `poder_seguridad_ejecucion` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 40 | `poder_respuesta_incidentes` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 41 | `poder_planificacion` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 42 | `poder_verificacion_resultado` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 43 | `poder_recuperacion` | Asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 44 | `poder_rollback` | Asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 45 | `poder_simulacion` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 46 | `poder_evaluacion_inteligencia` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 47 | `poder_revision_adversarial` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 48 | `poder_gestion_conocimiento` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 49 | `poder_confianza_evidencia` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 50 | `poder_analisis_causa_raiz` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 51 | `poder_regresion` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 52 | `poder_gestion_recursos` | Asignado | No asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 53 | `poder_control_costos` | No asignado | Asignado | Asignado | No asignado | No aplica |  |  | pendiente |
| 54 | `poder_optimizacion_rendimiento` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 55 | `poder_control_circuitos` | Asignado | No asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 56 | `poder_control_versiones` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 57 | `poder_gestion_dependencias` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 58 | `poder_continuidad_operativa` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 59 | `poder_gestion_cambios` | Asignado | No asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 60 | `poder_microeconomico` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 61 | `poder_macroeconomico` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 62 | `poder_especulacion` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 63 | `poder_econometrico` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 64 | `poder_investigacion_operaciones` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 65 | `poder_riesgo` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 66 | `poder_legal` | No asignado | Asignado | No asignado | Asignado | No aplica |  |  | pendiente |
| 67 | `poder_cumplimiento_normativo` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 68 | `poder_contratos` | No asignado | Asignado | Asignado | No asignado | No aplica |  |  | pendiente |
| 69 | `poder_ensenanza` | No asignado | No asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 70 | `poder_evaluacion_educativa` | No asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 71 | `poder_diseno_curricular` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 72 | `poder_creativo` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 73 | `poder_creacion_literaria` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 74 | `poder_editorial` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 75 | `poder_gestion_publicaciones` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 76 | `poder_critica_creativa` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 77 | `poder_estrategia` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 78 | `poder_modelos_negocio` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 79 | `poder_gestion_proyecto` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 80 | `poder_negociacion` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 81 | `poder_marketing` | Asignado | Asignado | No asignado | No asignado | No aplica |  |  | pendiente |
| 82 | `poder_investigacion_cientifica` | No asignado | No asignado | Asignado | No asignado | No aplica |  |  | pendiente |
| 83 | `poder_ingenieria` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 84 | `poder_diseno` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 85 | `poder_clonacion_web` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 86 | `poder_clonacion_sistemas` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 87 | `poder_ingenieria_inversa_asistida` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 88 | `poder_ingenieria_inversa_software` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 89 | `poder_aprendizaje_refuerzo_inverso` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 90 | `poder_ciberseguridad` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 91 | `poder_proteccion_cibernetica` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 92 | `poder_analisis_criptoactivos` | No asignado | Asignado | Asignado | No asignado | No aplica |  |  | pendiente |
| 93 | `poder_inteligencia_onchain` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 94 | `poder_seguimiento_ballenas` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 95 | `poder_microestructura_mercado` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 96 | `poder_analisis_tecnico` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 97 | `poder_lectura_graficos` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 98 | `poder_analisis_derivados` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 99 | `poder_analisis_liquidaciones_apalancamiento` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 100 | `poder_analisis_volatilidad` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 101 | `poder_analisis_renta_variable` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 102 | `poder_analisis_materias_primas` | No asignado | Asignado | Asignado | Asignado | No aplica |  | Antes fila 104 con espacio | pendiente |
| 103 | `poder_analisis_intermercado` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 104 | `poder_analisis_sentimiento_mercado` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 105 | `poder_gestion_universo_activos` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 106 | `poder_validacion_datos_mercado` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 107 | `poder_ingesta_datos_mercado` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 108 | `poder_analisis_fundamental` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 109 | `poder_backtesting` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
| 110 | `poder_gestion_portafolio` | No asignado | Asignado | Asignado | Asignado | No aplica |  |  | pendiente |
