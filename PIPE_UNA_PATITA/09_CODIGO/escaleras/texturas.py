"""Texturas del avatar (sacadas de la captura que envió su dueño) y caras de los vecinos. uso: texturas.py captura.jpg salida/ Montserrat.ttf"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
A = Image.open(sys.argv[1]).convert('RGB'); O = sys.argv[2]; F = sys.argv[3]
rng = np.random.default_rng(7)
def sube(b, k=6, nit=160):
    im = A.crop(b); w, h = im.size
    im = im.resize((w * k, h * k), Image.BICUBIC).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.UnsharpMask(k * .7, nit, 1)); return im
def ruido(n, oct=6, p=.55, sx=1, sy=1):
    z = np.zeros((n, n)); a = 1
    for o in range(oct):
        q = 2 ** (o + 1); g = rng.random((max(2, int(q * sy)), max(2, int(q * sx)))); g = np.pad(g, ((0, 1), (0, 1)), 'wrap')
        z += a * np.asarray(Image.fromarray((g * 255).astype('uint8')).resize((n + n // g.shape[1], n + n // g.shape[0]), Image.BICUBIC).crop((0, 0, n, n)), float) / 255; a *= p
    return (z - z.min()) / (z.max() - z.min())
def mezcla(a, b, t): return a + (b - a) * t[..., None]
# cielo pastel del pelo, los cuernos y el sombrero
n = 1024; w = ruido(n, 7, .56, 1, 2.2); w2 = ruido(n, 6, .55, 1.4, 3); s = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
c = mezcla(np.full((n, n, 3), [74, 154, 220.]), np.array([150, 202, 240.]), s(w2, .25, .7)); c = mezcla(c, np.array([252, 252, 255.]), s(w, .50, .74)); c = mezcla(c, np.array([226, 208, 244.]), .6 * s(ruido(n, 4), .55, .85)); Image.fromarray(c.astype('uint8')).save(O + 'cielo.png')
# brazos: músculos dibujados
for nom, b in {'brazo': (180, 662, 246, 762), 'ante': (158, 776, 222, 838)}.items():
    im = np.asarray(sube(b, 8, 120).convert('L'), float); fondo = np.asarray(Image.fromarray(im.astype('uint8')).filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(26)), float); r = np.clip(im / np.maximum(fondo, 1), 0, 1); r = np.where(r > .955, 1, r ** 1.7); v = 238 * r; Image.fromarray(np.stack([v, v, v * 1.01], -1).clip(0, 255).astype('uint8')).save(O + nom + '.png')
# jean negro gastado
im = sube((398, 896, 452, 1044), 8, 140).convert('L'); q = np.asarray(im, float); q = np.clip((q - 18) * 1.0, 4, 200); q *= .92 + .16 * rng.random(q.shape); Image.fromarray(np.stack([q, q, q * 1.02], -1).clip(0, 255).astype('uint8')).save(O + 'jean.png')
# camiseta negra con sisas rotas
im = Image.new('RGB', (1024, 1024), (9, 9, 11)); d = ImageDraw.Draw(im)
for lado in (0, 1):
    P = [(0, 60)]; y = 60
    while y < 470: x = 96 - 70 * abs((y - 200) / 300) ** 1.5 + rng.integers(-16, 16); P += [(x, y), (x + rng.integers(-14, 14), y + 16)]; y += 16
    P += [(0, 480)]; P = [(1024 - x, y) if lado else (x, y) for x, y in P]; d.polygon(P, fill=(212, 212, 214)); d.line(P[1:-1], fill=(120, 120, 124), width=5)
    for k in range(9): y = 90 + 40 * k; x = rng.integers(8, 50); d.line([(1024 - x if lado else x, y), ((1024 - x - 22) if lado else x + 22, y + 34)], fill=(150, 150, 154), width=4)
im.save(O + 'camiseta.png')
# muñequito del hombro
sube((475, 566, 565, 610), 10, 120).save(O + 'mini_cara.png'); sube((497, 600, 537, 640), 12, 140).save(O + 'mini_saco.png'); sube((499, 640, 533, 662), 12, 140).save(O + 'mini_pant.png'); sube((497, 520, 545, 556), 12, 120).save(O + 'mini_copa.png'); sube((500, 568, 538, 602), 12, 120).save(O + 'mini_rostro.png')
# caras Roblox de los vecinos (lienzo transparente)
def cara(n, f):
    im = Image.new('RGBA', (1024, 1024)); f(ImageDraw.Draw(im)); im.resize((512, 512), Image.LANCZOS).save(O + 'cara_' + n + '.png')
N = (22, 16, 16, 255)
def ojos(d, y=430, x=190, r=44, my=70): [d.ellipse([512 + s * x - r, y - my, 512 + s * x + r, y + my], fill=N) for s in (-1, 1)]
def preocupado(d): ojos(d, 440, 185, 42, 62); [d.line([(512 + s * 300, 330), (512 + s * 120, 250)], fill=N, width=34) for s in (-1, 1)]; d.chord([372, 600, 652, 900], 180, 360, fill=N); d.chord([420, 690, 604, 860], 180, 360, fill=(196, 70, 70, 255))
def abuela(d):
    for s in (-1, 1): d.arc([512 + s * 190 - 80, 380, 512 + s * 190 + 80, 500], 200, 340, fill=N, width=26); d.line([(512 + s * 330, 520), (512 + s * 390, 500)], fill=(120, 70, 50, 200), width=10)
    d.arc([380, 560, 644, 740], 25, 155, fill=N, width=28)
def feliz(d): ojos(d); d.arc([350, 500, 674, 740], 20, 160, fill=N, width=30)
cara('preocupado', preocupado); cara('abuela', abuela); cara('feliz', feliz)
# caras de Pipe: ojo grande brillante
im = Image.new('RGBA', (512, 512)); d = ImageDraw.Draw(im); d.ellipse([20, 10, 492, 502], fill=(12, 9, 10, 255)); d.ellipse([120, 80, 230, 190], fill=(255, 255, 255, 255)); d.ellipse([300, 330, 350, 380], fill=(150, 140, 150, 255)); im.save(O + 'pipe_ojo.png')
im = Image.new('RGB', (512, 512), (92, 12, 28)); d = ImageDraw.Draw(im); [d.ellipse(e, fill=(246, 232, 226)) for e in ([176, 250, 336, 390], [110, 190, 180, 280], [190, 130, 256, 230], [262, 130, 328, 230], [338, 190, 408, 280])]; im.save(O + 'pipe_huella.png')
# carteles y saldos
def fnt(z): f = ImageFont.truetype(F, z); f.set_variation_by_axes([900]); return f
def saldo(n, t, fo, bo, tx):
    im = Image.new('RGBA', (768, 384)); d = ImageDraw.Draw(im); d.rounded_rectangle([8, 8, 760, 376], 70, fill=bo); d.rounded_rectangle([34, 34, 734, 350], 50, fill=fo); d.text((384, 190), t, font=fnt(210 if len(t) < 4 else 180), fill=tx, anchor='mm'); im.save(O + f'saldo_{n}.png')
NG, NA, RO, VE, BL = (14, 11, 12, 255), (255, 122, 26, 255), (232, 22, 32, 255), (30, 168, 50, 255), (255, 255, 255, 255)
for v in (3, 11, 12, 44, 45, 46, 47, 89, 71): saldo(f'n{v}', f'${v}', NG, NA, NA)
for v in (11, 44, 45, 46): saldo(f'r{v}', f'${v}', RO, BL, BL)
saldo('v12', '$12', VE, (160, 255, 140, 255), BL)
def cartel(n, L, W, H, fo, bo):
    im = Image.new('RGB', (W, H), bo); d = ImageDraw.Draw(im); d.rectangle([18, 18, W - 18, H - 18], fill=fo)
    for y, z, t, c in L: d.text((W // 2, y), t, font=fnt(z), fill=c, anchor='mm')
    im.save(O + n + '.png')
cartel('regla', [(130, 92, 'SUBIR', (26, 26, 26)), (290, 170, '-$1', (222, 26, 34)), (450, 76, 'POR ESCALÓN', (26, 26, 26))], 820, 560, (236, 226, 204), (70, 52, 38)); cartel('parque', [(128, 130, 'PARQUE', (244, 236, 200))], 1000, 256, (22, 96, 46), (232, 206, 130)); cartel('torres', [(110, 150, 'TORRES', (255, 206, 60))], 900, 220, (40, 58, 88), (40, 58, 88))
