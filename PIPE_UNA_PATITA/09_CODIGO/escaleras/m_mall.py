"""El centro comercial: fachada con tiendas, dos escaleras eléctricas que se mueven de verdad, la fila y el final de Don Torres"""
import random
from cine import *; from reparto import *; import cine as K, pueblo as P
R = random.Random(9); F_ = lambda f: f / FPS; RM, DM, NM = .60, 1.0, 17; HM = RM * NM; VEL = 1.5; XS = {'s': -3.05, 'b': 3.05}
pav = mat('plaza', ph='concrete_pavers_02', coord='Object', esc=.105, tinte='#d8c6b4', brillo=1.09, contraste=.10, nor=1.5); bla = mat('blanco_m', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#fbf3e4', brillo=1.2); cre = mat('crema_m', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#ecd9b4', brillo=1.12); osc = mat('oscuro_m', '#2b2522', .7); neg = mat('hierro', '#0d0e10', .32, met=.7); gom = mat('goma', '#0b0b0d', .28, coat=.4); gri = mat('acero', '#8d949c', .28, met=.9, bump=.05, bn=80); peld = mat('peldano', '#22252b', .42, met=.6, bump=.25, bn=60); ama = mat('raya_a', '#ffbe1c', .45, emi=.1); made = mat('jardinera', ph='brown_planks_03', coord='Object', esc=.25, tinte='#b87a4a', brillo=1.0); ban_ = mat('banca_m', ph='brown_planks_03', coord='Object', esc=.3, tinte='#6a4030', brillo=.9)
vi = mat('vidrio_m', '#d6ecf2', .04, coat=1); vi.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; vt = mat('vitrina', '#e8f6fa', .03, coat=1); vt.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .07
caja('suelo', (170, 62, .6), None, pav, (0, -21, -.3), b=0); tie = mat('tierra', '#3f7a24', .95, bump=.6, bn=3); caja('campo', (900, 600, .4), None, tie, (0, -330, -.45), b=0); caja('campo2', (900, 400, .4), None, tie, (0, 230, -.45), b=0)
# ---- edificio: columnas, losa, galería y visera
caja('losa', (92, 9.6, .7), None, bla, (0, 21.8, HM - .36), b=.06); caja('losaf', (92, .3, 1.1), None, bla, (0, 17.0, HM - .5), b=.06); caja('techo', (96, 17, 1.0), None, bla, (0, 20.5, 22.6), b=.1); caja('plaf', (92, 13, .2), None, mat('plafon', '#c9b698', .8), (0, 20.5, 22.0), b=0); caja('visera', (96, 1.0, 4.6), None, mat('azul_m', '#16266e', .4, coat=.2), (0, 12.2, 24.0), b=.08)
[caja('vis', (96.4, 1.3, .3), None, bla, (0, 12.2, z), b=.05) for z in (21.6, 26.4)]; lamina('centro', 33, 3.9, None, mat('t_centro', tex=f'{Z.TX}t_centro.png', ru=.4, emi=.35), (0, 11.66, 24.0))
for x in (-44, -29, -14.4, 0, 14.4, 29, 44): caja('col', (1.15, 1.15, 22), None, bla, (x, 16.2 if abs(x) < 1 else 13.2, 11), b=.08); caja('colb', (1.6, 1.6, .8), None, gri, (x, 16.2 if abs(x) < 1 else 13.2, .4), b=.06)
caja('fondo1', (92, .5, HM), None, cre, (0, 25.6, HM / 2), b=0); caja('fondo2', (92, .5, 12), None, cre, (0, 26.2, HM + 6), b=0); caja('pisog', (92, 9.4, .06), None, mat('piso_g', ph='floor_tiles_06', coord='Object', esc=.2, brillo=1.1), (0, 21.8, HM + .03), b=0)
def baranda(x0, x1): w = x1 - x0; caja('bg', (w, .08, 2.5), None, vi, ((x0 + x1) / 2, 17.0, HM + 1.35), b=0); tubo('bp', [(x0, 17.0, HM + 2.75), (x1, 17.0, HM + 2.75)], .13, None, gri, 10); [caja('bv', (.14, .2, 2.7), None, gri, (x, 17.0, HM + 1.35), b=.02) for x in (x0, (x0 + x1) / 2, x1)]
baranda(-44, -5.7); baranda(5.7, 44); baranda(-.55, .55)
COLR = {'dulces': '#ff7a1c', 'libros': '#1f9a4a', 'helados': '#ff86c0', 'juguetes': '#2f7de0', 'jugos': '#f5c21c', 'ropa': '#8440c8'}; hue2 = ['#ff4d5a', '#ffb52a', '#3aa9f0', '#58c65a', '#c05af0', '#ff8ac4', '#f2ead8', '#f07a2a']
def tienda(n, cx, z, y, w=13.4, h=8.4):
    c = COLR[n]; bl = mat('tol' + c, c, .75, bump=.12, bn=50); wh = mat('tol_b', '#fdf6ea', .75, bump=.12, bn=50); it = mat('int' + c, '#fff0d4', .6, emi=.42); my = y + 2.4
    caja('in', (w, .2, h), None, it, (cx, my + .5, z + h / 2), b=0); caja('inp', (w, 3, .1), None, mat('piso_t', ph='laminate_floor_02', coord='Object', esc=.2, brillo=1.1), (cx, y + 1.2, z + .08), b=0); caja('inl', (w * .8, .5, .12), None, mat('luz_t', '#fff4dc', .5, emi=3.2), (cx, y + 1.0, z + h - .3), b=0)
    for s in (-1, 1): caja('mu', (1.0, 3.2, h), None, cre, (cx + s * (w / 2 + .3), y + 1.2, z + h / 2), b=.04)
    caja('zoc', (w, .5, 1.0), None, bl, (cx, y - .1, z + .5), b=.05); caja('vit', (w, .06, h - 3.0), None, vt, (cx, y - .1, z + 1.0 + (h - 3.0) / 2), b=0); [caja('mv', (.16, .28, h - 3.0), None, bla, (cx + x, y - .1, z + 1 + (h - 3) / 2), b=.02) for x in (-w / 2 + .1, -w / 6, w / 6, w / 2 - .1)]
    r = random.Random(n)
    for k in range(3):
        zz = z + 1.15 + k * 1.55; caja('es', (w - 1, .9, .12), None, made, (cx, my, zz), b=.02); x = cx - w / 2 + .9
        while x < cx + w / 2 - .9:
            m = mat('art' + (q := r.choice(hue2)), q, .4)
            if n == 'libros': e = r.uniform(.16, .30); caja('li', (e, .6, r.uniform(.8, 1.2)), None, m, (x, my - .1, zz + .6), (0, r.choice((0, 0, 0, .16)), 0), b=.02, seg=1); x += e + .04
            elif n == 'dulces': esfera('du', r.uniform(.24, .38), None, m, (x, my - .1, zz + .38), ns=12); x += .85
            elif n == 'helados': tubo('co', [(x, my, zz + .06), (x, my, zz + .75)], [.05, .27], None, mat('barq', '#dc9a4c', .7), 10); esfera('he', .32, None, m, (x, my, zz + .92), ns=12); x += .95
            elif n == 'juguetes': (caja('ju', (.62, .6, .62), None, m, (x, my - .1, zz + .38), (0, 0, r.uniform(-.4, .4)), b=.07, seg=2) if r.random() < .6 else esfera('jb', .36, None, m, (x, my - .1, zz + .42), ns=14)); x += .95
            elif n == 'jugos': tubo('jg', [(x, my, zz + .06), (x, my, zz + .8), (x, my, zz + .95), (x, my, zz + 1.12)], [.25, .25, .10, .10], None, m, 12); x += .72
            else: caja('ro', (.72, .5, r.uniform(.2, .8)), None, m, (x, my - .1, zz + .42), b=.08, seg=2); x += .9
    k = 11; d = w + .9; V, F, G, HH = [], [], [], []
    for i in range(k + 1):
        for a, b, e in ((-.05, h - 1.0, 0), (-2.3, h - 2.15, 0), (-2.34, h - 2.65, 0)): V.append((cx - d / 2 + d * i / k, y - .3 + a, z + b))
    for i in range(k): (F if i % 2 else G).extend([(i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3), (i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4)])
    for f, m in ((F, wh), (G, bl)): o = obj('tol', malla('tol', V, f, False), None, m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .09
    caja('le', (9.6, .4, 1.96), None, bl, (cx, y - .55, z + h + .1), b=.08); lamina('lt', 9.2, 1.84, None, mat('t_' + n, tex=f'{Z.TX}t_{n}.png', ru=.4, emi=.25), (cx, y - .77, z + h + .1))
for n, x, up in (('dulces', -15, 1), ('libros', 15, 1), ('jugos', 33, 1), ('helados', -15, 0), ('juguetes', 15, 0), ('ropa', 33, 0), ('jugos', -33, 0), ('ropa', -33, 1)): tienda(n, x, HM + .05 if up else 0, 22.6 if up else 20.6, h=8.9 if up else 7.4)
caja('cen', (11, .4, 7), None, mat('int_c', '#ffeccc', .6, emi=.3), (0, 24.9, HM + 4), b=0)
# ---- escaleras eléctricas
def zrel(u):
    def g(v): return 0 if v < -.6 else (v + .6) ** 2 / 2.4 if v < .6 else v
    return RM * (g(u) if u < NM / 2 else NM - g(NM - u))
pos = lambda x, s: Vector((x, (s - .5) * DM, zrel(s - .5)))
PEL = {}; NP = NM + 4
fila = lambda n, t, v, i: ((i + v * t) % NP)
for k, x in XS.items():
    L = [caja('pe', (3.9, DM * 1.02, .10), None, peld, (0, 0, -.05), b=.015, seg=1), caja('pr', (3.9, .10, RM + .1), None, peld, (0, -DM / 2 + .03, -RM / 2 - .05), b=.01, seg=1), caja('py', (3.9, .09, .06), None, ama, (0, -DM / 2 + .05, .012), b=.01, seg=1), caja('py2', (3.9, .03, .06), None, ama, (0, -DM / 2 - .025, -.03), b=.005, seg=1)] + [caja('ra', (.05, DM * .84, .03), None, neg, (-1.8 + i * .2, .05, .008), b=0, seg=1) for i in range(19)]; bpy.context.view_layer.update(); pm = junta('peld_' + k, L); PEL[k] = [mueve(P.inst('peldm', pm, (x, 0, 0))) for _ in range(NP)]
    lat = [(-1.6, 0), (.2, 0), (.8, .1)] + [(j, RM * (j - .1)) for j in range(1, NM + 1)] + [(NM + .4, HM), (NM + 1.8, HM)]
    for s in (-1, 1):
        X = x + s * 2.18; V = []; n = len(lat)
        for dx in (-.16, .16): V += [(X + dx, y, z + .55) for y, z in lat] + [(X + dx, y, max(-.02, z - 1.5)) for y, z in lat]
        F = [f for i in range(n - 1) for f in ((i, i + 1, n + i + 1, n + i), (2 * n + i + 1, 2 * n + i, 3 * n + i, 3 * n + i + 1), (i, 2 * n + i, 2 * n + i + 1, i + 1), (n + i + 1, 3 * n + i + 1, 3 * n + i, n + i))] + [(0, n, 3 * n, 2 * n)]; obj('fal', malla('fal', V, F, False), None, gri if s * x < 0 else mat('faldon', '#1a1d22', .35, met=.5, coat=.2))
        V = [(X, y, z + q) for q in (.5, 2.55) for y, z in lat]; obj('bal', malla('bal', V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], False), None, vi)
        tubo('pas', [(X, -1.4, .55), (X, -1.95, .9), (X, -2.1, 1.6), (X, -1.95, 2.3), (X, -1.4, 2.62)] + [(X, y, z + 2.68) for y, z in lat[1:]] + [(X, NM + 2.2, HM + 2.4), (X, NM + 2.3, HM + 1.2)], .17, None, gom, 12)
        [caja('jun', (.10, .06, 2.0), None, gri, (X, j, RM * (j - .1) + 1.5), b=.01, seg=1) for j in range(3, NM, 3)]
    caja('pla', (4.6, 2.3, .10), None, gri, (x, -1.35, .06), b=.03); caja('pla2', (4.6, 2.0, .10), None, gri, (x, NM + 1.0, HM + .09), b=.03); caja('bajo', (4.2, 3.4, .5), None, neg, (x, 1.2, -.42), b=0)
def mecanica(t, vs=VEL, vb=-VEL, t0=None):
    """mueve los peldaños; con t0 la escalera se detiene en ese instante"""
    q = t if t0 is None else min(t, t0)
    for k, v in (('s', vs), ('b', vb)):
        for i, o in enumerate(PEL[k]):
            u = (i + v * q) % NP - 1.0; o.location = pos(XS[k], u); e = 1 if -.85 < u < NP - 1.15 else .001; o.scale = (e, e, e)
def esc(k, t0, v, t1=None):
    """pasos sobre la escalera k: el escalón i queda fijo a la banda y viaja con ella"""
    f = (v * t0) % 1.0; m = lambda t: t if t1 is None else min(t, t1); return lambda i, t: pos(0, i + f + v * (m(t) - m(t0)))
def viaja(c, t, k, s0, t0, v, mira=0, t1=None, **kw):
    """parado sobre un peldaño, la escalera lo lleva"""
    p = esc(k, t0, v, t1)(s0, t); parado(c, XS[k] + kw.pop('dx', 0), p.y - .05, p.z, PI if mira else 0, t, s0, **kw)
# ---- pórticos, regla, bancas, macetas
def letrero(n, tx, w, h, p, rz=0, par=None, esp=.16):
    g = nodo(n, par, p); g.rotation_euler = (0, 0, rz); caja(n + 'c', (w + .22, esp, h + .22), g, mat('tabla', '#4a3322', .7) if 'regla' in tx[0] else mat('marco_l', '#f4f1ea', .4), (0, 0, 0), b=.05); return g, {q: [lamina(n + q, w, h, g, mat(q, tex=f'{Z.TX}{q}.png', ru=.5, emi=.12), (0, -esp / 2 - .02, 0))] for q in tx}
for k, x in XS.items():
    o = [tubo('por', [(x - 2.85, -2.6, 0), (x - 2.85, -2.6, 11.0), (x + 2.85, -2.6, 11.0), (x + 2.85, -2.6, 0)][q:q + 2], .13, None, neg, 10) for q in range(3)]; letrero('l' + k, ['t_sube' if k == 's' else 't_baja'], 3.3, 1.77, (x, -2.72, 9.7)); [tubo('cad', [(x + q, -2.6, 11.0), (x + q, -2.6, 10.6)], .05, None, neg, 6) for q in (-1.2, 1.2)]
RG, RD = letrero('regla', ['t_regla2', 't_regla3'], 3.9, 4.36, (-9.4, -3.4, 5.1)); [caja('rp', (.2, .2, 7.2), None, neg, (-9.4 + s * 1.75, -3.3, 3.6), b=.03) for s in (-1, 1)]
def banca(x, y, rz):
    g = nodo('banca', None, (x, y, 0)); g.rotation_euler = (0, 0, rz); [caja('b', (5.6, .44, .16), g, ban_, (0, -.15 + .5 * i, 1.75), b=.04) for i in range(-1, 2)]; [caja('b', (5.6, .14, .46), g, ban_, (0, .80 + .07 * i, 2.35 + .58 * i), (-.12, 0, 0), b=.04) for i in range(2)]; [caja('b', (.22, 1.5, 1.72), g, neg, (x_, .2, .86), b=.04) for x_ in (-2.35, 2.35)]; return g
BA = (-4.5, -20.0); BAO = sub(banca(*BA, PI)); banca(8.0, -20.5, PI); banca(20, -9, -.5)
oh = [P.hoja_mat('arbusto_t', '#176a24', '#3f9a34', .3), P.hoja_mat('arbol_t', '#1f7a22', '#5fb52e', .35), P.hoja_mat('pasto_t', '#3f8a1e', '#8cc63a', .4)]; co = mat('copa_int', '#0f3d14', .9); AB = P.follaje('arb', [((0, 0, .7), 1.0), ((.5, .2, .9), .75), ((-.5, -.2, .9), .8)], 2600, 3, oh[0], co, .24); bar = mat('barro', '#d8602a', .7, bump=.2, bn=30)
for x, y in ((-12.6, -1.5), (9.4, -1.6), (17.5, 9), (-20, 9), (25.5, 4), (-26, 2)): tubo('mac', [(x, y, 0), (x, y, 1.55), (x, y, 1.55), (x, y, 1.9)], [.85, 1.15, 1.32, 1.32], None, bar, 24); P.inst('ab', AB, (x, y, 1.7), x, 1.05)
AR = [P.follaje('arbolt%d' % q, [((0, 0, 9.4), 3.6)] + [((3.0 * C(a), 3.0 * S(a), 8.2 + .5 * S(a * 3 + q)), 2.6) for a in [2 * PI * i / 7 for i in range(7)]] + [((1.0, -.8, 11.9), 2.4), ((-1.2, .8, 11.4), 2.3)], 7000, q, oh[1], co, .62) for q in range(2)]; TR = junta('tronco', [tubo('t', [(0, 0, -1), (.1, 0, 2), (-.1, .1, 5), (.1, 0, 9)], [.75, .5, .42, .3], None, mat('tronco', '#4a2c18', .9, bump=1, bn=5), 10)])
def arbol(x, y, e, z=0): P.inst('ar', AR[R.randrange(2)], (x, y, z), R.uniform(0, 6), e); P.inst('tr', TR, (x, y, z), 0, e)
for x, y, e in ((-24, -37, 1.05), (-29, -22, 1.1), (22, -38, 1.05), (31, -26, 1.15), (-36, -40, 1.2), (42, -42, 1.2), (-44, -12, 1.1), (47, -8, 1.1)): arbol(x, y, e); caja('alc', (3.6, 3.6, .6), None, made, (x, y, .2), b=.08)
for i in range(150):
    x, y = R.uniform(-150, 150), R.uniform(-190, -62); arbol(x, y, R.uniform(.9, 1.6))
for i in range(60): x = -70 + i * 2.4; P.inst('ab', AB, (x, -51.4 + R.uniform(-.4, .4), 0), R.uniform(0, 6), 1.5)
PG = []
V, F = [], []; r = random.Random(1)
for _ in range(420): x, y, a = r.uniform(-1.3, 1.3), r.uniform(-1.3, 1.3), r.uniform(0, 6.28); h = r.uniform(.45, 1.15); w = r.uniform(.035, .06); d = r.uniform(.1, .42); ca, sa = C(a), S(a); b = len(V); V += [(x - sa * w, y + ca * w, -.1), (x + sa * w, y - ca * w, -.1), (x + ca * d, y + sa * d, h)]; F += [(b, b + 1, b + 2)]
me = bpy.data.meshes.new('pasto'); me.from_pydata(V, [], F); me.materials.append(oh[2])
for i in range(2600): P.inst('p', me, (R.uniform(-80, 80), -53 - 60 * R.random() ** 1.5, -.2), R.uniform(0, 6), R.uniform(1.4, 2.6))
col = mat('colina_l', '#6f9a56', .95); [esfera('col', 60, None, col, (x, -300 + abs(x) * .3, -30), (2.2, 1, .8), 24) for x in (-190, -40, 110, 240)]
fav = mat('vidrio_farol', '#fff3d8', .35, emi=.55); fa = junta('farol', [tubo('f', [(0, 0, 0), (0, 0, 9.2)], .15, None, neg, 12), caja('b', (.9, .9, .5), None, neg, (0, 0, .25), b=.08), tubo('v', [(0, 0, 9.2), (0, 0, 10.5)], [.36, .58], None, fav, 18), tubo('t', [(0, 0, 10.5), (0, 0, 10.62), (0, 0, 10.95)], [.68, .66, .12], None, neg, 18)])
for x, y in ((-13, -26), (17, -27), (-30, -8), (34, -14), (-22, -44), (24, -45)): P.inst('fa', fa, (x, y, 0))
# reloj de la azotea
RJ = nodo('reloj', None, (21, 12.0, 30.2)); caja('rb', (7.4, 1.6, 7.2), RJ, bla, (0, 0, 0), b=.12); caja('rb2', (9.4, 3.0, .8), RJ, bla, (0, 0, -3.8), b=.1); lamina('rl', 6.2, 6.2, RJ, mat('t_reloj', tex=f'{Z.TX}t_reloj.png', ru=.4, alfa=True), (0, -.84, 0)); tubo('ra', [(3.05 * C(2 * PI * i / 60), -.92, 3.05 * S(2 * PI * i / 60)) for i in range(61)], .20, RJ, gom, 12)
MH, MM = mueve(nodo('mh', RJ, (0, -1.0, 0)), nodo('mm', RJ, (0, -1.10, 0))), None; MM = MOVX[-1]; caja('mh1', (.26, .08, 1.75), MH, gom, (0, 0, .70), b=.03); caja('mm1', (.17, .08, 2.55), MM, gom, (0, 0, 1.05), b=.03); esfera('mc', .20, MM, mat('rojo_r', '#c8142a', .3), (0, -.05, 0), (1, .5, 1), 16)
def hora(h): MM.rotation_euler = (0, (h % 1) * 2 * PI, 0); MH.rotation_euler = (0, h / 12 * 2 * PI, 0)
# letreros que caen
FS = []
for i, k in enumerate(('s', 'b')):
    g = mueve(nodo('fuera' + k, None, (0, 0, -60))); caja('fc', (4.5, .22, 3.2), g, neg, (0, 0, 2.9), b=.05); lamina('fl', 4.3, 3.06, g, mat('t_fuera', tex=f'{Z.TX}t_fuera.png', ru=.45, emi=.15), (0, -.13, 2.9)); [caja('fp', (.22, .22, 3.0), g, neg, (s * 1.9, .1, 1.5), b=.03) for s in (-1, 1)]; [caja('fb', (.3, 1.9, .2), g, neg, (s * 1.9, .1, .1), b=.04) for s in (-1, 1)]; FS.append(g)
VE = mueve(nodo('vendido', None, (0, 0, -60))); caja('vc', (22, .5, 6.3), VE, mat('marco_l'), (0, 0, 0), b=.1); lamina('vl', 21.6, 6.05, VE, mat('t_vendido', tex=f'{Z.TX}t_vendido.png', ru=.4, emi=.25), (0, -.29, 0))
def cae(g, t, t0, p, alto=9, giro=0):
    if t < t0 - .20: g.location = (0, 0, -60); return
    u = cl((t - t0 + .20) / .20); g.location = (p[0], p[1], p[2] + alto * (1 - u * u) + .35 * abs(golpe(t, t0, 15, 7))); g.rotation_euler = (.06 * golpe(t, t0, 18, 6), giro + .07 * golpe(t, t0, 16, 5), 0)
PAJ = []
for i in range(11):
    a = nodo('ave'); al = [obj('ala', malla('ala', [(0, -.4, 0), (0, .5, 0), (s * 1.5, .35, 0), (s * 2.5, -.25, 0)], [(0, 1, 2, 3)], False), a, mat('ave', '#17181c', .8)) for s in (-1, 1)]; esfera('cu', .32, a, mat('ave'), (0, 0, 0), (.7, 2.3, .7), 10); PAJ.append((a, al)); mueve(a, *al)
def aves(t, cx, cy, cz, r=22):
    for i, (a, al) in enumerate(PAJ): q_ = random.Random(i); w = .24 + .1 * q_.random(); an = q_.uniform(0, 6.28) + t * w; q = r * q_.uniform(.5, 1.5); a.location = (cx + q * C(an) * 1.4, cy + q * S(an), cz + q_.uniform(-6, 9)); a.rotation_euler = (0, 0, an); f = .5 * S(t * 11 + i * 2); al[0].rotation_euler = (0, f, 0); al[1].rotation_euler = (0, -f, 0)
# notas musicales y billete
no = mat('nota', '#e8a81c', .35, met=.4, emi=.25); NO = []
for i in range(6): g = mueve(nodo(f'nota{i}')); esfera('n', .20, g, no, (0, 0, 0), (1.25, .5, .9), 12); caja('n2', (.07, .08, .95), g, no, (.20, 0, .45), b=.02); caja('n3', (.36, .08, .10), g, no, (.36, 0, .86), (0, .4, 0), b=.02); NO.append(g)
def notas(t, P0, si=True):
    for i, g in enumerate(NO):
        if not si: g.location = (0, 0, -60); continue
        u = (t * .55 + i / 6) % 1; p = P0[i % len(P0)]; g.location = (p[0] + .7 * S(u * 6 + i * 2), p[1], p[2] + 3.6 * u); g.rotation_euler = (0, .35 * S(u * 9 + i), 0); g.scale = (max(.01, min(1, u * 6) * min(1, (1 - u) * 4)) * 1.15,) * 3
gente()
av = protagonista(['n0', 'r0', 'o0', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v11', 'v143', 'v398', 'v568', 'g600', 'v602', 'v603', 'v604', 'n600', 'v600'])
CA_ = [8641, 8675, 8752, 8866, 9003, 9156, 9315, 9475, 9625, 9753, 9852, 9914, 9930]
ab = abuela(['n3', 'v4', 'v5', 'g9800'] + ['v%d' % v for v in CA_], ('abuela', 'abuela_picara', 'abuela_risa', 'abuela_viva'), con_flor=False)
to = torres(['o9800000', 'v1100', 'v1101', 'v1102', 'v1103', 'v1104', 'v1105'], ('picaro', 'orgullo', 'triste', 'preocupado')); po = policia()
h1 = gente_('h1', (), ('feliz',), piel='#e0b48c', sup='#a6a2b4', pan='#6b3420', pelo='copete', pcol='#15120f')
m1 = gente_('m1', ['n9', 'n8'] + ['v%d' % v for v in range(211, 222)] + ['n221'], ('risa', 'feliz', 'triste'), piel='#e6bd98', sup='#d9c8d6', manga='#a6a2b4', pan='#2d5a9c'); pelo_largo(m1, '#7a2a14')
m2 = gente_('m2', ['n6'] + ['v%d' % v for v in range(171, 182)] + ['n181'], ('risa', 'feliz', 'triste'), piel='#e0b48c', sup='#c41a24', pan='#17171c'); pelo_largo(m2, '#8a2f16')
h2 = gente_('h2', ['n2'] + ['v%d' % v for v in range(139, 150)] + ['n149'], ('risa', 'feliz', 'triste'), piel='#c98d62', sup='#7a4420', pan='#2a2c3a', pelo='copete', pcol='#1a1210'); tubo('cb', [(0, -.55, 3.92 - h2.hip), (0, -.58, 3.3 - h2.hip), (0, -.57, 2.75 - h2.hip)], [.08, .13, .03], h2.tor, mat('corb_r', '#a01420', .5), 8)
pi_ = gente_('pi_', ['n4'] + ['v%d' % v for v in range(250, 261)] + ['n260'], ('risa', 'feliz', 'triste'), piel='#d9a57e', sup='#6a2a1c', pan='#23283a'); pelo_picos(pi_, '#d01c24')
vi_ = gente_('vi_', ['n14'], ('feliz',), piel='#e6c0a0', sup='#b8741c', pan='#3a2a20'); barba(vi_)
c10 = gente_('c10', ['n0'], ('sonrisota',), piel='#8a5230', sup='#d01c24', pan='#f2efe8', pelo='copete', pcol='#120e0c'); lamina('ca10', 1.25, 1.25, c10.tor, mat('t_camisa10', tex=f'{Z.TX}t_camisa10.png', alfa=True, ru=.7), (0, -.53, 2.95 - c10.hip)); c10.sg2.location = (0, -.70, 3.62 - c10.hip)
cal = gente_('cal', ['n12'], ('serio',), piel='#c9bfae', sup='#6a1636', pan='#3a1424')
ta = gente_('ta', ['n14'], ('risa',), piel='#7a4526', sup='#2348b8', pan='#1c1d24', zap='#28d0d8', pelo='copete', pcol='#120e0c', w=.8, loc=(0, -.70, 3.35 - 2.0)); sx = gente_('sx', ['n9'], ('dormido',), piel='#7a4526', sup='#2f8a3a', pan='#c8b070', zap='#e8641c', w=.8, loc=(0, -.70, 3.55 - 2.0))
for x in (-.55, 0, .55): caja('cu', (.09, .06, 1.9), ta.tor, mat('cuad', '#0e1c5c', .8), (x, -.525, .95), b=0)
for z in (.35, .95, 1.55): caja('cu', (1.96, .06, .09), ta.tor, mat('cuad'), (0, -.53, z), b=0)
gb = nodo('bombo', ta.tor, (0, -1.28, .55)); tubo('bo', [(0, .62, 0), (0, -.62, 0)], [1.02, 1.02], gb, mat('bombo', '#c8142a', .25, coat=.6), 36); [tubo('ba', [(1.05 * C(2 * PI * i / 36), y, 1.05 * S(2 * PI * i / 36)) for i in range(37)], .08, gb, mat('oro_v', '#e6a51c', .26, met=.95, coat=.3), 8) for y in (-.6, .6)]; tubo('pa', [(0, -.60, 0), (0, -.66, 0)], [.96, .96], gb, mat('parche', '#f6efe0', .6), 36)
for i in (0, 1): tubo('baq', [(0, -.1, -.3), (0, -1.15, -.62)], .045, ta.mu[i], mat('palo', '#e0b070', .5), 8); esfera('bq', .12, ta.mu[i], mat('parche'), (0, -1.2, -.64), ns=12)
esfera('gorr', .72, sx.cab, mat('gorro_s', '#d83a1c', .85, bump=.4, bn=40), (0, .04, 1.02), (1.0, .98, .66)); tubo('gorb', [(.66 * C(2 * PI * i / 30), .64 * S(2 * PI * i / 30) + .02, .98) for i in range(31)], .12, sx.cab, mat('gorro_s'), 10); [tubo('ras', [(x, y, .9), (x * 1.08, y * 1.1, .2), (x * 1.05, y * 1.1, -.7)], [.11, .11, .05], sx.cab, mat('rasta', '#1c100a', .8, bump=.6, bn=20), 8) for x, y in ((-.62, -.05), (.62, -.05), (-.60, .25), (.60, .25), (-.35, .55), (0, .6), (.35, .55))]
ora = mat('oro_v'); gx = nodo('saxo', sx.cab, (0, -.62, .22)); tubo('s1', [(0, 0, .06), (0, -.30, .10), (0, -.48, -.05), (0, -.52, -.55), (0, -.55, -1.35), (0, -.72, -1.72), (0, -1.05, -1.72), (0, -1.22, -1.35), (0, -1.38, -.85)], [.05, .06, .08, .11, .15, .18, .20, .27, .46], gx, ora, 18); [esfera('sk', .08, gx, ora, (.13, -.55 - .02 * i, -.5 - i * .2), ns=8) for i in range(5)]
tr_ = [gente_('fo1', ['n7'], ('feliz',), piel='#e0b48c', sup='#1c1d24', pan='#2d4f8c', pelo='corto', pcol='#a8241c'), gente_('fo2', ['n4'], ('serio',), piel='#d9a57e', sup='#a8602c', pan='#3a3a44', pelo='corto', pcol='#c9ccd0')]
pe = perro(); PIPE, PIC = pipe3d(); K.ELENCO['pipe'] = PIPE
K.cielo(rot=.6)
try: FILA = gentio(['n10', 'n17', 'n3', 'n21', 'n8', 'n5', 'n12', 'n30', 'n6', 'n2'], 10)
finally: pass
Z.COL = bpy.data.collections['mundo']; FQ = []
def curva_(i): u = i * 2.05; return (22 - u * .92, -33 + u * .40 + 1.2 * S(i * .5), .42 + .2 * S(i)) if u < 26 else (22 - 26 * .92 - (u - 26) * .55, -33 + 10.4 + (u - 26) * .80, PI - .6)
for i in range(30): x, y, rz = curva_(i); FQ.append(P.inst('fq', FILA[i % 10], (x, y, 0), rz + PI + R.uniform(-.3, .3)))
FQ2 = [P.inst('fq2', FILA[(i * 3 + 1) % 10], (6.0 + i * 2.5, -9.5 + .5 * S(i * 2), 0), PI / 2 + R.uniform(-.35, .35)) for i in range(11)]; FQ3 = [P.inst('fq3', FILA[i], p, q) for i, p, q in ((0, (-21, 4.4, 0), 2.6), (4, (12.5, 5, 0), 2.9), (7, (24, 8, 0), 1.0), (2, (-23, 6, 0), .4), (5, (15.6, 19.4, HM), .3), (8, (-12, 19.2, HM), -.2), (9, (30, 19.0, HM), .1))]
def base(t, v=VEL, t1=None, regla='t_regla2', fq=0, fq2=0, fuera=(0, 0), h=16.4, bk=True):
    mecanica(t, v, -v, t1); muestra(RD, regla); ver(FQ, bool(fq)); ver(FQ2, bool(fq2)); ver(FQ3, True); ver(BAO, bk); notas(t, [(0, 0, 0)], False); hora(h); VE.location = (0, 0, -60); av.mini.rotation_euler = (0, .04 * S(t * 3), .1 * S(t * 1.7)); ver(to.tel, False); to.capa.rotation_euler = (.10 + .04 * S(t * 2.6), 0, .03 * S(t * 2)); [a.__setattr__('location', (0, 0, -60)) for a, _ in PAJ]
    for i, g in enumerate(FS): g.location = (XS['sb'[i]], -2.0, 0) if fuera[i] else (0, 0, -60); g.rotation_euler = (0, 0, 0)
def pasea(t, si=(1, 1)):
    """vecinos que se cruzan al fondo de la plaza"""
    if si[0]: u = (t * 2.3) % 40; camina(tr_[0], u, -22, -29, PI / 2)
    if si[1]: u = (t * 2.1 + 15) % 44; camina(tr_[1], u, 22, -31, -PI / 2)
def baja_en(c, t, s0, f0, per, n, vals, base_, v=VEL, k='s', dx=0, sube=0, tb=None, **kw):
    """camina hacia abajo por la escalera que sube: el pie de apoyo viaja con el peldaño"""
    tb = F_(K.INI[K_N[0]]) if tb is None else tb; ini, ev = marcha(s0, F_(f0), F_(per), n, sube, dur=.72); q = Pasos(ini, ev, .24, esc(k, tb, v)); f = PI * (t - F_(f0)) / F_(per); kw.setdefault('br', ((-.55 * C(f), .28, 0), (.55 * C(f), .28, 0))); kw.setdefault('an', (.55, .55)); kw.setdefault('cab', (.05 * S(2 * f), .05 * C(f), -.08 * C(f))); kw.setdefault('tor', (.0, .05 * C(f), .10 * C(f)))
    q.pon(c, t, XS[k] + dx, sube, sua=F_(per) * .5, lat=.04 * C(f), **kw); saldo_en(c, t, vals, base_); return c.raiz.location.copy()
K_N = [0]
def TT(*ns):
    def d(f):
        def g(t, u, dd): K_N[0] = max((n for n in ns if F_(K.INI[n]) <= t + 1e-6), default=ns[0]); f(t, u, dd)
        T(*ns)(g); return f
    return d
def pareja(t, s1=5.0, s2=11.0, h=1, m=1):
    if h: viaja(h1, t, 's', round(s1), F_(K.INI[K_N[0]]), VEL, 1)
    if m: cara(m1, 'risa' if S(t) > 0 else 'feliz'); sal(m1, 'n9'); viaja(m1, t, 'b', round(s2), F_(K.INI[K_N[0]]), -VEL, 0)
def en_banca(t, col, **kw): sentado(av, BA[0], BA[1] + .1, 1.60, PI, t, sep=1.0, **kw); sal(av, col)
@TT(53)
def _(t, u, d): base(t); aves(t, 0, 20, 40); pareja(t, 3, 14); sentado(tr_[1], 8.0, -20.4, 1.60, PI, t, sep=1.0); camina(tr_[0], 2.3 * u, -17, -9, PI / 2); camara((0, lerp(-60, -57, eo(u / d)), 6.4), (0, 10, 12.2), 40, t=t)
@TT(54)
def _(t, u, d): base(t); pasea(t); en_banca(t, 'n0', cab=(.22 + .03 * S(t * 2), 0, .05 * S(t)), tor=(-.10, 0, 0), br=((.40, .06, 0), (.40, .06, 0)), an=(.45, .45)); camara((BA[0] + .9, lerp(-7.6, -8.2, u / d), 3.7), (BA[0] - .1, BA[1], 4.0), 40, ap=3.2, f=(BA[0], BA[1] + .8, 4), t=t)
@TT(55)
def _(t, u, d): base(t); pasea(t); f = t * FPS; en_banca(t, 'r0' if f < 2035 or f >= 2044 else 'n0', cab=(.26, .05 * S(t * 2), .18 * S(t * 1.3)), tor=(-.14, 0, 0), br=((.45, .02, .1), (.45, .02, .1)), an=(.55, .55)); camara((BA[0] + lerp(5.4, 5.0, u / d), -11.4, 3.2), (BA[0] - .2, BA[1], 3.9), 38, rol=-.05, ap=3, f=(BA[0], BA[1] + .8, 4), t=t)
@TT(56)
def _(t, u, d): base(t); pareja(t, 4, 11); camina(tr_[0], 2.2 * u, 10.5, -7.5, PI / 2 + .3); en_banca(t, 'n0', cab=(-.06, 0, -.35 * ss(.1, .6, u)), br=((.35, .1, 0), (.35, .1, 0)), an=(.5, .5)); camara((lerp(-10.2, -9.4, u / d), -33.0, 9.0), (lerp(-.4, .2, u / d), 0, 8.2), 45, t=t)
@TT(57)
def _(t, u, d): base(t); pareja(t, 4, 7); camara((-5.4, lerp(-16.5, -15.6, u / d), 4.0), (-.1, 4, 5.0), 47, t=t)
def ante_regla(t, u, c, k=1): parado(c, -6.0, -6.2, 0, -1.05, t, cab=(-.14 * k, 0, -.40 * k), br=((.05, .16, 0), (.05, .16, 0)))
@TT(58)
def _(t, u, d): base(t); pareja(t, 6, 11, m=0); ante_regla(t, u, av, ss(.0, .5, u)); sal(av, 'n0'); camara((lerp(-8.5, -8.3, u / d), lerp(-22.8, -21.8, u / d), 3.6), (-8.1, -3.4, 4.7), 37, ap=5, t=t)
@TT(59)
def _(t, u, d): base(t, regla='t_regla3' if t >= F_(2150) else 't_regla2'); camara((-9.0, lerp(-16.4, -15.2, eo(u / d)), 4.4), (-9.25, -3.4, 4.8), 38, t=t)
@TT(60)
def _(t, u, d):
    base(t, regla='t_regla3'); pareja(t, 5, 11, m=0); k = ss(F_(2184), F_(2196), t); q = .5 + .5 * S(t * 11); sal(av, 'o0' if k > .3 else 'n0', .12 * q * k); r = .11 * S(t * 12)
    parado(av, -6.2, -6.4, 0, lerp(-.35, .08, k), t, br=((lerp(.05, 1.05 + r, k), lerp(.16, .02, k), -.55 * k), (lerp(.05, 1.05 - r, k), lerp(.16, .02, k), -.55 * k)), an=(lerp(.16, 1.2, k), lerp(.16, 1.2, k)), cab=(.10 * k + .05 * S(t * 9) * k, 0, lerp(-.25, .12, k)), tor=(-.06 * k, 0, .05 * S(t * 6) * k)); camara((-6.9, lerp(-17.6, -16.6, u / d), 4.5), (-6.6, -6, 4.7), 33, ap=3, f=(-6.2, -7, 4.6), t=t)
@TT(61)
def _(t, u, d):
    base(t); pasea(t); x = XS['s']; k = cl(u / .46)
    if u < .46: camina(av, 3.0 * u + .2, x, -4.6, PI, L=1.3)
    else: viaja(av, t, 's', 1, F_(2232), VEL, 1)
    sal(av, 'n0'); camara((-17.5, 1.4, 4.2), (-3, .2, 3.3), 42, t=t)
@TT(62)
def _(t, u, d):
    base(t); g = ss(F_(2244), F_(2251), t); tb = F_(2242); p = esc('s', tb, VEL)(6, t)
    if t < F_(2252): parado(av, XS['s'], p.y - .05, p.z, PI * (1 - g), t, br=((.1 + .4 * g, .2, 0), (.1 + .4 * g, .2, 0)), an=(.3 * g + .15,) * 2); sal(av, 'n0')
    else: baja_en(av, t, 6, 2261, 11, 3, [(F_(2261), 'v1', 'v1', 1)], 'n0', tb=tb, salta=0)
    camara((XS['s'] - .5, -11.2, 4.8), (XS['s'], 3, 5.3), 42, t=t, mano=.03)
@TT(63)
def _(t, u, d): base(t); pareja(t, 5, 13, h=0); l = baja_en(av, t, 6, 2268, 15, 4, [(F_(2268), 'v2', 'v2', 1), (F_(2283), 'v3', 'v3', 1)], 'v1', br=((.5 + .3 * S(t * 10), .7, 0), (.5 - .3 * S(t * 10), .7, 0)), an=(.9, .9)); camara((XS['s'] - 1.4, -6.6, 5.4), (XS['s'] + .1, l[1], l[2] + 3.7), 44, ap=4, t=t, mano=.05)
@TT(64)
def _(t, u, d): base(t); pasea(t); l = baja_en(av, t, 7, 2303, 21, 4, [(F_(2303), 'v4', 'v4', 1), (F_(2324), 'v5', 'v5', 1)], 'v3', br=((.4, .6 + .2 * S(t * 8), 0), (.4, .6 - .2 * S(t * 8), 0)), an=(.8, .8)); camara((XS['s'] - 13.0, 4.6, 9.4), (XS['s'], 7.2, 8.0), 42, ap=5, f=(XS['s'], 7, 8), t=t)
@TT(65)
def _(t, u, d): base(t); l = baja_en(av, t, 6, 2344, 20, 3, [(F_(2344), 'v6', 'v6', 1)], 'v5'); camara((XS['s'] - 1.0, -5.6, 3.6), (XS['s'], 4.2, 4.5), 42, ap=4, t=t)
@TT(66)
def _(t, u, d): base(t); pareja(t, 5, 14, h=0); baja_en(av, t, 4, 2364, 20, 3, [(F_(2364), 'v7', 'v7', 1)], 'v6'); parado(tr_[0], -8.6, -17.0, 0, PI - .3, t); parado(tr_[1], 2.6, -16.6, 0, PI + .4, t, br=((.4, .3, 0), (.2, .2, 0))); camara((-2.7, lerp(-24.4, -23.4, u / d), 5.2), (-2.4, 0, 6.6), 44, ap=6, f=(-3, 3, 5), t=t)
@TT(67)
def _(t, u, d): base(t, h=lerp(4 + 20 / 60, 4.5, ss(.05, .5, u))); aves(t, 10, 60, 44); camara((21.2, lerp(-6.4, -5.2, u / d), 28.6), (21, 12, 30.6), 42, t=t)
@TT(68)
def _(t, u, d):
    base(t); cara(m1, 'risa'); sal(m1, 'n9'); viaja(m1, t, 'b', 10, F_(2400), -VEL, 0); s = [(F_(f), v, v, 1) for f, v in ((2403, 'v143'), (2406, 'v398'), (2409, 'v568'))] + [(F_(2411), 'g600', 'g600', 1)]; k = ss(F_(2410), F_(2418), t); l = baja_en(av, t, 6, 2404, 9, 6, s, 'v11', br=((.4 + .9 * k, .4 + .9 * k, 0), (.4 + .9 * k, .4 + .9 * k, 0)), an=(.7, .7), cab=(-.10 * k, .08 * S(t * 12) * k, 0), salta=.0); camara((XS['s'] - 1.9, -8.4, 4.6), (XS['s'] + .2, 4, 5.6), 43, ap=4, f=(XS['s'], 3.6, 5), t=t)
@TT(69)
def _(t, u, d): base(t); pasea(t); cara(po, 'enojado'); parado(po, 7.5, -15.0, 0, PI - .22, t, br=((.75, .1, -.55), (1.05 + .03 * S(t * 3), .10, -.62)), an=(1.55, 1.75 + .05 * S(t * 5)), cab=(.04 + .03 * S(t * 2.4), .05, -.10 + .10 * S(t * 1.7))); camara((6.4, -6.0, 4.9), (7.3, -15, 4.5), 38, ap=2.8, f=(7.5, -14.4, 4.6), t=t)
@TT(70)
def _(t, u, d): base(t); k = ss(.35, .65, u); r = .12 * S(t * 15); cara(po, 'enojado' if u < .7 else 'serio'); ante_regla(t, u, po, 1); parado(po, -6.0, -6.2, 0, -1.0, t, br=((.1, .16, 0), (lerp(.1, 2.55, k), lerp(.16, .35 + r * k, k), -.5 * k)), an=(.2, lerp(.2, 1.6 + r, k)), cab=(-.10, .10 * k, -.35 + .06 * S(t * 3))); sal(av, 'v602'); baja_en(av, t, 6, 2478, 15, 5, [], 'v602'); camara((-7.4, lerp(-22.2, -21.2, u / d), 3.7), (-7.2, -3.4, 4.8), 36, ap=5, f=(-7.4, -5, 4), t=t)
@TT(71)
def _(t, u, d): base(t); cara(m1, 'feliz'); sal(m1, 'n9'); viaja(m1, t, 'b', 7, F_(2509), -VEL, 0); k = ss(.25, .5, u); baja_en(av, t, 6, 2508, 18, 3, [(F_(2526), 'v604', 'v604', 1)], 'v603', br=((lerp(.05, .55, k), lerp(.2, .85, k), 0), (lerp(.05, .55, k), lerp(.2, .85, k), 0)), an=(lerp(.2, 1.35, k),) * 2, cab=(-.06, .20 * k + .04 * S(t * 7), 0)); camara((XS['s'] - 1.6, -8.4, 4.5), (XS['s'] + .3, 4, 5.4), 43, ap=4, f=(XS['s'], 3.6, 5), t=t)
@TT(72)
def _(t, u, d): base(t); pasea(t, (1, 0)); cara(ab, 'abuela'); sal(ab, 'n3'); sal(av, 'n600'); camina(av, 2.2 * u, -4.2, -17.6, PI + .5, L=1.25); camina(ab, 2.2 * u, -.9, -18.6, PI + .5, L=1.1); camara((-3.2 - .5 * u, -4.4, 3.6), (-2.9 - .7 * u, -18, 4.3), 46, t=t)
@TT(73)
def _(t, u, d): base(t); pasea(t, (0, 1)); cara(ab, 'abuela_picara' if u > .5 else 'abuela'); sal(ab, 'n3'); k = ss(.05, .30, u); parado(ab, -3.95, -3.3, 0, PI, t, br=((.1, .16, 0), (lerp(.2, .98, k), lerp(.2, .02, k), 0)), an=(.2, lerp(.3, .10, k)), cab=(.10, 0, -.22 * ss(.3, .7, u)), tor=(-.05, 0, 0)); camara((-3.0, 4.6, 5.5), (-4.35, -3.2, 3.9), 44, ap=3.6, f=(-4.0, -2.8, 4.2), t=t)
@TT(74)
def _(t, u, d): base(t); cara(ab, 'abuela_viva'); baja_en(ab, t, 5, 2616, 21, 3, [(F_(2616), 'v4', 'v4', 1), (F_(2637), 'v5', 'v5', 1)], 'n3', br=((.35, .95, 0), (.35, .95, 0)), an=(.35, .35)); camara((XS['s'] - 4.2, -7.6, 7.6), (XS['s'] + .4, 3.4, 4.6), 44, ap=5, f=(XS['s'], 3, 4), t=t)
@TT(75)
def _(t, u, d): base(t, h=3 + 40 / 60 + 3 * ss(.05, .78, u)); aves(t, 34, 60, 44); camara((17.6, lerp(-5.8, -4.8, u / d), 27.6), (21, 12, 30.4), 42, t=t)
@TT(76)
def _(t, u, d):
    base(t); cara(ab, 'abuela_viva' if u < .5 else 'abuela_risa'); cara(m1, 'feliz'); sal(m1, 'n8'); viaja(m1, t, 'b', 9, F_(2668), -VEL, 0); s = [(F_(2668 + 4 * i), 'v%d' % v, 'v%d' % v, 1) for i, v in enumerate(CA_)]; r = .16 * S(t * 13); baja_en(ab, t, 5, 2676, 16, 5, s, 'v8641', br=((.5 + r, .85, 0), (.5 - r, .85, 0)), an=(.8, .8), cab=(-.14 + .07 * S(t * 13), .05 * S(t * 6), 0)); camara((XS['s'] - 1.4, -7.6, 4.7), (XS['s'] + .3, 3, 4.9), lerp(42, 40, u / d), ap=4, f=(XS['s'], 2.6, 4), t=t)
@TT(82)
def _(t, u, d): base(t, fq=1); pareja(t, 5, 11); pe.raiz.location = (0, -500, -60); camara((lerp(-16, -14.5, u / d), -53, 42), (3.5, -15.5, 0), 40, t=t)
def corredor(t, x, y, rz): f = t * 11; c10.pose((x, y, .16 * abs(S(f))), rz, (0, 0, -.05), pies=[(.55 * S(f), .55 * max(0, C(f)), .3 * S(f)), (-.55 * S(f), .55 * max(0, -C(f)), -.3 * S(f))], br=((-.9 * S(f), .15, 0), (.9 * S(f), .15, 0)), an=(1.4, 1.4), tor=(-.08, 0, .14 * S(f)), cab=(.03, 0, -.1 * S(f)))
@TT(83)
def _(t, u, d):
    base(t, fq2=0); sal(m1, 'n8'); sal(m2, 'n6'); cara(m1, 'feliz'); cara(m2, 'feliz'); y = -13; parado(m1, 6.6, y - .5, 0, PI + .5, t, 1); parado(h1, 8.4, y + 1.6, 0, -1.2, t, 2); parado(m2, 10.1, y - .3, 0, -1.1, t, 3); parado(cal, 12.9, y + .2, 0, -.7, t, 4); corredor(t, 15.7, y - .4, -.75); parado(pi_, 18.6, y + .6, 0, -.8, t, 5); sal(pi_, 'n4'); parado(tr_[0], 20.6, y + 2, 0, -1.0, t, 6)
    b = .05 * S(t * 5); PIPE.location = (14.30, y + 1.1, .02); PIPE.rotation_euler = (0, 0, -.25); PIC.rotation_euler = (0, .05 * S(t * 3), -.35 + .5 * ss(.3, .8, u)); camara((lerp(15.4, 14.8, u / d), -37.0, 4.4), (12.4, 0, 7.6), 40, ap=6, f=(12.9, y, 4), t=t)
def perrito(t, x, y, rz): pe.raiz.location = (x, y, 0); pe.raiz.rotation_euler = (0, 0, rz); [p.__setattr__('rotation_euler', (.05 * S(t * 3 + i), 0, 0)) for i, p in enumerate(pe.pt)]; pe.cz.rotation_euler = (.10 * S(t * 9), .06 * S(t * 4), .12 * S(t * 2.2)); pe.co.rotation_euler = (0, 0, .7 * S(t * 17))
@TT(84)
def _(t, u, d): base(t, fq2=0); sal(h2, 'n2'); cara(h2, 'feliz'); cara(vi_, 'feliz'); perrito(t, 14.2, -15.6, -1.15); k = .12 * S(t * 7); parado(vi_, 15.6, -13.4, 0, -.95, t, br=((.85 + k, .05, -.45), (.95 - k, .10, -.40)), an=(.55, .5), cab=(.10, 0, -.10)); parado(h2, 18.8, -12.4, 0, -.85, t, 2); corredor(t, 9.2, -13.0, -1.0); sal(c10, 'n0'); camara((11.6, -27.4, 4.2), (14.2, -13.6, 4.2), lerp(42, 40, u / d), ap=3.6, f=(15, -14.4, 4), t=t)
@TT(85)
def _(t, u, d):
    base(t, fq2=1); a, b = S(t * 13), S(t * 13 + PI); cara(ta, 'risa'); parado(ta, 1.4, -15.0, 0, .08, t, br=((1.0 + .45 * a, .32, -.1), (1.0 + .45 * b, .32, -.1)), an=(1.1, 1.1), cab=(.05 + .08 * S(t * 13), .06 * S(t * 6.5), 0), tor=(-.03, 0, .06 * S(t * 6.5))); parado(sx, 5.0, -14.6, 0, -.06, t, br=((.85, .10, -.62), (1.0, .10, -.62)), an=(.95 + .05 * a, 1.1 + .05 * b), cab=(-.10 + .10 * S(t * 6.5), 0, .10 * S(t * 3.2)), tor=(.06 * S(t * 6.5), 0, .10 * S(t * 3.2)))
    perrito(t, 6.6, -9.5, 1.2); parado(vi_, 4.0, -8.0, 0, .2, t); notas(t, [(.6, -16.4, 4.4), (5.2, -16.4, 5.6), (3.3, -15.6, 6.0)]); camara((3.2, lerp(-34.6, -33.4, u / d), 3.6), (3.2, -14, 5.0), 40, ap=4, f=(3, -15.4, 4), t=t)
CU = [(h2, 139, 3), (m2, 171, 6), (m1, 211, 9), (pi_, 250, 12)]
def cuatro(t, tb, v, t1, per, f0, vals=True, triste=0):
    for j, (c, b, s0) in enumerate(CU):
        cara(c, 'triste' if triste else 'risa'); f = f0 + j * 4
        if t1 is None or t < t1: n = int((F_(K.INI[88]) - F_(f)) / F_(per)) if t1 else 4; s = [(F_(f + i * per), f'v{b + 1 + i + (4 if K_N[0] == 88 else 0)}', f'v{b + 1 + i + (4 if K_N[0] == 88 else 0)}', 1) for i in range(5)]; baja_en(c, t, s0, f, per, 5, s, f'v{b + (4 if K_N[0] == 88 else 0)}', tb=tb)
@TT(86)
def _(t, u, d): base(t); cuatro(t, F_(3115), VEL, None, 20, 3122); camara((-11.8, lerp(-9.6, -8.6, u / d), 16.0), (-2.7, 6.6, 6.4), 49, t=t)
@TT(87)
def _(t, u, d): base(t, bk=False); m = F_(3202); aves(t, -6, 40, 44, 14); k = ss(m, m + .2, t); cara(to, 'orgullo' if t > m else 'picaro'); sal(to, 'o9800000'); r = .10 * S(t * 9); parado(to, -4.6, -14, 0, .06, t, br=((lerp(.98 + r * .5, .5, k), lerp(.02, 1.5, k), lerp(-.58, 0, k)), (lerp(.98 - r * .5, .5, k), lerp(.02, 1.5, k), lerp(-.58, 0, k))), an=(lerp(1.25 + r, .5, k), lerp(1.25 - r, .5, k)), cab=(-.06 - .10 * k, .06 * S(t * 3), 0)); cae(VE, t, m, (1.2, 11.0, 24.2), 14, .035); camara((-2.6, lerp(-37, -35.6, eo(u / d)), 3.0), (-.2, 4, 13.6), 48, t=t, mano=.02 + .16 * max(0, golpe(t, m, 22, 6)))
@TT(88)
def _(t, u, d):
    m = F_(3247); base(t, VEL, m); q = .16 * golpe(t, m, 13, 5); f = t * FPS
    for j, (c, b, s0) in enumerate(CU):
        p = esc('s', F_(3233), VEL, m)(s0, t); k = ss(m + .15 + j * .08, m + .5 + j * .08, t); cara(c, 'risa' if t < m + .1 else 'triste'); sal(c, f'v{b + (10 if t > F_(3240) else 9)}' if t < m + .55 else f'n{b + 10}'); parado(c, XS['s'], p.y - .05, p.z, 0, t, j, br=((lerp(.35, .05, k), lerp(.5, .14, k), 0),) * 2, an=(lerp(.6, .15, k),) * 2, tor=(-q * 1.5, 0, q * .5), cab=(lerp(-.05, .22, k) - q, 0, (.45 * S(t * 2.6 + j * 1.7)) * ss(m + .3, m + .7, t) * (1 - ss(m + 1.1, m + 1.4, t))))
    camara((-12.6, lerp(-12.6, -11.8, u / d), 13.2), (-2.6, 7.4, 7.0), 48, t=t, mano=.02 + .10 * max(0, golpe(t, m, 22, 6)))
def fuera_(t): cae(FS[0], t, F_(3317), (XS['s'], -2.0, 0)); cae(FS[1], t, F_(3322), (XS['b'], -2.0, 0))
@TT(89)
def _(t, u, d): base(t, 0, bk=False); fuera_(t); camara((0, lerp(-32.0, -30.0, u / d), 5.6), (0, 0, 6.8), 42, t=t, mano=.02 + .08 * max(0, golpe(t, F_(3317), 22, 6)) + .08 * max(0, golpe(t, F_(3322), 22, 6)))
@TT(90)
def _(t, u, d): base(t, 0, fuera=(1, 1), bk=False); cara(ab, 'abuela_picara'); sal(ab, 'g9800'); sal(av, 'v600'); parado(av, -2.0, -11, 0, .04, t, cab=(-.04, .08 * S(t * 2.4), .1 * S(t * 1.6))); parado(ab, 1.5, -11, 0, -.06, t, 2, br=((.05, .35, 0), (.05, .35, 0)), an=(.6, .6)); camara((-.3, lerp(-30.0, -29.0, u / d), 4.2), (-.2, -8, 5.2), 41, ap=4, f=(-.4, -11.6, 4), t=t)
def final(t, s0, f0, per, n, vals, b0, tb, **kw):
    f = PI * (t - F_(f0)) / F_(per); kw.setdefault('br', ((.05 - .28 * C(f), .16, 0), (.05 + .28 * C(f), .16, 0))); kw.setdefault('an', (.3, .3)); kw.setdefault('cab', (.10 + .04 * S(2 * f), .06 * C(f), .05 * S(t * 1.1))); to.capa.rotation_euler = (.12 + .05 * S(2 * f), 0, .04 * C(f)); return baja_en(to, t, s0, f0, per, n, vals, b0, tb=tb, tor=(-.06, .03 * C(f), .05 * C(f)), **kw)
def uno(t):
    """solo funciona la que sube"""
    base(t, VEL, None, fuera=(0, 1)); [o.__setattr__('location', pos(XS['b'], (i % NP) - 1.0)) for i, o in enumerate(PEL['b'])]
@TT(111)
def _(t, u, d): uno(t); cara(to, 'triste'); final(t, 6, 4250, 20, 6, [], 'v1100', F_(4241)); camara((.2, lerp(-32, -29.6, u / d), 5.4), (.1, 0, 7.8), 42, t=t)
@TT(112)
def _(t, u, d): uno(t); cara(to, 'triste'); final(t, 6, 4336, 20, 4, [], 'v1100', F_(4324)); camara((-11.4, lerp(-9.6, -9.2, u / d), 12.4), (-2.6, 5.4, 5.8), 44, ap=5, f=(XS['s'], 4, 5), t=t)
@TT(113)
def _(t, u, d): uno(t); cara(to, 'triste' if int(t * 1.1) % 3 else 'preocupado'); l = final(t, 6, 4377, 20.3, 7, [(F_(f), 'v%d' % v, 'v%d' % v, 1) for f, v in ((4377, 1101), (4398, 1102), (4418, 1103), (4438, 1104), (4458, 1105))], 'v1100', F_(4362)); camara((XS['s'] - .5, lerp(-9.0, -7.4, u / d), 5.0), (XS['s'] + .05, 4.0, lerp(6.0, 6.2, u / d)), 42, ap=4, f=(XS['s'], 4, 5), t=t)
