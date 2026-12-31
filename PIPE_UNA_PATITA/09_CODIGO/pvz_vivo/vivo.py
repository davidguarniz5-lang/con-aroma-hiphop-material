"""Le da volumen a una imagen original de Plants vs. Zombies SIN redibujar nada: separa suelo y personajes por su profundidad,
completa el suelo que queda detrás, y vuelve a iluminar la misma imagen (sombras proyectadas, oclusión, relieve, luz de borde)."""
import numpy as np, cv2, math, os
f32 = np.float32; cv2.setNumThreads(1); W0, H0 = 1188, 2112; WM, HM = W0 // 2, H0 // 2
def ga(a, s): return cv2.GaussianBlur(a, (0, 0), s)
def tam(a, w, h, q=cv2.INTER_LINEAR): return cv2.resize(a, (w, h), interpolation=q)
def corre(a, dx, dy, b=cv2.BORDER_CONSTANT): return cv2.warpAffine(a, np.array([[1, 0, dx], [0, 1, dy]], f32), (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR, borderMode=b)
def guia(I, p, r, e):
    """filtro guiado: pega el borde de la profundidad al contorno del dibujo"""
    b = lambda a: cv2.boxFilter(a, -1, (2 * r + 1,) * 2, borderType=cv2.BORDER_REFLECT); mi, mp = b(I), b(p); a = (b(I * p) - mi * mp) / (b(I * I) - mi * mi + e); return b(a) * I + b(mp - a * mi)
def base(w, h): y, x = np.mgrid[0:h, 0:w].astype(f32); x = (x + .5) / w - .5; y = (y + .5) / h - .5; return np.stack([np.ones_like(x), x, y, y * y, x * y, y ** 3, x * x], -1)
BS = base(99, 176); BM = base(WM, HM)
def suelo(z, c0=None):
    """superficie suave del suelo (en disparidad), ignorando lo que sobresale"""
    b = tam(z, 99, 176, cv2.INTER_AREA).ravel(); A = BS.reshape(-1, 7); e = np.percentile(b, 99) - np.percentile(b, 1) + 1e-3; m = np.ones(len(b), bool); re = np.diag([0, .02, 0, .6, .6, .9, .9]).astype(f32) * 40
    for i in range(16): q = A[m]; c = np.linalg.solve(q.T @ q + re, q.T @ b[m]); r = (b - A @ c) / e; m = (r < max(.03, .16 - .012 * i)) & (r > -.20)
    return c.astype(f32)
def separa(im, z, c, esc, um=.07, mas=None):
    """im 0..1 RGB; z disparidad; c suelo -> alfa (tamaño completo) y altura sobre el suelo (media)"""
    Y = tam(im @ np.array([.3, .59, .11], f32), WM, HM, cv2.INTER_AREA); zs = tam(z.astype(f32), WM, HM, cv2.INTER_CUBIC); hz = (zs - BM @ c) / esc; a = np.clip((hz - um * .6) / (um * .8), 0, 1)
    if mas is not None: a = np.maximum(a, mas)
    a = np.clip(guia(Y, a.astype(f32), 6, 6e-4), 0, 1); a = np.clip((a - .32) / .36, 0, 1); a = a * a * (3 - 2 * a); return tam(a, W0, H0), np.maximum(hz, 0) * (a > .02), a
def limpia(im, a):
    """rellena el suelo detrás de los personajes con el mismo suelo de la imagen"""
    k = 6; g = tam(im, W0 // k, H0 // k, cv2.INTER_AREA); m = (cv2.dilate(tam(a, W0 // k, H0 // k, cv2.INTER_AREA), np.ones((5, 5))) > .04).astype(np.uint8); r = cv2.inpaint((g * 255).astype(np.uint8), m, 3, cv2.INPAINT_TELEA).astype(f32) / 255; r = tam(r, W0, H0, cv2.INTER_CUBIC); M = ga(tam(m.astype(f32), W0, H0), 3)[..., None]; return np.clip(im * (1 - M) + r * M, 0, 1)
# ------------------------------------------------------------ textura fina de pasto (solo refuerza la que ya trae el juego)
def _pasto():
    r = np.random.default_rng(3); n = 1024; a = np.zeros((n, n), f32)
    for i in range(26000): x, y = r.integers(0, n, 2); l = int(r.uniform(7, 20)); d = r.uniform(-.45, .45); v = float(r.uniform(-1, 1)); cv2.line(a, (int(x), int(y)), (int(x + d * l), int(y - l)), v, 1, cv2.LINE_AA)
    a = ga(a, .6); return a / a.std()
PAS = None
def pasto(im):
    """máscara de césped + detalle"""
    global PAS
    if PAS is None: p = _pasto(); PAS = np.tile(p, (3, 2))[:H0, :W0]
    g = tam(im, WM // 2, HM // 2, cv2.INTER_AREA); v = np.clip(((g[..., 1] - np.maximum(g[..., 0], g[..., 2])) / (g[..., 1] + .05) - .36) * 6, 0, 1); return tam(ga(v, 2), W0, H0) * PAS
LUZ = np.array([-.46, -.62, .64], f32); LUZ /= np.linalg.norm(LUZ)
TIPO = dict(dia=dict(key=(1.06, 1.0, .88), som=(.30, .42, .62), rim=(1., .92, .68), k=1.0, ray=(1., .93, .66)), noche=dict(key=(1.10, 1.20, 1.30), som=(.30, .34, .66), rim=(.62, .86, 1.), k=1.12, ray=(.52, .74, 1.)), morado=dict(key=(1.16, 1.08, 1.24), som=(.34, .28, .66), rim=(.86, .70, 1.), k=1.15, ray=(.72, .55, 1.)), cian=dict(key=(1.02, 1.01, 1.), som=(.20, .48, .66), rim=(1., 1., .92), k=1., ray=(.85, 1., 1.)))
def ilumina(im, a, hz, am, fon, tipo, ps=.05, bor=1.):
    """devuelve (personajes, suelo) con la nueva luz. La imagen es la misma: solo se multiplica y suma luz"""
    q = TIPO[tipo]; inf = ga(am, 9); bul = np.sqrt(np.clip(inf, 0, 1)) * .5 + ga(hz.astype(f32), 3) * 1.6; gx = cv2.Sobel(bul, -1, 1, 0, ksize=3) * 2.6; gy = cv2.Sobel(bul, -1, 0, 1, ksize=3) * 2.6; n = 1 / np.sqrt(gx * gx + gy * gy + 1); nl = (-gx * LUZ[0] - gy * LUZ[1] + LUZ[2]) * n; sh = .60 + .62 * np.clip(nl, 0, 1.2)
    # sombra proyectada con la altura real, y oclusión
    s = np.zeros_like(am); o = np.zeros_like(am); h = hz * am; H = ga(h.astype(f32), 1.2)
    for i in range(1, 13): t = i * .026; dx, dy = 7.6 * i, 5.4 * i; f = np.clip((corre(H, dx, dy) - t) / .05, 0, 1); s = np.maximum(s, f * (1 - .035 * i)); o = np.maximum(o, np.clip((corre(H, dx, dy) - H - t - .02) / .06, 0, 1))
    s = ga(s, 5); o = ga(o, 4) * am; ao = np.clip(ga(am, 17) * 1.25, 0, 1) * (1 - am) + .5 * am * 0; cs = np.array(q['som'], f32)
    r = 5.; b = ga(am, r); bi = np.clip(am * (1 - corre(b, r * 1.0, r * 1.25)) * 1.9 - .42, 0, 1) * (1 - .8 * o); bo = np.clip(am * (1 - corre(b, -r * 1.1, -r * .5)) * 1.8 - .5, 0, 1)
    U = lambda x: tam(x, W0, H0)[..., None]; im = np.clip(im + (im - ga(im, 1.8)) * .55, 0, 1); tin = np.clip((im.max(2, keepdims=True) - .10) * 3.2, 0, 1); key = np.array(q['key'], f32); P = np.clip(im * U(sh) * key * (1 - U(o) * .42 * (1 - cs)) + bor * (U(bi) * np.array(q['rim'], f32) * .46 + U(bo) * np.array((.42, .60, 1.), f32) * .16) * tin, 0, 1.6); y, x = np.mgrid[0:HM, 0:WM].astype(f32); gr = 1.05 - .16 * (x / WM) - .10 * (y / HM); so = 1 - (1 - cs) * U(np.clip(s, 0, 1)) * .74; B = fon * (1 + ps * pasto(fon)[..., None]) * U(gr) * key * so * (1 - .40 * U(ao)); return P, np.clip(B, 0, 1.6), dict(s=s, bi=bi)
# ------------------------------------------------------------ recorte fino: la profundidad dice DÓNDE hay un personaje; el color y el contorno negro dicen EXACTAMENTE hasta dónde llega
def fino(im, z, c, esc, um=.06, z0=None):
    """z0: profundidad de ESTE cuadro (semillas del recorte); z: la promediada en el tiempo (altura)"""
    z0 = z if z0 is None else z0; c0 = suelo(z0); e0 = np.percentile(z0, 99.5) - np.percentile(z0, .5)
    w, h = W0 // 4, H0 // 4; g = tam(im, w, h, cv2.INTER_AREA); u8 = (g * 255).astype(np.uint8); zs = tam(z.astype(f32), WM, HM, cv2.INTER_CUBIC); hz = (zs - BM @ c) / esc; q = tam(((tam(z0.astype(f32), WM, HM, cv2.INTER_CUBIC) - BM @ c0) / e0).astype(f32), w, h, cv2.INTER_AREA); K = lambda n: cv2.getStructuringElement(2, (n, n))
    ce = cv2.dilate((q > um * 1.5).astype(np.uint8), K(5)); m = np.full((h, w), cv2.GC_BGD, np.uint8); m[cv2.dilate(ce, K(25)) > 0] = cv2.GC_PR_BGD; m[q > um * .8] = cv2.GC_PR_FGD; m[cv2.erode((q > um * 2.2).astype(np.uint8), K(5)) > 0] = cv2.GC_FGD; m[(m == cv2.GC_BGD) & (q > um * .4)] = cv2.GC_PR_BGD
    if (m == cv2.GC_FGD).sum() < 60 or (m == cv2.GC_BGD).sum() < 400: return None
    cv2.setRNGSeed(3); lab = cv2.cvtColor(u8, cv2.COLOR_RGB2LAB); cv2.grabCut(lab, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK); f = ((m == 1) | (m == 3)).astype(np.uint8); f = cv2.morphologyEx(f, cv2.MORPH_CLOSE, K(5)); n, L, st, _ = cv2.connectedComponentsWithStats(1 - f); [f.__setitem__(L == i, 1) for i in range(1, n) if st[i][4] < 60]; n, L, st, _ = cv2.connectedComponentsWithStats(f); [f.__setitem__(L == i, 0) for i in range(1, n) if st[i][4] < 40]
    Y = tam(im @ np.array([.3, .59, .11], f32), WM, HM, cv2.INTER_AREA); a = np.clip(guia(Y, tam(f.astype(f32), WM, HM), 5, 5e-4), 0, 1); a = np.clip((a - .28) / .40, 0, 1); a = a * a * (3 - 2 * a); hz = np.maximum(hz, um) * (a > .02); return tam(a, W0, H0), hz, a
