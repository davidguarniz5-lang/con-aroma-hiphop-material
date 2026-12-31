"""Motion graphics de «Plantas contra Zombis, si tuviera sentido». Todo vive DENTRO de la escena: los títulos son letras con cuerpo que
siguen a la cámara y pueden pasar por detrás de los personajes; los contornos se dibujan sobre la silueta real; las flechas van por el suelo.
Los colores salen del propio juego: girasol, pasto, tierra, Petaseta. Nada aparece sin una palabra o una acción que lo pida."""
import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from vivo import f32, ga, tam, corre
W, H = 1080, 1920; S, C = math.sin, math.cos; PI2 = 2 * math.pi
cl = lambda x, a=0., b=1.: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(cl((x - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k
eo = lambda k: 1 - (1 - cl(k)) ** 3; ei = lambda k: cl(k) ** 3; e5 = lambda k: 1 - (1 - cl(k)) ** 5; eio = lambda k: (lambda k: 4 * k ** 3 if k < .5 else 1 - (2 - 2 * k) ** 3 / 2)(cl(k))
az = lambda *k: (lambda v: v - math.floor(v))(S(sum(q * m for q, m in zip(k, (12.9898, 78.233, 37.719, 91.7))) + .5) * 43758.5453)
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], f32)
muelle = lambda u, d=.34, p=.18: 0. if u <= 0 else (1 + p) * eo(u / d / .6) if u < d * .6 else 1 + p * C((u - d * .6) * 15) * math.exp(-(u - d * .6) * 8)
FX, FY = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); F = [None]
def fnt(z, _c={}):
    if z not in _c: _c[z] = ImageFont.truetype(F[0], z)
    return _c[z]
# cara arriba, cara abajo, canto
TEMA = dict(oro=('#fff27a', '#ffb81c', '#7a3b06'), planta=('#e4ff6e', '#6fd31a', '#1d5a10'), peligro=('#ff9a6b', '#ee2a1e', '#5c0a12'), morado=('#e7a6ff', '#8a35e0', '#2c0d5e'), crema=('#ffffff', '#ffe9b8', '#6b3a17'),
            cielo=('#ffffff', '#7fdcff', '#1c4f9c'), tierra=('#ffd08a', '#c9782c', '#4a2410'), fuego=('#fff08a', '#ff7a18', '#6e1606'), fiesta=('#ffe1ff', '#ff5fc4', '#5b1290'))
FIESTA = [('#ffe37a', '#ff9a1c'), ('#c8ff8a', '#3fcf3a'), ('#a8f0ff', '#2fa4ff'), ('#ffc2f2', '#ff4fb4')]
def letra(ch, z, tema, k=0, _c={}):
    """una letra con volumen: canto grueso, borde oscuro, cara con degradado y brillo. Devuelve RGBA premultiplicado"""
    q = (ch, z, tema, k)
    if q in _c: return _c[q]
    f = fnt(z); c1, c2, c3 = TEMA[tema]; c1, c2 = FIESTA[k % 4] if tema == 'fiesta' else (c1, c2); b = f.getbbox(ch); st = max(6, int(z * .055)); de = int(z * .10); p = st + 8; w, h = int(b[2] - b[0]) + 2 * p, int(z * 1.18) + 2 * p + de; o = (p - b[0], p); R = lambda c, m=1.: tuple(int(v) for v in np.clip(hx(c) * 255 * m, 0, 255)); im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); os_ = R(c3, .34)
    for i in range(de, -1, -1): d.text((o[0], o[1] + i), ch, font=f, fill=R(c3), stroke_width=st, stroke_fill=os_ if i > de - 3 else R(c3, .72 + .55 * (1 - i / de)))
    d.text(o, ch, font=f, fill=os_, stroke_width=max(3, st // 2), stroke_fill=os_); m = Image.new('L', (w, h)); ImageDraw.Draw(m).text(o, ch, font=f, fill=255); m = np.asarray(m, f32) / 255; y = np.clip((np.arange(h, dtype=f32) - p - z * .20) / (z * .82), 0, 1)[:, None, None]; g = hx(c1) * (1 - y) + hx(c2) * y
    e = ga(m, z * .018); lu = np.clip(m - corre(e, z * .012, z * .020), 0, 1)[..., None]; so = np.clip(m - corre(e, -z * .010, -z * .020), 0, 1)[..., None]; br = np.clip(.5 - (y - .42 + .06 * np.sin(np.arange(w, dtype=f32) / w * 3.)[None, :, None]) * 14, 0, 1); g = g * (1 + .13 * br) + lu * .42 - so * .20; A = np.asarray(im, f32) / 255; rgb = A[..., :3] * (1 - m[..., None]) + np.clip(g, 0, 1.12) * m[..., None]; a = np.maximum(A[..., 3], m); _c[q] = np.dstack([rgb * a[..., None], a]).astype(f32); return _c[q]
class Vista:
    """de coordenadas de la imagen original (0..1) a la pantalla, con la cámara de ese instante"""
    def __init__(k, po, zo): k.po, (k.cx, k.cy, k.z) = po, zo
    def uv(k, X, Y): i = 1 - 1 / k.z; return ((np.asarray(X, f32) - .5) - k.cx * i) * k.z, ((np.asarray(Y, f32) - .5) * 16 / 9 - k.cy * i) * k.z
    def __call__(k, X, Y, Z=0.): return k.po.pro(*k.uv(X, Y), Z)
def anima(est, i, n, u, z, t):
    """(dx, dy, tamaño, giro, opacidad) de la letra i, con u = segundos desde que entra el título"""
    if est == 'golpe': k = u / .15; s = 1 + 1.5 * (1 - cl(k)) ** 2 if k < 1 else 1 + .10 * C((u - .15) * 34) * math.exp(-(u - .15) * 13); return 0, 0, s, 0, cl(u / .07)
    v = u - i * min(.045, .26 / max(1, n))
    if est == 'cae': k = cl(v / .30); y = -(1 - k * k) * z * 2.1 if v < .30 else -abs(S((v - .30) * 11)) * z * .20 * math.exp(-(v - .30) * 9); return 0, y, 1, (1 - k) * (-1) ** i * .35, cl(v / .06)
    if est == 'salta': return 0, 3 * S(t * 3 + i), muelle(v), (1 - cl(v / .3)) * .5 * (-1) ** i, cl(v / .05)
    if est == 'desliza': k = e5(v / .42); return (1 - k) * W * .95, 0, 1 + .25 * (1 - k), 0, cl(v / .08)
    if est == 'escalera': v = u - i * .055; return 0, -(i - (n - 1) / 2) * z * .125 - (1 - muelle(v, .26, .25)) * z * .55, muelle(v, .26, .22), 0, cl(v / .05)
    if est == 'flota': k = eo(v / .55); return 7 * S(t * 2.1 + i), (1 - k) * z * 1.2 + z * .055 * S(t * 3.1 + i * .8), .75 + .25 * k, .07 * S(t * 2.4 + i * 1.3), cl(v / .15)
    if est == 'crece': m = ss(0, 1, i / max(1, n - 1)); return 0, 0, (.62 + .62 * m) * muelle(u - i * .06, .4, .28) * (1 + .03 * S(t * 5 + i)), .04 * S(t * 3 + i), cl(v / .05)
    if est == 'brota': v = u - i * .05; k = muelle(v, .42, .14); return 0, (1 - k) * z * .95, 1, .10 * (1 - cl(v / .4)) * (-1) ** i, 1. if v > 0 else 0.
    if est == 'baila': b = abs(S(t * PI2 * 1.45 + i * .55)); return 0, -b * z * .16, muelle(v) * (1 + .04 * b), .13 * S(t * PI2 * .725 + i * .5), cl(v / .05)
    if est == 'cosquilla': q = .4 + .6 * abs(S(t * 2.2)); return 4 * q * S(t * 41 + i * 2), 6 * q * S(t * 37 + i * 1.7), muelle(v), .075 * q * S(t * 44 + i * 2.3), cl(v / .05)
    return 0, 0, 1, 0, 1
def titulo(q, vi, t):
    """capa RGBA premultiplicada (con su recuadro) del título q en el instante t, o None"""
    _, tx, a, b, X, Y, z, tema, est, _ = q; u = t - a; r = b - t
    if u <= 0 or r <= 0: return None
    f = fnt(z); L = [f.getlength(tx[:i]) for i in range(len(tx) + 1)]; n = len(tx); L0 = L[-1]; cre = est == 'crece'
    if cre: an = [(L[i + 1] - L[i]) * (.62 + .62 * ss(0, 1, i / (n - 1))) for i in range(n)]; L = [0] + list(np.cumsum(an)); L0 = L[-1]
    esc = min(1., W * .87 / L0) * (1 + .022 * u) / 1.07; po = vi.po; U, V = (X - .5) / 1.07, (Y - .5) * 16 / 9 / 1.07; incl = .05 * S(t * 1.1 + a); lad = (.10 if X < .5 else -.10 if X > .5 else .055) * C(t * .8 + a); O = np.zeros((H, W, 4), f32); c = [W, H, 0, 0]; sal = ei(1 - r / .13) if r < .13 else 0.
    for i, ch in enumerate(tx):
        if ch == ' ': continue
        dx, dy, s, g, al = anima(est, i, n, u, z, t)
        if al <= .01 or s <= .02: continue
        I = letra(ch, z, tema, i); h, w = I.shape[:2]; s *= 1 - sal; al *= 1 - sal * .6; cx, cy = (L[i] + L[i + 1] - L0) / 2 + dx, dy; e = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], f32) * s; R = np.array([[C(g), -S(g)], [S(g), C(g)]], f32); e = (e @ R.T + (cx, cy)) * esc / W
        x3 = e[:, 0] * C(lad); z3 = .05 - e[:, 0] * S(lad) - e[:, 1] * incl * .5; x, y = po.pro(U + x3, float(V) + e[:, 1], z3); x0, y0, x1, y1 = int(max(0, x.min() - 2)), int(max(0, y.min() - 2)), int(min(W, x.max() + 3)), int(min(H, y.max() + 3))
        if x1 <= x0 or y1 <= y0: continue
        M = cv2.getPerspectiveTransform(np.array([[-.5, -.5], [w - .5, -.5], [w - .5, h - .5], [-.5, h - .5]], f32), np.stack([x - x0, y - y0], 1).astype(f32)); G = cv2.warpPerspective(I, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR) * al
        if est == 'brota': yb = float(po.pro(np.float32(U), np.float32(float(V) + z * esc / W * .50), .05)[1]) - y0; G = G * np.clip((yb - np.arange(y1 - y0, dtype=f32)) / 5 + .5, 0, 1)[:, None, None]
        D = O[y0:y1, x0:x1]; D *= 1 - G[..., 3:]; D += G; c = [min(c[0], x0), min(c[1], y0), max(c[2], x1), max(c[3], y1)]
    return (O, c) if c[2] > c[0] else None
def pon(c, T, tapa=None, golpe=0.):
    """pega un título con su sombra; tapa: silueta que queda por delante (y que le da sombra)"""
    O, (x0, y0, x1, y1) = T; m = 60; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m); D = c[y0:y1, x0:x1]; G = O[y0:y1, x0:x1]; a = G[..., 3]; h, w = a.shape; q = tam(a, w // 3, h // 3, cv2.INTER_AREA); so = tam(np.clip(ga(corre(q, 9, 10), 6) * .60 + ga(corre(q, 3, 5), 2.2) * .35, 0, .8), w, h)[..., None]
    fr = 1. if tapa is None else 1 - tapa[y0:y1, x0:x1, None]; D *= 1 - so * fr * np.array([.95, .90, .72], f32); al = a[..., None] * fr
    if tapa is not None: t_ = tam(tapa[y0:y1, x0:x1], w // 3, h // 3, cv2.INTER_AREA); al_s = tam(ga(corre(t_, 6, 6), 4.5), w, h)[..., None] * .55; G = G * np.concatenate([1 - al_s * np.array([.9, .85, .7], f32), np.ones_like(al_s)], 2)
    D *= 1 - al; D += np.clip(G[..., :3], 0, 1.15) * fr * (1 + golpe)
# ------------------------------------------------------------ contorno que se dibuja solo sobre la silueta real
def contorno(c, m, col, k, v=1., gr=1.):
    """k 0..1: cuánto se ha dibujado; v: intensidad"""
    ys, xs = np.nonzero(tam(m, W // 8, H // 8, cv2.INTER_AREA) > .4)
    if len(xs) < 12 or v <= .01: return
    x0, x1, y0, y1 = max(0, xs.min() * 8 - 60), min(W, xs.max() * 8 + 68), max(0, ys.min() * 8 - 60), min(H, ys.max() * 8 + 68); q = m[y0:y1, x0:x1]; K = lambda n: cv2.getStructuringElement(2, (n, n)); e0 = cv2.dilate(q, K(int(7 * gr) | 1)); e1 = cv2.dilate(q, K(int(19 * gr) | 1)); an = np.clip(ga(e1, 1.0) - ga(e0, .8), 0, 1); cx, cy = xs.mean() * 8 - x0, ys.mean() * 8 - y0; h, w = q.shape
    A = (np.arctan2(FY[:h, :w] - cy, FX[:h, :w] - cx) / PI2 + .25) % 1; vis = np.clip((k * 1.06 - A) * 26, 0, 1) if k < 1 else 1.; cab = np.exp(-((A - k) / .030) ** 2) * (k < 1); li = (an * vis)[..., None] * v; D = c[y0:y1, x0:x1]; D *= 1 - li * .95; D += li * (col * 1.05 + .10 * an[..., None] + cab[..., None] * 1.1 if k < 1 else col * 1.05 + .08); gl = tam(ga(tam((an * vis).astype(f32), max(1, w // 4), max(1, h // 4), cv2.INTER_AREA), 5), w, h)[..., None] * v; D += gl * col * .75 * (1 - np.clip(q[..., None], 0, 1) * .6)
# ------------------------------------------------------------ dibujo de líneas con borde
class Lienzo:
    def __init__(k): k.a = np.zeros((H, W), np.uint8); k.b = np.zeros((H, W), np.uint8)
    def pol(k, p, w=0): p = (np.asarray(p, f32) * 16).round().astype(np.int32); cv2.fillPoly(k.a, [p], 255, cv2.LINE_AA, 4); cv2.polylines(k.b, [p], True, 255, w or 12, cv2.LINE_AA, 4); cv2.fillPoly(k.b, [p], 255, cv2.LINE_AA, 4)
    def lin(k, p, g, w=8): p = (np.asarray(p, f32) * 16).round().astype(np.int32); cv2.polylines(k.a, [p], False, 255, int(g), cv2.LINE_AA, 4); cv2.polylines(k.b, [p], False, 255, int(g + w), cv2.LINE_AA, 4)
    def pega(k, c, col, bo=(.07, .06, .10), v=1., tapa=None, brillo=.35):
        ys = np.nonzero(k.b.max(1))[0]
        if not len(ys): return
        y0, y1 = max(0, ys[0] - 40), min(H, ys[-1] + 41); a, b = k.a[y0:y1].astype(f32) / 255, k.b[y0:y1].astype(f32) / 255; fr = v if tapa is None else v * (1 - tapa[y0:y1]); D = c[y0:y1]; so = ga(corre(b, 8, 10), 7)[..., None] * (fr if np.isscalar(fr) else fr[..., None]); D *= 1 - so * .40; b = (b * fr)[..., None]; a = (a * fr)[..., None]; D *= 1 - b; D += b * np.array(bo, f32); D *= 1 - a; D += a * col
        if brillo: D += tam(ga(tam(a[..., 0], W // 4, (y1 - y0) // 4, cv2.INTER_AREA), 6), W, y1 - y0)[..., None] * col * brillo
def camino(c, vi, pts, k, t, col, g=17, v=1., tapa=None, cola=0., punta=1, vel=1.5):
    """flecha de guiones que avanza por el suelo de la escena. pts en coordenadas de la imagen"""
    P = np.array(pts, f32); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P * (1, 16 / 9), axis=0).T))]; s = np.linspace(0, 1, 160); X = np.interp(s * d[-1], d, P[:, 0]); Y = np.interp(s * d[-1], d, P[:, 1])
    if len(P) > 2: kx = np.ones(13) / 13; X, Y = [np.convolve(np.pad(q, 6, mode='edge'), kx, 'valid') for q in (X, Y)]
    x, y = vi(X, Y, .012); Q = np.stack([x, y], 1); L = Lienzo(); lar = d[-1] * W; n = max(3, int(lar / 74)); fin = k - (.045 if punta else 0)
    for i in range(-1, n + 1):
        a = (i + (t * vel) % 1) / n; b = a + .56 / n; a, b = max(a, cola), min(b, fin)
        if b - a > .10 / n: i0, i1 = int(a * 159), max(int(a * 159) + 1, int(b * 159)); L.lin(Q[i0:i1 + 1], g)
    if punta and k > .04: i = min(159, int(k * 159)); p = Q[i]; r = p - Q[max(0, i - 9)]; r = r / (np.hypot(*r) + 1e-3); o = np.array([-r[1], r[0]]); z = g * 2.5; L.pol([p + r * z * .55, p - r * z * .75 + o * z * .85, p - r * z * .35, p - r * z * .75 - o * z * .85])
    L.pega(c, col, v=v, tapa=tapa)
def anillo(c, vi, X, Y, r, g, col, v=1., tapa=None, chato=.42, z=.01):
    """onda en el suelo, en la perspectiva de la escena"""
    if v <= .01 or r <= 0: return
    a = np.linspace(0, PI2, 73); x, y = vi(X + np.cos(a) * r, Y + np.sin(a) * r * chato * 9 / 16, z); m = np.zeros((H // 2, W // 2), np.uint8); cv2.polylines(m, [(np.stack([x, y], 1) * 8).round().astype(np.int32)], True, 255, max(1, int(g / 2)), cv2.LINE_AA, 4); m = m.astype(f32) / 255; m = np.clip(m + ga(m, 7) * .9, 0, 1.4); m = tam(m, W, H) * v; m = m if tapa is None else m * (1 - tapa); m = m[..., None]; c *= 1 - np.clip(m, 0, 1) * .55; c += m * col
def disco(c, vi, X, Y, r, col, v, tapa=None, chato=.42):
    x, y = vi(X, Y, .0); q = np.exp(-(((FX - x) / (r * W)) ** 2 + ((FY - y) / (r * W * chato)) ** 2) * 1.4); q = q if tapa is None else q * (1 - tapa); c += (q * v)[..., None] * col
def rafagas(c, t, sem, col, v, y0=.1, y1=.8, n=26, dir=1, vel=2.6, tapa=None, vert=0):
    """líneas de velocidad con punta afilada"""
    m = np.zeros((H // 2, W // 2), f32); A, B = (H, W) if not vert else (W, H)
    for i in range(n):
        p = (az(i, sem) + t * vel * (.7 + .6 * az(i, sem, 2))) % 1.5 - .25; p = p if dir > 0 else 1 - p; l = .10 + .22 * az(i, sem, 3); y = lerp(y0, y1, az(i, sem, 4)); g = .8 + 2.2 * az(i, sem, 5) ** 2; q = [(p * B, y * A - g), ((p - l * dir) * B, y * A), (p * B, y * A + g)]; q = [(b, a) for a, b in q] if vert else q; cv2.fillConvexPoly(m, (np.array(q) * 8).round().astype(np.int32), .35 + .65 * az(i, sem, 6), cv2.LINE_AA, 4)
    m = tam(ga(m, .7), W, H) * v; m = m if tapa is None else m * (1 - tapa); c += m[..., None] * col
def impacto(c, x, y, u, r, col, n=12, d=.42):
    """estrella de golpe: entra de golpe, gira un poco y se abre en rayas"""
    if not 0 <= u < d: return
    k = u / d; L = Lienzo(); a0 = .3 * k; R = r * (.5 + .7 * e5(k * 2.2)); p = [(x + C(a0 + i * math.pi / n) * R * (1 if i % 2 == 0 else .50 + .08 * az(i)), y + S(a0 + i * math.pi / n) * R * (1 if i % 2 == 0 else .50 + .08 * az(i))) for i in range(2 * n)]; v = 1 - ss(.45, 1, k)
    if k < .62: L.pol(p, 10); L.pega(c, col, v=v, brillo=.7); L = Lienzo(); L.pol([(x + (a - x) * .56, y + (b - y) * .56) for a, b in p], 1); L.pega(c, np.ones(3, f32), bo=(1, 1, 1), v=v, brillo=.3)
    L = Lienzo()
    for i in range(n): a = a0 + (i + .5) * PI2 / n; r0, r1 = r * lerp(.9, 2.1, e5(k)), r * lerp(1.2, 2.3, e5(k * 1.3)); L.lin([(x + C(a) * r0, y + S(a) * r0), (x + C(a) * r1, y + S(a) * r1)], max(2, 11 * (1 - k)), 6)
    L.pega(c, col, v=1 - k ** 3, brillo=.5)
def tacha(c, x0, y0, x1, y1, k, g, col):
    """brochazo que cruza una palabra"""
    if k <= 0: return
    n = 26; s = np.linspace(0, k, n); X = x0 + (x1 - x0) * s; Y = y0 + (y1 - y0) * s + np.sin(s * 5) * 9; w = g * (.55 + .45 * np.sin(np.clip(s * 1.1, 0, 1) * math.pi) ** .5) * (.92 + .16 * np.array([az(i, 9) for i in range(n)])); L = Lienzo(); L.pol(np.r_[np.stack([X, Y - w / 2], 1), np.stack([X, Y + w / 2], 1)[::-1]], 12); L.pega(c, col, brillo=.3)
def lupa(c, x, y, r, k, t):
    """círculo de enfoque: acerca y aclara lo que Pipe pide mirar; alrededor baja la luz"""
    if k <= .01: return c
    R = r * muelle(k * .5, .34, .12); z = 1.34; x0, y0, x1, y1 = [int(v) for v in (max(0, x - R - 60), max(0, y - R - 60), min(W, x + R + 60), min(H, y + R + 60))]; d = np.hypot(FX - x, FY - y); osc = (1 - .42 * cl(k * 2) * np.clip((d - R) / 40, 0, 1))[..., None]; f = tam(ga(tam(c, W // 2, H // 2, cv2.INTER_AREA), 3), W, H); e = cl(k * 2) * np.clip((d - R) / 160, 0, .8)[..., None]; s = c.copy(); c = (c + (f - c) * e) * osc
    dx, dy, q = FX[y0:y1, x0:x1] - x, FY[y0:y1, x0:x1] - y, d[y0:y1, x0:x1] / R; zz = 1 / (z - .16 * np.clip(q, 0, 1) ** 3); G = cv2.remap(s, x + dx * zz, y + dy * zz, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); m = np.clip((1 - q) * R + .5, 0, 1)[..., None]; D = c[y0:y1, x0:x1]; so = np.clip(ga(corre(m[..., 0], 10, 14), 14), 0, 1)[..., None]; D *= 1 - so * .35; G = G * (1.10 - .16 * np.clip(q, 0, 1)[..., None] ** 4) + (np.exp(-(((dx + R * .42) / (R * .5)) ** 2 + ((dy + R * .62) / (R * .22)) ** 2)) * .16)[..., None]; D *= 1 - m; D += G * m; D_ = d[y0:y1, x0:x1] - R
    for a, b, col in ((9, 11, hx('#23301a')), (9, 7.5, hx('#ffcf3a')), (5.5, 1.6, np.ones(3, f32))): w = np.clip(b - np.abs(D_ - a) + .5, 0, 1)[..., None]; D *= 1 - w; D += col * w
    return c
def onda(c, x, y, r, an, fu):
    """empujón de aire de una explosión: dobla la imagen en un anillo que se abre"""
    if fu < .5: return c
    a, b = tam(FX, W // 4, H // 4), tam(FY, W // 4, H // 4); dx, dy = a - x, b - y; d = np.hypot(dx, dy) + 1; q = np.exp(-((d - r) / an) ** 2) * fu / d; return cv2.remap(c, tam((a - dx * q).astype(f32), W, H), tam((b - dy * q).astype(f32), W, H), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
# ------------------------------------------------------------ transiciones por formas
_r = np.random.default_rng(12); HOJ = [[(_r.uniform(-.03, 1.03), _r.uniform(.050, .100), _r.uniform(.10, .27), _r.uniform(-.08, .08), _r.uniform(-.14, .14)) for _ in range(46)] for _ in range(13)]
def pasto(c, k, t, noche=0):
    """el pasto del patio crece hasta tapar la pantalla (k=1) y vuelve a bajar"""
    n = 13; a, b = (hx('#0b5a12'), hx('#8fe03a')) if not noche else (hx('#052a2c'), hx('#2f8f74'))
    for f in range(n):
        q = eio(cl(k * 1.55 - .55 * f / (n - 1) if k < 1 else 1)); y = lerp(H * 1.22, (f - .9) / (n - 1.6) * H, q)
        if y > H * 1.2: continue
        s = f / (n - 1); co = (a + (b - a) * (.12 + .80 * s)) * (.82 + .18 * (f % 2)); im = (np.clip(co, 0, 1) * 255).tolist(); os_ = (np.clip(co * .60, 0, 1) * 255).tolist(); lu = (np.clip(co * 1.30 + .04, 0, 1) * 255).tolist(); L = np.zeros((H, W, 3), np.uint8); m = np.zeros((H, W), np.uint8); yb = int(y + 52)
        if yb < H: cv2.rectangle(L, (0, max(0, yb)), (W, H), os_, -1); cv2.rectangle(m, (0, max(0, yb)), (W, H), 255, -1)
        fl = np.array([(i * 17 - 20 + 9 * az(i, f), yb + 10 - (0 if i % 2 else 45 + 95 * az(i, f, 2))) for i in range(68)] + [(W + 40, yb + 12), (-40, yb + 12)]); [cv2.fillPoly(q_, [(fl * 16).round().astype(np.int32)], c_, cv2.LINE_AA, 4) for q_, c_ in ((L, os_), (m, 255))]   # hojas cortas: sin borde recto entre filas
        for x, w, h, d, o in HOJ[f]:
            x0, w_, h_ = x * W, w * W * 1.25, h * H * (.8 + .4 * s); s_ = np.linspace(0, 1, 9); vi = (d + .025 * S(t * 7 + x * 20 + f)) * W; cx = x0 + (vi + o * W * .3) * s_ ** 1.8; cy = y + 60 - h_ * s_; an = w_ / 2 * (1 - s_) ** .75; p = lambda e0, e1: (np.r_[np.stack([cx + e0 * an, cy], 1), np.stack([cx + e1 * an, cy], 1)[::-1]] * 16).round().astype(np.int32); [(cv2.fillPoly(L, [p(*e)], c_, cv2.LINE_AA, 4)) for e, c_ in (((-1.12, 1.12), os_), ((-.86, .80), im), ((-.60, -.12), lu))]; cv2.fillPoly(m, [p(-1.12, 1.12)], 255, cv2.LINE_AA, 4)
        m = m.astype(f32) / 255; so = tam(ga(tam(m, W // 8, H // 8, cv2.INTER_AREA), 5), W, H)[..., None]; gr = np.clip(1.10 - (FY - y) / H * .55, .5, 1.15)[..., None]; c = c * (1 - so * .35) * (1 - m[..., None]) + L.astype(f32) / 255 * gr * m[..., None]
    return c
def iris(A, B, k, x, y, col):
    r = 2300 * (k ** 1.5 * .55 + .45 * eio(k)); d = np.hypot(FX - x, (FY - y)); m = np.clip(r - d, 0, 1)[..., None]; A = A * (1 - .55 * np.exp(-np.clip(d - r, 0, None) / 90))[..., None]; c = A * (1 - m) + B * m
    for of, g, co in ((0, 15, col), (34 + 60 * k, 8, np.ones(3, f32)), (-40 - 40 * k, 4, col * .6 + .4)): w = np.exp(-((d - r - of) / g) ** 2)[..., None] * (1 - k) ** .3; c = c * (1 - w * .8) + co * w * 1.15
    return c
def barrido(A, B, k, col, dir=1):
    """corte en diagonal: la escena nueva entra detrás de tres filos de luz"""
    s = FX + FY * .42; tot = W + H * .42; s = s if dir > 0 else tot - s; d = eio(k) * (tot + 620) - 160 - s; c = A * (1 - .50 * np.exp(-np.clip(-d, 0, None) / 190) * (d < 0))[..., None]
    for a, b, q in ((0, 150, col * .92), (150, 205, col * .38), (205, 222, np.ones(3, f32)), (262, 290, col)): m = (np.clip(d + b, 0, 1) * np.clip(-d - a, 0, 1))[..., None]; g = np.clip(.72 + .5 * (-d - a) / (b - a), .6, 1.2)[..., None]; c = c * (1 - m) + q * g * m
    m = np.clip(d, 0, 1)[..., None]; c = c * (1 - m) + B * m * (1 - .45 * np.exp(-np.clip(d, 0, None) / 60))[..., None]; return c + (np.exp(-(np.abs(d) / 9)) * .8 * (0 < k < 1))[..., None]
def luz(A, B, k, col):
    """amanece / anochece: la luz cruza la escena en diagonal"""
    s = (FX * .75 + FY) / (W * .75 + H); f = lerp(-.30, 1.30, k); m = np.clip((f - s) / .26 + .5, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; g = np.exp(-((s - f) / .13) ** 2)[..., None]; return A * (1 - m) + B * m + g * col * .55
def desplaza(A, B, k, dx, dy):
    """la cámara corre de una escena a la otra: las dos van pegadas, con estela"""
    e = eio(k); c = np.zeros_like(A); ox, oy = -dx * W * e, -dy * H * e; M = lambda x, y: np.array([[1, 0, x], [0, 1, y]], f32); q = lambda im, x, y: cv2.warpAffine(im, M(x, y), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); c = q(A, ox, oy) + q(B, ox + dx * W, oy + dy * H); v = (eio(k + .05) - eio(k - .05)) * 3.2; return estela(c, abs(dx) * v * .55, abs(dy) * v * .55)
def estela(c, bx, by):
    if max(bx, by) < .012: return c
    a = tam(c, W // 2, H // 2, cv2.INTER_AREA); q = lambda v: max(1, int(v) | 1); o = cv2.blur(cv2.blur(a, (q(bx * W / 3), q(by * H / 3)), borderType=cv2.BORDER_REFLECT), (q(bx * W / 5), q(by * H / 5)), borderType=cv2.BORDER_REFLECT); k = cl((max(bx, by) - .012) * 25); return c * (1 - k) + tam(o, W, H) * k
def radial(c, bz, x, y):
    if bz < .012: return c
    n = 11; a = tam(c, W // 2, H // 2, cv2.INTER_AREA); o = 0
    for i in range(n): z = 1 + bz * i / (n - 1); o = o + cv2.warpAffine(a, np.array([[z, 0, x / 2 * (1 - z)], [0, z, y / 2 * (1 - z)]], f32), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT)
    return tam(o / n, W, H)
def acerca(c, z, x, y): return cv2.warpAffine(c, np.array([[z, 0, x * (1 - z)], [0, z, y * (1 - z)]], f32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
