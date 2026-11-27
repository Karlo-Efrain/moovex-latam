import os
from moviepy import ColorClip, TextClip, CompositeVideoClip

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/reels"
os.makedirs(BASE_DIR, exist_ok=True)

def crear_reel(texto, subtitulo="", color_fondo=(5, 8, 15), color_texto="white", duracion=5, nombre_archivo=None):
    try:
        fondo = ColorClip(size=(1080, 1920), color=color_fondo, duration=duracion)
        
        try:
            txt_principal = TextClip(text=texto, font_size=80, color=color_texto, font="/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf", size=(1000, None))
            txt_principal = txt_principal.with_position(("center", "center")).with_duration(duracion)
        except Exception as e:
            return f"❌ Error al crear el texto principal: {str(e)}. Asegúrate de tener ImageMagick instalado."
        
        clips = [fondo, txt_principal]
        if subtitulo:
            try:
                txt_sub = TextClip(text=subtitulo, font_size=50, color="cyan", font="/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf", size=(1000, None))
                txt_sub = txt_sub.with_position(("center", 1200)).with_duration(duracion)
                clips.append(txt_sub)
            except:
                pass
        
        video = CompositeVideoClip(clips, size=(1080, 1920))
        
        if not nombre_archivo:
            nombre_archivo = f"reel_{texto.lower().replace(' ', '_')[:20]}.mp4"
        ruta_salida = os.path.join(BASE_DIR, nombre_archivo)
        
        video.write_videofile(ruta_salida, fps=24, codec="libx264", audio=False)
        
        return f"✅ Reel creado en: {ruta_salida}\n- Duración: {duracion}s\n- Resolución: 1080x1920 (9:16)"
    except Exception as e:
        return f"❌ Error al crear el Reel: {str(e)}"
