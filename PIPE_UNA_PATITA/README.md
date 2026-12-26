# PIPE · Una patita ayuda a la otra 🐾

| Carpeta | Qué hay |
|---|---|
| `01_VIDEO` | El video listo para publicar y sus subtítulos |
| `02_PERSONAJE` | Diseño maestro, poses, expresiones y vestuario |
| `03_BIBLIA_VISUAL` | Paleta y tipografía |
| `04_GUION_Y_STORYBOARD` | Guion y storyboard |
| `05_VOZ` | Voz de referencia y grabaciones |
| `06_MUSICA_Y_EFECTOS` | Música original y mezcla |
| `07_GRAFICOS` | Logo, foto de perfil, portada, plantillas y `AVANCE_DE_PIPE.html` |
| `08_PUBLICACION` | `GUIA_PIPE.pdf`: personaje, voz, serie, textos para publicar y cuentas claras |
| `09_CODIGO` | Programas que hacen la película, el audio y las piezas |
| `10_PRODUCCION` | Capas del personaje, fondos y tiempos |

## Volver a producir

```bash
node 09_CODIGO/pelicula/render.cjs video salida.mp4        # imagen, unos 6 minutos (Node, Playwright, ffmpeg)
python 09_CODIGO/audio/partitura.py <datos> <salida>       # música, efectos y mezcla; <datos>: timeline.json, cues.json y voz_limpia.wav (05_VOZ/voz_completa_video_1.flac pasada a WAV)
python 09_CODIGO/voz/hablar.py "Texto" salida.wav          # voz de PIPE
node 09_CODIGO/kit/kit.cjs .                               # láminas y plantillas
node 09_CODIGO/kit/herramienta.cjs 07_GRAFICOS/AVANCE_DE_PIPE.html
```

Fuentes Baloo 2 y Manrope, licencia OFL. three.js y opentype.js, licencia MIT. Las ilustraciones de PIPE son del proyecto.
