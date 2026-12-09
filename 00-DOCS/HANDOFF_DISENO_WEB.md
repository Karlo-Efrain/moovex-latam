# HANDOFF DE DISEÑO Y ESTADO — PORTAL MOOVEX LATAM
**Fecha:** 2026-11-02
**Estado:** Frontend vivo en `:8082/moovex-latam/public/`

## 1. ARQUITECTURA ACTUAL
- **Portal:** `/home/opc/moovex-latam/public/index.html`
- **CSS:** `/home/opc/moovex-latam/public/css/styles.css`
- **JS:** `/home/opc/moovex-latam/public/js/app.js`
- **Logo (Globo):** `/home/opc/moovex-latam/public/assets/img/logo-moovex.png`
- **O.R.B.I.S. (Backend):** `:5000` (INTACTO, no se ha tocado).

## 2. DISEÑO DEL HERO (Estilo Inmersivo)
- **Fondo:** Globo de "Conectividad orbital" como imagen principal.
- **Tamaño del globo:** 75vw, centrado verticalmente en `top: 60%`.
- **Animación del Globo:**
  - Flota suavemente (`transform: scale`).
  - Brillo cian intermitente (`drop-shadow` y `brightness`).
  - Línea de escaneo cian que baja por encima del globo (efecto holográfico).
- **Texto (Hero):**
  - Título: "Conectando Experiencias en la Era Digital".
  - Tamaño: `clamp(1.5rem, 3vw, 2.5rem)` (reducido a petición).
  - Ubicación: Pegado a la parte inferior de la pantalla.
  - Sin párrafo descriptivo, sin botones (limpio).

## 3. HEADER Y NAVEGACIÓN
- **Estilo:** Barra flotante semi-transparente con `backdrop-filter: blur`.
- **Logo Header:** Solo texto ("MOOVEX LATAM"). Se eliminó la imagen de la esquina para que no estorbara.
- **Navegación:** Divisiones, O.R.B.I.S. ↗

## 4. DIVISIONES (Tarjetas)
- **Grid:** 6 divisiones en cuadrícula.
- **Nombres aprobados:**
  1. ORBIS CORE (Cian)
  2. MOOVEX HUNTER RESEARCH (Verde)
  3. MOOVEX IQ INTELLIGENCE (Dorado)
  4. MOOVEX FORGE (Naranja)
  5. MOOVEX SENTINEL VITALIS (Rojo/Verde)
  6. MOOVEX VENTRUM (Púrpura)
- **Nota:** Los enlaces a `pages/*/` aún no tienen contenido (darán 404 hasta que se creen).

## 5. PENDIENTES (Próximos pasos)
- Crear las 6 subpáginas de las divisiones en `public/pages/`.
- Ajustar el footer (si se requiere).
- Validar que el escaneo del globo no afecte el rendimiento en móviles.

## 6. CÓMO REINICIAR O VER EL PORTAL
El portal se sirve por Nginx en:
`http://139.177.98.105:8082/moovex-latam/public/index.html`
(Si hay cambios, solo hay que hacer `Ctrl + Shift + R` en el navegador).
