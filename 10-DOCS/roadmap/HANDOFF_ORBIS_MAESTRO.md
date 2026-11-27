# HANDOFF MAESTRO — O.R.B.I.S. (Director de Inteligencia)

**Fecha:** 2026-10-31
**Estado:** 20 poderes activos, backend funcional, conectado a DeepSeek.
**Objetivo:** Documentar paso a paso cómo se construyó O.R.B.I.S., los errores cometidos y las soluciones, para replicarlo con ENGRAM, Tannos, Ahrie y Argos.

---

## 1. ARQUITECTURA FINAL (Lo que funciona)

### Servicios Activos
| Servicio | Puerto | Estado |
| :--- | :--- | :--- |
| Nginx (proxy inverso) | 8082 | ACTIVO |
| Backend O.R.B.I.S. (FastAPI) | 5000 | ACTIVO |
| DeepSeek (API externa) | - | ACTIVO |

### Estructura de Carpetas
/home/opc/moovex-latam/
├── backend_orbis.py                    (Backend principal)
├── backend/orbis/
│   ├── __init__.py
│   └── skills/
│       ├── __init__.py
│       ├── file_reader.py              (Poder 1: Lectura de archivos)
│       ├── system_monitor.py           (Poder 4: Monitoreo)
│       ├── system_awareness.py         (Poder 6: Mapa del sistema)
│       ├── semantic_search.py          (Poder 5: Búsqueda semántica)
│       ├── code_analyzer.py            (Poder 7: Análisis de código)
│       ├── file_manager.py             (Poder 8: Gestión de archivos)
│       ├── command_executor.py         (Poder 9: Comandos seguros)
│       ├── cron_manager.py             (Poder 10: Cron)
│       ├── web_designer.py             (Poder 11: Páginas web)
│       ├── image_processor.py          (Poder 12: Imágenes)
│       ├── svg_generator.py            (Poder 13: SVG)
│       ├── image_optimizer.py          (Poder 14: WebP)
│       ├── translator.py               (Poder 15: Traducción)
│       ├── animator.py                 (Poder 16: Animaciones)
│       ├── ux_analyzer.py              (Poder 17: UX/UI)
│       ├── code_generator.py           (Poder 18: Generación de código)
│       ├── code_debugger.py            (Poder 19: Depuración)
│       └── script_runner.py            (Poder 20: Ejecución de scripts)
├── cerebros/orbis/
│   ├── HANDOFF_ORBIS.md                (Identidad)
│   ├── conversations/                  (Historial de chats)
│   └── workspace/                      (Archivos generados)
├── data/logs/                          (Logs de seguridad)
├── .env                                (API Key de DeepSeek)
└── consola.html                        (Interfaz del chat)

---

## 2. ERRORES COMETIDOS Y SOLUCIONES

### Error 1: Usar cat > con bloques gigantes
**Qué pasó:** La terminal se saturaba y cortaba el código a la mitad (errores de indentación, f-strings rotas).
**Solución:** Usar python3 - << 'PYEOF' para escribir archivos largos.
**Lección:** Para bloques de más de 50 líneas, usar Python o dividir en partes.

### Error 2: DeepSeek se adelantaba a los poderes
**Qué pasó:** Cuando le pedíamos un poder, DeepSeek respondía con su rol de Director en lugar de ejecutar la función.
**Solución:** Asegurar que la lógica de cada poder esté ANTES de la conexión a DeepSeek en el código.
**Lección:** El orden de las condiciones es crítico.

### Error 3: Errores de indentación en f-strings
**Qué pasó:** Las f-strings con saltos de línea se rompían al escribirlas con cat.
**Solución:** Usar Python para escribir el archivo.
**Lección:** No confiar en cat para código con comillas y saltos de línea.

### Error 4: Proxy de Nginx mal configurado
**Qué pasó:** El proxy daba 404 porque la regla location estaba fuera del bloque server.
**Solución:** Reescribir el archivo completo de Nginx con tee y verificar con nginx -t.
**Lección:** Siempre verificar la sintaxis de Nginx antes de recargar.

### Error 5: Permisos de archivos y SELinux
**Qué pasó:** Nginx no podía leer los archivos por permisos y SELinux.
**Solución:** chmod 755, chown nginx:nginx, chcon -t httpd_sys_content_t.
**Lección:** Aplicar permisos y SELinux desde el principio.

---

## 3. PROTOCOLO PARA CONSTRUIR UN NUEVO CEREBRO

### Fase 1 — Estructura
1. Crear carpeta backend/engram/skills/.
2. Crear __init__.py en backend/engram/ y backend/engram/skills/.
3. Crear los scripts de poderes (copiar de O.R.B.I.S. y adaptar).
4. Crear HANDOFF_ENGRAM.md en cerebros/engram/.
5. Crear carpetas conversations/ y workspace/ en cerebros/engram/.

### Fase 2 — Backend
1. Copiar backend_orbis.py a backend_engram.py.
2. Cambiar port=5000 a port=5001.
3. Cambiar CONVERSATIONS_DIR a cerebros/engram/conversations/.
4. Cambiar el handoff_path a HANDOFF_ENGRAM.md.
5. Ajustar los poderes según la identidad de ENGRAM.

### Fase 3 — Nginx
1. Añadir una nueva regla en /etc/nginx/conf.d/moovex-latam.conf:
   location /api/engram {
       proxy_pass http://127.0.0.1:5001/api/engram;
       proxy_set_header Host $host;
   }
2. Verificar con nginx -t.
3. Recargar con systemctl reload nginx.

### Fase 4 — Frontend
1. Copiar la consola y ajustar el fetch a /api/engram.
2. Probar con curl y en el navegador.

---

## 4. COMANDOS CLAVE

### Arrancar el backend
nohup python3 /home/opc/moovex-latam/backend_orbis.py > /home/opc/moovex-latam/backend_orbis.log 2>&1 &

### Detener el backend
pkill -9 -f backend_orbis.py

### Verificar que está vivo
ss -tulpn | grep 5000

### Probar un poder
curl -X POST http://localhost:5000/api/orbis -H "Content-Type: application/json" -d '{"texto":"¿Quién eres?"}'

### Ver logs
cat /home/opc/moovex-latam/backend_orbis.log

---

## 5. REGLAS DE ORO (Para no repetir errores)

1. Para escribir archivos largos, usar Python, no cat.
2. Los poderes deben ir ANTES de DeepSeek en el código.
3. Verificar sintaxis con python3 -m py_compile antes de arrancar.
4. Nunca pegar API Keys en el chat. Usar el archivo .env.
5. Probar cada poder con curl antes de conectarlo al frontend.
6. Un comando a la vez en la terminal.

---

## 6. FIRMA

"Construimos O.R.B.I.S. con 20 poderes, sin parches, sin JARVIS y sin romper el sistema. Este handoff es el precedente para que ENGRAM, Tannos, Ahrie y Argos se construyan en horas, no en días." — O.R.B.I.S. Director, MOOVEX LATAM.
