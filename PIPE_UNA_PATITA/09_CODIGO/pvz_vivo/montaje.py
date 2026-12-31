"""Montaje de «Plantas contra Zombis, si tuviera sentido»: las imágenes originales, en capas con profundidad, dentro de un marco 3D,
con luz nueva, y Pipe (dibujo 2D original) adelante. Un solo sistema visual de principio a fin.
python montaje.py datos/ material/ pipe/ fuente.ttf salida a b   -> salida_a.mp4 (sin audio)      ... salida n1,n2 x -> fotos"""
import sys, os, json, math, subprocess, re, unicodedata, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter; from vivo import *
D, MA, PP, F, OUT, A_, B_ = sys.argv[1:8]; W, H, FPS = 1080, 1920, 30; T = json.load(open(D + 'timeline.json')); E = json.load(open(D + 'momentos.json')); PL = E['planos']; BX, BY = 640, 1340
cl = lambda x, a=0., b=1.: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(cl((x - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k; eo = lambda k: 1 - (1 - cl(k)) ** 3; ei = lambda k: cl(k) ** 3; S, C = math.sin, math.cos; az = lambda *k: (lambda v: v - math.floor(v))(S(sum(q * m for q, m in zip(k, (12.9898, 78.233, 37.719, 91.7))) + .5) * 43758.5453); hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], f32)
nz = lambda w: re.sub('[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c)))
IU, IV = .458, .458 * 16 / 9; DC = 2.5; YC = .468   # ventana visible (en anchos de la imagen), distancia de cámara y centro
# ------------------------------------------------------------ la imagen original de cada instante
def fuente(p, t):
    q = p['src']; i = max(j for j in range(len(q)) if q[j][0] <= t + 1e-6) if t >= q[0][0] else 0; i = min(i, len(q) - 2); k = cl((t - q[i][0]) / max(1e-3, q[i + 1][0] - q[i][0])); f = lerp(q[i][1], q[i + 1][1], k) * 60; f = int(round(f / p.get('paso', 2))) * p.get('paso', 2); return max(p['f0'], min(p['f1'], f))
def leer(f):
    im = cv2.imread(f'{MA}c/{f:05d}.jpg')
    if im is None: f = min((g for g in range(f - 40, f + 41) if os.path.exists(f'{MA}c/{g:05d}.jpg')), key=lambda g: abs(g - f)); im = cv2.imread(f'{MA}c/{f:05d}.jpg')
    return im[..., ::-1].astype(f32) / 255, np.load(f'{MA}z/{f:05d}.npy').astype(f32)
_z = {}
def zmed(f, p, z):
    """promedia la profundidad con los cuadros vecinos: el volumen no tiembla"""
    L = [z]; s = p.get('paso', 2)
    for d in (-2 * s, -s, s, 2 * s):
        g = f + d; q = f'{MA}z/{g:05d}.npy'
        if p['f0'] <= g <= p['f1'] and os.path.exists(q):
            if g not in _z: _z[g] = np.load(q).astype(f32); [_z.pop(k) for k in list(_z)[:-10]]
            L.append(_z[g])
    m = np.median(z); return sum(q + (m - np.median(q)) for q in L) / len(L)
CO = {}
def constantes(p, t_=None):
    """una sola escala de profundidad y un solo suelo por toma, para que nada tiemble"""
    if p['id'] not in CO:
        fs = sorted({fuente(p, lerp(p['t0'], p['t1'], k)) for k in (.05, .3, .55, .8, .97)} if not os.environ.get('RAPIDO') else {fuente(p, t_)}); L = []
        for f in fs: z = leer(f)[1]; L.append((suelo(z), np.percentile(z, 99.5) - np.percentile(z, .5)))
        CO[p['id']] = (np.median([a for a, _ in L], 0), float(np.median([b for _, b in L])))
    return CO[p['id']]
_c = {}; _po = {}
def recorte(im, x0, y0, x1, y1, cie=0):
    """recorta un elemento original (logo, letras, lanzaguisantes) siguiendo su contorno negro"""
    q = im[y0:y1, x0:x1]; r, g, b = q[..., 0], q[..., 1], q[..., 2]; f = ((g > .42) & (b > .40) & (r < g * .80) & (np.abs(g - b) < .24)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(f, connectivity=4); bo = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1]); bo.discard(0); a = 1 - np.isin(lab, list(bo)).astype(f32); k = 0
    if cie: k = 41; a = cv2.copyMakeBorder(a, k, k, k, k, cv2.BORDER_CONSTANT); a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (k, k))); m = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8); u = (a > .5).astype(np.uint8); cv2.floodFill(u, m, (0, 0), 2); a = (u != 2).astype(f32)[k:-k, k:-k]; a = cv2.erode(a, np.ones((3, 3)))
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8)); a *= np.isin(lab, [i for i in range(1, n) if st[i][4] > 500 and (st[i][1] + st[i][3] < a.shape[0] - 1 or st[i][4] > 60000)]); return q, ga(a, 1.0), (x0, y0)
def portada(t):
    """primera toma: los mismos elementos del original (fondo, logo, lanzaguisantes, letras), cada uno en su capa"""
    if not _po:
        px = lambda *k: [int(v * m) for v, m in zip(k, (W0, H0, W0, H0))]; _po['f'] = leer(0)[0]; _po['logo'] = recorte(leer(5)[0], *px(.0, .285, 1, .533)); [_po.__setitem__(k, recorte(leer(f)[0], *px(.02, .32, .98, .462))) for k, f in (('si', 90), ('tuviera', 102), ('sentido', 138))]; _po['p'] = {f: recorte(leer(f)[0], *px(.28, .01, .76, .285), 1) for f in range(40, 128, 4)}
    P = _po['f'].copy(); a = np.zeros((H0, W0), f32); hz = np.zeros((HM, WM), f32); fs = sorted(_po['p']); i = int(t * 15) % (2 * len(fs) - 2); i = i if i < len(fs) else 2 * len(fs) - 2 - i; el = [(_po['p'][fs[i]], brinca(t + .05, .3) if t < .6 else 1, .24)] + [(_po[k], brinca(t - E[k][0] + (.08 if k == 'logo' else 0), .26, .12), .30) for k in ('logo', 'si', 'tuviera', 'sentido') if E[k][0] <= t < E[k][1]]
    for (q, m, (x0, y0)), k, h in el:
        if k < .03: continue
        k *= .89 if h > .27 else .96; hh, ww = m.shape; cx, cy = x0 + ww / 2, y0 + hh / 2; M = np.array([[k, 0, cx - ww / 2 * k], [0, k, cy - hh / 2 * k]], f32); w = lambda z, b: cv2.warpAffine(z, M, (W0, H0), flags=cv2.INTER_LINEAR, borderMode=b); A = w(m, cv2.BORDER_CONSTANT); C_ = w(q, cv2.BORDER_REPLICATE); P = P * (1 - A[..., None]) + C_ * A[..., None]; a = np.maximum(a, A); hz = np.maximum(hz, tam(A, WM, HM) * h)
    return P, a, hz, _po['f']
def capas(p, t):
    f = fuente(p, t) if p['id'] != 's1' else -1 - int(t * FPS); k = (p['id'], f); re = p.get('modo') == 'relieve'
    if k in _c: return _c[k]
    if f < 0: im, a, hz, fo = portada(t); am = tam(a, WM, HM, cv2.INTER_AREA); c, e = np.zeros(7, f32), 1.
    else: im, z = leer(f); c, e = constantes(p, t); c = c.copy(); d = suelo(z); c[0] += np.clip(np.median((BS @ d - BS @ c)), -.35 * e, .35 * e); z0, z = z, zmed(f, p, z); a, hz, am = (None if re else fino(im, z, c, e, .06, z0)) or separa(im, z, c, e, p.get('um', .07)); fo = im if re else limpia(im, a)
    if p.get('muro'):  # pared morada y azul: solo tiene volumen lo que NO es de ese color (tierra, casco, pico)
        q = (ga(im[..., 1], 1.5) > .62 * ga(im[..., 2], 1.5)) & (im.max(2) > .12); q = cv2.morphologyEx(q.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); q = ga(cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((9, 9), np.uint8)).astype(f32), 4); a = np.maximum(a, .9) * q; am = tam(a, WM, HM, cv2.INTER_AREA); hz = np.maximum(hz, .10) * (am > .02)
    if 0 <= f <= p.get('liso', -1): a, hz, am, fo = a * 0, hz * 0, am * 0, im  # fondo solo, sin personaje: plano
    P, B, X = ilumina(im, a, hz, am, fo, p['tipo'], bor=.22 if re else 1.); hz = np.minimum(hz, .75)
    ero = cv2.erode(am, np.ones((9, 9))) + am * 1e-3; w1, w2 = ga(ero, 7), ga(ero, 26); h1, h2 = ga(hz * ero, 7) / (w1 + 1e-5), ga(hz * ero, 26) / (w2 + 1e-5); k1 = np.clip(w1 * 14, 0, 1); hh = (h1 * k1 + h2 * (1 - k1)) * np.clip(w2 * 60, 0, 1); me = tam(im, 24, 43, cv2.INTER_AREA); acc = me.reshape(-1, 3); acc = acc[np.argsort(-(acc.max(1) - acc.min(1)) * acc.max(1))[:260]].mean(0); acc = acc / max(acc.max(), .2)
    n, lab, st, _ = cv2.connectedComponentsWithStats((tam(am, WM // 4, HM // 4, cv2.INTER_AREA) > .5).astype(np.uint8)); toca = np.zeros(n, f32); [toca.__setitem__(i, 1.) for i in range(1, n) if st[i][0] <= 1 or st[i][1] <= 1 or st[i][0] + st[i][2] >= WM // 4 - 1 or st[i][1] + st[i][3] >= HM // 4 - 1]; lib = 1 - cv2.dilate(toca[lab], np.ones((3, 3)))
    hb = None
    if re: a = ga(a, 5); B = B * (1 - a[..., None]) + P * a[..., None]; hb = ga((hh * ga(am, 3)).astype(f32), 5) * p.get('hr', .42); a = np.zeros_like(a)
    _c.clear(); _c[k] = dict(hb=hb, P=P, B=B, Bf=ga(B, 6), a=a, h=hh.astype(f32), c=c / e, acc=acc.astype(f32), lib=lib, im=im, f=f); return _c[k]
# ------------------------------------------------------------ cámara: rayo por píxel contra el relieve de la imagen
class Pose:
    def __init__(k, x=0, y=0, s=1., yaw=0, pit=0, rol=0): cy, sy, cp, sp, cr, sr = C(yaw), S(yaw), C(pit), S(pit), C(rol), S(rol); k.R = np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]], f32) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], f32) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], f32); k.T = np.array([x, y, 0], f32); k.s = s; k.yaw = yaw; k.O = k.R.T @ ((np.array([0, 0, DC], f32) - k.T) / s)
    def rayo(k, px, py): d = np.stack([(px - W / 2) / W - 0, (py - H * YC) / W, np.full_like(px, -DC)], -1) @ k.R; return d
    def toca(k, d, Z): t = (Z - k.O[2]) / d[..., 2]; return k.O[0] + d[..., 0] * t, k.O[1] + d[..., 1] * t
    def pro(k, u, v, Z=0.): X = (np.stack([np.asarray(u, f32), np.asarray(v, f32), np.broadcast_to(np.asarray(Z, f32), np.shape(u))], -1) * k.s) @ k.R.T + k.T; q = DC / (DC - X[..., 2]); return X[..., 0] * q * W + W / 2, X[..., 1] * q * W + H * YC
    def frente(k): return float(k.R[2, 2]) > 0
GX, GY = np.meshgrid((np.arange(W // 4, dtype=f32) + .5) * 4 - .5, (np.arange(H // 4, dtype=f32) + .5) * 4 - .5); FX, FY = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32))
KG, KH0 = .52, .46
def Zs(c, u, v): v = v * 9 / 16; u = np.clip(u, -.62, .62); v = np.clip(v, -.62, .62); return KG * ((c[1] * u + c[2] * v + c[3] * v * v + c[4] * u * v + c[5] * v ** 3 + c[6] * u * u) - 0 * c[0]) - .02
amp = lambda a: cv2.resize(a.astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
def proyecta(L, po, zo):
    """devuelve suelo y personajes vistos desde la cámara. zo=(cx,cy,z): acercamiento dentro de la imagen"""
    KH = KH0 * cl(1.22 - abs(po.yaw) * 1.9, .12, 1); d = po.rayo(GX, GY); u, v = po.toca(d, np.zeros_like(GX)); cx, cy, zz = zo; a = lambda u: (u - 0) / zz + cx * (1 - 1 / zz); b = lambda v: v / zz + cy * (1 - 1 / zz); m = lambda u, v, w, h: ((a(u) + .5) * w - .5, (b(v) * 9 / 16 + .5) * h - .5)
    for i in range(4 if L['hb'] is None else 7):
        Zb = Zs(L['c'], a(u), b(v))
        if L['hb'] is not None: x, y = m(u, v, WM, HM); Zb = Zb + KH * cv2.remap(L['hb'], x.astype(f32), y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        u, v = po.toca(d, Zb)
    mx, my = m(u, v, W0, H0); mx, my = amp(mx), amp(my); B = cv2.remap(L['B'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); dz = np.clip((amp(-Zb) - .06) * 6, 0, 1)[..., None]; B = B + (cv2.remap(L['Bf'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - B) * dz; ub, vb = amp(u), amp(v)
    Z = np.zeros_like(GX); u, v = po.toca(d, Z)
    for i in range(7): x, y = m(u, v, WM, HM); Zn = Zs(L['c'], a(u), b(v)) + KH * cv2.remap(L['h'], x.astype(f32), y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); Z = Z + (Zn - Z) * (1. if i < 3 else .7); u, v = po.toca(d, Z)
    mx, my = m(u, v, W0, H0); mx, my = amp(mx), amp(my); P = cv2.remap(L['P'], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.remap(L['a'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); lx, ly = m(u, v, L['lib'].shape[1], L['lib'].shape[0]); li = amp(cv2.remap(L['lib'], lx.astype(f32), ly.astype(f32), cv2.INTER_LINEAR)); return B, P, al, li, dz
# ------------------------------------------------------------ el marco
ESC = 1000; CU, CV = .56, .93; _y, _x = np.mgrid[0:int(2 * CV * ESC), 0:int(2 * CU * ESC)].astype(f32); _u, _v = (_x + .5) / ESC - CU, (_y + .5) / ESC - CV
def caja(iu, iv, r): q0, q1 = np.abs(_u) - (iu - r), np.abs(_v) - (iv - r); return np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - r
SD = caja(IU, IV, .040); GR = .020; px = 1.2 / ESC; MV = np.clip(.5 - SD / px, 0, 1); MB = np.clip(.5 - (SD - GR) / px, 0, 1) * (1 - MV); e_ = np.clip(SD / GR, 0, 1); gy_, gx_ = np.gradient(SD); no_ = (e_ - .5) * 2.2; BI = np.clip((-(gx_ * no_ * LUZ[0] + gy_ * no_ * LUZ[1]) * ESC + LUZ[2] * .55), 0, 1.5); FIL = np.exp(-((SD - .0035) / .0022) ** 2); HAL = np.exp(-np.maximum(-SD, 0) / .030) * MV; ACO = np.exp(-np.maximum(-SD, 0) / .055) * MV
def H3(po, Z=0.): s = [(-CU, -CV), (CU, -CV), (CU, CV), (-CU, CV)]; x, y = po.pro(*[np.array(q, f32) for q in zip(*s)], Z); w, h = _u.shape[1], _u.shape[0]; return cv2.getPerspectiveTransform(np.array([[-.5, -.5], [w - .5, -.5], [w - .5, h - .5], [-.5, h - .5]], f32), np.stack([x, y], 1).astype(f32))
def contorno(po, g, Z):
    a = np.linspace(0, math.pi / 2, 7); r = .040 + g; U, V = IU + g - r, IV + g - r; q = [(sx * U + r * C(b + o), sy * V + r * S(b + o)) for (sx, sy, o) in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for b in a]; x, y = po.pro(*[np.array(k, f32) for k in zip(*q)], Z); return (np.stack([x, y], 1) * 16).round().astype(np.int32)
def relleno(po, g, Z, c=1.): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [contorno(po, g, Z)], 255, cv2.LINE_AA, 4); return m.astype(f32) / 255 * c
# ------------------------------------------------------------ aire: rayos, niebla, partículas
rg = np.random.default_rng(5); RU = [ga(np.tile(rg.random(256).astype(f32), 3)[None], s)[0][256:512] for s in (1.6, 5)]; RU = [(r - r.min()) / (r.max() - r.min()) for r in RU]
def fbm(n, o=5):
    a = np.zeros((n, n), f32)
    for k in range(o): m = 3 * 2 ** k; r = np.pad(rg.random((m, m)).astype(f32), 2, mode='wrap'); b = cv2.resize(r, None, fx=n / m, fy=n / m, interpolation=cv2.INTER_CUBIC); q = int(2 * n / m); a += b[q:q + n, q:q + n] / 2 ** k
    return (a - a.min()) / (a.max() - a.min())
NI = fbm(512); AN = np.arctan2(GY + 420, GX + 330); RA = np.hypot(GX + 330, GY + 420) / 2300
def rayos(t, po):
    i = (AN * 150 + po.yaw * 60) % 256; s = lambda r, v: cv2.remap(r[None], ((i + t * v) % 255).astype(f32), np.zeros_like(GX), cv2.INTER_LINEAR); return amp(np.clip(s(RU[0], 1.7) * s(RU[1], -1.1) * 2.6 - .42, 0, 1) * np.clip(1.25 - RA, 0, 1) ** 1.3)
def sello(r, d=0, _c={}):
    r = max(1, int(r)); k = (r, d)
    if k not in _c: g = np.mgrid[-3 * r:3 * r + 1, -3 * r:3 * r + 1].astype(f32) / r; q = np.hypot(*g); _c[k] = (np.clip((1.05 - q) * r * .7, 0, 1) * (.55 + .45 * np.clip(q, 0, 1) ** 3) if d else np.exp(-q * q * 2.4))[..., None]
    return _c[k]
def punto(c, x, y, r, col, v, d=0):
    s = sello(r, d) * v; h, w = s.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); u0, v0, u1, v1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if u1 > u0 and v1 > v0: q = c[v0:v1, u0:u1]; q += s[v0 - y0:v1 - y0, u0 - x0:u1 - x0] * col * (1 - np.clip(q, 0, 1) * .6)
PA = dict(dia=('#fff3b0', '#ffffff'), noche=('#a8ffd0', '#8ac8ff'), morado=('#e0a0ff', '#a0b0ff'), cian=('#ffffff', '#c8fff4'))
def aire(c, t, tipo, po, capa):
    for i in range(38 if capa == 0 else 15):
        j = i + 100 * capa; z = az(j, 1); v = .012 + .02 * az(j, 2); x = (az(j, 3) + .03 * S(t * .6 + j) + t * .006 * (1 + z) + po.yaw * (.12 + .3 * capa)) % 1; y = (az(j, 4) - t * v) % 1; b = .45 + .55 * S(t * (1 + z) + j * 2.1)
        if b > 0: punto(c, x * W * 1.1 - 50, y * H * 1.1 - 90, (2.2 + 3.4 * z) if capa == 0 else 14 + 26 * z, hx(PA[tipo][i % 2]), b * (.62 if capa == 0 else .10), 0)
# ------------------------------------------------------------ Pipe
LP = dict(dia=((255, 226, 168), (130, 190, 255), 1.02), noche=((160, 205, 255), (120, 170, 255), .93), morado=((225, 180, 255), (140, 160, 255), .95), cian=((255, 250, 226), (90, 230, 255), 1.02))
def pipe_capa(f):
    p = f'{PP}a/{f:05d}.png'
    if not os.path.exists(p): return None
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)[..., [2, 1, 0, 3]].astype(f32) / 255; im[..., :3] *= im[..., 3:]; return im
def pipe(c, im, x, y, h, tipo, ex, sombra):
    k = h / 1180; pad = 60; X0, Y0 = int(x - BX * k) - pad, int(y - BY * k) - pad; WW, HH = int(1240 * k) + 2 * pad, int(1400 * k) + 2 * pad; q = im
    if k < .6: q = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); e = 1.
    else: e = k
    A = np.clip(cv2.warpAffine(q, np.array([[e, 0, x - BX * k - X0], [0, e, y - BY * k - Y0]], f32), (WW, HH), flags=cv2.INTER_LINEAR), 0, 1); a = A[..., 3]; rgb = A[..., :3]; r = max(2, 13 * k / .55); b = ga(a, r); iz, de, br = LP[tipo]; bi = np.clip(a * (1 - corre(b, r, r * .9)) * 1.7 - .30, 0, 1)[..., None]; bd = np.clip(a * (1 - corre(b, -r * 1.1, -r * .2)) * 1.7 - .30, 0, 1)[..., None]; tin = np.clip((rgb.max(2, keepdims=True) - .13) * 3.4, .07, 1); bi = bi * tin; bd = bd * tin; gr = np.linspace(1.05, .84, HH, dtype=f32)[:, None, None] * br; rgb = rgb * gr; rgb = rgb + (np.array(iz, f32) / 255 - rgb * .35) * bi * .62 + (np.array(de, f32) / 255 - rgb * .35) * bd * .34
    if ex[0] > .003: rgb = rgb + (ex[1] * a[..., None] - rgb * .3) * min(.8, ex[0]) * (.22 + .78 * np.maximum(bd, bi))
    x1, y1, x2, y2 = max(0, X0), max(0, Y0), min(W, X0 + WW), min(H, Y0 + HH)
    if x2 <= x1 or y2 <= y1: return
    s = np.s_[y1 - Y0:y2 - Y0, x1 - X0:x2 - X0]; d = c[y1:y2, x1:x2]; so = np.clip(ga(corre(a, 34, 26), 20) * .50 + ga(corre(a, 9, 7), 6) * .22, 0, .62)[s][..., None] * sombra[y1:y2, x1:x2, None]; d *= 1 - so * np.array([.95, .88, .72], f32); c[y1:y2, x1:x2] = d * (1 - a[s][..., None]) + np.clip(rgb[s], 0, 1.25)
def contacto(c, x, y, h): X, Y = (FX - x - h * .05) / (h * .44), (FY - y + h * .015) / (h * .070); s = np.exp(-np.maximum(X * X + Y * Y, 0) ** .8 * 1.6)[..., None]; c *= 1 - s * np.array([.66, .60, .50], f32)
# ------------------------------------------------------------ letras
CLAVE = {'plantas', 'zombis', 'sentido', 'pipe', 'inteligentes', 'tontos', 'manejar', 'deporte', 'prohibidos', 'escaleras', 'vuelan', 'tuneles', 'patio', 'ejercito', 'armadas', 'morir', 'cabezon', 'orillita', 'planta', 'sabotaje', 'proyectil', 'nuca', 'explosiones', 'horda', 'cosquillas', 'petaseta', 'logica', 'aliado', 'enemigo', 'despedaza', 'chao', 'siganme'}; GR_ = []
for l in T['lines']:
    g = []
    for w in l['words']:
        if w.get('br') and g: GR_.append(g); g = []
        g.append(w)
    if g: GR_.append(g)
for i, g in enumerate(GR_): g[0]['a'] = g[0]['t'] - .06; g[0]['z'] = min(g[-1]['e'] + .40, GR_[i + 1][0]['t'] - .06 if i + 1 < len(GR_) else 999)
def fnt(z, _c={}):
    if z not in _c: _c[z] = ImageFont.truetype(F, z)
    return _c[z]
def palabra(w, z, col, _c={}):
    k = (w, z, col)
    if k not in _c: f = fnt(z); b = f.getbbox(w, stroke_width=10); im = Image.new('RGBA', (int(b[2] - b[0]) + 40, int(z * 1.5) + 40)); p = (20 - b[0], 20); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).text((p[0], p[1] + 7), w, font=f, fill=(0, 0, 0, 200), stroke_width=11, stroke_fill=(0, 0, 0, 200)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(4))); ImageDraw.Draw(im).text(p, w, font=f, fill=col, stroke_width=10, stroke_fill=(12, 16, 22)); _c[k] = im
    return _c[k]
def subt(im, t):
    g = next((g for g in GR_ if g[0]['a'] <= t < g[0]['z']), None)
    if not g: return
    z = 86; an = lambda z: [fnt(z).getlength(w['w']) for w in g]; tot = lambda z: sum(an(z)) + z * .30 * (len(g) - 1)
    while tot(z) > 860: z -= 2
    u = t - g[0]['a']; en = 1 + .16 * math.exp(-u * 16) - (1 - min(1, u / .05)) * .25; x = W / 2 - tot(z) * en / 2
    for w, a in zip(g, an(z)):
        on = w['t'] - .04 <= t < w['e'] + .05; ya = t >= w['t'] - .04; col = (255, 206, 46) if on and nz(w['w']) in CLAVE else (168, 255, 92) if on else (255, 255, 255) if ya else (222, 228, 236); k = en * (1 + .10 * math.exp(-max(0, t - w['t'] + .04) * 9) * ya); q = palabra(w['w'], z, col); q2 = q.resize((max(1, int(q.width * k)), max(1, int(q.height * k))), Image.BICUBIC); im.alpha_composite(q2, (int(max(0, x + a * en / 2 - q2.width / 2)), int(1566 - q2.height / 2))); x += (a + z * .30) * en
def rotulo(tx, z, c1, c2, _c={}):
    """título con cuerpo 3D: caras con brillo y canto grueso"""
    k = (tx, z); c1, c2 = tuple(c1), tuple(c2)
    if k not in _c:
        f = fnt(z); b = f.getbbox(tx, stroke_width=12); w, h = int(b[2] - b[0]) + 60, int(b[3] - b[1]) + 80; p = (30 - b[0], 26 - b[1]); im = Image.new('RGBA', (w, h)); s = Image.new('RGBA', (w, h)); ImageDraw.Draw(s).text((p[0], p[1] + 24), tx, font=f, fill=(0, 0, 0, 190), stroke_width=13, stroke_fill=(0, 0, 0, 190)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(9))); dr = ImageDraw.Draw(im); [dr.text((p[0], p[1] + i), tx, font=f, fill=(18, 34, 16), stroke_width=12, stroke_fill=tuple(int(v * (.34 + .02 * (16 - i))) for v in c2)) for i in range(16, -1, -1)]; dr.text(p, tx, font=f, fill=c2, stroke_width=12, stroke_fill=(16, 28, 14)); m = Image.new('L', (w, h)); ImageDraw.Draw(m).text(p, tx, font=f, fill=255); g = np.linspace(1.12, .80, h)[:, None, None]; g = np.clip(np.array(c1)[None, None] * g + np.where(np.linspace(0, 1, h)[:, None, None] < .45, 26, 0), 0, 255); im.paste(Image.fromarray(np.broadcast_to(g, (h, w, 3)).astype(np.uint8)), (0, 0), m); _c[k] = im
    return _c[k]
def pega(im, G, x, y, k, ro=0.):
    if k < .03: return
    G = G.resize((max(1, int(G.width * k)), max(1, int(G.height * k))), Image.BICUBIC); G = G.rotate(ro, Image.BICUBIC, True) if ro else G; im.paste(G, (int(x - G.width / 2), int(y - G.height / 2)), G)
brinca = lambda u, d=.42, p=.16: 0. if u <= 0 else (1 + p) * eo(u / d / .6) if u < d * .6 else 1 + p * C((u - d * .6) * 13) * math.exp(-(u - d * .6) * 7)
# ------------------------------------------------------------ transiciones y movimiento de cada toma
def de(t): return max((p for p in PL if p['t0'] <= t + 1e-6), key=lambda p: p['t0'])
def pose(p, t):
    """posición del marco: deriva lenta y continua + entrada/salida según la transición"""
    i = PL.index(p); u = cl((t - p['t0']) / (p['t1'] - p['t0'])); c = p['cam']; L = lambda k, d=0.: (lambda v: lerp(v[0], v[1], u) if isinstance(v, list) else v)(c.get(k, d)); g = math.radians; x, y, s, ya, pi_, ro = L('x'), L('y'), L('s', .88), g(L('yaw')), g(L('pit')), g(L('rol')); ya += g(.9) * S(t * 1.1); pi_ += g(.7) * S(t * .83 + 1); y += .004 * S(t * 1.6); bl = (0, 0); et = p['ent']; sa = PL[i + 1]['ent'] if i + 1 < len(PL) else None; a, b = t - p['t0'], p['t1'] - t
    if et == 'giro' and a < .42: k = eo(a / .42); q = 1 - k; ya += -math.pi / 2 * q * (1) + 0; ya += g(9) * S(k * math.pi) * k; s *= 1 - .10 * q; bl = (.10 * q, 0)
    if sa == 'giro' and b < .20: k = ei(1 - b / .20) * .4 + .6 * (1 - b / .20) ** 2; ya += math.pi / 2 * k; s *= 1 - .10 * k; bl = (.10 * k, 0)
    if et == 'latigo' and a < .40: k = eo(a / .40); x += p.get('dir', 1) * 1.04 * (1 - k); ya += p.get('dir', 1) * g(26) * (1 - k); bl = (.55 * (1 - k) ** 1.4, 0)
    if sa == 'latigo' and b < .17: k = (1 - b / .17) ** 2; dr = PL[i + 1].get('dir', 1); x -= dr * 1.04 * k; ya -= dr * g(26) * k; bl = (.55 * k, 0)
    if et == 'tunel' and a < .62: k = eo(a / .62); q = 1 - k; s = lerp(s, 1.20, q); ya *= k; pi_ *= k; x *= k; y = lerp(y, (.5 - YC) * H / W, q); bl = (0, .16 * q * (a < .3))
    if sa == 'tunel' and b < .26: k = ei(1 - b / .26); s = lerp(s, 1.26, k); ya *= 1 - k; pi_ *= 1 - k; x *= 1 - k; y = lerp(y, (.5 - YC) * H / W, k); bl = (0, .22 * k)
    if et == 'abre' and a < 1.35: k = ss(.10, 1.30, a); s = lerp(1.10, s, k); ya *= k; pi_ *= k; x *= k; y = lerp((.5 - YC) * H / W, y, k)
    for bt, fu, _ in E['bums']:
        v = t - bt
        if 0 <= v < .8: q = fu * math.exp(-v * 5.5); x += .012 * q * S(v * 71); y += .010 * q * S(v * 83 + 1); ro += g(1.3) * q * S(v * 59); s *= 1 + .045 * q * C(v * 16)
    return Pose(x, y, s, ya, pi_, ro), bl
def zoom(p, t): u = ss(-.05, 1.05, (t - p['t0']) / (p['t1'] - p['t0'])); cx, cy, a, b = p.get('zoom', (0, 0, 1.0, 1.05)); return cx, cy, lerp(a, b, u)
def borra(c, bx, bz):
    if bx > .015: n = 11 if bx < .2 else 25; a = tam(c, W // 2, H // 2, cv2.INTER_AREA); c = tam(sum(corre(a, bx * W / 2 * (i / (n - 1) - .5), 0, cv2.BORDER_REFLECT) for i in range(n)) / n, W, H)
    if bz > .015:
        n = 9; a = tam(c, W // 2, H // 2, cv2.INTER_AREA); o = 0
        for i in range(n): z = 1 + bz * i / (n - 1); o = o + cv2.warpAffine(a, np.array([[z, 0, W / 4 * (1 - z)], [0, z, H / 4 * .94 * (1 - z)]], f32), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT)
        c = tam(o / n, W, H)
    return c
VI = (1 - .40 * np.clip((((FX / W - .5) * 1.2) ** 2 + ((FY / H - .46) * 1.02) ** 2) * 2.2 - .16, 0, 1))[..., None]; GRA = [np.random.default_rng(i).normal(0, 1, (H // 2, W // 2)).astype(f32) for i in range(6)]; GRA = [tam(g, W, H)[..., None] for g in GRA]
def fondo(L, po, tipo, t, p):
    """detrás del marco: el mismo escenario original de la toma, grande, desenfocado y en penumbra; nítido abajo, donde se para Pipe"""
    z = 1.42; b = lambda k, s: ga(tam(L['B'], W0 // k, H0 // k, cv2.INTER_AREA), s); bb = b(6, 5.); bn = b(3, 1.6); mx = ((FX / W - .5) / z + .5 + po.yaw * .10 + .004 * S(t * .4)); my = ((FY / W - H / W / 2) / z * 9 / 16 + .5 + .045); R_ = lambda a: cv2.remap(a, mx * a.shape[1] - .5, my * a.shape[0] - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); k = np.clip((FY - 1500) / 300, 0, 1)[..., None]; c = R_(bb) * (1 - k) + R_(bn) * k; l = c.mean(2, keepdims=True); c = l + (c - l) * .92; n = np.array(TIPO[tipo]['som'], f32); return c * (.30 + .24 * k) * (.55 + .8 * n) + n * .012
def cuadro(f):
    t = f / FPS; p = de(t); po, bl = pose(p, t); L = capas(p, t); tipo = p['tipo']; q = TIPO[tipo]; c = fondo(L, po, tipo, t, p); acc = L['acc']; ex = (0, None)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < 1.6: e = fu * math.exp(-v * 3.4); ex = max(ex, (e, hx(co)), key=lambda q: q[0])
    ry = rayos(t, po)[..., None] * np.array(q['ray'], f32); c = c + ry * .20
    # sombra y cuerpo del marco
    m = relleno(po, GR, 0.); c *= 1 - np.clip(ga(corre(m, 46, 40), 34) * .62 + ga(corre(m, 14, 12), 10) * .25, 0, .8)[..., None]; c += (ga(tam(m, W // 8, H // 8, cv2.INTER_AREA), 6) @ np.eye(H and W // 8, dtype=f32) if 0 else tam(ga(tam(m, W // 8, H // 8, cv2.INTER_AREA), 7), W, H))[..., None] * acc * (.085 + .30 * ex[0])
    if not po.frente(): pass
    T_ = np.ones((H, W), f32); G_ = np.zeros((H, W), f32)  # canto del marco: diez capas, de adelante hacia atrás
    for i in range(10):
        mm = relleno(po, GR, -.062 * i / 9) * T_; G_ += mm * (1.5 - i / 9); T_ -= mm
        if i == 0: m0 = mm.copy()
    c = c * T_[..., None] + G_[..., None] * lerp(np.array([.10, .12, .17], f32), acc * .20 + .03, .5) + m0[..., None] * acc * .55
    HM_ = H3(po); wp = lambda a, b=0: cv2.warpPerspective(a, HM_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=b); mv = wp(MV)[..., None]; mb = wp(MB)[..., None]; B, P, al, li, dz = proyecta(L, po, zoom(p, t)); B = B + ry * .34 * (1 - B * .5); aco = wp(ACO)[..., None]; hal = wp(HAL)[..., None]; som = np.clip(corre(1 - mv[..., 0], 26, 24), 0, 1); som = ga(som, 13)[..., None]
    if ex[0] > .01: B = B * (1 + .55 * ex[0]) + ex[1] * ex[0] * .12; P = P * (1 + .45 * ex[0])
    ni = cv2.remap(NI, ((GX * .30 + t * 9 - po.yaw * 120) % 511).astype(f32), ((GY * .42 + t * 3) % 511).astype(f32), cv2.INTER_LINEAR); ni = amp(np.clip(ni - .42, 0, 1) * 1.5 * np.clip(1.15 - GY / H * 1.15, .06, 1))[..., None]; B = B + (np.array(q['ray'], f32) * .55 - B) * ni * (.26 if tipo != 'dia' else .10)
    B = B * (1 - .46 * aco * (1 - np.array(q['som'], f32) * .5)) * (1 - .40 * som); B += hal * acc * .10; c = c * (1 - mv) + B * mv
    # borde con brillo
    bi = wp(BI)[..., None]; fil = wp(FIL)[..., None]; sw = np.exp(-(((FX * .8 + FY * .55) - ((t * 620) % 3600 - 500)) / 90) ** 2)[..., None]; co = np.array([.115, .135, .185], f32) * (.55 + 1.1 * bi) + acc * .10 + bi ** 6 * .50 + sw * .55 * bi; al_ = (al * np.maximum(li, mv[..., 0]))[..., None]; fs = ga(corre(al_[..., 0], 16, 14), 9)[..., None]; co = co * (1 - .55 * fs); c = c * (1 - mb) + co * mb; c = c + fil * (acc * .75 + .18) * (1 - .6 * fs) * mb
    P = P * (1 - .20 * aco * mv) + ry * .16; c = c * (1 - al_) + P * al_
    # partículas, resplandor y cristal
    aire(c, t, tipo, po, 0); s = tam(np.minimum(c, 1.5), W // 4, H // 4, cv2.INTER_AREA); lm = s.max(2, keepdims=True); br = s * np.clip((lm - .80) / .35, 0, 1); g = ga(br, 5) * .5 + ga(br, 16) * .5; c = c + tam(g, W, H) * (.30 + .5 * ex[0]); c = c * VI
    c = borra(c, *bl); return c, p, po, tipo, ex, m
def revela(c):
    """color final común a todo el video: negros profundos, luces cálidas y contraste de cine"""
    c = np.clip(c, 0, 1.6); c = np.where(c > .86, .86 + .14 * np.tanh((c - .86) / .14 * .75) / .92, c); c = np.clip(c, 0, 1); s = c * c * (3 - 2 * c); c = c * .62 + s * .38; l = (c @ np.array([.3, .59, .11], f32))[..., None]; c = l + (c - l) * 1.10; return c * (1 + (np.array([1.02, 1.0, .965], f32) - 1) * l) + (1 - l) ** 3 * np.array([-.004, .001, .016], f32)
def listo(f):
    t = f / FPS; c, p, po, tipo, ex, m = cuadro(f); u = t - p['t0']; im = pipe_capa(f); pj = p.get('pipe')
    if pj and im is not None:
        i = PL.index(p); pa = PL[i - 1].get('pipe') if i else None; k = eo(u / .34) if pa and i else 1.; x, y, h = pj; x += po.yaw * .30 * 0 + 0
        if pa and k < 1: x, y, h = [lerp(a, b, k) for a, b in zip(pa, pj)]
        elif not pa: y += (1 - eo(u / .4)) * 900
        x = (x + .10 * float(np.clip(po.yaw, -.2, .2))) * W; contacto(c, x, y, h); pipe(c, im, x, y, h, tipo, ex, np.ones((H, W), f32))
    aire(c, t, tipo, po, 1)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < 1.5:
            for i in range(int(46 * fu)): g = 6.283 * az(i, bt); s_ = 260 + 1250 * az(i, 3); x, y = W * .5 + C(g) * s_ * v * (1 - .22 * v), H * .43 + S(g) * s_ * v * (1 - .22 * v) + 380 * v * v; punto(c, x, y, 3 + 7 * az(i, 5), hx(co) * .7 + .3, 1.1 * (1 - v / 1.5) ** 1.5)
    c = revela(c); fl = 0; cf = np.ones(3, f32)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < .22 and .75 * fu * (1 - v / .22) ** 2 > fl: fl = .75 * fu * (1 - v / .22) ** 2; cf = hx(co) * .35 + .65
    for q in PL[1:]:
        v = t - q['t0']
        if q['ent'] == 'tunel' and -.05 < v < .18: fl = max(fl, .34 * (1 - abs(v) / .18) ** 2)
    c = c + (cf - c) * fl + GRA[f % 6] * .010
    if t > E['fin'] - .5: c = c * (1 - .97 * ss(E['fin'] - .48, E['fin'] - .05, t))
    im = Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA')
    for tx, z, y, a, b, c1, c2 in E['rotulos']:
        if a <= t < b: k = brinca(t - a) * (1 - ss(b - .16, b, t)); pega(im, rotulo(tx, z, c1, c2), W / 2, y + 5 * S(t * 2.4), k, -1.6 + 1.2 * S(t * 1.7))
    subt(im, t); return im.convert('RGB')
if __name__ == '__main__':
    if B_ == 'x':
        for n in A_.split(','): listo(int(n)).save(f'{OUT}_{int(n):05d}.jpg', quality=93)
    else:
        a, b = int(A_), int(B_); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', f'{OUT}_{a:05d}.mp4'], stdin=subprocess.PIPE)
        for n in range(a, b): ff.stdin.write(listo(n).tobytes())
        ff.stdin.close(); ff.wait(); print('tramo', a, b, flush=True)
