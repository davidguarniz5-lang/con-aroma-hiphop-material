"""Reparto del video: cada función arma un personaje (con sus caras y saldos) y lo apunta en el elenco."""
import math, random
from piezas import *
import piezas as Z, cine as K
from pueblo import junta
def alta(n, k): k.n = n; K.ELENCO[n] = k; return k
ORO = lambda: mat('oro_v', '#e6a51c', .26, met=.95, coat=.3)
def protagonista(vs):
    k = avatar(); k.n = 'av'; K.saldos(k, vs, 1.16, (0, -.70, 3.30 - k.hip)); return alta('av', k)
def abuela(vs, cs=('abuela',), con_flor=True, n='ab'):
    k = vecino(n, '#a8714e', '#6a35b0', '#5a2414', cara='abuela', pelo='mono', pcol='#8d8f94'); gafas(k); saco(k); K.caras(k, list(cs)); K.saldos(k, vs, .92, (-.42, -.68, 3.42 - k.hip)); k.fl = flor(k.mu[0], (.0, -.12, -.25)) if con_flor else None; return alta(n, k)
def con_flor(k, si): K.ver(K.sub(k.fl), si)
def senor(vs, cs=('preocupado',), n='em'):
    k = vecino(n, '#b9794f', '#5aa9e6', '#15161f', cara='preocupado', pelo='copete'); corbata(k); K.caras(k, list(cs)); K.saldos(k, vs, 1.0, (.22, -.70, 3.05 - k.hip), (0, .06, 0)); return alta(n, k)
def gente_(n, vs=(), cs=('feliz',), esc=1, w=.92, loc=None, **kw):
    k = vecino(n, kw.pop('piel', '#d9a57e'), kw.pop('sup', '#9fa9c8'), kw.pop('pan', '#2d4f8c'), cara=cs[0], **kw); k.raiz.scale = (esc,) * 3; K.caras(k, list(cs))
    if vs: K.saldos(k, list(vs), w, loc or (0, -.70, 3.15 - k.hip))
    return alta(n, k)
def corona(c, z=1.08, r=.60, piel=True, esc=1):
    g = nodo('corona', c, (0, .06, z)); g.scale = (esc,) * 3; o = ORO(); N = 40
    V, F = [], []
    for i in range(N * 2):
        a = PI * i / N; pk = abs(((i / (2 * N)) * 7 + .5) % 1 - .5) * 2; h = .20 + .46 * pk ** 1.4
        V += [(r * C(a), r * S(a), 0), ((r + .05 + .10 * h) * C(a), (r + .05 + .10 * h) * S(a), h)]
    for i in range(N * 2): j = (i + 1) % (N * 2); F.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
    q = obj('cor', malla('cor', V, F), g, o); m = q.modifiers.new('s', 'SOLIDIFY'); m.thickness = .07
    for i in range(7): a = 2 * PI * i / 7; esfera('bo', .085, g, o, ((r + .125) * C(a), (r + .125) * S(a), .70), ns=14)
    for i in range(7): a = 2 * PI * (i + .5) / 7; esfera('ge', .075, g, mat('gema', '#d0122e', .08, coat=1), ((r + .05) * C(a), (r + .05) * S(a), .17), ns=12)
    if piel: tubo('armi', [((r + .04) * C(2 * PI * i / 36), (r + .04) * S(2 * PI * i / 36), -.02 + .02 * S(i * 2.1)) for i in range(37)], .145, g, mat('armino', '#f6f2ec', .95, bump=1, bn=9, sss=.1), 14)
    return g
def torres(vs, cs=('orgullo',), n='to'):
    k = vecino(n, '#f0cdb0', '#c01420', '#8f0f1a', zap='#d99a18', cara='orgullo', pelo='corto', pcol='#c98a3c'); t = -k.hip; o = ORO(); r = mat('capa', '#b80f1c', .62, bump=.15, bn=30); am = mat('ribete', '#f2b62c', .35, met=.6)
    corona(k.cab); K.caras(k, list(cs)); caja('fr', (.13, .06, 1.95), k.tor, am, (0, -.54, 2.98 + t), b=.02); caja('ci', (2.0, 1.08, .15), k.tor, am, (0, 0, 2.52 + t), b=.03); caja('ci2', (2.02, 1.10, .10), k.tor, am, (0, 0, 2.02 + t), b=.03); caja('heb', (.42, .10, .30), k.tor, o, (0, -.55, 2.52 + t), b=.05)
    hb = mat('hombrera', '#f0941c', .30, met=.55, bump=.9, bn=4.5, coat=.5); bl = mat('blanco_r', '#f4ead8', .5)
    for i, s in enumerate((-1, 1)):
        h = nodo('homb', k.tor, (s * 1.36, 0, 3.98 + t)); h.rotation_euler = (0, s * .20, 0); k.S[f'h{i}'] = h; esfera('ho', .74, h, hb, (s * .06, 0, -.10), (1.0, .98, .66), 30); tubo('rb', [(s * .06 + .755 * C(2 * PI * j / 32), .74 * S(2 * PI * j / 32), -.16) for j in range(33)], .085, h, bl, 10); tubo('rb2', [(s * .06 + .52 * C(2 * PI * j / 32), .51 * S(2 * PI * j / 32), .22) for j in range(33)], .035, h, o, 8)
        for j in range(5): a = -PI / 2 + (j - 2) * .62; esfera('re', .055, h, o, (s * .06 + .70 * C(a), .69 * S(a), .06), ns=10)
        caja('pu', (.80, .86, .16), k.an[i], am, (0, 0, -.54), b=.05); caja('tob', (.96, 1.0, .14), k.pi[i][1], am, (0, 0, -.70), b=.04)
    tubo('buf', [((.60 + .03 * S(j * 1.3)) * C(2 * PI * j / 30), (.52 + .03 * S(j * 1.7)) * S(2 * PI * j / 30) - .03, 4.06 + t + .05 * S(j * .9)) for j in range(31)], .20, k.tor, r, 14); tubo('bufp', [(.34, -.60, 4.0 + t), (.40, -.68, 3.72 + t), (.44, -.64, 3.42 + t)], [.15, .13, .05], k.tor, r, 10)
    # capa: malla con pliegues, cuelga de la espalda
    g = k.capa = nodo('capa_n', k.tor, (0, .52, 3.96 + t)); V, F = [], []; nu, nv = 30, 16
    for j in range(nv + 1):
        for i in range(nu + 1): u, v = i / nu * 2 - 1, j / nv; V.append((u * (.92 + .42 * v), .10 + .30 * v + .10 * S(u * 9 + 1) * v + .05 * S(u * 17) * v - .28 * abs(u) ** 3 * (1 - .4 * v), -3.35 * v))
    for j in range(nv):
        for i in range(nu): a = j * (nu + 1) + i; F.append((a, a + 1, a + nu + 2, a + nu + 1))
    q = obj('capa', malla('capa', V, F), g, r); m = q.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05
    tel = mat('telefono', '#0c0d10', .15, coat=1); k.tel = [caja('tel', (.34, .12, .78), k.mu[0], tel, (.0, -.30, -.30), b=.05)]
    K.saldos(k, vs, 1.0, (0, -.72, 3.36 - k.hip)); return alta(n, k)
def policia(n='po'):
    k = gente_(n, (), ('enojado', 'serio'), piel='#c98b52', sup='#1a3fa0', pan='#14307c', zap='#0c0c0e'); t = -k.hip; az = mat('gorra', '#12307e', .6, bump=.1); o = ORO(); ne = mat('charol', '#08080a', .15, coat=1)
    loft('go', [(1.02, .64, .62, 0, .02), (1.30, .66, .64, 0, .02), (1.42, .80, .76, 0, .0), (1.66, .74, .70, 0, .06)], k.cab, az, e=2.4, tapa=.08); tubo('gb', [(.655 * C(2 * PI * j / 32), .635 * S(2 * PI * j / 32) + .02, 1.16) for j in range(33)], .075, k.cab, ne, 8)
    V, F = [], []
    for j in range(2):
        for i in range(13): a = PI + PI * i / 12; q = .60 + .34 * j; V.append((q * C(a) * (1 if j == 0 else .80), q * S(a) - .02, 1.12 - .07 * j))
    for i in range(12): F.append((i, i + 1, i + 14, i + 13))
    q = obj('vis', malla('vis', V, F), k.cab, ne); m = q.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05
    for p, z, y, e in ((k.cab, 1.44, -.76, .17), (k.tor, 3.35 + t, -.58, .18)): esfera('pl', e, p, o, (0 if p is k.cab else .48, y, z), (1, .3, 1.15), 8)
    caja('cn', (1.98, 1.07, .20), k.tor, ne, (0, 0, 2.02 + t), b=.03); caja('hb', (.32, .08, .24), k.tor, mat('plata', '#cfd3d8', .25, met=1), (0, -.54, 2.02 + t), b=.03); caja('bo', (.05, .04, 1.7), k.tor, mat('azul_o', '#0f2766', .7), (0, -.53, 3.0 + t), b=.01); [caja('ch', (.42, .5, .07), k.tor, o, (s * .78, 0, 4.02 + t), b=.02) for s in (-1, 1)]; return k
def obrero(vs, n='ob'):
    k = gente_(n, vs, ('sonrisota', 'feliz'), piel='#8a5230', sup='#5d6470', pan='#1f49a8', zap='#3a2416', w=.86, loc=(.30, -.76, 3.25 - 2.0)); t = -k.hip; na = mat('chaleco', '#f4591a', .7, bump=.15, bn=60); cr = mat('reflec', '#f2f0d8', .3, emi=.12); ca = mat('casco', '#f2641c', .22, coat=.6)
    for s in (-1, 1): loft('cv', [(1.98 + t, .44, .56, s * .53, 0), (3.2 + t, .44, .56, s * .53, 0), (3.98 + t, .34, .56, s * .58, 0)], k.tor, na, e=7, tapa=.05); caja('rf', (.90, 1.17, .16), k.tor, cr, (s * .53, 0, 2.75 + t), b=.02); caja('rf2', (.15, 1.17, 1.9), k.tor, cr, (s * .62, 0, 3.02 + t), b=.02)
    loft('ca', [(.98, .66, .66, 0, .04), (1.30, .64, .64, 0, .04), (1.52, .48, .50, 0, .05), (1.62, .22, .26, 0, .05)], k.cab, ca, e=2.3, tapa=.08); loft('al', [(.94, .74, .84, 0, -.06), (1.02, .72, .82, 0, -.06)], k.cab, ca, e=2.3, tapa=.03); caja('cs', (.14, 1.1, .10), k.cab, ca, (0, .04, 1.60), b=.04); return k
def pelo_picos(k, col, seed=3, n=26, h=.62):
    m = mat('pelo_' + col, col, .6, bump=.3, bn=9); esfera('p', .69, k.cab, m, (0, .14, .99), (1.02, .98, .50)); R = random.Random(seed)
    for i in range(n): a = R.uniform(0, 2 * PI); r = .58 * math.sqrt(R.random()); x, y = r * C(a), r * S(a) + .06; q = h * R.uniform(.7, 1.2); tubo('pi', [(x, y, 1.12), (x * 1.35, y * 1.3, 1.12 + q * .6), (x * 1.7 + R.uniform(-.1, .1), y * 1.6 - .05, 1.12 + q)], [.19, .12, .012], k.cab, m, 8)
def pelo_largo(k, col, w=1.0):
    m = mat('pelo_' + col, col, .45, bump=.4, bn=9, coat=.15); esfera('p', .71, k.cab, m, (0, .15, .97), (1.05, 1.0, .60)); R = random.Random(5)
    for i in range(17):
        a = -.25 + (PI + .5) * i / 16; x, y = .66 * C(a), .60 * S(a) + .10; l = R.uniform(1.7, 2.1) * w if 2 < i < 14 else R.uniform(1.3, 1.7) * w; tubo('m', [(x * .8, y * .8, 1.25), (x * 1.06, y * 1.06, .75), (x * 1.12, y * 1.12, .1), (x * 1.10, y * 1.05 + .02, .95 - l)], [.13, .16, .17, .05], k.cab, m, 9)
    for s in (-1, 1): [tubo('fl', [(s * .02, -.30 - dy, 1.36), (s * (.28 + dx), -.60, 1.20 + dx * .3), (s * .60, -.54, .82), (s * .67, -.42, .20)], [.12, .15, .14, .04], k.cab, m, 9) for dx, dy in ((0, 0), (.16, -.14))]
def barba(k, col='#e8e4dc'):
    m = mat('pelo_' + col, col, .9, bump=.7, bn=8); esfera('p', .71, k.cab, m, (0, .15, .99), (1.03, 1.0, .55)); [esfera('ba', .24, k.cab, m, (x, -.50, z), (1, .7, 1), 14) for x, z in ((-.42, .22), (-.2, .06), (0, -.02), (.2, .06), (.42, .22), (-.28, -.12), (.28, -.12), (0, -.26))]; [esfera('rz', .22, k.cab, m, (.62 * C(a), .5 * S(a) + .12, 1.22), ns=12) for a in [2 * PI * i / 9 for i in range(9)]]
def perro(n='pe'):
    """perro de bloques; camina hacia -Y"""
    class Pe: pass
    k = Pe(); k.n = n; k.raiz = nodo(n); r_ = k.raiz; a = mat('perro', '#d98a2c', .7, bump=.2, bn=30); b = mat('perro_o', '#8a4216', .75, bump=.2, bn=30); c = mat('perro_c', '#f0dcb8', .75); ne = mat('pipe_nariz', '#120d0f', .22, coat=.7); k.pt = []
    caja('cu', (1.15, 2.7, 1.15), r_, a, (0, 0, 1.75), b=.12); caja('lo', (1.18, 1.5, .4), r_, b, (0, .3, 2.20), b=.10); caja('pe', (.9, .3, .9), r_, c, (0, -1.28, 1.65), b=.1)
    for x in (-.36, .36):
        for y in (-.98, 1.0): p = nodo('pt', r_, (x, y, 1.35)); caja('pa', (.40, .44, 1.25), p, a, (0, 0, -.60), b=.06); caja('pz', (.44, .56, .22), p, c, (0, -.05, -1.22), b=.06); k.pt.append(p)
    h = k.cz = nodo('cz', r_, (0, -1.35, 2.35)); caja('ca', (1.25, 1.1, 1.1), h, a, (0, -.35, .35), b=.12); caja('ho', (.72, .70, .55), h, c, (0, -1.10, .10), b=.1); esfera('na', .16, h, ne, (0, -1.47, .30), (1.2, .7, .9), 14); caja('le', (.26, .5, .07), h, mat('lengua', '#e0566a', .4), (.08, -1.42, -.20), (.35, 0, 0), b=.03)
    for s in (-1, 1): caja('or', (.16, .55, .95), h, b, (s * .70, -.15, .28), (0, s * -.10, 0), b=.06); esfera('oj', .14, h, mat('blanco_ojo', '#ffffff', .2), (s * .34, -.90, .55), (1, .3, 1.2), 14); esfera('pu', .08, h, ne, (s * .33, -.945, .54), (1, .4, 1.2), 12)
    q = k.co = nodo('co', r_, (0, 1.3, 2.1)); caja('cl', (.26, .26, 1.0), q, a, (0, .12, .45), (-.35, 0, 0), b=.08); tubo('cr', [(.55 * C(2 * PI * j / 20), -1.32 + .1 * S(2 * PI * j / 20), 2.05 + .50 * S(2 * PI * j / 20)) for j in range(21)], .07, r_, mat('collar', '#c8142a', .4), 8); K.ELENCO[n] = k; return k
PAL = [('#d9a57e', '#9fa9c8', '#2d4f8c', 'largo', '#7a2a14'), ('#8a5230', '#c22b2b', '#e9e6df', 'corto', '#120e0c'), ('#e0b48c', '#2f9a5a', '#3a3a44', 'copete', '#5a3216'), ('#b9794f', '#e8a21e', '#23407a', 'mono', '#17120f'), ('#f0cdb0', '#7a3fb0', '#1d1d24', 'largo', '#c9781c'), ('#6a3f26', '#2a6ad0', '#5b3a22', 'corto', '#0d0b0a'), ('#d2996a', '#d8d4cc', '#234a34', 'copete', '#1a1210'), ('#e6bd98', '#e0588a', '#2c3550', 'mono', '#8a4a20'), ('#c08050', '#1c1d24', '#6a6d78', 'corto', '#6b3a1c'), ('#a8714e', '#7fb8d8', '#3b2a4a', 'largo', '#1a1312')]
def gentio(vals, n=10, brazos=None):
    """vecinos de fondo: cada uno queda en una sola malla para repetirlos sin gastar memoria"""
    import bpy; G = []; K.texturas(list(vals)); R = random.Random(8)
    for i in range(n):
        p, s, q, h, c = PAL[i % 10]; k = vecino(f'g{i}', p, s, q, cara=('feliz', 'serio', 'risa')[i % 3], pelo=h, pcol=c); v = vals[i % len(vals)]; saldo_ = K.saldos; k.n = f'g{i}'; saldo_(k, [v], .92, (0, -.70, 3.15 - k.hip)); a = R.uniform(0, .3); k.pose(br=((a, .14, 0), (-a * .6, .14, 0)), an=(.25, .2), pies=[(.12, 0, 0), (-.12, 0, 0)]); bpy.context.view_layer.update(); L = [o for o in K.sub(k.raiz) if o.type == 'MESH']; E = [o for o in K.sub(k.raiz) if o.type == 'EMPTY']; G.append(junta(f'gentio{i}', L)); [bpy.data.objects.remove(o) for o in E]
    return G
