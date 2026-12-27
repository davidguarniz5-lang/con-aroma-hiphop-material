"""Une los cuadros del video completo: subtítulos palabra por palabra, títulos de los días, +1/-1 que flotan, destellos de Don Torres, brillo de los letreros y acabado de cine.
montaje_total.py cuadros/ subs.json tiempos.json fuente.ttf salida a b        -> tramo salida_a.mp4 (sin audio)
montaje_total.py ... salida n1,n2,... x                                       -> fotos sueltas para revisar"""
import sys, json, subprocess, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from cortes import INI, FIN
Q, SUB, TF, F, OUT, A_, B_ = sys.argv[1:8]; W, H, FPS = 1080, 1920, 30; SU = json.load(open(SUB)); T = json.load(open(TF)); TOM = sorted((INI[k], FIN[k], k) for k in INI); LEE = {}
ROJO, VERDE, BLA, ORO = (255, 48, 48), (58, 226, 84), (255, 255, 255), (255, 200, 60)
def dat(n):
    if n not in LEE: d = json.load(open(f'{Q}{n:05d}.json')); LEE[n] = {k: (v if isinstance(v, dict) else dict(c=v)) for k, v in d.items()}
    return LEE[n]
def fnt(z, _c={}):
    if z not in _c: _c[z] = ImageFont.truetype(F, z); _c[z].set_variation_by_axes([900])
    return _c[z]
def texto(t, z, col, bo=9, k=1.0, a=1.0, fijo=False):
    """fijo: todas las palabras comparten la misma línea de base"""
    f = fnt(z); b = f.getbbox(t, stroke_width=bo); q = f.getbbox('Álpg', stroke_width=bo); b = (b[0], q[1], b[2], q[3]) if fijo else b; im = Image.new('RGBA', (int(b[2] - b[0] + 40), int(b[3] - b[1] + 48))); d = ImageDraw.Draw(im); p = (20 - b[0], 16 - b[1]); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).text((p[0], p[1] + 9), t, font=f, fill=(0, 0, 0, 150), stroke_width=bo, stroke_fill=(0, 0, 0, 150)); im = Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)), im); ImageDraw.Draw(im).text(p, t, font=f, fill=col + (255,), stroke_width=bo, stroke_fill=(8, 8, 10, 255))
    if abs(k - 1) > .004: im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BICUBIC)
    if a < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    return im
def pon(c, im, x, y): c.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)
def cinta(t, fondo, borde, col=BLA, z=104, bo=9):
    f = fnt(z); b = f.getbbox(t); w, h = int(b[2] - b[0] + 104), int(b[3] - b[1] + 74); im = Image.new('RGBA', (w + 60, h + 60)); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).rounded_rectangle((30, 40, 30 + w, 40 + h), 34, fill=(0, 0, 0, 150)); im = Image.alpha_composite(im, s.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(im); d.rounded_rectangle((30, 30, 30 + w, 30 + h), 34, fill=fondo + (255,), outline=borde + (255,), width=bo); d.text((30 + 52 - b[0], 30 + 37 - b[1]), t, font=f, fill=col + (255,)); return im
def entra(im, u, v):
    """u: cuadros desde que entra; v: cuadros que faltan para irse"""
    k = 1 + .30 * np.exp(-u * .75) if u < 9 else 1; a = min(1, (u + 1) / 3, max(0, v) / 7); de = max(0, 7 - 2.2 * u) if u < 4 else 0
    if k > 1.004: im = im.resize((int(im.width * k), int(im.height * k)), Image.BICUBIC)
    if de: im = im.filter(ImageFilter.GaussianBlur(de))
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda q: int(q * a)))
    return im
# ---- lo que pasa en cada cuadro (medido en el original)
TIT = [(1478, 1514, 'LUNES'), (1625, 1660, 'MARTES'), (1786, 1822, 'MIÉRCOLES'), (1970, 2006, 'JUEVES'), (2545, 2580, 'VIERNES'), (2770, 2805, 'SÁBADO'), (3777, 3813, 'ESA NOCHE'), (3878, 3912, '7:00 AM'), (3997, 4032, 'UNA SEMANA DESPUÉS')]
POP = [(f, q, t) for q, t, L in (('nar', '+1', (596, 610)), ('nar', '-1', (659, 671, 683)), ('to', '+1', (909, 921, 3894, 3911, 3936, 3944, 3952, 3960, 4377, 4398, 4418, 4438, 4458)), ('to', '+2,000', (980,)), ('av', '+40', (1537,)), ('av', '-1', (1556, 1562, 1565, 1568, 1571, 1574)), ('av', '-40', (1593,)), ('av', '±0', (1614,)), ('av', '+12', (1648,)), ('av', '-4', (1703, 1718, 1730, 1734, 1739, 1743)), ('av', '+1', (2261, 2268, 2283, 2303, 2324, 2344, 2364, 2508, 2526)), ('av', '+600', (2411,)), ('ab', '+1', (2616, 2637)), ('ab', '-1', (2785, 2805, 2825)), ('ab', '-2,000,000', (3589,)), ('to', '-1', (3788, 3800, 3824, 3831, 3837, 3973, 3981, 3988)), ('to', '$100', (4203,)), ('to', '-100', (4221,))) for f in L]
TAM = {'+2,000': 190, '+600': 205, '+40': 200, '-40': 150, '±0': 140, '+12': 150, '-2,000,000': 88, '$100': 185, '-100': 165}
CHI = [(1537, 'av'), (2411, 'av'), (2738, 'ab'), (2904, 'ab'), (980, 'to'), (3589, 'ob')]
num = lambda v: int(re.sub(r'\D', '', v))
def toma(n): return next(q for q in TOM if q[0] <= n < q[1])
def cambios(a, b):
    """en la fila de la escalera eléctrica cada quien suma su propio +1"""
    R = []
    for n in range(a + 1, b):
        p, q = dat(n - 1), dat(n)
        for k in q:
            if k in p and 'v' in q[k] and 'v' in p[k] and num(q[k]['v']) == num(p[k]['v']) + 1: R.append((n, k, '+1'))
    return R
def quien(f, q, t):
    """el personaje cuyo letrero cambia en ese cuadro; si no, el previsto"""
    if t[0] in '+-' and f - 2 >= toma(f)[0]:
        for g in (f, f + 1, f - 1):
            if g >= toma(f)[1] or g - 1 < toma(f)[0]: continue
            a, b = dat(g - 1), dat(g); L = [k for k in b if k in a and 'v' in a[k] and 'v' in b[k] and num(a[k]['v']) != num(b[k]['v']) and -.1 < b[k]['c'][0] < 1.1]
            if q not in L and len(L) == 1: return L[0]
    return q
yy, xx = np.mgrid[0:H, 0:W]; r2 = ((xx / W - .5) * 1.25) ** 2 + ((yy / H - .5) * 1.12) ** 2; VI = (1 - .26 * np.clip(r2 * 2.1 - .18, 0, 1))[..., None].astype(np.float32); VF = (1 - .55 * np.clip(r2 * 2.3 - .12, 0, 1))[..., None].astype(np.float32); K4 = 4; w4, h4 = W // K4, H // K4
def halo(L, s, f, col):
    """el letrero se enciende: pantalla, halo cercano y luz que se riega"""
    if f < .02: return
    x0, y0, x1, y1 = s[0] * w4, s[1] * h4, s[2] * w4, s[3] * h4
    if x1 - x0 < 2 or x0 > w4 or x1 < 0: return
    e = min(1.6, (x1 - x0) / 44); m = Image.new('L', (w4, h4)); ImageDraw.Draw(m).rounded_rectangle((x0, y0, x1, y1), 4, fill=255); q = lambda g: np.asarray(m.filter(ImageFilter.GaussianBlur(g * e)), np.float32) / 255; L += (q(2.5) * .50 + q(11) * .50 + q(30) * .50)[..., None] * f * np.array(col, np.float32)
def estrella(d, x, y, s, c, g=.11, rot=0):
    P = []
    for i in range(8): r = s if i % 2 == 0 else s * g * 1.4; r = r * (1 if i % 4 == 0 else (.62 if i % 2 == 0 else 1)); a = rot - np.pi / 2 + i * np.pi / 4; P.append((x + r * np.cos(a), y + r * np.sin(a)))
    d.polygon(P, fill=c)
def destellos(d, n, p, t):
    """brillos dorados que titilan alrededor de Don Torres"""
    c, s = p['c'], p.get('s'); e = abs(s[2] - s[0]) * W if s else 2200 / max(3, c[2]); e = min(300, max(40, e)); x0, y0 = c[0] * W / 2, c[1] * H / 2 + e * .55
    for i in range(7):
        T_ = .62 + .07 * (i % 4); u = (t + i * .377) / T_; j = int(u); u -= j; R = np.random.default_rng(1000 * i + j); a = R.uniform(0, 6.283); q = R.uniform(.35, 1.0); x = x0 + np.cos(a) * q * e * .78; y = y0 + np.sin(a) * q * e * 1.25; z = np.sin(np.pi * u) ** 1.4 * R.uniform(.13, .34) * e; estrella(d, x, y, z, (255, int(R.uniform(176, 222)), int(R.uniform(70, 120))), rot=.12 * np.sin(t * 3 + i))
def lluvia(d, s, u, sem=5):
    """chispitas de oro que saltan del letrero"""
    R = np.random.default_rng(sem); e = min(1.5, max(.45, (s[2] - s[0]) * W / 185)); cx, cy = (s[0] + s[2]) / 2 * W, (s[1] + s[3]) / 2 * H; v = max(0, 1 - u / .6)
    for i in range(26): a = R.uniform(0, 6.283); q = R.uniform(150, 340) * (1 - np.exp(-6 * u)) * e; estrella(d, (cx + np.cos(a) * (q + 60 * e)) / 2, (cy + np.sin(a) * (q * .6 + 25) + 260 * u * u) / 2, R.uniform(8, 19) * v * e * (.7 + .3 * np.sin(40 * u + i)), (255, int(R.uniform(170, 225)), 70), .16)
def tapa(k, _c={}):
    """si un letrero importante cae donde va la palabra, la palabra baja un poco"""
    if k not in _c:
        a, b, _ = next(q for q in TOM if q[2] == k); m = 0
        for n in range(a, b, 3):
            for p in dat(n).values():
                s = p.get('s'); m += bool(s and s[2] - s[0] > .10 and s[1] < .728 and s[3] > .668 and s[0] < .75 and s[2] > .25)
        _c[k] = .775 if m > 2 else .70
    return _c[k]
per = T['paso'] if 'paso' in T else (T['C'] - T['B']) / 4.1; E0 = T.get('resta', T['B'] + .62 * per); VIE = [(E0 + j * per, 'em', '-1') for j in range(3)] + [(T['menos'], 'av', '-1'), (T['mas'], 'av', '+1')]
def cuadro(n):
    t = n / FPS; a, b, k = toma(n); im = Image.open(f'{Q}{n:05d}.png').convert('RGB'); pr = dat(n)
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    L = np.asarray(im.resize((w4, h4), Image.BILINEAR), np.float32); L = np.asarray(Image.fromarray((np.clip(L - 205, 0, 50) * 1.5).astype('uint8')).filter(ImageFilter.GaussianBlur(9)), np.float32) * .75
    if k == 2: x, y = pr['ab']['c'][:2]; halo(L, (x - .223, y + .132, x - .013, y + .194), .42 + .22 * np.cos((t - T['C']) * 9), (255, 122, 18))
    if k == 4: v = min(1, max(0, (t - T['brilla'] + .08) / .5)); x, y, z = pr['av']['c']; halo(L, (x - 1.7 / z, y + 2.57 / z, x + 1.7 / z, y + 3.49 / z), v * v * (3 - 2 * v) * (.92 + .10 * np.sin(t * 20)), (255, 122, 18))
    if k == 6 and t >= T.get('clinc', 1e9): x, y = pr['av']['c'][:2]; halo(L, (x - .106, y + .147, x + .078, y + .197), 1.15 * np.exp(-3.2 * (t - T['clinc'])), (255, 190, 40))
    if n >= 292:
        for q, p in pr.items():
            s = p.get('s')
            if not s or s[2] - s[0] < .05: continue
            j = n
            while j > a and n - j < 12 and dat(j - 1).get(q, {}).get('v') == p['v']: j -= 1
            u = (n - j) / FPS if j > a else 9; c0 = p['v'][0]; pu = np.exp(-6 * u); f, c = {'g': (.34 + .7 * pu, (255, 176, 40)), 'o': (.30 + .5 * pu, (255, 122, 18)), 'v': (.16 + .5 * pu, (70, 230, 90)), 'r': (.14 + .5 * pu, (255, 50, 40))}.get(c0, (0, BLA)); halo(L, s, f, c)
    es = Image.new('RGB', (W // 2, H // 2)); d = ImageDraw.Draw(es); hay = 0
    if 'to' in pr and -.15 < pr['to']['c'][0] < 1.15: destellos(d, n, pr['to'], t); hay = 1
    for f, q in CHI:
        if 0 <= n - f < 18 and a <= f < b and 's' in pr.get(q, {}): lluvia(d, pr[q]['s'], (n - f) / FPS, f); hay = 1
    if k == 6 and 0 <= t - T.get('clinc', 1e9) < .5: x, y = pr['av']['c'][:2]; lluvia(d, (x - .11, y + .150, x + .06, y + .200), t - T['clinc']); hay = 1
    X = np.asarray(im, np.float32); up = lambda q: np.asarray(Image.fromarray(q.clip(0, 255).astype('uint8')).resize((W, H), Image.BICUBIC), np.float32); X = 255 - (255 - X) * (255 - up(L)) / 255
    if hay: X = 255 - (255 - X) * (255 - np.minimum(255, up(np.asarray(es.filter(ImageFilter.GaussianBlur(9)), np.float32) * 2.2) + up(np.asarray(es, np.float32)))) / 255
    if k in (29, 30): g = X @ np.array([.30, .59, .11], np.float32); X = (X * .22 + g[..., None] * .78 * np.array([1.04, .99, .90], np.float32)) * .92 + 14; X = X * VF
    else: X = X * VI
    im = Image.fromarray(X.clip(0, 255).astype('uint8'))
    EV = [(f, quien(f, q, s), s) for f, q, s in POP if a <= f < b and 0 <= n - f < 26] + [(int(np.ceil(t0 * FPS)), q, s) for t0, q, s in VIE if a <= t0 * FPS + 1e-3 < b and 0 <= t - t0 < .85] + ([e for e in cambios(a, min(b, n + 1)) if 0 <= n - e[0] < 26] if k == 86 else [])
    TOPE = {}
    for f, q, s in sorted(EV, reverse=True):      # del más nuevo al más viejo: los viejos quedan arriba sin encimarse
        if q not in pr: continue
        u = max(0, (n - f) / FPS) / (.85 if len(s) < 4 else 1.1); p = pr[q]; X_, Y_ = p['c'][:2]; sw = abs(p['s'][2] - p['s'][0]) * W if 's' in p else 185; e = min(1.15, max(.50, sw / 185)) if n >= 292 else 1; g = len(s) > 2
        if u >= 1: continue
        z = 1 + .45 * np.exp(-9 * u) * np.cos(16 * u) if u > 0 else .4; col = VERDE if s[0] in '+$' else ROJO; an = (190 if q == 'em' else 235) * e; tam = TAM.get(s, 128) * (e if not g else min(1, e * 1.15)); tx = texto(s, int(tam / 4) * 4, col, 11, z, min(1, (1 - u) * 3.2)); lx = X_ * W + (an if s[0] in '+±$' else -an) * (.62 if g else 1); lx = min(W - tx.width / 2 - 6, max(tx.width / 2 + 6, lx)); ly = max(170, Y_ * H - 10 - 170 * e * (1 - (1 - u) ** 2) + (0 if not g else -30 - 150 * e * (q == "to"))); ly = min(ly, TOPE.get(q, 1e9) - 104 * e) if n >= 292 else ly; TOPE[q] = ly; pon(im, tx, lx, ly)
    for f, g, s in TIT:
        if f - 3 <= n < g + 7: pon(im, entra(cinta(s, (15, 14, 17), (255, 112, 30), z=104 if len(s) < 12 else 76), n - f + 3, g + 7 - n), W / 2, H * .152)
    if n >= 4396: pon(im, entra(cinta('FALTAN $900', (214, 22, 32), (255, 86, 78), z=96, bo=5), n - 4396, 99), W / 2, H * .140)
    c = [w for w in SU if w['i'] <= n]
    if c and n < c[-1]['f'] + 8:
        w = c[-1]; u = (n - w['i']) / FPS; pon(im, texto(w['w'], 84, ROJO if w['r'] else BLA, 9, 1 + .22 * np.exp(-u * 26), fijo=True), W / 2, H * (.74 if k == 4 else .70 if n < 292 else tapa(k)))
    return im
if ',' in A_ or B_ == 'x':
    for n in map(int, A_.split(',')): cuadro(n).save(f'{OUT}_{n:05d}.jpg', quality=90)
else:
    a, b = int(A_), int(B_); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-maxrate', '16M', '-bufsize', '32M', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '2', f'{OUT}_{a:05d}.mp4'], stdin=subprocess.PIPE)
    for n in range(a, b): ff.stdin.write(cuadro(n).tobytes()); [LEE.pop(q) for q in list(LEE) if q < n - 400]
    ff.stdin.close(); ff.wait(); print('listo', OUT, a, b)
