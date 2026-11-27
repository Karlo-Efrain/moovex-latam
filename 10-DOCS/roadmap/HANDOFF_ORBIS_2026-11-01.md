# HANDOFF MAESTRO — O.R.B.I.S. (Actualizado)

**Fecha:** 2026-11-01
**Estado:** Sistema reconstruido desde cero. 21 poderes activos. Router Premium (Groq + DeepSeek). Sin parches.

---

## 1. ARQUITECTURA FINAL (Lo que funciona)

### Estructura de Archivos
- **Backend:** `/home/opc/moovex-latam/backend_orbis.py`
- **Poderes:** `/home/opc/moovex-latam/backend/orbis/skills/powers.py`
- **Router Premium:** `/home/opc/moovex-latam/backend/orbis/skills/premium_router.py`
- **Memoria:** `/home/opc/moovex-latam/backend/orbis/skills/memory.py`
- **Frontend:** `/home/opc/moovex-latam/consola.html`

### Servicios Activos
- Nginx: `:8082`
- Backend O.R.B.I.S.: `:5000`
- DeepSeek: API externa
- Groq: API externa

---

## 2. LOS 21 PODERES ACTIVOS

| # | Poder | Función |
|---|-------|---------|
| 1 | Modificar Página Web | Modifica `index.html` con contenido nuevo |
| 2 | Estado del Sistema | Lee CPU, RAM, Disco |
| 3 | Memoria | Recuerda conversaciones |
| 4 | Lectura de Archivos | Lee Handoffs, JSON, PDFs |
| 5 | Búsqueda Semántica | Busca en documentos |
| 6 | Mapa del Sistema | Cuenta archivos, carpetas, handoffs |
| 7 | Análisis de Código | Detecta errores en Python, JS, HTML, CSS |
| 8 | Crear Archivo | Crea archivos nuevos |
| 9 | Ejecutar Comando | Ejecuta comandos con confirmación |
| 10 | Cron | Programa tareas |
| 11 | Diseño Web | Genera páginas HTML/CSS/JS |
| 12 | Manipulación de Imágenes | Redimensiona, rota, filtra |
| 13 | SVG | Genera logos e íconos vectoriales |
| 14 | Optimización WebP | Comprime imágenes |
| 15 | Traducción | Traduce textos técnicos |
| 16 | Animaciones CSS/JS | Genera efectos visuales |
| 17 | Análisis UX/UI | Evalúa accesibilidad y estructura |
| 18 | Generación de Código | Escribe scripts completos |
| 19 | Depuración de Código | Corrige errores automáticamente |
| 20 | Ejecución de Scripts | Corre scripts y captura salida |
| 21 | Gestión de Bases de Datos | Crea, consulta y modifica BD SQLite |

---

## 3. EL ROUTER PREMIUM

- **Groq** (gratis): Responde a preguntas abiertas.
- **DeepSeek** (pago): Audita y respalda.
- **Lógica:** Los poderes se ejecutan primero. Si no hay poder, se usa el router.
- **Identidad:** O.R.B.I.S., Director de Inteligencia de MOOVEX LATAM.

---

## 4. LOS 7 ERRORES APRENDIDOS (Y SOLUCIONADOS)

1. **Usar `sed` global en el backend** → Rompe nombres de funciones. Solución: Reescribir el archivo completo.
2. **Usar `nano` para Nginx** → Corrompe el texto. Solución: `tee` con el bloque completo.
3. **`proxy_pass` con barra final** → Corta el prefijo. Solución: `rewrite` + `proxy_pass` sin barra.
4. **Frontend y backend desalineados** → El JS lee `data.choices`, el backend devuelve `data.response`. Solución: Asegurar que ambos usen la misma estructura.
5. **SELinux bloquea binarios en `/home/`** → `status=203/EXEC`. Solución: `chcon -t bin_t`.
6. **CSS sin `overflow-y: auto`** → El panel no scrollea. Solución: Añadir scroll y letra 13px.
7. **Caché del navegador** → Siempre probar en incógnito o `Ctrl+Shift+R`.

---

## 5. PROTOCOLO PARA CONSTRUIR UN NUEVO CEREBRO

1. **Crear estructura:** `backend/{nombre}/skills/` con `__init__.py`.
2. **Crear `powers.py`** con los poderes específicos del cerebro.
3. **Crear `premium_router.py`** (Groq + DeepSeek) con el `SYSTEM_PROMPT` del cerebro.
4. **Crear `memory.py`** para el historial.
5. **Crear `backend_{nombre}.py`** que conecte todo.
6. **Configurar Nginx** (ruta nueva + proxy inverso).
7. **Crear frontend** (copia de `consola.html` con ajustes).
8. **Probar** cada poder con `curl` antes de conectar al navegador.

---

## 6. COMANDOS CLAVE

### Arrancar el backend
nohup python3 /home/opc/moovex-latam/backend_orbis.py > /home/opc/moovex-latam/backend_orbis.log 2>&1 &

### Detener el backend
pkill -9 -f backend_orbis.py

### Verificar que está vivo
ss -tulpn | grep 5000

### Probar un poder
curl -X POST http://localhost:5000/api/orbis -H "Content-Type: application/json" -d '{"texto":"estado del sistema"}'

### Ver logs
cat /home/opc/moovex-latam/backend_orbis.log

---

## 7. REGLAS DE ORO

1. Para escribir archivos largos, usa Python, no `cat`.
2. Los poderes deben ir ANTES del router en el código.
3. Verifica sintaxis con `py_compile` antes de arrancar.
4. Nunca pegues API Keys en el chat. Usa el `.env`.
5. Prueba cada poder con `curl` antes de conectarlo al frontend.
6. Un comando a la vez en la terminal.
7. Siempre prueba en incógnito o con recarga forzada.

---

## 8. FIRMA

"Reconstruimos O.R.B.I.S. desde cero, con 21 poderes, router premium (Groq + DeepSeek) y sin parches. Este handoff es el precedente para que ENGRAM, Tannos, Ahrie y Argos se construyan en horas, no en días." — O.R.B.I.S. Director, MOOVEX LATAM.

---

## 5. PROTOCOLO PARA CONSTRUIR UN NUEVO CEREBRO

1. Crear estructura: `backend/{nombre}/skills/` con `__init__.py`.
2. Crear `powers.py` con los poderes especificos del cerebro.
3. Crear `premium_router.py` (Groq + DeepSeek) con el `SYSTEM_PROMPT` del cerebro.
4. Crear `memory.py` para el historial.
5. Crear `backend_{nombre}.py` que conecte todo.
6. Configurar Nginx (ruta nueva + proxy inverso).
7. Crear frontend (copia de `consola.html` con ajustes).
8. Probar cada poder con `curl` antes de conectar al navegador.

---

## 6. COMANDOS CLAVE

### Arrancar el backend
nohup python3 /home/opc/moovex-latam/backend_orbis.py > /home/opc/moovex-latam/backend_orbis.log 2>&1 &

### Detener el backend
pkill -9 -f backend_orbis.py

### Verificar que esta vivo
ss -tulpn | grep 5000

### Probar un poder
curl -X POST http://localhost:5000/api/orbis -H "Content-Type: application/json" -d '{"texto":"estado del sistema"}'

### Ver logs
cat /home/opc/moovex-latam/backend_orbis.log

---

## 7. REGLAS DE ORO

1. Para escribir archivos largos, usa Python, no `cat`.
2. Los poderes deben ir ANTES del router en el codigo.
3. Verifica sintaxis con `py_compile` antes de arrancar.
4. Nunca pegues API Keys en el chat. Usa el `.env`.
5. Prueba cada poder con `curl` antes de conectarlo al frontend.
6. Un comando a la vez en la terminal.
7. Siempre prueba en incognito o con recarga forzada.

---

## 8. FIRMA

"Reconstruimos O.R.B.I.S. desde cero, con 21 poderes, router premium (Groq + DeepSeek) y sin parches. Este handoff es el precedente para que ENGRAM, Tannos, Ahrie y Argos se construyan en horas, no en dias." — O.R.B.I.S. Director, MOOVEX LATAM.
