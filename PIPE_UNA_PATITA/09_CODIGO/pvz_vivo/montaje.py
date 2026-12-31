"""Montaje de «Plantas contra Zombis, si tuviera sentido», a PANTALLA COMPLETA: la escena original del juego ocupa todo el cuadro, separada en
capas con profundidad (2.5D), con luz nueva, gráficos animados metidos dentro de la escena y Pipe (dibujo 2D original) cuando tiene algo que decir.
python montaje.py datos/ material/ pipe/ fuente.ttf salida a b   -> salida_a.mp4 (sin audio)      ... salida n1,n2 x -> fotos"""
import sys, os, json, math, subprocess, re, unicodedata, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter; from vivo import *; import graficos as gf; from graficos import S, C, cl, ss, lerp, eo, ei, e5, eio, az, hx, muelle, fnt, FX, FY
D, MA, PP, F, OUT, A_, B_ = sys.argv[1:8]; W, H, FPS = 1080, 1920, 30; gf.F[0] = F; T = json.load(open(D + 'timeline.json')); E = json.load(open(D + 'momentos.json')); PL = E['planos']; BX, BY = 640, 1340; ZT = {p['id']: p['t0'] for p in PL}; FT = {p['id']: p['t1'] for p in PL}; WT = E['w']
nz = lambda w: re.sub('[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c)))
DC = 2.5; YC = .5   # distancia de cámara y centro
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
        for f in fs: z = leer(f)[1]; z = sinmarco(np.zeros((8, 8, 3), f32), z)[1] if p.get('orla') else z; L.append((suelo(z), np.percentile(z, 99.5) - np.percentile(z, .5)))
        CO[p['id']] = (np.median([a for a, _ in L], 0), float(np.median([b for _, b in L])))
    return CO[p['id']]
_c = {}; _po = {}; _fi = {}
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
        k *= .89 if h > .27 else .96; hh, ww = m.shape; cx, cy = x0 + ww / 2, y0 + hh / 2 + (.030 * H0 if h < .27 else 0); M = np.array([[k, 0, cx - ww / 2 * k], [0, k, cy - hh / 2 * k]], f32); w = lambda z, b: cv2.warpAffine(z, M, (W0, H0), flags=cv2.INTER_LINEAR, borderMode=b); A = w(m, cv2.BORDER_CONSTANT); C_ = w(q, cv2.BORDER_REPLICATE); P = P * (1 - A[..., None]) + C_ * A[..., None]; a = np.maximum(a, A); hz = np.maximum(hz, tam(A, WM, HM) * h)
    return P, a, hz, _po['f']
def sinmarco(im, z):
    """quita la orla de neón que el editor original puso en el borde: se queda con el interior de la imagen"""
    k = .034; r = lambda a, w, h: cv2.resize(a[int(a.shape[0] * k * .62):int(a.shape[0] * (1 - k * .62)), int(a.shape[1] * k):int(a.shape[1] * (1 - k))], (w, h), interpolation=cv2.INTER_CUBIC); return np.clip(r(im, W0, H0), 0, 1), r(z, z.shape[1], z.shape[0])
_li = {}
def calca(p, im, z):
    """cuando el letrero original tapa al personaje: usa su mismo dibujo limpio (unos cuadros después), encajado en la posición y el tamaño de este cuadro"""
    if p['id'] not in _li: q, zq = sinmarco(*leer(p['limpia'][2])); _li[p['id']] = (q, zq)
    q, zq = _li[p['id']]; g = lambda v: cv2.cvtColor((np.clip(v, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY); ma = lambda v: (((np.abs(v[..., 2] - v[..., 0]) < .30) & (np.arange(H0)[:, None] > H0 * .25)) * 255).astype(np.uint8); s = cv2.SIFT_create(3000); (ka, da), (kb, db) = [s.detectAndCompute(g(v), ma(v)) for v in (q, im)]
    pa = [m for m, n in cv2.BFMatcher().knnMatch(da, db, k=2) if m.distance < .75 * n.distance]; A, _ = cv2.estimateAffine2D(np.float32([ka[m.queryIdx].pt for m in pa]), np.float32([kb[m.trainIdx].pt for m in pa]), ransacReprojThreshold=4)
    if A is None: return im, z
    B_z = A.copy(); e = np.array([z.shape[1] / W0, z.shape[0] / H0]); B_z[:, :2] = A[:, :2] * e[:, None] / e[None]; B_z[:, 2] *= e; return np.clip(cv2.warpAffine(q, A.astype(f32), (W0, H0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 1), cv2.warpAffine(zq, B_z.astype(f32), z.shape[::-1], flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def capas(p, t):
    f = fuente(p, t) if p['id'] != 's1' else -1 - int(t * FPS); k = (p['id'], f); re = p.get('modo') == 'relieve'
    if p['id'] in _c and _c[p['id']]['k'] == k: return _c[p['id']]
    if f < 0: im, a, hz, fo = portada(t); am = tam(a, WM, HM, cv2.INTER_AREA); c, e = np.zeros(7, f32), 1.
    else:
        im, z = leer(f); im, z = sinmarco(im, z) if p.get('orla') else (im, z); im, z = calca(p, im, z) if p.get('limpia') and p['limpia'][0] <= f < p['limpia'][1] else (im, z); c, e = constantes(p, t); c = c.copy(); d = suelo(z); c[0] += np.clip(np.median((BS @ d - BS @ c)), -.35 * e, .35 * e); z0, z = z, z if p.get('fija') else zmed(f, p, z); a, hz, am = (None if re else fino(im, z, c, e, .06, z0)) or separa(im, z, c, e, p.get('um', .07));
        if f >= p.get('cesped', 1e9):  # el pasto nunca es personaje
            q = ((im[..., 1] > 1.30 * np.maximum(im[..., 0], im[..., 2])) & (im[..., 1] > .22)).astype(np.uint8); q = 1 - ga(cv2.morphologyEx(q, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (15, 15))).astype(f32), 1.2); a = a * q; am = tam(a, WM, HM, cv2.INTER_AREA); hz = hz * (am > .02)
        if p.get('fija'):  # de noche: lo verdoso o azulado es suelo o copia fantasma; la planta es gris
            q = (np.minimum(im[..., 1], im[..., 2]) - im[..., 0] > .075).astype(np.uint8); q = 1 - ga(cv2.morphologyEx(q, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (7, 7))).astype(f32), 1.2); n_, lb, st, _ = cv2.connectedComponentsWithStats((a * q > .35).astype(np.uint8)); q = q * (cv2.dilate((lb == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), np.ones((7, 7), np.uint8)) if n_ > 1 else 1); a = (a * q).astype(f32); am = tam(a, WM, HM, cv2.INTER_AREA); hz = hz * (am > .02)
        if p.get('fija') and p['id'] not in _fi: _fi[p['id']] = cv2.dilate(np.max([(fino(i_, z_, c, e, .06, z_) or [a * 0])[0] for i_, z_ in map(leer, range(*p['fija']))], 0), cv2.getStructuringElement(2, (9, 9)))
        fo = im if re else limpia(im, np.maximum(a, _fi[p['id']]) if p.get('fija') and f >= p['fija'][0] else a)  # fija: borra del suelo la copia fantasma del temblor original
    if p.get('placa') and f > p['placa']:   # el fondo limpio ya existe en el original: solo se toma al personaje, sin el letrero ni el halo celeste
        q = ((im[..., 2] > .50) & (im[..., 2] - im[..., 0] > .13)) | ((im.min(2) > .78) & (im.max(2) - im.min(2) < .14) & (np.arange(H0)[:, None] < H0 * .235)); q = cv2.dilate(q.astype(np.uint8), np.ones((3, 3), np.uint8)); a = a * (1 - ga(q.astype(f32), 1.2)); n_, lb, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); a = a * cv2.dilate((lb == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), np.ones((5, 5), np.uint8)) if n_ > 1 else a; am = tam(a.astype(f32), WM, HM, cv2.INTER_AREA); hz = hz * (am > .02); fo = sinmarco(*leer(p['placa']))[0]
    if p.get('muro'):  # pared morada y azul: solo tiene volumen lo que NO es de ese color (tierra, casco, pico)
        q = (ga(im[..., 1], 1.5) > .62 * ga(im[..., 2], 1.5)) & (im.max(2) > .12); q = cv2.morphologyEx(q.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); q = ga(cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((9, 9), np.uint8)).astype(f32), 4); a = np.maximum(a, .9) * q; am = tam(a, WM, HM, cv2.INTER_AREA); hz = np.maximum(hz, .10) * (am > .02)
    if 0 <= f <= p.get('liso', -1): a, hz, am, fo = a * 0, hz * 0, am * 0, im  # fondo solo, sin personaje: plano
    P, B, X = ilumina(im, a, hz, am, fo, p['tipo'], bor=.22 if re else 1.); hz = np.minimum(hz, .75)
    ero = cv2.erode(am, np.ones((9, 9))) + am * 1e-3; w1, w2 = ga(ero, 7), ga(ero, 26); h1, h2 = ga(hz * ero, 7) / (w1 + 1e-5), ga(hz * ero, 26) / (w2 + 1e-5); k1 = np.clip(w1 * 14, 0, 1); hh = (h1 * k1 + h2 * (1 - k1)) * np.clip(w2 * 60, 0, 1); me = tam(im, 24, 43, cv2.INTER_AREA); acc = me.reshape(-1, 3); acc = acc[np.argsort(-(acc.max(1) - acc.min(1)) * acc.max(1))[:260]].mean(0); acc = acc / max(acc.max(), .2)
    n, lab, st, _ = cv2.connectedComponentsWithStats((tam(am, WM // 4, HM // 4, cv2.INTER_AREA) > .5).astype(np.uint8)); toca = np.zeros(n, f32); [toca.__setitem__(i, 1.) for i in range(1, n) if st[i][0] <= 1 or st[i][1] <= 1 or st[i][0] + st[i][2] >= WM // 4 - 1 or st[i][1] + st[i][3] >= HM // 4 - 1]; lib = 1 - cv2.dilate(toca[lab], np.ones((3, 3)))
    hb = None
    if re: a = ga(a, 5); B = B * (1 - a[..., None]) + P * a[..., None]; hb = ga((hh * ga(am, 3)).astype(f32), 5) * p.get('hr', .42); a = np.zeros_like(a)
    _c.pop(p['id'], None); [_c.pop(q) for q in list(_c)[:-1]]; _c[p['id']] = dict(k=k, muro=p.get('muro'), re=bool(re), am=am.astype(f32), mas=None, src=None if f < 0 else (z, c, e, z0), hb=hb, P=P, B=B, Bf=ga(B, 6), a=a, h=hh.astype(f32), c=c / e, acc=acc.astype(f32), lib=lib, im=im, f=f); return _c[p['id']]
# ------------------------------------------------------------ cámara: rayo por píxel contra el relieve de la imagen
class Pose:
    def __init__(k, x=0, y=0, s=1., yaw=0, pit=0, rol=0): cy, sy, cp, sp, cr, sr = C(yaw), S(yaw), C(pit), S(pit), C(rol), S(rol); k.R = np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]], f32) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], f32) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], f32); k.T = np.array([x, y, 0], f32); k.s = s; k.yaw = yaw; k.O = k.R.T @ ((np.array([0, 0, DC], f32) - k.T) / s)
    def rayo(k, px, py): d = np.stack([(px - W / 2) / W - 0, (py - H * YC) / W, np.full_like(px, -DC)], -1) @ k.R; return d
    def toca(k, d, Z): t = (Z - k.O[2]) / d[..., 2]; return k.O[0] + d[..., 0] * t, k.O[1] + d[..., 1] * t
    def pro(k, u, v, Z=0.): X = (np.stack([np.asarray(u, f32), np.asarray(v, f32), np.broadcast_to(np.asarray(Z, f32), np.shape(u))], -1) * k.s) @ k.R.T + k.T; q = DC / (DC - X[..., 2]); return X[..., 0] * q * W + W / 2, X[..., 1] * q * W + H * YC
    def frente(k): return float(k.R[2, 2]) > 0
GX, GY = np.meshgrid((np.arange(W // 4, dtype=f32) + .5) * 4 - .5, (np.arange(H // 4, dtype=f32) + .5) * 4 - .5)
KG, KH0 = .52, .34
def Zs(c, u, v): v = v * 9 / 16; u = np.clip(u, -.62, .62); v = np.clip(v, -.62, .62); return KG * ((c[1] * u + c[2] * v + c[3] * v * v + c[4] * u * v + c[5] * v ** 3 + c[6] * u * u) - 0 * c[0]) - .02
amp = lambda a: cv2.resize(a.astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
def proyecta(L, po, zo):
    """devuelve suelo y personajes vistos desde la cámara. zo=(cx,cy,z): acercamiento dentro de la imagen"""
    KH = KH0 * cl(1.22 - abs(po.yaw) * 1.9, .12, 1); d = po.rayo(GX, GY); u, v = po.toca(d, np.zeros_like(GX)); cx, cy, zz = zo; a = lambda u: (u - 0) / zz + cx * (1 - 1 / zz); b = lambda v: v / zz + cy * (1 - 1 / zz); m = lambda u, v, w, h: ((a(u) + .5) * w - .5, (b(v) * 9 / 16 + .5) * h - .5)
    for i in range(4 if L['hb'] is None else 7):
        Zb = Zs(L['c'], a(u), b(v))
        if L['hb'] is not None: x, y = m(u, v, WM, HM); Zb = Zb + KH * cv2.remap(L['hb'], x.astype(f32), y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        u, v = po.toca(d, Zb)
    mx, my = m(u, v, W0, H0); mx, my = amp(mx), amp(my); B = cv2.remap(L['B'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); dz = np.clip((amp(-Zb) - .06) * 6, 0, 1)[..., None]; B = B + (cv2.remap(L['Bf'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - B) * dz; MB = (mx, my)
    Z = np.zeros_like(GX); u, v = po.toca(d, Z)
    for i in range(7): x, y = m(u, v, WM, HM); Zn = Zs(L['c'], a(u), b(v)) + KH * cv2.remap(L['h'], x.astype(f32), y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); Z = Z + (Zn - Z) * (1. if i < 3 else .7); u, v = po.toca(d, Z)
    mx, my = m(u, v, W0, H0); mx, my = amp(mx), amp(my); P = cv2.remap(L['P'], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.remap(L['a'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); return B, P, al, MB, (mx, my)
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
# ------------------------------------------------------------ letras de la narración
CLAVE = {'plantas', 'zombis', 'sentido', 'pipe', 'inteligentes', 'tontos', 'manejar', 'deporte', 'prohibidos', 'escaleras', 'vuelan', 'tuneles', 'patio', 'ejercito', 'armadas', 'morir', 'cabezon', 'orillita', 'planta', 'sabotaje', 'proyectil', 'nuca', 'explosiones', 'horda', 'cosquillas', 'petaseta', 'logica', 'aliado', 'enemigo', 'despedaza', 'chao', 'siganme'}; GR_ = []
for l in T['lines']:
    g = []
    for w in l['words']:
        if w.get('br') and g: GR_.append(g); g = []
        g.append(w)
    if g: GR_.append(g)
for i, g in enumerate(GR_): g[0]['a'] = g[0]['t'] - .06; g[0]['z'] = min(g[-1]['e'] + .40, GR_[i + 1][0]['t'] - .06 if i + 1 < len(GR_) else 999)
def palabra(w, z, col, _c={}):
    k = (w, z, col)
    if k not in _c: f = fnt(z); b = f.getbbox(w, stroke_width=10); im = Image.new('RGBA', (int(b[2] - b[0]) + 40, int(z * 1.5) + 40)); p = (20 - b[0], 20); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).text((p[0], p[1] + 7), w, font=f, fill=(0, 0, 0, 200), stroke_width=11, stroke_fill=(0, 0, 0, 200)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(4))); ImageDraw.Draw(im).text(p, w, font=f, fill=col, stroke_width=10, stroke_fill=(12, 16, 22)); _c[k] = im
    return _c[k]
brinca = lambda u, d=.42, p=.16: 0. if u <= 0 else (1 + p) * eo(u / d / .6) if u < d * .6 else 1 + p * C((u - d * .6) * 13) * math.exp(-(u - d * .6) * 7)
VI = (1 - .30 * np.clip((((FX / W - .5) * 1.2) ** 2 + ((FY / H - .46) * 1.02) ** 2) * 2.2 - .16, 0, 1))[..., None]; GRA = [np.random.default_rng(i).normal(0, 1, (H // 2, W // 2)).astype(f32) for i in range(6)]; GRA = [tam(g, W, H)[..., None] for g in GRA]
# ------------------------------------------------------------ cámara de cada toma: deriva lenta, empujón en cada palabra fuerte y sacudida en cada explosión
def de(t): return max((p for p in PL if p['t0'] <= t + 1e-6), key=lambda p: p['t0'])
def pose(p, t):
    u = (t - p['t0']) / (p['t1'] - p['t0']); u = cl(u, -.25, 1.25); c = p['cam']; L = lambda k, d=0.: (lambda v: lerp(v[0], v[1], u) if isinstance(v, list) else v)(c.get(k, d)); g = math.radians; s = L('s', .88) + .165; ya, pi_, ro = g(L('yaw')) * .52, g(L('pit')) * .6, g(.35) * S(t * .9); ya += g(.7) * S(t * 1.1); pi_ += g(.5) * S(t * .83 + 1); x, y = .004 * S(t * 1.3), .005 * S(t * 1.6)
    for q in E['titulos']:
        v = t - q[2] - (.15 if q[8] == 'golpe' else .05)
        if q[0] == p['id'] and 0 <= v < .7: s *= 1 + (.030 if q[8] == 'golpe' else .014) * math.exp(-v * 9) * C(v * 22)
    for bt, fu, _ in E['bums']:
        v = t - bt
        if 0 <= v < .9: q = fu * math.exp(-v * 5); x += .016 * q * S(v * 71); y += .014 * q * S(v * 83 + 1); ro += g(1.5) * q * S(v * 59); s *= 1 + .05 * q * C(v * 16)
    return Pose(x, y, max(s, 1.04), ya, pi_, ro)
def zoom(p, t): u = ss(-.05, 1.05, (t - p['t0']) / (p['t1'] - p['t0'])); cx, cy, a, b = p.get('zoom', (0, 0, 1.0, 1.05)); return cx, cy, 1 + (lerp(a, b, u) - 1) * .5
# ------------------------------------------------------------ siluetas reales de los personajes, vistas desde la cámara
def proy(m, M): return cv2.remap(m, (M[0] + .5) * m.shape[1] / W0 - .5, (M[1] + .5) * m.shape[0] / H0 - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
def mascara(L):
    """silueta fina de todo lo que sobresale (en las tomas de una sola superficie se calcula cuando hace falta)"""
    if L['mas'] is None and L['muro']: L['mas'] = L['am']
    if L['mas'] is None: q = fino(L['im'], *L['src'][:3], .06, L['src'][3]) if L['re'] and L['src'] else None; L['mas'] = q[2].astype(f32) if q else L['am']
    return L['mas']
def quien(L, M, pts, rad=.10):
    """silueta de los personajes que están en esos puntos (0..1 de la imagen)"""
    a = mascara(L); w, h = WM // 3, HM // 3; n, lb = cv2.connectedComponents((tam(a, w, h, cv2.INTER_AREA) > .45).astype(np.uint8)); yy, xx = np.mgrid[0:h, 0:w]; s = set()
    for X, Y in pts: d = np.hypot(xx - X * w, yy - Y * h) + 1e6 * (lb == 0); i = int(np.argmin(d)); s |= {int(lb.flat[i])} if d.flat[i] < rad * w else set()
    if not s: return None
    q = tam(cv2.dilate(np.isin(lb, list(s)).astype(f32), np.ones((3, 3))), WM, HM); return proy(a * (q > .3), M)
def sigue(L, X, Y, rad=.22):
    """centro del personaje más cercano a ese punto, en coordenadas de la imagen"""
    a = mascara(L); w, h = WM // 6, HM // 6; q = tam(a, w, h, cv2.INTER_AREA); yy, xx = np.mgrid[0:h, 0:w]; q = q * (np.hypot(xx / w - X, (yy / h - Y) * 16 / 9) < rad); s = q.sum(); return (float((q * xx).sum() / s / w), float((q * yy).sum() / s / h)) if s > 30 else (X, Y)
AMA, VER, ROJ, MOR, CEL, BLA = [hx(c) for c in ('#ffd23a', '#a8f03c', '#ff4630', '#b45cff', '#7fe3ff', '#fff6dc')]
tr = lambda t, a, b, i=.12, o=.14: ss(a, a + i, t) * (1 - ss(b - o, b, t))
def graficos(cp, c, p, t, vi, L, M, tapa, ex):
    """lo que acompaña a cada frase. cp: 'suelo' (por debajo de los personajes) o 'frente'. Devuelve la imagen"""
    n = p['id']; a0, a1 = p['t0'], p['t1']; w = WT; su = cp == 'suelo'
    def sil(pts, col, t0, dur=.55, hasta=None, gr=1.):
        if not su and t0 < t < (hasta or a1) + .05:
            m = quien(L, M, pts)
            if m is not None: gf.contorno(c, m, col, eio((t - t0) / dur), tr(t, t0, hasta or a1, .05, .16) * (1 if t < t0 + dur else .72 + .28 * C((t - t0 - dur) * 9)), gr)
    if n == 's1' and su:
        for i in range(3): v = t - w['k1']['pipe'] - .12 * i; gf.anillo(c, vi, .5, .42, .15 + .75 * eo(v / .9), 12, BLA, .7 * (1 - cl(v / .9)) * (v > 0), None, 1.)
    if n == 's2' and su:
        for i in range(4): v = t - w['k2']['inteligentes'] - .26 * i; gf.anillo(c, vi, .48, .34, .16 + .62 * eo(v / 1.), 13, CEL * .7 + .3, .85 * (1 - cl(v / 1.)) * (v > 0), tapa, 1.)   # ideas que salen de la cabeza
    if n == 's3' and not su:
        a, b = w['k2']['mirenlos'] - .02, w['k2']['no'] - .02; k = tr(t, a, b, .30, .20)
        if k > 0: u = (t - a) / (b - a); e = (t * 30 - 215) / 25; q = eio((u - .34) / .30); X, Y = lerp(.37, .86, q) - .14 * e, lerp(.155, .41, q) - .165 * e; x, y = vi(X, Y, .1); c = gf.lupa(c, float(x), float(y), 232, k, t)
    if n == 's4':
        if su: gf.rafagas(c, t, 4, BLA, .50 * tr(t, a0 + .1, a1, .2, .1), .30, .74, 24, 1, 1.9, tapa)
        X, Y = sigue(L, .72, .52, .45) if not su else (0, 0); sil([(X, Y)], AMA, w['k3']['este'] + .02, .50)
    if n == 's5':
        sil([(.58, .20), (.58, .52)], AMA, a0 + .16, .50)
        if su: gf.rafagas(c, t, 5, BLA, .36 * tr(t, a0 + .1, a1, .2, .1), .10, .74, 20, 1, 1.6, tapa)
    if n == 's6':
        pe = .5553; b = ((t - a0) % pe) / pe; j = int((t - a0) / pe); co = [AMA, VER, CEL, hx('#ff6fc8')]
        if su and t > a0 + .1: gf.disco(c, vi, .5, .56, .62, co[j % 4], .34 * (1 - b) ** 1.5, tapa); [gf.anillo(c, vi, .5, .58, .12 + .85 * eo(b * .5 + .5 * i), 14, co[(j - i) % 4], .8 * (1 - (b * .5 + .5 * i)), tapa) for i in (0, 1)]
    if n == 's7':
        sil([(.80, .45), (.62, .20)], AMA, a0 + .20, .5, w['k4']['escaleras'] + .1)
    if n == 's8':
        if su: gf.rafagas(c, t, 8, BLA, .42 * tr(t, a0 + .1, a1, .2, .1), .08, .92, 18, -1, 1.5, tapa, 1)
        elif t > a0 + .16: X, Y = sigue(L, .60, .45, .4); gf.camino(c, vi, [(.84, .70), (.84, .56), (.84, .43)], e5((t - a0 - .16) / .5), t, CEL, 13, tr(t, a0 + .16, a1, .1, .12))
    if n == 's9' and su: X = lerp(.66, .30, cl((t - a0) / (a1 - a0))); gf.camino(c, vi, [(1.12, .555), (.86, .565), (X + .20, .575)], e5((t - a0 - .1) / .6), t, hx('#ffb765'), 17, .95 * tr(t, a0 + .1, a1, .15, .12), tapa, 0, 0, -1.3)
    if n == 's10' and not su:
        a, b = w['k5']['cruzan'] - .10, w['k5']['estan'] - .02
        if a < t < b: gf.camino(c, vi, [(1.06, .60), (.80, .575), (.50, .605), (.20, .575), (-.05, .60)], eio((t - a) / .95), t, AMA, 27, tr(t, a, b, .06, .16))
        if t > w['k5']['armadas'] - .05: gf.rafagas(c, t, 10, AMA, .5 * tr(t, w['k5']['armadas'] - .05, a1 + .2, .06, .2), .20, .70, 30, 1, 3.)
    if n == 's12' and t > w['k6']['mas'] - .05:
        v = t - w['k6']['mas'] + .05
        if su: [gf.anillo(c, vi, .37, .345, .10 + .055 * i + .17 * muelle(v - .12 * i, .5, .22), 11, AMA, .85 * (1 - .28 * i) * tr(t, a0, a1, .01, .16) * (v > .12 * i), tapa, 1.) for i in range(3)]
    if n == 's13':
        a = w['k6']['orillita'] - .22
        if su and t > a: k = tr(t, a, a1, .3, .15); y = vi(np.float32(.5), np.float32(.765))[1]; c *= 1 - .42 * k * np.clip((float(y) - FY) / 60 + .5, 0, 1)[..., None]; c += (np.exp(-((FY - float(y) - 16) / 26) ** 2) * .30 * k)[..., None] * AMA; gf.camino(c, vi, [(1.05, .955), (.72, .925), (.40, .945), (.05, .92)], eio((t - a) / 1.0), t, AMA, 21, k, tapa)
    if n == 's14': sil([(.52, .45)], ROJ, w['k7']['sabotaje'] - .02, .45, None, 1.3)
    if n == 's15' and su: gf.rafagas(c, t, 15, VER, .55 * tr(t, w['k8']['cuando'] - .05, a1 + .1, .1, .1), .16, .84, 16, 1, 1.8, tapa)
    if n == 's16' and not su:
        q, r = w['k8']['pega'], w['k8']['nuca']; X, Y = sigue(L, .52, .36, .2)
        if q - .55 < t < a1: gf.camino(c, vi, [(-.04, Y - .06), (X * .5, Y - .105), (X - .13, Y - .012)], eio((t - q + .55) / .55), t, VER, 17, tr(t, q - .55, r + .35, .08, .15))
        x, y = vi(X - .13, Y - .012, .1); [gf.impacto(c, float(x), float(y), t - b, 92, AMA) for b in (q, r)]
    if n == 's17' and not su:
        v = E['bums'][0][0] - t
        if v > 0: X, Y = .52, .50; [gf.anillo(c, vi, X, Y, .20 + .85 * cl((v - .10 * i) / 1.05), 10 + 6 * i, ROJ if i % 2 == 0 else AMA, .9 * (1 - cl((v - .10 * i) / 1.1)) * (v > .02), None, 1.) for i in range(3)]
    if n == 's18' and not su and t > w['k9']['media'] - .05:
        k = tr(t, w['k9']['media'] - .05, a1, .1, .14); e = e5((t - w['k9']['media'] + .05) / .4); P = lambda X, Y: [float(v) for v in vi(X, Y, .08)]; m = .44; Q = gf.Lienzo(); Q.lin([P(.115, m - .25 * e), P(.065, m - .25 * e), P(.065, m + .25 * e), P(.115, m + .25 * e)], 15, 10); Q.lin([P(.065, m), P(.030, m)], 15, 10); Q.pega(c, hx('#ffb43a'), v=k)
    if n == 's19': sil([(.55, .14), (.55, .77)], VER, max(E['bums'][2][0] + .42, w['k9']['a'] - .05), .50, None, 1.1)
    if n == 's20':
        if su: gf.disco(c, vi, .55, .60, .55, MOR, .30 * (.7 + .3 * S(t * 5)) * tr(t, a0, a1 + .3, .5, .1), tapa); [gf.anillo(c, vi, .56, .625, .10 + .75 * (((t - a0) / 1.1 + i / 2) % 1), 13, MOR, .8 * (1 - ((t - a0) / 1.1 + i / 2) % 1) * (t > a0 + .2), tapa) for i in (0, 1)]
        sil([(.55, .48)], MOR * .8 + .2, w['k10']['petaseta'] - .06, .5, None, 1.2)
    if n == 's21': sil([(.53, .45)], AMA, w['k10']['logica'] - .02, .45, w['k11']['porque'] - .02, 1.1)
    if n == 's22' and su: [gf.anillo(c, vi, .48, .585, .08 + .62 * (1 - ((t - a0) * .95 + i / 3) % 1), 15, MOR if i % 2 else hx('#ff5ad0'), .95 * S((((t - a0) * .95 + i / 3) % 1) * math.pi), tapa) for i in range(3)]
    if n == 's24' and su: v = t - w['k12']['siganme']; [gf.anillo(c, vi, .5, .245, .30 + .60 * eo((v - .2 * i) / 1.), 11, AMA, .7 * (1 - cl((v - .2 * i) / 1.)) * (v > .2 * i), None, .6) for i in range(3)]
    return c
def escena(p, t):
    po, zo = pose(p, t), zoom(p, t); L = capas(p, t); tipo = p['tipo']; q = TIPO[tipo]; vi = gf.Vista(po, zo); ex = (0, None)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < 1.6 and p['t0'] - .3 <= t: e = fu * math.exp(-v * 3.4); ex = max(ex, (e, hx(co)), key=lambda q: q[0])
    B, P, al, MB, MP = proyecta(L, po, zo); M = MB if L['re'] else MP; ry = rayos(t, po)[..., None] * np.array(q['ray'], f32); c = B + ry * .34 * (1 - B * .5)
    if ex[0] > .01: c = c * (1 + .55 * ex[0]) + ex[1] * ex[0] * .12; P = P * (1 + .45 * ex[0])
    ni = cv2.remap(NI, ((GX * .30 + t * 9 - po.yaw * 120) % 511).astype(f32), ((GY * .42 + t * 3) % 511).astype(f32), cv2.INTER_LINEAR); ni = amp(np.clip(ni - .42, 0, 1) * 1.5 * np.clip(1.15 - GY / H * 1.15, .06, 1))[..., None]; c = c + (np.array(q['ray'], f32) * .55 - c) * ni * (.24 if tipo != 'dia' else .09)
    ti = [k for k in E['titulos'] if k[0] == p['id'] and k[2] < t < k[3]]; hay = p['id'] in CON or any(k[9] == 'atras' for k in ti); tapa = (np.maximum(al, proy(mascara(L), M)) if L['re'] else al) if hay else None
    c = graficos('suelo', c, p, t, vi, L, M, tapa, ex)
    for k in ti:
        if k[9] == 'atras': G = gf.titulo(k, vi, t); G and gf.pon(c, G, tapa)
    c = c * (1 - al[..., None]) + (P + ry * .16) * al[..., None]; c = graficos('frente', c, p, t, vi, L, M, tapa, ex)
    for k in ti:
        if k[9] == 'frente':
            G = gf.titulo(k, vi, t); G and gf.pon(c, G, None)
            if k[1] == '¿TONTOS?' and G: x0, y0, x1, y1 = G[1]; gf.tacha(c, x0 - 14, (y0 + y1) / 2 + 52, x1 + 14, (y0 + y1) / 2 - 50, e5((t - WT['k2']['tontos'] - .02) / .22), 44, ROJ)
            if k[8] == 'golpe' and G: v = t - k[2] - .13; 0 < v < .25 and gf.anillo(c, vi, k[4], k[5], .30 + 1.2 * v, 10 * (1 - v * 4) + 1, BLA, .5 * (1 - v * 4), None, .5)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < .55: c = gf.onda(c, W * .5, H * .47, 200 + 3300 * v, 150, 60 * fu * (1 - v / .55))
    aire(c, t, tipo, po, 0); s = tam(np.minimum(c, 1.5), W // 4, H // 4, cv2.INTER_AREA); lm = s.max(2, keepdims=True); br = s * np.clip((lm - .80) / .35, 0, 1); g = ga(br, 5) * .5 + ga(br, 16) * .5; c = c + tam(g, W, H) * (.26 + .5 * ex[0]); return c * VI, po, ex
CON = {'s2', 's4', 's5', 's6', 's8', 's9', 's12', 's13', 's15', 's20', 's22'}   # tomas con gráficos por debajo de los personajes
# ------------------------------------------------------------ transiciones: antes, después (segundos en que conviven las dos escenas)
DUR = dict(pasto=(.30, .36), latigo=(.14, .26), sube=(.14, .28), baja=(.14, .28), tunel=(.18, .32), iris=(.05, .42), barrido=(.12, .34), amanece=(.16, .44), anochece=(.16, .44), destello=(0, .12), corte=(0, 0), abre=(0, 0))
PUN = dict(s6=(.5, .50), s15=(.5, .45), s20=(.55, .46), s3=(.5, .40), s10=(.32, .58), s22=(.5, .48)); COL = dict(s5=AMA, s6=hx('#ff6fc8'), s15=VER, s16=VER, s19=hx('#ff9a2a'), s20=MOR)
def cuadro(f):
    t = f / FPS; p = de(t)
    for j in range(1, len(PL)):
        q = PL[j]; e = q['ent']; a, b = DUR[e]
        if not (a + b and q['t0'] - a <= t < q['t0'] + b): continue
        k = (t - q['t0'] + a) / (a + b); an = PL[j - 1]; x, y = [v * m for v, m in zip(PUN.get(q['id'], (.5, .5)), (W, H))]; co = COL.get(q['id'], AMA)
        if e == 'pasto': c, po, ex = escena(p, t); return gf.pasto(c, 1 - (q['t0'] - t) / a if t < q['t0'] else 1 - (t - q['t0']) / b, t, q['tipo'] == 'noche'), p, po, ex
        A, _, x1 = escena(an, t); B, po, x2 = escena(q, t); ex = max(x1, x2, key=lambda q: q[0])
        if e == 'latigo': c = gf.desplaza(A, B, k, q.get('dir', 1), 0)
        elif e == 'sube': c = gf.desplaza(A, B, k, 0, -1)
        elif e == 'baja': c = gf.desplaza(A, B, k, 0, 1)
        elif e == 'barrido': c = gf.barrido(A, gf.acerca(B, 1.10 - .10 * eo(k), W / 2, H / 2), k, co)
        elif e == 'iris': c = gf.iris(A, gf.acerca(B, 1.22 - .22 * eo(k), x, y), k, x, y, co)
        elif e in ('amanece', 'anochece'): c = gf.luz(A, B, eio(k) * .6 + k * .4, hx('#ffd98a') if e == 'amanece' else hx('#5a7bd8'))
        elif e == 'destello': c = A * (1 - k) + B * k
        else: m = a / (a + b); v = ei(k / m) if k < m else 0; r = 1 - eo((k - m) / (1 - m)) if k >= m else 1; w = ss(m - .10, m + .12, k); X = gf.radial(gf.acerca(A, 1 + 1.3 * v, x, y), .30 * v, x, y) if w < 1 else 0; Y = gf.radial(gf.acerca(B, 1 + .55 * r, W / 2, H / 2), .24 * r, W / 2, H / 2) if w > 0 else 0; c = X * (1 - w) + Y * w + np.array(TIPO[q['tipo']]['ray'], f32) * .42 * math.exp(-((k - m) / .13) ** 2)
        return c, p, po, ex
    c, po, ex = escena(p, t); return c, p, po, ex
# ------------------------------------------------------------ narración en pantalla: cada palabra entra cuando Pipe la dice; se acomoda al lado libre
def lado(a, b):
    """0 nadie, -1 Pipe a la izquierda, 1 a la derecha, 2 al centro"""
    for x in E['pipe']:
        if min(b, x[1] + .1) - max(a, x[0] - .1) > .30 * (b - a): return 2 if abs(x[2] - .5) < .05 else 1 if x[2] > .5 else -1
    return 0
for g in GR_: g[0]['y'] = 1235 if de(g[0]['t'] + .1)['id'] == 's13' else None; g[0]['l'] = lado(g[0]['a'], min(g[-1]['e'] + .2, g[0]['z']))
def subt(im, t):
    g = next((g for g in GR_ if g[0]['a'] <= t < g[0]['z']), None)
    if not g: return
    la = g[0]['l']; an, cx, cy = ((960, W / 2, 1505), (585, 330, 1480), (985, W / 2, 1610), (600, 735, 1480))[la] if la >= 0 else (600, 735, 1480); cy = g[0]['y'] or cy; cv_ = [nz(w['w']) in CLAVE for w in g]; z = 88 if la != 2 else 80
    while True:
        zz = [int(z * (1.20 if k else 1)) for k in cv_]; ln = [[]]; x = 0
        for i, w in enumerate(g):
            v = fnt(zz[i]).getlength(w['w'])
            if ln[-1] and x + v > an: ln.append([]); x = 0
            ln[-1].append((i, x, v)); x += v + z * .33
        if (max(q[-1][1] + q[-1][2] for q in ln) <= an and len(ln) <= (1 if la == 2 else 2 if la == 0 else 3)) or z < 50: break
        z -= 3
    hl = z * 1.16
    for r, q in enumerate(ln):
        tot = q[-1][1] + q[-1][2]
        for i, x, v in q:
            w = g[i]; u = t - w['t'] + .05
            if u <= 0: continue
            on = t < w['e'] + .05; col = (255, 206, 46) if cv_[i] else (255, 255, 255) if not on else (190, 255, 110); k = muelle(u, .20, .09); s = palabra(w['w'], zz[i], col); s = s.resize((max(1, int(s.width * k)), max(1, int(s.height * k))), Image.BICUBIC); s = s.rotate((1 - cl(u / .16)) * 9, Image.BICUBIC, True) if u < .16 else s
            im.alpha_composite(s, (int(max(0, cx - tot / 2 + x + v / 2 - s.width / 2)), int(cy + (r - (len(ln) - 1) / 2) * hl + (1 - eo(u / .18)) * 26 - s.height / 2)))
def revela(c):
    """color final común a todo el video: negros profundos, luces cálidas y contraste de cine"""
    c = np.clip(c, 0, 1.6); c = np.where(c > .86, .86 + .14 * np.tanh((c - .86) / .14 * .75) / .92, c); c = np.clip(c, 0, 1); s = c * c * (3 - 2 * c); c = c * .62 + s * .38; l = (c @ np.array([.3, .59, .11], f32))[..., None]; c = l + (c - l) * 1.10; return c * (1 + (np.array([1.02, 1.0, .965], f32) - 1) * l) + (1 - l) ** 3 * np.array([-.004, .001, .016], f32)
def listo(f):
    t = f / FPS; c, p, po, ex = cuadro(f); tipo = p['tipo']; q = next((q for q in E['pipe'] if q[0] <= t < q[1] + .24), None)
    if q and (im := pipe_capa(f)) is not None:
        a, b, x, y, h = q; k = 1. if a < 0 else muelle(t - a, .36, .10); s = ei((t - b) / .22) if t > b else 0; y2 = y + (1 - k) * h * 1.12 + s * h * 1.15; x = (x + .06 * float(np.clip(po.yaw, -.2, .2))) * W; k < .05 or contacto(c, x, y + s * h, h * cl(k)); pipe(c, im, x, y2, h, tipo, ex, np.ones((H, W), f32))
    aire(c, t, tipo, po, 1)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < 1.5:
            for i in range(int(46 * fu)): g = 6.283 * az(i, bt); s_ = 260 + 1250 * az(i, 3); x, y = W * .5 + C(g) * s_ * v * (1 - .22 * v), H * .43 + S(g) * s_ * v * (1 - .22 * v) + 380 * v * v; punto(c, x, y, 3 + 7 * az(i, 5), hx(co) * .7 + .3, 1.1 * (1 - v / 1.5) ** 1.5)
    c = revela(c); fl = 0; cf = np.ones(3, f32)
    for bt, fu, co in E['bums']:
        v = t - bt
        if 0 <= v < .18 and .50 * fu * (1 - v / .18) ** 2 > fl: fl = .50 * fu * (1 - v / .18) ** 2; cf = hx(co) * .35 + .65
    c = c + (cf - c) * fl + GRA[f % 6] * .010
    if t > E['fin'] - .5: c = c * (1 - .97 * ss(E['fin'] - .48, E['fin'] - .05, t))
    im = Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype('uint8')).convert('RGBA'); subt(im, t); return im.convert('RGB')
if __name__ == '__main__':
    if B_ == 'x':
        for n in A_.split(','): listo(int(n)).save(f'{OUT}_{int(n):05d}.jpg', quality=93)
    else:
        a, b = int(A_), int(B_); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', f'{OUT}_{a:05d}.mp4'], stdin=subprocess.PIPE)
        for n in range(a, b): ff.stdin.write(listo(n).tobytes())
        ff.stdin.close(); ff.wait(); print('tramo', a, b, flush=True)
