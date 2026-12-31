"""Tomas de la plaza y la escalera del parque"""
import random
from cine import *; from reparto import *; import cine as K, pueblo as P
H = P.crea(); AR, TRO = H['AR']; R = random.Random(5)
y_, z_ = P.N_ * P.D_ + 1, P.N_ * P.R_
for x, y, e in ((-14, 22, 1.0), (-6, 30, .8), (5, 28, .85), (13, 20, 1.05), (-22, 16, 1.2), (23, 14, 1.15), (0, 36, .8), (30, 26, 1.2), (-31, 28, 1.2)): P.inst('ar', AR[R.randrange(3)], (x, y_ + y - 6, z_), R.uniform(0, 6), e); P.inst('tr', TRO, (x, y_ + y - 6, z_), 0, e)
for o in bpy.data.collections['mundo'].objects:
    if o.name.startswith('colina'):
        for v in o.data.vertices:
            if v.co.y > y_ - 2: v.co.z = min(v.co.z, z_ - .6)
# ladera derecha con pasto y árboles, para la vista aérea
PG = [m for m in bpy.data.meshes if m.name.startswith('pasto')]
for i in range(5200):
    x, y = P.A_ + 14 + 78 * R.random(), R.uniform(-6, 205); P.inst('pl', PG[i % 3], (x, y, P.ladera(x, y) - .3), R.uniform(0, 6), R.uniform(1.7, 2.7))
for i in range(26): x, y = P.A_ + R.uniform(40, 88), R.uniform(4, 200); e = R.uniform(1.0, 1.5); q = (x, y, P.ladera(x, y) - .4); P.inst('ar', AR[i % 3], q, R.uniform(0, 6), e); P.inst('tr', TRO, q, 0, e)
TO = mueve(bpy.data.objects['torre']); TO0 = tuple(TO.location)
neg = mat('hierro'); vid = mat('vidrio_farol')
for x in (-8.4, 8.4): tubo('fp', [(x, y_ + 6, z_), (x, y_ + 6, z_ + 8)], .15, None, neg, 10); esfera('fb', .55, None, vid, (x, y_ + 6, z_ + 8.4))
gente()
av = protagonista(['n12', 'g24', 'n24', 'r20', 'n20', 'r16', 'n16', 'r12', 'r8', 'r4', 'r0', 'n0'])
ab = abuela(['n3', 'r3', 'n9814', 'r9813', 'n9813', 'r9812', 'n9812', 'r9811', 'n9811', 'n0', 'o0'], ('abuela', 'abuela_triste', 'abuela_risa', 'abuela_picara', 'abuela_viva', 'sonrisota'))
nar = gente_('nar', ['n20', 'v21', 'n21', 'v22', 'n22', 'n23', 'r22', 'r21', 'r20'], ('sonrisota', 'serio', 'esfuerzo'), piel='#eebc94', sup='#2c7d34', pan='#17171c', zap='#6a2f18', w=1.0, loc=(0, -.70, 3.30 - 2.0)); pelo_largo(nar, '#e0601a')
em = senor(['n0'], ('sonrisota',)); ro = gente_('ro', ['n0'], ('risa',), piel='#c98d62', sup='#c41a24', pan='#17171c'); pelo_largo(ro, '#8a2416')
c1 = gente_('c1', ['n9'], ('feliz',), piel='#e0b48c', sup='#b8541c', pan='#4a4a50', pelo='corto', pcol='#b9bcc0'); c2 = gente_('c2', ['n7'], ('feliz',), piel='#c98d62', sup='#b4121c', pan='#23407a', pelo='corto', pcol='#1c1412'); w1 = gente_('w1', ['n5'], ('feliz',), piel='#d9a57e', sup='#9fa9c8', pan='#2d4f8c', pelo='largo', pcol='#7a2a14'); w2 = gente_('w2', ['n8'], ('feliz',), piel='#a8714e', sup='#5a6478', pan='#6a3a24', pelo='mono', pcol='#17120f'); ban = gente_('ban', ['n6'], ('serio',), piel='#d8a078', sup='#17181c', pan='#202228', pelo='copete', pcol='#a8321a', zap='#1f7a5a')
mueve(*[x for a, al in H['aves'] for x in [a] + al])
# frasco del pueblo
g = FR = nodo('frasco'); K.ELENCO['frasco'] = FR; ma = mat('mesa', ph='brown_planks_03', coord='Object', esc=.3, tinte='#c8743c', brillo=1.1); caja('ta', (5.6, 3.0, .30), g, ma, (0, 0, 2.55), b=.05); [caja('pt', (.36, .36, 2.4), g, ma, (x, y, 1.2), b=.04) for x in (-2.5, 2.5) for y in (-1.2, 1.2)]
vi = mat('vidrio_claro', '#dff1f6', .04, coat=1); vi.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .09
def anillo(n, r0, r1, z0, z1, p, m, ns=48): V = [(r * C(2 * PI * i / ns), r * S(2 * PI * i / ns), z) for r, z in ((r0, z0), (r1, z1)) for i in range(ns)]; return obj(n, malla(n, V, [(i, (i + 1) % ns, ns + (i + 1) % ns, ns + i) for i in range(ns)]), p, m)
anillo('fr', 1.25, 1.25, 2.72, 5.6, g, vi); anillo('fr2', 1.20, 1.20, 2.72, 5.6, g, vi); tubo('fa', [(0, 0, 2.70), (0, 0, 2.86)], [1.27, 1.27], g, vi, 40); tubo('tp', [(1.30 * C(2 * PI * i / 40), 1.30 * S(2 * PI * i / 40), 5.72) for i in range(41)], .19, g, mat('tapa', '#d81a22', .3, coat=.4), 14)
ORM = mat('moneda', '#ffc531', .34, met=.55); mn = junta('mn', [tubo('mn', [(0, 0, -.04), (0, 0, .04)], .21, None, ORM, 20)]); MO = []
for i in range(520): a, r = R.uniform(0, 6.28), 1.12 * R.random() ** .5; q = i / 520; bo = i > 380; o = P.inst('mo', mn, ((r if not bo else 1.08) * C(a), (r if not bo else 1.08) * S(a), 4.45 + R.uniform(-.06, .22) if not bo else R.uniform(2.9, 4.4)), rot=(R.uniform(-.5, .5) + (PI / 2 if bo else 0), R.uniform(-.5, .5), a + PI / 2 if bo else R.uniform(0, 6))); o.parent = g
tubo('rel', [(0, 0, 2.88), (0, 0, 4.42)], [1.10, 1.10], g, ORM, 40)
for i in range(26): n = nodo('mc', g); obj('mcd', mn, n); MO.append(n)
MV = [9800, 14210, 23286, 88120, 186838, 330415, 495550, 672908, 859592, 1052340, 1258685, 1449120, 1623553, 1772084, 1893596, 1960210, 1994564, 1999870]; TAB, TD = tablero('tab', ['n%d' % v for v in MV] + ['g2000000'], 6.9, g, (0, -.2, 9.0), emi=.9); caja('tm', (7.1, .3, 2.3), g, mat('tab_n', '#121014', .4), (0, .02, 9.0), b=.1); caja('tp1', (.22, .22, 9), g, neg, (0, .55, 4.5), b=.02)
K.cielo()
def aves(t, cx, cy, cz, r=26):
    for i, (a, al) in enumerate(H['aves']): q_ = random.Random(i); w = .22 + .1 * q_.random(); an = q_.uniform(0, 6.28) + t * w; q = r * q_.uniform(.5, 1.6); a.location = (cx + q * C(an) * 1.5, cy + q * S(an), cz + q_.uniform(-12, 14) + S(t + i)); a.rotation_euler = (0, 0, an); f = .5 * S(t * 11 + i * 2); al[0].rotation_euler = (0, f, 0); al[1].rotation_euler = (0, -f, 0)
def sube_fondo(c, t, n, x, per, fase):
    k0 = int(t / per); q = Pasos((n + k0 - 1, n + k0 - 2) if k0 % 2 else (n + k0 - 2, n + k0 - 1), [((j + .1) * per, (j + .95) * per, j % 2, n + j) for j in range(k0 - 1, k0 + 4)]); q.pon(c, t, x, 1, sua=.3, br=((.7 * S(t * PI / per), .15, 0), (-.7 * S(t * PI / per), .15, 0)), an=(.5, .5), tor=(-.2, 0, 0))
def fondo(t, plaza=1, cima=1):
    TO.location = TO0
    aves(t, 6, 150, 128); con_flor(ab, True); ab.fl.rotation_euler = (PI - .35 + .05 * S(t * 3), .06 * S(t * 2.2), 0); av.mini.rotation_euler = (0, .04 * S(t * 3), .1 * S(t * 1.7))
    if plaza:
        u = t % 7; camina(w1, 2.4 * u, 8 - 0, -29, -PI / 2 - .15); camina(w2, 2.5 * u, 14.0, -21, -PI / 2 - .12); b = H['banca'].location; sentado(ban, b[0], b[1], 1.55, 1.15, t, sep=1.0)
    if cima: sube_fondo(c1, t % 20, 60, -1.6, .5, 0); sube_fondo(c2, t % 20, 84, 1.7, .56, 0)
F_ = lambda f: f / FPS
flor_br = lambda t: ((1.30 + .05 * S(t * 3), .50, 0), (-.05, .26, 0))
def baja_sube(c, t, x, n0, f0, per, n, sube, vals, base, **kw):
    """camina por la escalera y cambia el saldo al pisar"""
    ini, ev = marcha(n0, F_(f0), F_(per), n, sube); q = Pasos(ini, ev, .28); f = PI * (t - F_(f0)) / F_(per)
    q.pon(c, t, x, sube, sua=F_(per) * .55, br=((-.75 * C(f), .22, 0), (.75 * C(f), .22, 0)), an=(.6, .6), tor=(-.12 if sube else .02, .04 * C(f), .12 * C(f)), cab=kw.pop('cab', (.05 + .05 * S(2 * f), .05 * C(f), -.10 * C(f))), lat=.03 * C(f), **kw); saldo_en(c, t, vals, base); return q
@T(14)
def _(t, u, d):
    fondo(t, 0); cara(nar, 'sonrisota'); baja_sube(nar, t, .25, 14, 582, 14, 5, 0, [(F_(596), 'v21', 'n21', .27), (F_(610), 'v22', 'n22', .3)], 'n20'); a = P.paso(12).lerp(P.paso(9), cl(u / d)); camara((-.9, a.y - 9.4, a.z - 4.7), (.1, a.y, a.z + 3.2), lerp(52, 48, eo(u / d)), ap=5, f=(.25, a.y, a.z + 4), t=t)
@T(15)
def _(t, u, d):
    fondo(t, 1, 0); m = ss(F_(646), F_(652), t); cara(nar, 'serio' if m < .5 else 'esfuerzo')
    if t < F_(647): p = P.paso(6); nar.pose((.1, p.y, p.z), PI, (0, 0, resp(t)), br=((.0, .20, 0), (.0, .20, 0)), an=(.12, .12), cab=(lerp(.10, .34, ss(F_(620), F_(634), t)), 0, .06 * S(t * 2))); sal(nar, 'n23')
    else: baja_sube(nar, t, .1, 6, 659, 12, 4, 1, [(F_(659), 'r22', 'n22', .27), (F_(671), 'r21', 'n21', .27), (F_(683), 'r20', 'n20', .3)], 'n23', ini=None) if False else baja_sube(nar, t, .1, 6, 659, 12, 4, 1, [(F_(659), 'r22', 'n22', .27), (F_(671), 'r21', 'n21', .27), (F_(683), 'r20', 'n20', .3)], 'n23')
    a = P.paso(6); camara((-.4, a.y + 9.8, a.z + 10.6), (0, a.y - 3.4, a.z + 1.2), 52, ap=4, f=(.1, a.y, a.z + 4), t=t)
@T(27)
def _(t, u, d):
    aves(t, 0, y_ + 60, z_ + 30, 22); a = P.paso(191); camara((-.9, a.y - lerp(4.6, 3.2, u / d), a.z + 3.0), (.2, y_, z_ + 6.6), 66, t=t)
@T(28)
def _(t, u, d):
    fondo(t, 0); TO.location = (-75, 262, 48); aves(t, 40, 200, 190, 30); camara((205 - 6 * u, -20, 96), (0, 122, 118), 50, t=t)
@T(32)
def _(t, u, d):
    fondo(t, 0); cara(ab, 'abuela_triste'); f = t * FPS; r = f < 1328 or 1334 <= f < 1343 or f >= 1349; sal(ab, 'r3' if r else 'n3', .06 * r); parado(ab, .1, -3.0, 0, 0, t, br=flor_br(t), an=(1.25, .3), cab=(.18 + .03 * S(t * 2), 0, .05 * S(t * 1.5))); z = eo(u / d); camara((lerp(-.9, -.5, z), lerp(-14.6, -13.2, z), 3.7), (.1, -3, 3.0), 36, ap=2, f=(.1, -3.6, 4), t=t)
@T(33)
def _(t, u, d):
    fondo(t, 0); cara(ab, 'abuela_risa' if t > F_(1362) and int(t * 7) % 2 else 'abuela'); sal(ab, 'n3'); sal(av, 'n12'); parado(ab, 1.75, -3.0, 0, -.42, t, br=flor_br(t), an=(1.25, .3), cab=(-.04 + .05 * S(t * 9), .04 * S(t * 5), -.12)); parado(av, -1.65, -3.1, 0, .50, t, 2, cab=(.06, .05, .22 + .03 * S(t * 2))); z = eo(u / d); camara((.2, lerp(-21.6, -20.6, z), 4.2), (.2, -3, 3.75), 39, ap=2.2, f=(0, -3.8, 4), t=t)
@T(34)
def _(t, u, d):
    fondo(t, 1); cara(ab, 'abuela_triste'); sal(ab, 'n3'); sal(av, 'n12'); parado(av, 0, -8.0, 0, PI, t, cab=(lerp(.10, .42, ss(0, .6, u)), 0, .05 * S(t)), br=((.0, .13, 0), (.0, .13, 0)), an=(.08, .08)); camina(ab, 1.9 * u, 4.4, -10.5, PI / 2 - .1, braceo=.35, L=.9); z = u / d; camara((.3, lerp(6.6, 5.6, z), lerp(8.8, 8.3, z)), (0, -9.2, 2.2), 42, ap=3.2, f=(0, -8, 4), t=t)
@T(42)
def _(t, u, d):
    fondo(t, 0); m = F_(1648); g = salto(t, m, .32, .30); cara(ab, 'abuela'); sal(ab, 'n3'); saldo_en(av, t, [(m, 'g24', 'g24', 9)], 'n12'); parado(ab, 1.75, -3.0, 0, -.30, t, br=flor_br(t), an=(1.25, .3), cab=(.02, .08 * S(t * 4), -.2)); e = ss(m, m + .16, t); parado(av, -1.65, -3.1, 0, .30, t, 2, cab=(-.10 * e, .05 * S(t * 6), .10), br=((.2 * e, .16 + 1.5 * e + .2 * S(t * 12) * e, 0), (.2 * e, .16 + .5 * e, 0)), an=(.15 + .9 * e, .15 + .9 * e)); av.raiz.location[2] += g; z = eo(u / d); camara((.2, lerp(-21.6, -20.6, z), 4.2), (.2, -3, 4.1), 39, ap=2.2, f=(0, -3.8, 4), t=t)
@T(43)
def _(t, u, d):
    fondo(t, 0); cara(ab, 'abuela'); sal(ab, 'n3'); sal(av, 'n24'); con_flor(ab, False); k = ss(0, .28, u); parado(av, 1.9, -5.0, 0, PI / 2 - .42, t, tor=(-.20, .05 * S(t * 8), 0), cab=(.06, 0, -.15), br=((.95, .22, 0), (.95, .22, 0)), an=(1.1, 1.1), agacha=.12 * (1 - k) + .05 + .03 * S(t * 8)); acuestas(av, ab, -.85, lerp(1.2, 1.7, k), 1.2, t, cab=(.10, -.12, -.5)); camara((lerp(-.6, 0, u / d), -20.5, 3.2), (1.7, -4.4, 4.2), 36, ap=2.2, f=(1.8, -5.6, 4), t=t)
def cargando(t, n0, f0, per, n, vals, base, evs=None):
    ini, ev = marcha(n0, F_(f0), F_(per), n, 1)
    if evs: ev = [(F_(a) - .13, F_(a), j % 2, n0 + 1 + j) for j, a in enumerate(evs)]
    q = Pasos(ini, ev, .24); f = PI * (t - F_(f0)) / F_(per); con_flor(ab, False); q.pon(av, t, .1, 1, sua=F_(per) * .55, br=((.5 + .1 * S(f), .85 + .15 * C(f), 0), (.5 + .1 * S(f), .85 - .15 * C(f), 0)), an=(.7, .7), tor=(-.20 + .03 * S(2 * f), .10 * C(f), .08 * C(f)), cab=(.12, .08 * C(f), -.06 * C(f)), lat=.06 * C(f), agacha=.06); acuestas(av, ab, -1.25, 1.95, 1.0, t, 1, cab=(.16, .16 + .06 * C(f), .1)); cara(ab, 'abuela'); sal(ab, 'n3'); saldo_en(av, t, vals, base); return q
@T(44)
def _(t, u, d):
    fondo(t, 1); cargando(t, 2, 1703, 15, 3, [(F_(1703), 'r20', 'n20', .28), (F_(1718), 'r16', 'n16', .3)], 'n24'); a = P.paso(2).lerp(P.paso(4), ss(0, d, u)); camara((-.8, a.y + 11.2, a.z + 9.6), (.1, a.y - 1.6, a.z + 3.0), 48, ap=3.4, f=(.1, a.y, a.z + 5), t=t, mano=.03)
@T(45)
def _(t, u, d):
    fondo(t, 1); cargando(t, 4, 1730, 4.4, 4, [(F_(1730), 'r12', 'r12', 9), (F_(1734), 'r8', 'r8', 9), (F_(1739), 'r4', 'r4', 9), (F_(1743), 'r0', 'r0', 9)], 'n16', [1730, 1734, 1739, 1743]); a = P.paso(4).lerp(P.paso(8), ss(.1, d, u)); camara((.9, a.y + 11.0, a.z + 9.4), (.1, a.y - 1.6, a.z + 3.2), 46, rol=-.05, ap=3.4, f=(.1, a.y, a.z + 5), t=t, mano=.05)
@T(46)
def _(t, u, d):
    fondo(t, 0); f = t * FPS - 1747; r = (f % 15) < 8; sal(av, 'r0' if r else 'n0', .05 * r); sal(ab, 'n3'); cara(ab, 'abuela'); y, z = 3.0, 1.4
    for c, x, rz in ((av, -1.45, .10), (ab, 1.35, -.12)): c.pose((x, y, z), rz, (0, 0, 1.4 + .44 - c.hip + resp(t, x)), pies=[(1.28, 0, 0), (1.28, 0, 0)], br=((.40, .14, 0), (.40, .14, 0)) if c is av else ((1.0, .30, 0), (.4, .14, 0)), an=(.5, .5) if c is av else (1.2, .5), cab=(.22 if c is av else .05, 0, .05 * S(t * 2 + x)), tor=(-.10, 0, 0))
    TO.location = (-62, 200, 14); camara((.3, lerp(-12.4, -11.6, u / d), 2.3), (-.9, 8, 10.4), 68, t=t)
@T(78)
def _(t, u, d):
    fondo(t, 1, 0); cara(ab, 'sonrisota' if 'sonrisota' in ab.fc else 'abuela_viva'); baja_sube(ab, t, .1, 24, 2785, 20, 4, 1, [(F_(2785), 'r9813', 'n9813', .26), (F_(2805), 'r9812', 'n9812', .26), (F_(2825), 'r9811', 'n9811', .26)], 'n9814'); f = PI * (t - F_(2785)) / F_(20); ab.br[0].rotation_euler = Euler((-1.25 - .08 * C(f), .45, 0)); ab.an[0].rotation_euler = (-1.25, 0, 0); a = P.paso(24).lerp(P.paso(27), cl((t - F_(2772)) / F_(66))); camara((-.6, a.y + lerp(11.6, 9.2, u / d), a.z + lerp(11.4, 9.8, u / d)), (.1, a.y - 3.4, a.z + 2.4), 52, ap=6, f=(.1, a.y, a.z + 4), t=t)
@T(91)
def _(t, u, d):
    fondo(t, 0, 1); f = t * FPS; FR.location = (0, -5.4, 0); i = int(cl((f - 3378) / 2, 0, 17)); muestra(TD, 'g2000000' if f >= 3413 else 'n%d' % MV[i]); TAB.scale = (1 + .12 * max(0, golpe(t, F_(3413), 11, 5)),) * 3
    for j, o in enumerate(MO): q = (t * 1.5 + j / len(MO)) % 1; a = j * 2.4 + t * 3; o.location = (lerp(.8 * S(j * 7), .25 * S(j), q) + .35 * S(q * 5 + j) * (1 - q), -.25 + .2 * C(j), lerp(8.4, 4.6, q * q)); o.rotation_euler = (a * 2, j, a)
    for c, x, y, rz, v in ((em, -4.1, -6.6, .35, 'n0'), (ro, 4.1, -6.6, -.35, 'n0'), (av, -2.6, -2.6, .0, 'n0'), (ab, 2.4, -2.6, 0, 'n0')): e = .25 * S(t * 11 + x); sal(c, v); parado(c, x, y, 0, rz, t, x, br=((.9, .5 + e, 0), (.4, .3, 0)) if x > 0 else ((.4, .3, 0), (.9, .5 + e, 0)), an=(1.0, 1.0), cab=(-.10, .06 * S(t * 7 + x), 0)); c.raiz.location[2] += .10 * abs(S(t * 8 + x))
    cara(ab, 'abuela_risa'); cara(ro, 'risa'); con_flor(ab, False); z = eo(u / d); camara((0, lerp(-24.6, -23.4, z), 4.6), (0, -4, 6.2), 46, t=t)
@T(92)
def _(t, u, d):
    fondo(t, 0, 1); con_flor(ab, False); FR.location = (-2.05, -5.6, 0); muestra(TD, 'g2000000'); [setattr(o, 'location', (0, 0, 3.4)) for o in MO]; m = F_(3435); b = ss(m - .05, m + .15, t); cara(ab, 'sonrisota' if t < m and 'sonrisota' in ab.fc else 'abuela' if t < m else 'abuela_picara'); sal(ab, 'n0' if t < m else 'o0', .05 * b + .2 * max(0, golpe(t, m, 11, 5))); parado(ab, .75, -3.2, 0, -.12, t, cab=(.05 + .08 * b, -.08 * b, .16 * b), br=((.5 + .9 * b, .1, 0), (.05, .28, 0)), an=(.8 + 1.1 * b, .3)); parado(av, -5.6, -2.8, 0, .1, t); sal(av, 'n0'); z = eo(u / d); camara((lerp(-.6, -.3, z), lerp(-14.2, -13.2, z), 4.3), (-.15, -3.4, 3.7), 36, ap=2.4, f=(.7, -3.8, 4), t=t)
