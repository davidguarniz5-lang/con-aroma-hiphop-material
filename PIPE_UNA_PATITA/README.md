# PIPE · Una patita ayuda a la otra 🐾

| Carpeta | Qué hay |
|---|---|
| `01_VIDEO` | Los videos listos para publicar y sus subtítulos: video 1 (campaña), video 2 (La Llorona), video 3 (los cárteles) y video 4 (7 días). El video 5 (Plantas contra Zombis) se entrega por el chat porque usa imágenes y música del juego. El tráiler de Squishy Heist también se entrega por el chat, porque lleva una grabación de pantalla. «Plantas contra Zombis, si tuviera sentido» también, porque usa imágenes del juego |
| `02_PERSONAJE` | Diseño maestro, poses, expresiones y vestuario |
| `03_BIBLIA_VISUAL` | Paleta y tipografía |
| `04_GUION_Y_STORYBOARD` | Guion y storyboard |
| `05_VOZ` | Voz de referencia y grabaciones |
| `06_MUSICA_Y_EFECTOS` | Música original y mezcla |
| `07_GRAFICOS` | Logo, foto de perfil, banner y foto para YouTube, portada, plantillas y `AVANCE_DE_PIPE.html` |
| `08_PUBLICACION` | `GUIA_PIPE.pdf`: personaje, voz, serie, textos para publicar y cuentas claras. `VIDEO_2_LA_LLORONA.md`: descripción, comentario y guion del video 2. `VIDEO_3_LOS_CARTELES.md`: lo mismo para el video 3, con todas las fuentes. `VIDEO_4_7_DIAS.md`: guion con tiempos exactos y un prompt visual por escena. `VIDEO_5_PLANTAS_VS_ZOMBIS.md`: descripción, comentario, guion con tiempos, canciones por escena y fuentes `VIDEO_SQUISHY_HEIST.md`: descripción, comentario y guion del tráiler del juego. `VIDEO_PVZ_SI_TUVIERA_SENTIDO.md`: descripción, comentario, guion con tiempos y qué se hizo con cada imagen |
| `09_CODIGO` | Programas que hacen la película, el audio y las piezas |
| `10_PRODUCCION` | Capas del personaje, fondos y tiempos |

## Volver a producir

```bash
node 09_CODIGO/pelicula/render.cjs video salida.mp4        # imagen, unos 6 minutos (Node, Playwright, ffmpeg)
python 09_CODIGO/audio/partitura.py <datos> <salida>       # música, efectos y mezcla; <datos>: timeline.json, cues.json y voz_limpia.wav (05_VOZ/voz_completa_video_1.flac pasada a WAV)
PELICULA=llorona PIPE_DATOS=10_PRODUCCION/video_2 node 09_CODIGO/pelicula/render.cjs video salida.mp4   # video 2
python 09_CODIGO/audio/partitura_llorona.py 10_PRODUCCION/video_2/datos <salida> 05_VOZ/video_2   # audio del video 2 (voz_limpia.wav: 05_VOZ/video_2/voz_completa_video_2.flac pasada a WAV)
PELICULA=carteles PIPE_DATOS=10_PRODUCCION/video_3 node 09_CODIGO/pelicula/render.cjs video salida.mp4   # video 3
python 09_CODIGO/audio/partitura_carteles.py 10_PRODUCCION/video_3/datos <salida>   # audio del video 3 (voz_limpia.wav: 05_VOZ/video_3/voz_completa_video_3.flac pasada a WAV)
PELICULA=siete PIPE_DATOS=10_PRODUCCION/video_4 node 09_CODIGO/pelicula/render.cjs video salida.mp4   # video 4
python 09_CODIGO/audio/partitura_siete.py 10_PRODUCCION/video_4/datos <salida>   # audio del video 4 (voz_limpia.wav: 05_VOZ/video_4/voz_completa_video_4.flac pasada a WAV)
OPT='{"prueba":"B"}' PELICULA=pruebas PIPE_DATOS=<datos> node 09_CODIGO/pelicula/render.cjs video salida.mp4   # pruebas visuales del video 5: B patio de noche, C jardín de día (A usa tomas del juego que no están en este repositorio)
PELICULA=secuencia PIPE_DATOS=<datos> node 09_CODIGO/pelicula/render.cjs video salida.mp4   # video 5, secuencia de prueba: juego real + patio nocturno (las tomas del juego y la voz van aparte; `OPT='{"solo":"juego"}'` abre sin el 3D)
python 09_CODIGO/audio/partitura_secuencia.py <datos> <salida> [sin]   # su música original y efectos; con «sin», solo voz y efectos
PELICULA=pvz PIPE_DATOS=<datos> node 09_CODIGO/pelicula/render.cjs video salida.mp4   # video 5 completo (las imágenes del juego van aparte; `OPT='{"portada":1,"solo":"juego"}'` con el modo stills hace la portada; el modo cuadros dibuja solo los tramos que pidas)
MUSICA=<canciones> python 09_CODIGO/audio/partitura_pvz.py <datos> <salida> [sin]   # audio del video 5: las cuatro canciones por escena y los efectos; con «sin», solo voz y efectos
python 09_CODIGO/squishy/tiempos.py <datos>/   # tráiler de Squishy Heist: momentos clave a partir de la voz
node 09_CODIGO/squishy/pipe_render.cjs <datos> <salida> 0-1350   # Pipe en 2D (dibujo original) con fondo transparente
python 09_CODIGO/squishy/escenas.py <datos>/ <cuadros>/ 720 2 f=0-1350 0/3   # mundo 3D en Blender (0/3, 1/3 y 2/3 a la vez)
python 09_CODIGO/audio/partitura_squishy.py <datos> <salida>   # música y efectos originales (con `CANCION=<carpeta>` usa otra pista ya separada, sin voces; no está en este repositorio)
python 09_CODIGO/squishy/montaje.py <datos>/ <cuadros>/ <pipe>/ <fuente> <salida> 0 1350   # Pipe nítido sobre el 3D, brillo y subtítulos
python 09_CODIGO/pvz_vivo/tiempos.py <datos>/   # «PvZ si tuviera sentido»: qué toma original va con cada palabra
python 09_CODIGO/pvz_vivo/material.py <video> <modelo.pth> <material>/ <datos>/cuadros.txt 0/2   # nitidez y profundidad de cada fotograma original
ACT=09_CODIGO/pvz_vivo node 09_CODIGO/squishy/pipe_render.cjs <datos> <pipe> 0-1817   # actuación de Pipe en 2D
python 09_CODIGO/audio/partitura_pvz_vivo.py <datos> <salida>   # música y efectos originales
python 09_CODIGO/pvz_vivo/montaje.py <datos>/ <material>/ <pipe>/ <fuente> <salida> 0 1817   # pantalla completa 2.5D, luz, títulos (graficos.py), transiciones y subtítulos
python 09_CODIGO/voz/hablar.py "Texto" salida.wav          # voz de PIPE
node 09_CODIGO/kit/kit.cjs .                               # láminas y plantillas
node 09_CODIGO/kit/herramienta.cjs 07_GRAFICOS/AVANCE_DE_PIPE.html
node 09_CODIGO/marca/foto.cjs perfil.html 07_GRAFICOS/youtube_foto_de_perfil.png 2048 2048 durazno
node 09_CODIGO/marca/foto.cjs banner.html 07_GRAFICOS/youtube_banner.png 2560 1440 final
```

Fuentes Baloo 2, Manrope, Outfit y Lilita One, licencia OFL. three.js y opentype.js, licencia MIT. Las ilustraciones de PIPE son del proyecto.
