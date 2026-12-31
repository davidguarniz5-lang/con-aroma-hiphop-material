"""La escuela de tres pisos: corredor con barandales verdes y escalera exterior en zigzag"""
from verde import *; from reparto import *
import random; R = random.Random(12); V_ = Verde(); AV = Aves(); K.cielo(rot=.3)
HF, RS, DS, NS = 8.4, .60, 1.0, 7; bei = mat('beige_e', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#e2b986', brillo=1.1); bla = mat('blanco_e', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#fbf3e4', brillo=1.2); ver_ = mat('verde_e', '#12854a', .35, coat=.3); verp = mat('puerta_e', '#0f7a42', .4, coat=.3, bump=.12, bn=6); vid = mat('vidrio_e', '#1a3350', .05, coat=1, met=.3); neg = mat('hierro', '#0d0e10', .32, met=.7); hue = mat('hormigon_e', ph='brushed_concrete', coord='Object', esc=.16, tinte='#f2dcc0', brillo=1.1, nor=.8); esc_ = mat('peld_e', ph='brown_planks_07', coord='Object', esc=.3, tinte='#c08a58', brillo=1.1); pat = mat('patio', ph='concrete_floor_02', coord='Object', esc=.09, tinte='#e0ccb4', brillo=1.25); lin_ = mat('linea', '#f6f2e8', .7)
caja('pat', (170, 90, .5), None, pat, (0, -34, -.25), b=0); caja('campo', (900, 700, .4), None, V_.tierra, (0, 290, -.35), b=0); caja('ad', (90, 7, .3), None, hue, (0, -1.8, .02), b=.05)
[caja('jt', (.12, 90, .02), None, mat('junta', '#a8947c', .9), (x, -34, .01), b=0) for x in range(-80, 81, 10)]; [caja('jt', (170, .12, .02), None, mat('junta'), (0, y, .01), b=0) for y in range(-75, 1, 10)]
# cancha
cy = -34
for r in (6.0, 1.0): tubo('ci', [(r * C(2 * PI * i / 60) - 6, cy + r * S(2 * PI * i / 60), .02) for i in range(61)], .16, None, lin_, 6)
[caja('li', t, None, lin_, p, b=0) for t, p in (((.3, 36, .04), (-6, cy, .02)), ((56, .3, .04), (-6, cy + 18, .02)), ((56, .3, .04), (-6, cy - 18, .02)), ((.3, 36, .04), (-34, cy, .02)), ((.3, 36, .04), (22, cy, .02)))]
def canasta(x, s): tubo('ct', [(x, cy, 0), (x, cy, 10)], .22, None, neg, 10); caja('cb', (.2, 6, 4), None, lin_, (x + s * 1.2, cy, 11), b=.05); tubo('cb2', [(x, cy, 10), (x + s * 1.2, cy, 10.8)], .16, None, neg, 8); tubo('ca', [(x + s * (2.3 + .9 * C(2 * PI * i / 24)), cy + .9 * S(2 * PI * i / 24), 9.8) for i in range(25)], .07, None, mat('aro', '#e8501c', .4), 8)
canasta(-35.5, 1); canasta(23.5, -1)
# edificio
X0, X1 = -36, 5.6; W = X1 - X0; cx = (X0 + X1) / 2
for f in range(4): caja('lo', (W, 9.2, .8), None, bla, (cx, 5.0, f * HF - .4 + .0), b=.06) if f else None
caja('ro', (W + 1.4, 18, .9), None, bla, (cx, 9, 3 * HF + .3), b=.1); caja('mu', (W, 8, 3 * HF), None, bei, (cx, 13.2, 1.5 * HF), b=0); caja('late', (.6, 9, 3 * HF), None, bei, (X1 - .2, 13, 1.5 * HF), b=.03)
def baranda(x0, x1, y, z, eje='x'):
    q = (lambda a: (a, y)) if eje == 'x' else (lambda a: (y, a)); n = max(2, int(abs(x1 - x0) / .85)); tubo('bh', [(*q(x0), z + 2.9), (*q(x1), z + 2.9)], .12, None, ver_, 8); tubo('bh', [(*q(x0), z + .35), (*q(x1), z + .35)], .08, None, ver_, 8); [tubo('bv', [(*q(lerp(x0, x1, i / n)), z + .3), (*q(lerp(x0, x1, i / n)), z + 2.9)], .05, None, ver_, 6) for i in range(n + 1)]
for f in range(3):
    z = f * HF
    if f: baranda(X0, X1 - .4, .55, z); caja('ff', (W, .3, 1.3), None, ver_ if f == 9 else mat('faja', '#12854a', .35, coat=.3), (cx, .35, z - .30), b=.04); caja('fb', (W, .26, 1.5), None, bei, (cx, .42, z - 1.6), b=.03)
    for i in range(6): x = X0 + .6 + i * (W - 1.2) / 5; caja('co', (.75, .75, HF), None, bla, (x, .7, z + HF / 2), b=.05)
    for i in range(5):
        a = X0 + 4.6 + i * 8.05; caja('pu', (2.9, .3, 6.2), None, verp, (a, 9.1, z + 3.1), b=.04); [caja('pm', (.3, .5, 6.6), None, bla, (a + s * 1.6, 9.05, z + 3.2), b=.03) for s in (-1, 1)]; caja('pm', (3.6, .5, .35), None, bla, (a, 9.05, z + 6.4), b=.03); esfera('po', .14, None, mat('oro_e', '#d9a62e', .3, met=1), (a + 1.1, 8.85, z + 3.0), ns=12); caja('vi', (3.4, .25, 2.9), None, vid, (a + 3.9, 9.1, z + 4.3), b=.02); [caja('vm', (.2, .4, 3.2), None, bla, (a + 3.9 + s * 1.75, 9.05, z + 4.3), b=.02) for s in (-1, 0, 1)]; [caja('vm', (3.8, .5, .22), None, bla, (a + 3.9, 9.0, z + q), b=.02) for q in (2.75, 5.85)]
for f, i, t in ((2, 4, 't_3b'), (1, 4, 't_6a'), (0, 4, 't_2c'), (2, 3, 't_3b'), (1, 3, 't_6a')): rotulo('sa', [t], 2.1, 1.16, (X0 + 4.6 + i * 8.05, 8.8, f * HF + 5.35), marco='#f4f1ea', emi=.15)
caja('le', (25, .7, 5.4), None, bla, (X1 - 14.2, 1.4, 3 * HF + 3.6), b=.08); lamina('lt', 21.5, 4.0, None, mat('t_primaria', tex=f'{Z.TX}t_primaria.png', ru=.5), (X1 - 14.2, 1.02, 3 * HF + 3.6)); tubo('as', [(X1 + 1, -9, 0), (X1 + 1, -9, 0)], .1, None, neg, 6)
# escalera: carril B (atrás, sube hacia +X) y carril A (delante, sube hacia -X)
EX, YB, YA = 9.4, -2.0, -5.4; M = Matrix
def tramo(x0, y, z0, s):
    for i in range(1, NS + 1): caja('pe', (DS + .06, 3.0, .22), None, hue, (x0 + s * (i - .5) * DS, y, z0 + i * RS - .11), b=.03, seg=2); caja('pc', (DS, 2.8, .5), None, esc_, (x0 + s * (i - .5) * DS, y, z0 + i * RS - .42), b=.02, seg=1)
    L = math.hypot(NS * DS, NS * RS); [caja('zb', (L, .22, .9), None, esc_, (x0 + s * NS * DS / 2, y + q, z0 + NS * RS / 2 - .25), (0, -s * math.atan2(RS, DS), 0), b=.03) for q in (-1.5, 1.5)]
    for q in (-1.42, 1.42):
        a = lambda u, h: (x0 + s * u * NS * DS, y + q, z0 + u * NS * RS + h); tubo('ph', [a(-.02, 3.0), a(1.02, 3.0)], .12, None, ver_, 8); tubo('ph', [a(0, .6), a(1, .6)], .07, None, ver_, 6); [tubo('pv', [a(i / 9, .4), a(i / 9, 3.0)], .05, None, ver_, 6) for i in range(10)]
for f in range(2):
    z = f * HF; tramo(EX, YB, z, 1); tramo(EX + NS * DS, YA, z + HF / 2, -1); xl = EX + NS * DS; caja('la', (3.4, 6.8, .5), None, hue, (xl + 1.7, (YA + YB) / 2, z + HF / 2 - .25), b=.04); baranda(YA - 1.5, YB + 1.5, xl + 3.3, z + HF / 2, 'y'); baranda(xl, xl + 3.3, YB + 1.45, z + HF / 2); baranda(xl, xl + 3.3, YA - 1.45, z + HF / 2)
    caja('pl', (EX - X1 + .4, 8.6, .8), None, hue, ((EX + X1) / 2, -2.9, z + HF - .4), b=.05); baranda(X1, EX, YA - 1.5, z + HF); caja('pl2', (EX - X1 + .4, 2.4, .8), None, hue, ((EX + X1) / 2, 2.4, z + HF - .4), b=.04); baranda(1.2, 3.4, EX, z + HF, 'y')
baranda(YB - 1.5, YB + 1.5, EX + .05, 2 * HF, 'y')
for x in (EX - .5, EX + NS * DS + 3.0): [caja('cl' if x > 12 or y > -3 else 'colf', (.7, .7, 2 * HF + (3 if x < 12 else -4.4)), None, bla, (x, y, (2 * HF + (3 if x < 12 else -4.4)) / 2), b=.05) for y in (YA - 1.9, YB + 1.9)]
for x, y, e in ((24, 8, 1.2), (32, 2, 1.3), (27, 22, 1.4), (-46, 6, 1.3), (42, 18, 1.4), (15, 30, 1.4), (52, -10, 1.3), (-54, -14, 1.4)): V_.arbol(x, y, e)
for i in range(60): x, y = R.uniform(-140, 140), R.uniform(45, 130); V_.arbol(x, y, R.uniform(1, 1.7))
V_.pasto(12, 60, 12.5, 34, 700, 1.0, 1.7); [V_.arbusto(x, y, e) for x, y, e in ((22.5, -6.5, 1.5), (24.6, -1, 1.2), (-38.5, -3, 1.3), (21.6, 3, 1.2))]; [(caja('jd', (4.2, 2.2, .9), None, esc_, (x, -5.6, .45), b=.08), V_.arbusto(x - .9, -5.6, .8, .7), V_.arbusto(x + .9, -5.6, .75, .7)) for x in (-26, -15)]
gente()
av = protagonista(['n12', 'v52', 'g52', 'n52', 'n13', 'n14', 'r51', 'r50', 'r49', 'r48', 'r47', 'r46', 'r12'] + ['v%d' % v for v in range(13, 40, 1)]); a1 = gente_('a1', ['n6'], ('feliz',), esc=.92, piel='#e0b48c', sup='#1c1d24', pan='#2d4f8c', pelo='corto', pcol='#a8241c'); a2 = gente_('a2', ['n2'], ('risa',), esc=.88, piel='#8a5230', sup='#e8a21e', pan='#23407a', pelo='mono', pcol='#17120f'); a3 = gente_('a3', ['n9'], ('feliz',), esc=.9, piel='#d9a57e', sup='#2f9a5a', pan='#3a3a44', pelo='copete', pcol='#5a3216')
BAL = mueve(nodo('balon')); esfera('ba', .62, BAL, mat('balon', '#e8742a', .6, bump=.5, bn=40), (0, 0, 0), ns=24); [tubo('bl', [(.625 * C(2 * PI * i / 24), 0, .625 * S(2 * PI * i / 24)) if e else (0, .625 * C(2 * PI * i / 24), .625 * S(2 * PI * i / 24)) for i in range(25)], .025, BAL, neg, 6) for e in (0, 1)]
foco_('rel', (-5, -12, 9), (12, -2.6, 5), 0, '#ffe9cc', 6)
COLF = [o for o in bpy.data.objects if o.name.startswith('colf')]
def base(t): ver(COLF, True); LUZ['rel'].energy = 0; AV.guarda(); av.mini.rotation_euler = (0, .04 * S(t * 3), .1 * S(t * 1.7)); BAL.location = (0, 0, -60)
def patio(t, u): camina(a1, 2.6 * u, -3.5, -11, PI / 2); q = t * 6.5; parado(a2, 3.4, -31, 0, 1.4, t, br=((.6 + .4 * abs(S(q)), .1, 0), (.1, .2, 0)), an=(.6, .2), pies=[(.3, 0, 0), (-.3, 0, 0)]); BAL.location = (4.9, -31.3, .62 + 2.5 * abs(C(q))); BAL.rotation_euler = (t * 4, 0, 0)
psB = lambda i, t: Vector((0, (i - .5) * DS, i * RS)) if i > 0 else Vector((0, (i - .5) * DS, 0))
def pasos(c, t, car, z, n0, t0, per, n, sube, vals, b, **kw):
    ini, ev = marcha(n0, t0, per, n, sube, dur=.95); q = Pasos(ini, ev, .24, psB); f = PI * (t - t0) / per; tr = ((EX, YB, z), -PI / 2) if car == 'B' else ((EX + NS * DS, YA, z + HF / 2), PI / 2); kw.setdefault('br', ((-.8 * C(f), .25, 0), (.8 * C(f), .25, 0))); kw.setdefault('an', (1.0, 1.0)); kw.setdefault('cab', (.05, .05 * C(f), -.08 * C(f))); kw.setdefault('tor', (-.14 if sube else .02, .04 * C(f), .12 * C(f))); q.pon(c, t, 0, sube, sua=per * .6, tr=tr, lat=.04 * C(f), **kw); saldo_en(c, t, vals, b)
def baja_todo(t, t0, per=.085):
    """recorre el corredor y toda la escalera corriendo"""
    u = t - t0; T1 = .42
    if u < T1: camina(av, 9.0 * u, EX - 1.6 - 9.0 * T1, YA + .2, PI / 2, z=2 * HF, L=1.9, alto=.6, braceo=1.0, an=(1.2, 1.2)); sal(av, 'n12'); return
    u -= T1; n = NS + 1; tr = n * per; gi = .16; ci = tr + gi; j = int(u // ci); v = u - j * ci; c = 'AB'[j % 2]; z = (1 - j // 2) * HF; e = 12 + j * 7 + min(NS, int(v / per))
    if j > 3: j = 3; v = 9; z = 0; c = 'B'
    pasos(av, min(t, t0 + T1 + j * ci + tr), c, z, NS, t0 + T1 + j * ci + per, per, NS, 0, [], 'v%d' % max(13, min(39, e))); av.raiz.location[2] += .10 * abs(S(PI * v / per)) * (v < tr)
@T(37)
def _(t, u, d): base(t); AV.vuela(t, -4, 60, 62, 26); patio(t, u); baja_todo(t, F_(INI[37]) - .05, .075); camara((9.4, lerp(-68, -65.5, eo(u / d)), 8.0), (7.6, 0, 16.2), 43, t=t)
@T(38)
def _(t, u, d): base(t); per = .118; s = [(F_(1506) + .03 + i * per, 'v%d' % (31 + i), 'v%d' % (31 + i), 1) for i in range(8)]; pasos(av, min(t, F_(1506) + 7.3 * per), 'B', 0, NS, F_(1506) + per * .3, per, 7, 0, s, 'v31', an=(1.1, 1.1)); av.raiz.location[2] += .12 * abs(S(PI * (t - F_(1506)) / per)) * (t < F_(1506) + 6.5 * per); parado(a3, 24.5, 3.5, 0, -.8, t); LUZ['rel'].energy = 5200; camara((lerp(-11.4, -10.2, u / d), -8.2, 4.4), (12.5, -2.9, 5.9), 42, t=t)
@T(39)
def _(t, u, d): base(t); m = F_(1537); k = ss(m - .02, m + .12, t); h = salto(t, m, .36, .75); saldo_en(av, t, [(m, 'g52', 'v52', .30)], 'v52'); parado(av, 14.0, -13.5, h, .04, t, br=((lerp(.1, .3, k), lerp(.2, 2.55, k), 0),) * 2, an=(.25, .25), cab=(-.12 * k, .06 * S(t * 14) * k, 0), pies=[(.12 * k, -.25 * h, .3 * h), (-.12 * k, -.25 * h, .3 * h)], agacha=.18 * ss(m - .16, m - .06, t) * (1 - k)); camara((13.8, lerp(-27.4, -26.4, u / d), 4.2), (14.0, -13, 4.9), 40, ap=4, f=(14, -13.6, 4), t=t)
@T(40)
def _(t, u, d):
    base(t); ver(COLF, False); L = [(1556, 51), (1562, 50), (1565, 49), (1568, 48), (1571, 47), (1574, 46)]; s = [(F_(f), f'r{v}', f'r{v}', 1) for f, v in L]; T0 = [F_(f) for f, _ in L]; ev = []; pr = F_(1552)
    for j, a in enumerate(T0): ev.append((max(pr, a - .20), a, j % 2, 2 + j)); pr = a - .02
    q = Pasos((0, 1), ev, .22, psB); f = PI * u * 4.6 * (1 - ss(.85, 1.0, u)); c_ = ss(.85, 1.1, u); q.pon(av, t, 0, 1, sua=.10, tr=((EX + NS * DS, YA, HF / 2), PI / 2), br=((lerp(.6 * C(f), .1, c_), .15, 0), (lerp(-.35 * C(f), -.05, c_), .42, 0)), an=(.5, .25), tor=(-.16 - .06 * S(t * 7) * c_, 0, .22), cab=(.16 + .06 * S(t * 7), 0, .30 * ss(.2, .5, u)), agacha=.08 + .04 * S(t * 7) * c_); saldo_en(av, t, s, 'n52'); k = ss(.05, .95, u / d); camara((lerp(6.6, 3.4, k), -19.6, lerp(11.2, 13.8, k)), (lerp(14.4, 11.4, k), -5, lerp(8.0, 10.7, k)), 41, t=t)
@T(41)
def _(t, u, d):
    base(t); m, n = F_(1593), F_(1614); q = .5 * golpe(t, m, 16, 6); k = ss(n, n + .2, t); saldo_en(av, t, [(m, 'r12', 'n12', F_(1614) - m)], 'n13'); XA = X0 + 4.6 + 4 * 8.05; parado(av, XA + 2.3, 3.2, 2 * HF, -.10 + .1 * k, t, br=((.75, .25, -.1), (.75, .25, -.1)), an=(.45, .45), tor=(-.16 - .1 * q, 0, .1 * q), cab=(.14 + .25 * q + .12 * k, .10 * q, .20 * S(t * 2) * (1 - k)), agacha=.05); camara((XA - .4, lerp(-15.6, -14.8, u / d), 2 * HF + 4.6), (XA + .9, 6, 2 * HF + 4.0), 46, t=t)
