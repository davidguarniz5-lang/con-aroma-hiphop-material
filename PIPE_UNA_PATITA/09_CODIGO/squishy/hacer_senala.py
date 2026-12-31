"""Saca de la ilustración oficial 'saludo' una versión con el brazo suelto (puño y pata originales) para que Pipe pueda señalar. No redibuja la cara ni el cuerpo."""
import json, os, numpy as np, math; from scipy.ndimage import label; from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '10_PRODUCCION', 'capas') + '/'; MX = 200; K = 4
q = lambda L: [(x / 1.5 + 60, y / 1.5 + 560) for x, y in L]
b = Image.open(D + 'saludo_base.png').convert('RGBA')
def bez(p0, p1, p2, p3, n=40): return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * c + 3 * (1 - t) * t * t * d + t ** 3 * e for a, c, d, e in zip(p0, p1, p2, p3)) for t in [i / n for i in range(n + 1)]]
def mascara(P, sz): m = Image.new('L', (sz[0] * 2, sz[1] * 2)); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in P], fill=255); return m.resize(sz, Image.LANCZOS)
# --- puño y pata: recorte con el contorno original
corte = q([(-40, -20), (300, -20), (330, 95), (345, 120), (376, 134), (396, 161), (410, 196), (411, 225), (450, 229), (484, 270), (499, 330), (494, 372), (470, 436), (410, 530), (330, 622), (250, 676), (188, 700), (-40, 720)])
br = b.copy(); a = br.getchannel('A'); br.putalpha(Image.composite(a, Image.new('L', b.size), mascara(corte, b.size))); g, n = label(np.asarray(br.getchannel('A')) > 20); t = np.bincount(g.ravel()); t[0] = 0; br.putalpha(Image.composite(br.getchannel('A'), Image.new('L', b.size), Image.fromarray(((g == t.argmax()) * 255).astype('uint8')))); caja = br.getbbox(); piv = q([(338, 528)])[0]; br = br.crop(caja); br.save(D + 'senala_brazo.png')
# --- cuerpo sin el brazo: se cierra la mejilla y el hombro con los colores del dibujo
quita = q([(-60, -30), (298, -30), (330, 95), (376, 128), (398, 158), (404, 250), (440, 345), (505, 385), (420, 420), (350, 520), (322, 680), (325, 800), (340, 893), (-60, 893)])
z = Image.new('RGBA', b.size); b2 = Image.composite(z, b, mascara(quita, b.size)); FUR, VINO, INK = (253, 236, 230, 255), (122, 16, 38, 255), (8, 5, 6, 255)
S = Image.new('RGBA', (b.width * 2, b.height * 2)); d = ImageDraw.Draw(S); e = lambda L: [(x * 2, y * 2) for x, y in q(L)]; me = bez((408, 128), (378, 220), (420, 330), (505, 382)); ho = bez((498, 384), (380, 410), (322, 560), (332, 905))
d.polygon(e(me + [(560, 380), (560, 100), (430, 100)]), fill=FUR); d.polygon(e(ho + [(520, 905), (560, 640), (585, 500), (590, 440), (520, 395)]), fill=VINO)
def raya(L, w): P = e(L); d.line(P, fill=INK, width=w * 2, joint='curve'); [d.ellipse((x - w, y - w, x + w, y + w), fill=INK) for x, y in (P[0], P[-1])]
raya(me, 21); raya(ho, 22); S = S.resize(b.size, Image.LANCZOS)
# solo donde estaba el brazo (y sus costuras)
zona = mascara(q([(250, 90), (408, 128), (408, 160), (512, 372), (512, 400), (560, 470), (470, 700), (400, 850), (352, 905), (250, 905)]), b.size).filter(ImageFilter.GaussianBlur(1.2)); S.putalpha(Image.composite(S.getchannel('A'), Image.new('L', b.size), zona)); b2 = Image.alpha_composite(b2, S)
L = Image.new('RGBA', (b.width + MX, b.height)); L.paste(b2, (MX, 0)); L.save(D + 'senala_base.png')
r = json.load(open(D + 'rig.json')); s = json.loads(json.dumps(r['saludo'])); s['w'] += MX; mv = lambda p, *i: [v + MX if j in i else v for j, v in enumerate(p)]
for k in ('pom', 'bend', 'neck', 'apex', 'CL', 'CR', 'B', 'lobes'):
    if k in s: s[k] = mv(s[k], 0)
for k in ('ears', 'feet'): s[k] = [mv(p, 0, 2) for p in s.get(k, [])]
if 'tail' in s: s['tail'] = mv(s['tail'], 0, 2)
for o in s['eyes']: o['c'] = mv(o['c'], 0); o['o'] = mv(o['o'], 0)
s.pop('arm', None); hx, hy = q([(452, 640)])[0]; s['brazo'] = dict(h=[hx + MX, hy], piv=[piv[0] - caja[0], piv[1] - caja[1]], a0=-2.10); r['senala'] = s
# --- misma pose con los ojos abiertos (los ojos originales de 'ilusion', girados a la inclinación de esta cabeza)
o = json.loads(json.dumps(s)); I = r['ilusion']; C_ = [(500, 512), (1012, 614)]; ang = lambda A, B: math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])); da = ang(*C_) - ang(I['eyes'][0]['c'], I['eyes'][1]['c']); k = 1.0; o['eyes'] = []
cer = [[(122, 150), (138, 112), (180, 106), (240, 118), (288, 148), (304, 178), (292, 194), (235, 190), (180, 192), (138, 199), (120, 178)], [(602, 250), (638, 222), (690, 213), (748, 217), (790, 248), (800, 282), (784, 316), (752, 322), (712, 294), (665, 274), (622, 266)]]
A = np.asarray(L).astype(np.float32); M = np.zeros(A.shape[:2], bool)
for P in cer: M |= np.asarray(mascara([(x + 300 + MX, y + 350) for x, y in P], L.size)) > 60
from scipy.ndimage import distance_transform_edt, gaussian_filter
ix = distance_transform_edt(M | (A[..., :3].sum(2) < 420), return_indices=True)[1]; F_ = A[ix[0], ix[1]]
for q_ in range(3): F_[..., q_] = np.where(M, gaussian_filter(F_[..., q_], 9), A[..., q_])
F_[..., 3] = A[..., 3]; LA = Image.fromarray(F_.clip(0, 255).astype('uint8'))
IB = Image.open(D + 'ilusion_base.png').convert('RGBA'); LO = LA.copy()
for i, (c0, F) in enumerate(zip(C_, I['eyes'])):
    R = 170; cx, cy = F['c']; c = (c0[0] + MX, c0[1]); an = math.radians(F['a']); yy, xx = np.mgrid[-R:R, -R:R]; u, v = xx * math.cos(an) + yy * math.sin(an), -xx * math.sin(an) + yy * math.cos(an); e = np.hypot(u / (F['rx'] * 1.13), v / (F['ry'] * 1.20)); m = Image.fromarray((np.clip((1.06 - e) / .09, 0, 1) * 255).astype('uint8')); ojo = IB.crop((cx - R, cy - R, cx + R, cy + R)); ojo.putalpha(Image.composite(ojo.getchannel('A'), Image.new('L', ojo.size), m)); ojo = ojo.rotate(-da, Image.BICUBIC); p = (c[0] - R, c[1] - R); LO.alpha_composite(ojo, p)
    m2 = Image.fromarray((np.clip((1.16 - e) / .09, 0, 1) * 255).astype('uint8')).rotate(-da); pa = LA.crop((p[0], p[1], p[0] + 2 * R, p[1] + 2 * R)); pa.putalpha(Image.composite(pa.getchannel('A'), Image.new('L', pa.size), m2)); pa.save(f'{D}senala_abierto_ojo{i}.png'); o['eyes'].append(dict(c=list(c), rx=F['rx'], ry=F['ry'], a=round(F['a'] + da, 1), o=list(p)))
r['senala_abierto'] = o; json.dump(r, open(D + 'rig.json', 'w'), ensure_ascii=False)
for i in range(len(s['eyes'])): Image.open(f'{D}saludo_ojo{i}.png').save(f'{D}senala_ojo{i}.png')
[Image.open(D + 'saludo_belfos.png').save(f'{D}{n}_belfos.png') for n in ('senala', 'senala_abierto')]; LO.save(D + 'senala_abierto_base.png'); br.save(D + 'senala_abierto_brazo.png'); print(caja, s['brazo'], list(s))
