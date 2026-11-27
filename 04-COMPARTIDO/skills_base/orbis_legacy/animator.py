import os

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace"

def generar_animacion_css(tipo, duracion="1s"):
    """Genera una animación CSS predefinida."""
    animaciones = {
        "fade_in": f'''
@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to {{ opacity: 1; }}
}}
.elemento {{
    animation: fadeIn {duracion} ease-in-out;
}}''',
        "slide_in": f'''
@keyframes slideIn {{
    from {{ transform: translateX(-100%); opacity: 0; }}
    to {{ transform: translateX(0); opacity: 1; }}
}}
.elemento {{
    animation: slideIn {duracion} ease-out;
}}''',
        "pulso": f'''
@keyframes pulso {{
    0% {{ transform: scale(1); box-shadow: 0 0 10px var(--primary); }}
    50% {{ transform: scale(1.05); box-shadow: 0 0 30px var(--primary); }}
    100% {{ transform: scale(1); box-shadow: 0 0 10px var(--primary); }}
}}
.elemento {{
    animation: pulso {duracion} infinite alternate;
}}''',
        "flotacion": f'''
@keyframes flotacion {{
    0% {{ transform: translateY(0px); }}
    50% {{ transform: translateY(-15px); }}
    100% {{ transform: translateY(0px); }}
}}
.elemento {{
    animation: flotacion {duracion} infinite ease-in-out;
}}''',
        "rotacion": f'''
@keyframes rotacion {{
    from {{ transform: rotate(0deg); }}
    to {{ transform: rotate(360deg); }}
}}
.elemento {{
    animation: rotacion {duracion} linear infinite;
}}''',
        "brillo": f'''
@keyframes brillo {{
    0% {{ filter: drop-shadow(0 0 5px var(--primary)); }}
    50% {{ filter: drop-shadow(0 0 25px var(--primary)); }}
    100% {{ filter: drop-shadow(0 0 5px var(--primary)); }}
}}
.elemento {{
    animation: brillo {duracion} infinite alternate;
}}'''
    }
    
    if tipo not in animaciones:
        return f"⚠️ Animación no válida: {tipo}. Disponibles: {', '.join(animaciones.keys())}"
    
    css = f'''/* Animación generada por O.R.B.I.S. — {tipo} */
{animaciones[tipo]}'''
    
    ruta = os.path.join(BASE_DIR, f"animacion_{tipo}.css")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(css)
    return f"✅ Animación CSS '{tipo}' generada en: {ruta}"

def generar_animacion_js(tipo):
    """Genera un snippet de JS para interactividad."""
    animaciones_js = {
        "parpadeo": '''
// Parpadeo de un elemento
setInterval(() => {
    const el = document.querySelector('.elemento');
    if (el) el.style.opacity = el.style.opacity === '0' ? '1' : '0';
}, 500);''',
        "contador": '''
// Contador animado
let contador = 0;
const el = document.querySelector('.contador');
const intervalo = setInterval(() => {
    contador++;
    if (el) el.textContent = contador;
    if (contador >= 100) clearInterval(intervalo);
}, 50);''',
        "escribir": '''
// Efecto máquina de escribir
const texto = "MOOVEX LATAM";
const el = document.querySelector('.escribir');
let i = 0;
const intervalo = setInterval(() => {
    if (el) el.textContent += texto[i];
    i++;
    if (i >= texto.length) clearInterval(intervalo);
}, 150);'''
    }
    
    if tipo not in animaciones_js:
        return f"⚠️ Animación JS no válida: {tipo}. Disponibles: {', '.join(animaciones_js.keys())}"
    
    js = f'''// Animación JS generada por O.R.B.I.S. — {tipo}
{animaciones_js[tipo]}'''
    
    ruta = os.path.join(BASE_DIR, f"animacion_{tipo}.js")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(js)
    return f"✅ Animación JS '{tipo}' generada en: {ruta}"

def generar_transicion_hover(tipo, duracion="0.3s"):
    """Genera una transición CSS para hover."""
    transiciones = {
        "crecer": f'''
.elemento:hover {{
    transform: scale(1.1);
    transition: transform {duracion} ease;
}}''',
        "brillar": f'''
.elemento:hover {{
    box-shadow: 0 0 20px var(--primary);
    transition: box-shadow {duracion} ease;
}}''',
        "cambiar_color": f'''
.elemento:hover {{
    background-color: var(--secondary);
    transition: background-color {duracion} ease;
}}''',
        "deslizar": f'''
.elemento:hover {{
    transform: translateX(10px);
    transition: transform {duracion} ease;
}}'''
    }
    
    if tipo not in transiciones:
        return f"⚠️ Transición no válida: {tipo}. Disponibles: {', '.join(transiciones.keys())}"
    
    css = f'''/* Transición generada por O.R.B.I.S. — {tipo} */
{transiciones[tipo]}'''
    
    ruta = os.path.join(BASE_DIR, f"transicion_{tipo}.css")
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(css)
    return f"✅ Transición '{tipo}' generada en: {ruta}"
