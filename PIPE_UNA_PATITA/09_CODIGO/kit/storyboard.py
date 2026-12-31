"""storyboard.py <video.mp4> <cues.json> <salida.jpg>: 22 planos numerados sacados de la pelicula terminada"""
import sys, json, subprocess, pathlib, io
from PIL import Image, ImageDraw, ImageFont
v, c, o = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
P = [('Cuarto a oscuras', 1.75), ('Los ojos', c['cerca'] + .75), ('Su nombre', c['quiero'] - .4), ('Toca la pantalla', c['toque'] + .12), ('Personajes', c['personajes'] + .45), ('Mundos', c['mundos'] + .7), ('Curiosidades', c['curio2'] + .4), ('Historias', c['libro'] + 1.1), ('Aventuras', c['avent'] + .9), ('Sonreír', c['sonreir'] + .5), ('Su sueño', c['mira'] + .2), ('El iPhone', c['iphone'] + .6), ('Grabar', c['grabar'] + .6), ('Editar', c['editar'] + .35), ('Mejor calidad', c['calidad'] + .5), ('Apoyo papás', c['dos'] + .75), ('Lo que falta', c['completar'] + .9), ('Camina hacia ti', c['ayudarme'] + .5), ('Compartir', c['comparte'] + .6), ('Esto comienza', c['comienza'] + 1.0), ('Choca la patita', c['choca'] + .12), ('Pantalla final', c['cierre'] + 2.2)]
F = pathlib.Path(__file__).resolve().parent.parent / 'film/fuentes'; ft = ImageFont.truetype(str(F / 'Baloo2-ExtraBold.ttf'), 34); fs = ImageFont.truetype(str(F / 'Manrope-Bold.ttf'), 22)
W, H, G, L = 300, 533, 24, 92; N = 6; R = -(-len(P) // N); im = Image.new('RGB', (N * (W + G) + G, R * (H + L) + G), '#fff6ec'); d = ImageDraw.Draw(im)
ps = [subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', v, '-frames:v', '1', '-vf', f'scale={W}:{H}', '-f', 'image2pipe', '-c:v', 'png', '-threads', '1', '-'], stdout=subprocess.PIPE) for _, t in P]
for i, ((n, t), p) in enumerate(zip(P, ps)):
    x, y = G + i % N * (W + G), G + i // N * (H + L); f = Image.open(io.BytesIO(p.communicate()[0])); im.paste(f, (x, y)); d.rectangle([x, y, x + W, y + H], outline='#0b0708', width=4); d.text((x, y + H + 4), f'{i + 1}. {n}', font=ft if d.textlength(f'{i + 1}. {n}', font=ft) < W else fs, fill='#780a22'); d.text((x, y + H + 48), f'{t:.1f} s', font=fs, fill='#7a5a62')
im.save(o, quality=90); print(im.size)
