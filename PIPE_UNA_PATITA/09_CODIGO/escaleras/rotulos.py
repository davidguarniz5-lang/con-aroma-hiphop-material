"""Rótulos, saldos y caras para el video completo. Solo crea lo que falta. uso: rotulos.py salida/ Montserrat.ttf saldo:n123,v600,... cara:todas cartel:todos"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O, F = sys.argv[1], sys.argv[2]
def fnt(z, p=900): f = ImageFont.truetype(F, z); f.set_variation_by_axes([p]); return f
NG, NA, RO, VE, BL = (14, 11, 12, 255), (255, 122, 26, 255), (232, 22, 32, 255), (30, 168, 50, 255), (255, 255, 255, 255)
EST = {'n': (NG, NA, NA), 'r': (RO, BL, BL), 'v': (VE, (160, 255, 140, 255), BL), 'o': (NG, (255, 190, 60, 255), (255, 206, 84, 255)), 'g': ((196, 134, 16, 255), (255, 226, 130, 255), BL)}
def saldo(q):
    p = O + f'saldo_{q}.png'
    if os.path.exists(p): return
    fo, bo, tx = EST[q[0]]; t = '$' + f'{int(q[1:]):,}'; L = len(t); W = 768 if L < 6 else 900 if L < 8 else 1240; im = Image.new('RGBA', (W, 384)); d = ImageDraw.Draw(im); d.rounded_rectangle([8, 8, W - 8, 376], 70, fill=bo); d.rounded_rectangle([34, 34, W - 34, 350], 50, fill=fo); z = 210
    while fnt(z).getlength(t) > W - 120: z -= 6
    d.text((W // 2, 190), t, font=fnt(z), fill=tx, anchor='mm'); im.save(p)
N = (22, 16, 16, 255)
def ojos(d, y=430, x=190, r=44, my=70): [d.ellipse([512 + s * x - r, y - my, 512 + s * x + r, y + my], fill=N) for s in (-1, 1)]
def cejas(d, y, dy, x0=110, x1=290, w=34): [d.line([(512 + s * x0, y + dy), (512 + s * x1, y)], fill=N, width=w) for s in (-1, 1)]
def curva(d, P, w=30):
    Q = [((1 - u) ** 2 * P[0][0] + 2 * u * (1 - u) * P[1][0] + u * u * P[2][0], (1 - u) ** 2 * P[0][1] + 2 * u * (1 - u) * P[1][1] + u * u * P[2][1]) for u in [i / 40 for i in range(41)]]; d.line(Q, fill=N, width=w, joint='curve'); [d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=N) for x, y in (Q[0], Q[-1])]
def arcos(d, y=440, x=190, r=80, abre=1): [d.arc([512 + s * x - r, y - 62, 512 + s * x + r, y + 70], *((200, 340) if abre > 0 else (20, 160)), fill=N, width=28) for s in (-1, 1)]
def boca_abierta(d, y=600, w=150, h=150, dientes=1):
    d.chord([512 - w, y - h, 512 + w, y + h], 0, 180, fill=N); d.chord([512 - w * .62, y + h * .30, 512 + w * .62, y + h * 1.15], 0, 360, fill=(214, 62, 70, 255)); d.chord([512 - w, y - h, 512 + w, y + h], 0, 180, outline=N, width=16)
    if dientes: d.rectangle([512 - w * .84, y + 6, 512 + w * .84, y + 34], fill=(255, 255, 255, 255))
def rubor(d): [d.ellipse([512 + s * 300 - 72, 560, 512 + s * 300 + 72, 650], fill=(236, 96, 92, 150)) for s in (-1, 1)]
def c_triste(d): ojos(d, 440, 180, 40, 60); cejas(d, 330, -60); curva(d, [(400, 720), (512, 630), (624, 720)])
def c_enojado(d): ojos(d, 460, 180, 40, 52); cejas(d, 330, 80, 80, 300, 40); curva(d, [(400, 710), (512, 640), (624, 710)])
def c_risa(d): arcos(d); boca_abierta(d)
def c_sonrisota(d): arcos(d); d.chord([360, 500, 664, 780], 0, 180, fill=(255, 255, 255, 255), outline=N, width=24); d.line([(362, 640), (662, 640)], fill=N, width=22); [d.line([(x, 640), (x, 760)], fill=N, width=9) for x in (440, 512, 584)]
def c_esfuerzo(d):
    for s in (-1, 1): d.line([(512 + s * 290, 370), (512 + s * 130, 450), (512 + s * 290, 520)], fill=N, width=32, joint='curve')
    rubor(d); d.ellipse([462, 620, 562, 720], outline=N, width=28)
def c_asombro(d): ojos(d, 420, 190, 46, 84); cejas(d, 270, -50, 120, 280, 28); d.ellipse([442, 580, 582, 780], fill=N); d.ellipse([474, 690, 550, 770], fill=(206, 62, 70, 255))
def c_dormido(d): [d.arc([512 + s * 190 - 84, 380, 512 + s * 190 + 84, 490], 20, 160, fill=N, width=28) for s in (-1, 1)]; curva(d, [(470, 660), (512, 690), (554, 660)], 24)
def c_picaro(d): ojos(d, 450, 180, 40, 52); cejas(d, 320, 64, 90, 290, 36); curva(d, [(370, 610), (530, 760), (680, 580)]); d.ellipse([560, 660, 640, 730], fill=(224, 70, 78, 255))
def c_orgullo(d): arcos(d, 450, abre=-1); cejas(d, 320, 0, 120, 280, 30); curva(d, [(380, 610), (512, 740), (680, 590)])
def c_serio(d): ojos(d); d.line([(420, 660), (604, 660)], fill=N, width=30)
def ab_ojos(d, abre=1):
    for s in (-1, 1): d.arc([512 + s * 190 - 80, 380, 512 + s * 190 + 80, 500], *((200, 340) if abre > 0 else (20, 160)), fill=N, width=26); d.line([(512 + s * 330, 520), (512 + s * 390, 500)], fill=(120, 70, 50, 200), width=10)
def c_abuela_triste(d): [d.ellipse([512 + s * 190 - 30, 400, 512 + s * 190 + 30, 490], fill=N) for s in (-1, 1)]; cejas(d, 300, -46, 120, 290, 28); curva(d, [(410, 700), (512, 620), (614, 700)], 28)
def c_abuela_risa(d): ab_ojos(d); boca_abierta(d, 600, 140, 140)
def c_abuela_picara(d): [d.chord([512 + s * 190 - 46, 386, 512 + s * 190 + 46, 500], 0, 180, fill=N) for s in (-1, 1)]; cejas(d, 290, 66, 90, 300, 34); curva(d, [(380, 610), (540, 750), (680, 570)], 28)
def c_abuela_viva(d): [d.ellipse([512 + s * 190 - 32, 396, 512 + s * 190 + 32, 492], fill=N) for s in (-1, 1)]; curva(d, [(390, 610), (512, 740), (634, 610)], 28)
def cara(n, f):
    p = O + 'cara_' + n + '.png'
    if os.path.exists(p): return
    im = Image.new('RGBA', (1024, 1024)); f(ImageDraw.Draw(im)); im.resize((512, 512), Image.LANCZOS).save(p)
def cartel(n, W, H, fo, bo, L, m=18, r=0, a=False):
    p = O + n + '.png'
    if os.path.exists(p): return
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0) if r else bo); d = ImageDraw.Draw(im)
    if r: d.rounded_rectangle([0, 0, W, H], r, fill=bo)
    d.rounded_rectangle([m, m, W - m, H - m], max(0, r - m), fill=fo) if m else None
    for y, z, t, c in L:
        if t == '__': d.rectangle([W * .1, y - z, W * .9, y + z], fill=c); continue
        if t == '##': d.rectangle([m + 6, y - z, W - m - 6, y + z], fill=c); continue
        while fnt(z).getlength(t) > W - 2 * m - 30: z -= 4
        d.text((W // 2, y), t, font=fnt(z), fill=c, anchor='mm')
    (im if r else im.convert('RGB')).save(p)
K, RJ, VD, HU, CR = (26, 26, 26), (222, 26, 34), (18, 130, 44), (236, 226, 204), (246, 240, 226)
def carteles():
    ne, do = (16, 15, 18), (214, 160, 48)
    cartel('t_renta', 420, 220, (240, 236, 230), RJ, [(110, 88, 'SE RENTA', RJ)], 16); cartel('t_panaderia', 1200, 190, (120, 24, 20), (120, 24, 20), [(95, 130, 'PANADERÍA', (255, 206, 60))])
    cartel('t_recamara', 700, 380, CR, (90, 62, 40), [(125, 92, 'RECÁMARA', K), (265, 130, '-$14', RJ)]); cartel('t_pornoche', 700, 420, CR, (90, 62, 40), [(150, 170, '$3', (240, 110, 24)), (315, 84, 'POR NOCHE', K)])
    for i in list(range(1, 4)) + [35, 36, 80, 81, 100]: cartel(f't_piso{i}', 760, 300, ne, do, [(150, 150, f'PISO  {i}', (255, 206, 60))], 20)
    cartel('t_piso100', 600, 300, CR, (120, 80, 50), [(150, 120, 'PISO 100', RJ)]) if 0 else None
    cartel('t_letrero100', 640, 300, CR, (110, 70, 44), [(150, 116, 'PISO 100', RJ)]); cartel('t_letrero80', 640, 300, CR, (110, 70, 44), [(150, 120, 'PISO 80', RJ)])
    cartel('t_elevador', 900, 640, ne, do, [(130, 104, 'ELEVADOR', (255, 206, 60)), (325, 210, '$5,000', BL[:3]), (520, 84, 'POR VIAJE', (255, 206, 60))], 24); cartel('t_elev_abuela', 900, 640, (22, 30, 84), do, [(120, 104, 'ELEVADOR', (255, 206, 60)), (310, 150, 'DUEÑA:', BL[:3]), (490, 128, 'LA ABUELA', BL[:3])], 24)
    cartel('t_primaria', 1500, 280, (236, 232, 222), (236, 232, 222), [(140, 190, 'PRIMARIA', (20, 120, 60))]); cartel('t_3b', 400, 220, BL[:3], (20, 110, 56), [(110, 130, '3°B', (20, 110, 56))]); cartel('t_6a', 400, 220, BL[:3], (20, 110, 56), [(110, 130, '6 A', (20, 110, 56))]); cartel('t_2c', 400, 220, BL[:3], (20, 110, 56), [(110, 130, '2°C', (20, 110, 56))])
    cartel('t_rampa', 640, 420, (22, 128, 62), (240, 240, 232), [(150, 140, 'RAMPA', BL[:3]), (300, 96, 'GRATIS', BL[:3])]); cartel('t_escalera', 760, 330, ne, do, [(165, 140, 'ESCALERA', (255, 206, 60))], 20)
    cartel('t_centro', 2200, 260, (24, 40, 100), (24, 40, 100), [(132, 190, 'CENTRO COMERCIAL', (255, 200, 50))]); cartel('t_vendido', 1500, 420, RJ, BL[:3], [(210, 260, '¡VENDIDO!', BL[:3])], 26)
    for n, t, c in (('dulces', 'DULCES', (244, 110, 30)), ('libros', 'LIBROS', (22, 130, 66)), ('helados', 'HELADOS', (240, 120, 180)), ('juguetes', 'JUGUETES', (36, 110, 226)), ('jugos', 'JUGOS', (250, 190, 30)), ('ropa', 'ROPA', (126, 50, 190))): cartel('t_' + n, 1000, 200, c, c, [(102, 140, t, BL[:3])])
    cartel('t_sube', 560, 300, (24, 150, 66), BL[:3], [(150, 130, 'SUBE ↑', BL[:3])]); cartel('t_baja', 560, 300, RJ, BL[:3], [(150, 130, 'BAJA ↓', BL[:3])])
    base = lambda r: ([(608, 128, '##', (255, 214, 40))] if r else []) + [(88, 66, 'REGLA DEL PUEBLO', K), (148, 4, '__', K), (236, 66, 'SUBES UN ESCALÓN', RJ), (352, 130, '-$1', RJ), (530, 66, 'BAJAS UN ESCALÓN', VD), (650, 130, '+$1', VD), (780, 44, '(Y YA)', K)]
    cartel('t_regla2', 760, 850, HU, (60, 46, 34), base(0)); cartel('t_regla3', 760, 850, HU, (60, 46, 34), base(1))
    p = O + 't_fuera.png'
    if not os.path.exists(p):
        im = Image.new('RGB', (900, 640), (255, 200, 20)); d = ImageDraw.Draw(im)
        for y0, y1 in ((0, 84), (556, 640)): [d.polygon([(x, y0), (x + 50, y0), (x + 50 - 84, y1), (x - 84, y1)], fill=K) for x in range(-20, 1100, 100)]
        d.text((450, 235), 'FUERA DE', font=fnt(140), fill=K, anchor='mm'); d.text((450, 400), 'SERVICIO', font=fnt(150), fill=K, anchor='mm'); im.save(p)
    cartel('t_repara', 1500, 420, (24, 40, 100), (24, 40, 100), [(130, 150, 'REPARACIÓN DE', BL[:3]), (295, 150, 'ELEVADORES', BL[:3])]); cartel('t_unica', 1500, 190, (236, 160, 30), (236, 160, 30), [(95, 104, 'LA ÚNICA DEL PUEBLO', (24, 40, 100))]); cartel('t_duena', 1500, 190, (24, 40, 100), (236, 160, 30), [(95, 120, 'DUEÑA: LA ABUELA', (255, 206, 60))])
    # calendario: base y con días marcados
    for k in range(6):
        p = O + f't_cal{k}.png'
        if os.path.exists(p): continue
        W, H = 1000, 1400; im = Image.new('RGB', (W, H), (250, 246, 236)); d = ImageDraw.Draw(im); d.rectangle([50, 50, W - 50, 590], fill=(168, 216, 240)); d.chord([90, 300, W - 90, 1000], 180, 360, fill=(110, 196, 60)); d.rectangle([50, 590, W - 50, 650], fill=(250, 246, 236)); d.rectangle([484, 260, 516, 590], fill=(150, 100, 60)); [d.line([(484, y), (516, y)], fill=(90, 56, 34), width=5) for y in range(270, 590, 20)]
        def fl(x, y, r): [d.ellipse([x + r * math.cos(a) - r * .62, y + r * math.sin(a) - r * .62, x + r * math.cos(a) + r * .62, y + r * math.sin(a) + r * .62], fill=(255, 190, 20)) for a in [i * 1.0472 for i in range(6)]]; d.ellipse([x - r * .5, y - r * .5, x + r * .5, y + r * .5], fill=(150, 80, 20))
        fl(790, 170, 36); d.rectangle([50, 630, W - 50, 760], fill=(226, 30, 36)); d.text((W // 2, 696), 'NOVIEMBRE', font=fnt(104), fill='white', anchor='mm')
        for i, (n, v) in enumerate(zip('LUN MAR MIÉ JUE VIE SÁB DOM'.split(), range(10, 17))):
            x = 118 + i * 127
            if i < k: d.rectangle([x - 58, 800, x + 58, 1120], fill=(255, 220, 60)); d.line([(x - 26, 1062), (x - 6, 1086), (x + 32, 1034)], fill=K, width=12)
            d.text((x, 840), n, font=fnt(44), fill=K, anchor='mm'); d.text((x, 950), str(v), font=fnt(92), fill=K, anchor='mm')
        x = 118 + 5 * 127; d.ellipse([x - 82, 868, x + 82, 1032], outline=RJ, width=13); fl(x, 1090, 22); d.text((x, 1180), 'PARQUE', font=fnt(64), fill=RJ, anchor='mm'); d.text((W // 2, 1300), '¡CON LA ABUELA!', font=fnt(62), fill=K, anchor='mm'); im.save(p)
    p = O + 't_mantel.png'
    if not os.path.exists(p): im = Image.new('RGB', (1024, 1024), (246, 242, 236)); d = ImageDraw.Draw(im); [d.rectangle([x * 64, y * 64, x * 64 + 63, y * 64 + 63], fill=(214, 26, 34)) for x in range(16) for y in range(16) if (x + y) % 2]; im.save(p)
    p = O + 't_alfombra.png'
    if not os.path.exists(p): im = Image.new('RGB', (1024, 1024), (176, 26, 26)); d = ImageDraw.Draw(im); [d.rectangle([a, a, 1023 - a, 1023 - a], outline=(236, 196, 110), width=w) for a, w in ((60, 34), (130, 12), (220, 40))]; d.polygon([(512, 330), (694, 512), (512, 694), (330, 512)], outline=(236, 196, 110), width=26); im.save(p)
    p = O + 't_reloj.png'
    if not os.path.exists(p):
        im = Image.new('RGB', (1024, 1024), (238, 228, 210)); d = ImageDraw.Draw(im); d.ellipse([60, 60, 964, 964], fill=K); d.ellipse([112, 112, 912, 912], fill=(248, 244, 234))
        for i in range(60): a = i * math.pi / 30; r0 = 300 if i % 15 == 0 else 325 if i % 5 == 0 else 362; d.line([(512 + r0 * math.sin(a), 512 - r0 * math.cos(a)), (512 + 380 * math.sin(a), 512 - 380 * math.cos(a))], fill=K, width=24 if i % 5 == 0 else 7)
        im.save(p)
    p = O + 't_billete.png'
    if not os.path.exists(p): im = Image.new('RGB', (512, 256), (60, 170, 80)); d = ImageDraw.Draw(im); d.rectangle([14, 14, 498, 242], outline=(200, 240, 200), width=10); d.ellipse([176, 48, 336, 208], fill=(200, 240, 200)); d.text((256, 128), '$', font=fnt(130), fill=(30, 110, 50), anchor='mm'); im.save(p)
    p = O + 't_camisa10.png'
    if not os.path.exists(p): im = Image.new('RGB', (512, 512), (206, 24, 28)); d = ImageDraw.Draw(im); d.text((256, 250), '10', font=fnt(250), fill='white', anchor='mm'); im.save(p)
for q in sys.argv[3:]:
    a, b = q.split(':')
    if a == 'saldo': [saldo(x) for x in b.split(',') if x]
    if a == 'cara': [cara(n[2:], f) for n, f in list(globals().items()) if n.startswith('c_')]
    if a == 'cartel': carteles()
