"""Montaje final del tráiler: fondo 3D + Pipe (dibujo original, nítido) con luz de contorno, resplandor de cine, partículas, transiciones y subtítulos palabra por palabra.
python montaje.py datos/ cuadros/ pipe/ fuente.ttf salida a b      -> salida_a.mp4 (sin audio)
python montaje.py ... salida n1,n2,... x                          -> fotos sueltas"""
import sys, json, subprocess, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
D, Q, PP, F, OUT, A_, B_ = sys.argv[1:8]; W, H, FPS = 1080, 1920, 30; T = json.load(open(D + 'timeline.json')); E = json.load(open(D + 'momentos.json')); CORT = [E['s2'], E['s3'], E['s4'], E['s5']]; BX, BY = 640, 1340
ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, (x - a) / (b - a)))); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VI = (1 - .19 * np.clip((((xx / W - .5) * 1.2) ** 2 + ((yy / H - .47) * 1.1) ** 2) * 2.0 - .16, 0, 1))[..., None]
def fnt(z, _c={}):
    if z not in _c: _c[z] = ImageFont.truetype(F, z)
    return _c[z]
# ---------------- subtítulos: grupos cortos, la palabra que suena se enciende
CLAVE = {'videojuego', 'roblox', 'mascotas', 'habilidades', 'poderes', 'mapas', 'mejoras', 'mecanicas', 'sorpresa', '31', 'diciembre', 'vip', 'idea', 'squishy', 'heist', 'ayuden'}
import re, unicodedata; nz = lambda w: re.sub('[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c))); GR = []
for l in T['lines']:
    g = []
    for w in l['words']:
        if w.get('br') and g: GR.append(g); g = []
        g.append(w)
    if g: GR.append(g)
for i, g in enumerate(GR): g[0]['a'] = g[0]['t'] - .06; g[0]['z'] = min(g[-1]['e'] + .45, GR[i + 1][0]['t'] - .06 if i + 1 < len(GR) else 99)
def palabra(w, z, col, _c={}):
    k = (w, z, col)
    if k not in _c: f = fnt(z); b = f.getbbox(w, stroke_width=10); im = Image.new('RGBA', (int(b[2] - b[0]) + 40, int(z * 1.5) + 40)); d = ImageDraw.Draw(im); p = (20 - b[0], 20); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).text((p[0], p[1] + 7), w, font=f, fill=(0, 0, 0, 200), stroke_width=11, stroke_fill=(0, 0, 0, 200)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(4))); d.text(p, w, font=f, fill=col, stroke_width=10, stroke_fill=(6, 10, 10)); _c[k] = im
    return _c[k]
def subt(im, t):
    g = next((g for g in GR if g[0]['a'] <= t < g[0]['z']), None)
    if not g: return
    z = 82; an = lambda z: [fnt(z).getlength(w['w']) for w in g]; esp = lambda z: z * .30; tot = lambda z: sum(an(z)) + esp(z) * (len(g) - 1)
    while tot(z) > 860: z -= 2
    u = t - g[0]['a']; en = 1 + .16 * math.exp(-u * 16) - (1 - min(1, u / .05)) * .25; x = W / 2 - tot(z) * en / 2
    for w, a in zip(g, an(z)):
        on = w['t'] - .04 <= t < w['e'] + .05; ya = t >= w['t'] - .04; col = (255, 214, 40) if on and nz(w['w']) in CLAVE else (110, 255, 170) if on else (255, 255, 255) if ya else (225, 236, 234); k = en * (1 + .10 * math.exp(-max(0, t - w['t'] + .04) * 9) * ya); q = palabra(w['w'], z, col); q2 = q.resize((max(1, int(q.width * k)), max(1, int(q.height * k))), Image.BICUBIC); im.alpha_composite(q2, (int(max(0, x + a * en / 2 - q2.width / 2)), int(1502 - q2.height / 2))); x += (a + esp(z)) * en
# ---------------- Pipe nítido con luz de contorno
LU = [((70, 255, 170), (255, 214, 110)), ((90, 255, 220), (255, 226, 130)), ((90, 250, 255), (160, 220, 255)), ((60, 255, 140), (255, 206, 80)), ((110, 255, 170), (255, 224, 110))]
def pipe(c, f, p):
    im = Image.open(f'{PP}a/{f:05d}.png').convert('RGBA'); k = p['k'] * H; x0, y0 = p['x'] * W, p['y'] * H; pad = 40; w, h = im.width * k, im.height * k; X0, Y0 = int(x0 - BX * k) - pad, int(y0 - BY * k) - pad; WW, HH = int(w) + 2 * pad + 2, int(h) + 2 * pad + 2; dx, dy = x0 - BX * k - X0, y0 - BY * k - Y0; q = im.convert('RGBa').transform((WW, HH), Image.AFFINE, (1 / k, 0, -dx / k, 0, 1 / k, -dy / k), Image.BICUBIC) if k > .55 else im.convert('RGBa').resize((max(1, round(w)), max(1, round(h))), Image.LANCZOS).transform((WW, HH), Image.AFFINE, (1, 0, -round(dx), 0, 1, -round(dy)))
    A = np.asarray(q, np.float32) / 255; a = A[..., 3]; rgb = A[..., :3]; r = max(2, 13 * k / .9); b = gaussian_filter(a, r); sh = lambda ox: np.roll(b, int(ox), 1); iz, de = LU[p['e']]; bi = np.clip(a * (1 - sh(r * 1.1)) * 1.7 - .25, 0, 1)[..., None]; bd = np.clip(a * (1 - sh(-r * 1.1)) * 1.7 - .25, 0, 1)[..., None]; gr = (np.linspace(1.045, .93, HH)[:, None, None]).astype(np.float32); rgb = np.clip(rgb * gr, 0, 1)
    rgb = rgb + (np.array(iz) / 255 - rgb * .3) * bi * .62 + (np.array(de) / 255 - rgb * .3) * bd * .62; ha = np.clip(gaussian_filter(a, r * 2.2) * .34, 0, 1)[..., None] * (1 - a[..., None])
    x1, y1, x2, y2 = max(0, X0), max(0, Y0), min(W, X0 + WW), min(H, Y0 + HH)
    if x2 <= x1 or y2 <= y1: return
    s = np.s_[y1 - Y0:y2 - Y0, x1 - X0:x2 - X0]; z = c[y1:y2, x1:x2]; z += ha[s] * np.array([.75, 1, .9]) * .30; z *= 1 - a[s][..., None]; z += np.clip(rgb[s], 0, 1.4) * (a[s][..., None] > 0)
# ---------------- chispas delante de Pipe
R = np.random.default_rng(8); CH = [(R.uniform(0, 1), R.uniform(0, 1), R.uniform(.02, .07), R.uniform(3, 11), R.uniform(0, 6.3), i % 3) for i in range(34)]; RAF = [(E['cae'], .5, .72, 60, 1), (E['ayuden'], .5, .22, 40, 1), (E['roblox'] + .1, .5, .16, 36, 0), (E['idea'] + .1, .5, .2, 50, 1), (E['sorpresa'], .34, .385, 90, 1), (E['vip'], .5, .19, 90, 1), (E['nos'] - .05, .5, .22, 80, 1), (E['finh5'] + .55, .30, .45, 26, 0)]
RAF += [(E[k], x, y, 22, 2) for k, x, y in (('mascotas', .15, .485), ('habilidades', .185, .29), ('poderes', .385, .18), ('mapas', .62, .18), ('mejoras', .808, .30), ('mecanicas', .872, .455))]; COL = [np.array(c) / 255 for c in ((120, 255, 190), (255, 216, 100), (210, 255, 250))]
def sello(r, _c={}):
    r = max(2, int(r))
    if r not in _c: g = np.mgrid[-4 * r:4 * r + 1, -4 * r:4 * r + 1] / r; d = np.hypot(*g); _c[r] = (np.exp(-d * d * 1.8) + .35 * np.exp(-np.abs(g[0]) * 5) * np.exp(-np.abs(g[1]) * .9) + .35 * np.exp(-np.abs(g[1]) * 5) * np.exp(-np.abs(g[0]) * .9)).astype(np.float32)[..., None]
    return _c[r]
def punto(c, x, y, r, col, v):
    s = sello(r); n = s.shape[0] // 2; x, y = int(x), int(y); x1, y1, x2, y2 = max(0, x - n), max(0, y - n), min(W, x + n + 1), min(H, y + n + 1)
    if x2 > x1 and y2 > y1: c[y1:y2, x1:x2] += s[y1 - y + n:y2 - y + n, x1 - x + n:x2 - x + n] * col * v
def chispas(c, t):
    for x, y, v, r, q, k in CH: punto(c, (x + .04 * math.sin(t * .8 + q)) * W, ((y - v * t) % 1) * H, r, COL[k], .16 + .16 * math.sin(t * 3 + q))
    for j, (t0, x, y, n, k) in enumerate(RAF):
        u = t - t0
        if 0 <= u < .9:
            g = np.random.default_rng(50 + j)
            for i in range(n): a = g.uniform(0, 6.283); d = g.uniform(120, 560) * (1 - math.exp(-4.5 * u)); punto(c, x * W + math.cos(a) * d, y * H + math.sin(a) * d * .8 + 330 * u * u, g.uniform(3, 9) * (1 - u / .9) + 1.5, COL[(k + (i % 4 == 0)) % 3], .95 * (1 - u / .9))
def rad(A, k, n=7):
    """zoom con barrido radial (transición)"""
    im = Image.fromarray((np.clip(A, 0, 1) * 255).astype('uint8')).resize((W // 2, H // 2), Image.BILINEAR); o = np.zeros((H // 2, W // 2, 3), np.float32)
    for i in range(n): z = 1 + k * i / (n - 1); w, h = W / 2 / z, H / 2 / z; o += np.asarray(im.transform((W // 2, H // 2), Image.EXTENT, ((W / 2 - w) / 2, (H / 2 - h) * .45, (W / 2 - w) / 2 + w, (H / 2 - h) * .45 + h), Image.BILINEAR), np.float32)
    return np.asarray(Image.fromarray((o / n).astype('uint8')).resize((W, H), Image.BICUBIC), np.float32) / 255
def cuadro(f):
    t = f / FPS; p = json.load(open(f'{Q}{f:05d}.json')); im = Image.open(f'{Q}{f:05d}.png').convert('RGB')
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.8, 70, 1))
    c = np.asarray(im, np.float32) / 255; c = c.copy()
    if p['x'] < 1.6: pipe(c, f, p)
    chispas(c, t); s = np.asarray(Image.fromarray((np.clip(c, 0, 1) * 255).astype('uint8')).resize((W // 4, H // 4), Image.BILINEAR), np.float32) / 255; lu = s.max(2, keepdims=True); br = s * np.clip((lu - .74) / .26, 0, 1) ** 1.5; bl = .30 * gaussian_filter(br, (3, 3, 0)) + .34 * gaussian_filter(br, (11, 11, 0)) + .30 * gaussian_filter(br, (30, 30, 0)); bl = np.asarray(Image.fromarray((np.clip(bl, 0, 1) * 255).astype('uint8')).resize((W, H), Image.BICUBIC), np.float32) / 255; c = 1 - (1 - np.clip(c, 0, 1)) * (1 - np.clip(bl * .62, 0, 1)); g = c.mean(2, keepdims=True); c = g + (c - g) * 1.10; c = c * VI
    fl = 0
    for a in CORT:
        u = t - a
        if -.14 <= u < 0: k = (u + .14) / .14; c = rad(c, .05 + .42 * k * k); fl = max(fl, .55 * k ** 3)
        elif 0 <= u < .26: k = 1 - u / .26; c = rad(c, .02 + .26 * k * k) if k > .12 else c; fl = max(fl, .75 * k ** 2.2)
    for a, v in ((E['cae'], .22), (E['sorpresa'], .45), (E['vip'], .35), (E['nos'] - .02, .30)):
        if 0 <= t - a < .2: fl = max(fl, v * (1 - (t - a) / .2) ** 2)
    if fl: c = c + (np.array([.86, 1, .90]) - c) * fl
    if t < .5: c = c * ss(.03, .34, t)
    if t > 44.55: q = ss(44.55, 45.0, t); c = c * (1 - .0 * q); x = (t - 44.45) / .5; b = np.exp(-(((xx / W + yy / H * .35) - 1.7 * x + .1) / .10) ** 2)[..., None]; c = c + b * np.array([.8, 1, .85]) * .45
    o = Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA'); subt(o, t); return o.convert('RGB')
if __name__ == '__main__':
    if B_ == 'x':
        for n in A_.split(','): cuadro(int(n)).save(f'{OUT}_{int(n):05d}.jpg', quality=93)
    else:
        a, b = int(A_), int(B_); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', f'{OUT}_{a:05d}.mp4'], stdin=subprocess.PIPE)
        for n in range(a, b): ff.stdin.write(cuadro(n).tobytes())
        ff.stdin.close(); ff.wait(); print('tramo', a, b, flush=True)
