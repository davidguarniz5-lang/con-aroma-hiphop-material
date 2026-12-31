"""Escena de prueba: "cada escalón que subes te cuesta un peso". 7 tomas.
uso: python escena.py <datos/> <salida/> <ancho> <muestras> <cuadros: a-b | t1,t2 (con t=)> """
import sys, os, json, math, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import piezas as Z, pueblo as P
from piezas import *
D, O, AN, SP, Q = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; FPS = 30
Z.TX = D + 'tx/'; Z.PH = D + 'ph/'
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; T0 = time.time()
col = bpy.data.collections.new('mundo'); s.collection.children.link(col); Z.COL = col; H = P.crea(); col2 = bpy.data.collections.new('gente'); s.collection.children.link(col2); Z.COL = col2
# tiempos: de la voz si ya existe; si no, los del video de referencia
TL = {'A': 0, 'B': .77, 'C': 2.52, 'D': 3.95, 'E': 5.45, 'F': 6.80, 'G': 8.15, 'fin': 10.6, 'menos': 7.55, 'mas': 8.95, 'brilla': 5.95, 'tres': 3.0, 'doscientos': 4.7}
TJ = D + os.environ.get('TIEMPOS', 'tiempos.json')
if os.path.exists(TJ): TL.update(json.load(open(TJ)))
PB = TL.get('paso', (TL['C'] - TL['B']) / 4.1); TB = TL['resta'] - .62 * PB if 'resta' in TL else TL['B']          # ritmo de los pasos del señor
cl = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(cl((x - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k
def eo(k): k = cl(k); return 1 - (1 - k) ** 3
def golpe(t, t0, f=9, d=5): return 0 if t < t0 else math.exp(-d * (t - t0)) * S(f * (t - t0))
# ------- reparto
av = Z.avatar(); sav, sd = Z.saldo(av.tor, 'av', ['n12', 'n11', 'r11', 'v12'], 1.16, (0, -.70, 3.30 - av.hip))
ab = Z.vecino('ab', '#a8714e', '#6a35b0', '#5a2414', cara='abuela', pelo='mono', pcol='#8d8f94'); Z.gafas(ab); Z.saco(ab); sab, _ = Z.saldo(ab.tor, 'ab', ['n3'], .92, (-.42, -.68, 3.42 - ab.hip)); fl = Z.flor(ab.mu[0], (.0, -.12, -.25)); 
em = Z.vecino('em', '#b9794f', '#5aa9e6', '#15161f', cara='preocupado', pelo='copete'); Z.corbata(em); se_, ed = Z.saldo(em.tor, 'em', ['n47', 'n46', 'n45', 'n44', 'r46', 'r45', 'r44'], 1.0, (.22, -.70, 3.05 - em.hip), (0, .06, 0))
c1 = Z.vecino('c1', '#e0b48c', '#b8541c', '#4a4a50', cara='feliz', pelo='corto', pcol='#b9bcc0'); c2 = Z.vecino('c2', '#c98d62', '#b4121c', '#23407a', cara='feliz', pelo='corto', pcol='#1c1412'); w1 = Z.vecino('w1', '#d9a57e', '#9fa9c8', '#2d4f8c', cara='feliz', pelo='largo', pcol='#7a2a14'); w2 = Z.vecino('w2', '#a8714e', '#5a6478', '#6a3a24', cara='feliz', pelo='mono', pcol='#17120f'); ban = Z.vecino('ban', '#d8a078', '#17181c', '#202228', cara='feliz', pelo='copete', pcol='#a8321a', zap='#1f7a5a')
pi, pic = Z.pipe3d(); PIPE = pi; piso_ = [pi]
def sub(o): L = [o]; [L.extend(sub(c)) for c in o.children]; return L
# ------- pasos: cada pie va de escalón a escalón y se queda quieto donde pisa
class Pasos:
    def __init__(k, ini, ev, arr=.30): k.ini = ini; k.ev = ev; k.arr = arr         # ini (pie izq, der); ev: (t0,t1,pie,escalón)
    def pie(k, i, t):
        a = k.ini[i]
        for t0, t1, f, e in k.ev:
            if f != i or t < t0: continue
            if t >= t1: a = e; continue
            u = (t - t0) / (t1 - t0); q = u * u * (3 - 2 * u); p0, p1 = P.paso(a), P.paso(e); sube = e > a; y = lerp(p0.y, p1.y, q if not sube else ss(.12, 1, u)); z = lerp(p0.z, p1.z, eo(u * 1.35) if sube else ss(.30, 1, u)) + k.arr * S(PI * u) * (1 if sube else .7); return y, z, (.45 * S(PI * u) if sube else -.30 * S(PI * u))
        p = P.paso(a); return p.y, p.z, 0
    def base(k, c, t):
        F = [k.pie(i, t) for i in (0, 1)]; y = (F[0][0] + F[1][0]) / 2; L = (c.l1 + c.l2) * .985; zs = [f[1] + c.tob + math.sqrt(max(.05, L * L - (f[0] - y) ** 2)) for f in F]; return y, min(zs)          # cadera lo más alta que dejan las dos piernas
    def pon(k, c, t, x, sube, rz=None, sua=.10, **kw):
        W = [(j / 5 * sua, math.exp(-(j / 5) ** 2 * 1.6)) for j in range(-5, 6)]; B = [k.base(c, t + d) for d, _ in W]; sw = sum(w for _, w in W); y = sum(b[0] * w for b, (_, w) in zip(B, W)) / sw; zh = sum(b[1] * w for b, (_, w) in zip(B, W)) / sw - .03; dl = kw.pop('ade', 0); y += dl; ag = kw.pop('agacha', 0)
        F = [k.pie(i, t) for i in (0, 1)]; z = (F[0][1] + F[1][1]) / 2; sg = 1 if sube else -1; pies = [((f[0] - y) * sg, f[1] - z, f[2]) for f in F]
        c.pose((x, y, z), PI if sube else 0, (0, 0, min(0, zh - z - c.hip) - ag), pies=pies, **kw); return y, z
def anda(c, t, x, y, rz, v=2.6, per=.5, **kw):
    f = t / per * PI; e = v * per * .5; pies = [(e * S(f + q) * .95, max(0, C(f + q)) * .38, .4 * max(0, C(f + q)) - .0) for q in (0, PI)]; cr = .10 + .06 * abs(S(f)); d = v * t; c.pose((x + S(rz) * d, y - C(rz) * d, 0), rz, (0, 0, -cr), pies=pies, br=((-.75 * S(f), .10, 0), (.75 * S(f), .10, 0)), an=(.35 + .2 * S(f), .35 - .2 * S(f)), tor=(-.05, 0, .10 * S(f)), cab=(.03, 0, -.08 * S(f)), **kw)
FUERA = (0, -500, -60)
def esconde(*L): [setattr(c.raiz if hasattr(c, 'raiz') else c, 'location', FUERA) for c in L]
VIS = {}
def muestra(d, v):
    for k, L in d.items(): [VIS.__setitem__(o, k == v) for o in L]
def pulso(g, k): g.scale = (1 + k,) * 3
MATS = {n: [x for x in bpy.data.materials['saldo_' + n].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'][0].inputs['Emission Strength'] for n in ('n12', 'n3', 'n11', 'r11', 'v12')}
EMI = {}
cam = bpy.data.cameras.new('cam'); cam.sensor_fit = 'VERTICAL'; oc = Z.obj('cam', cam); s.camera = oc; foco = Z.nodo('foco')
def camara(p, m, fov, rol=0, ap=0, f=None, t=0, mano=.02):
    p = Vector(p) + Vector((S(t * 1.7) * mano, C(t * 1.3 + 1) * mano, S(t * 2.1 + 2) * mano)); m = Vector(m) + Vector((S(t * 1.1 + 3), 0, S(t * 1.9))) * mano * .6; oc.location = p; q = (m - p).to_track_quat('-Z', 'Y').to_euler(); q.rotate_axis('Z', rol); oc.rotation_euler = q; cam.angle = math.radians(fov); cam.dof.use_dof = ap > 0; cam.dof.focus_distance = ((Vector(f) if f else m) - p).length; cam.dof.aperture_fstop = ap or 8
def resp(t, f=0): return .012 * S(t * 2.4 + f)
def aves(t, cx, cy, cz, r=26):
    for i, (a, al) in enumerate(H['aves']): R = random.Random(i); w = .22 + .1 * R.random(); an = R.uniform(0, 6.28) + t * w; q = r * R.uniform(.5, 1.6); a.location = (cx + q * C(an) * 1.5, cy + q * S(an), cz + R.uniform(-12, 14) + S(t + i)); a.rotation_euler = (0, 0, an); f = .5 * S(t * 11 + i * 2); al[0].rotation_euler = (0, f, 0); al[1].rotation_euler = (0, -f, 0)
def cima(t): # los que suben al fondo
    n = 60; k = Pasos((n, n - 1), [(j * .48 - 2, j * .48 - 1.56, 1 - j % 2, n + 1 + j) for j in range(30)]); k.pon(c1, t, -1.6, True, sua=.3, br=((.7 * S(t * 6.5), .15, 0), (-.7 * S(t * 6.5), .15, 0)), an=(.5, .5), tor=(-.2, 0, 0)); n = 84; k = Pasos((n, n - 1), [(j * .55 - 2, j * .55 - 1.5, 1 - j % 2, n + 1 + j) for j in range(30)]); k.pon(c2, t, 1.7, True, sua=.34, br=((.7 * S(t * 5.7), .15, 0), (-.7 * S(t * 5.7), .15, 0)), an=(.5, .5), tor=(-.2, 0, 0))
def gente(t): anda(w1, t, 8.0, -29, -PI / 2 - .15, 2.4, .52); w1.raiz.rotation_euler[2] += 0; anda(w2, t + 3, 2.0, -22, -PI / 2 - .2, 2.6, .46); g = H['banca'].location; ban.pose((g[0], g[1], -.12), 1.15, (0, .1, 0), pies=[(.95, 0, 0), (.95, 0, 0)], br=((.55, .05, 0), (.55, .05, 0)), an=(.9, .9), cab=(.12 + .05 * S(t * 1.3), 0, .25 * S(t * .7)))
B_, C_ = 0, 0
def toma(k, t):
    """posición de todo en el instante t según la toma k"""
    esconde(av, ab, em, c1, c2, pi); gente(t); cima(t); aves(t, 6, 150, 128); fl.rotation_euler = (PI - .35 + .05 * S(t * 3), .06 * S(t * 2.2), 0); muestra(sd, 'n12'); muestra(ed, 'n47'); pulso(sav, 0); pulso(sab, 0); EMI.update(n12=.7, n3=.7, n11=.7, r11=.6, v12=.6); av.mini.rotation_euler = (0, .04 * S(t * 3), .1 * S(t * 1.7)); u = t - TL[k]
    if k == 'A':
        av.pose((-2.35, -4.6, 0), PI, (0, 0, resp(t)), br=((.05, .20, 0), (.18, .42, 0)), an=(.15, .12), cab=(-.34 - .05 * S(t * 2), 0, .10), tor=(-.03, 0, 0)); ab.pose((.95, -4.4, 0), PI, (0, 0, resp(t, 1)), br=((1.5, .35, 0), (.18, .30, 0)), an=(1.0, .1), cab=(-.30, 0, -.14 + .1 * S(t * 2)))
        z = eo(u / 1.2); camara((-.5, lerp(-27.5, -25.8, z), lerp(3.2, 3.6, z)), (-.9, 0, lerp(8.4, 9.6, z)), 60, t=t)
    if k == 'B':
        n0 = 4; per = PB; ev = [(TB - .28 * per + j * per, TB + .62 * per + j * per, j % 2, n0 + 1 + j) for j in range(-3, 6)]; q = Pasos((n0 - 3, n0 - 4), ev, .26); f = PI * (t - TB + .28 * per) / per
        y, z = q.pon(em, t, .35, True, sua=per * .62, ade=.06, br=((-.95 * S(f), .24, 0), (.95 * S(f), .24, 0)), an=(.85, .85), tor=(-.20, .06 * S(f), .16 * S(f)), cab=(.10 + .07 * S(2 * f), .07 * S(f), -.14 * S(f)), lat=.03 * S(f)); v = 'n47'
        for j in range(4):
            tt = TB + .62 * per + (j - 0) * per
            if j < 3 and t >= tt: v = ('r' if t < tt + .24 else 'n') + str(46 - j)
        muestra(ed, v); a = P.paso(n0).lerp(P.paso(n0 + 4), cl(u / 1.75)); camara((-1.1, a.y + 8.2, a.z + 8.6), (.05, a.y - .3, a.z + 2.75), lerp(46, 42, eo(u / 1.7)), rol=.05, ap=2.8, f=(.35, a.y, a.z + 4), t=t, mano=.035)
    if k == 'C':
        p = golpe(t, TL['tres'], 11, 4) * .35; ab.pose((1.0, -4.6, 0), .10, (0, 0, resp(t)), br=((1.30 + .06 * S(t * 3), .50, 0), (-.10, .28, 0)), an=(1.25, .35), cab=(.06 - .04 * S(t * 3.2), .06 * S(t * 2), -.10 + .12 * ss(TL['C'] + .2, TL['C'] + .7, t)), tor=(0, .02 * S(t * 2), .06)); pulso(sab, .06 + .05 * S(t * 7) + p); EMI['n3'] = 1.0 + .7 * S(t * 7) ** 2 + 2 * max(0, p)
        z = eo(u / 1.4); camara((lerp(5.0, 4.4, z), lerp(-18.2, -16.6, z), 3.5), (.75, -4.4, 3.2), 35, ap=1.6, f=(1, -5.2, 4), t=t)
    if k == 'D':
        ab.pose((1.45, -3.4, 0), PI, (0, 0, resp(t)), br=((1.5, .3, 0), (.10, .33, 0)), an=(.9, .1), cab=(-.42, 0, .1 * S(t * 2))); av.pose((-1.55, -3.5, 0), PI, (0, 0, resp(t, 2)), br=((.10, .38, 0), (.05, .22, 0)), an=(.1, .15), cab=(-.42, .10 * ss(TL['doscientos'], TL['doscientos'] + .3, t), .08))
        PIPE.location = (7.2, -11.2, 0); PIPE.rotation_euler = (0, 0, PI - .2); pic.rotation_euler = (-.25, .1 * S(t * 3), .35 * S(t * 1.8)); PIPE.scale = (1.05,) * 3
        z = eo(u / 1.7); camara((0, lerp(13.5, 16.8, z), lerp(14.2, 17.2, z)), (0, -9.5, 0), 55, t=t)
    if k == 'E':
        p = golpe(t, TL['brilla'], 9, 3.2) * .30; av.pose((0, -2.6, 0), 0, (0, 0, resp(t)), br=((-.02, .24 + .02 * S(t * 2), 0), (-.02, .24 + .02 * S(t * 2), 0)), an=(.14, .14), cab=(.02 + .20 * ss(TL['brilla'] - .15, TL['brilla'] + .25, t), .05 * S(t * 1.4), .05 * S(t * 1.1)), tor=(-.03, 0, 0)); b = ss(TL['brilla'] - .1, TL['brilla'] + .15, t); pulso(sav, .10 * b + p); EMI['n12'] = .8 + b * (1.4 + 1.2 * S(t * 9) ** 2)
        z = eo(u / 1.3); camara((lerp(-.5, -.1, z), lerp(-14.4, -12.9, z), lerp(3.7, 4.1, z)), (0, -2.6, lerp(4.35, 4.4, z)), 40, ap=2.0, f=(0, -3.3, 4), t=t)
    if k == 'F':
        m = TL['menos']; q = Pasos((3, 3), [(m - .62, m - .22, 0, 4), (m - .26, m + .06, 1, 4)], .30); r = ss(m + .05, m + .30, t); g = golpe(t, m + .05, 12, 5)
        y, z = q.pon(av, t, .1, True, sua=.17, br=((.45 * S(PI * cl((t - m + .62) / .6)) + .35 * r, .26 + .20 * r, 0), (-.35 * S(PI * cl((t - m + .62) / .6)) + .35 * r, .26 + .20 * r, 0)), an=(.3 + 1.0 * r, .3 + 1.0 * r), cab=(-.16 + .50 * r + .1 * g, .10 * g, .16 * S(26 * (t - m)) * r * math.exp(-3 * max(0, t - m - .1))), tor=(-.06 - .10 * r + .05 * g, 0, 0), agacha=.05 * r + .05 * g); muestra(sd, 'n12' if t < m else 'r11' if t < m + .5 else 'n11'); pulso(sav, .25 * max(0, golpe(t, m, 11, 5)))
        a = P.paso(3).lerp(P.paso(4), ss(m - .6, m, t)); camara((-.7, a.y + 10.4, a.z + 9.4), (.0, a.y - .4, a.z + 3.6), lerp(47, 43, eo(u / 1.3)), rol=-.02, ap=2.8, f=(.1, a.y, a.z + 4.5), t=t, mano=.03)
    if k == 'G':
        m = TL['mas']; q = Pasos((10, 10), [(m - .60, m - .20, 0, 9), (m - .28, m + .04, 1, 9)], .22); r = ss(m, m + .22, t); g = golpe(t, m, 10, 3.4); al = max(0, S(PI * cl((t - m - .02) / .34))) * .34
        y, z = q.pon(av, t, -.50, False, sua=.17, br=((-.4 * S(PI * cl((t - m + .6) / .6)) + .25 * r, .26 + 2.05 * r + .16 * S(t * 11) * r, 0), (.4 * S(PI * cl((t - m + .6) / .6)) + .25 * r, .26 + 2.05 * r - .16 * S(t * 11) * r, 0)), an=(.25 + .35 * r, .25 + .35 * r), cab=(.10 - .22 * r, .12 * S(t * 7) * r, 0), tor=(-.04 + .05 * r, .05 * S(t * 7) * r, 0), agacha=-al * 0 + .08 * abs(g)); av.raiz.location[2] += al
        cl_ = TL.get('clinc', 1e9); muestra(sd, 'n11' if t < m else 'v12' if t < cl_ else 'n12'); pulso(sav, .30 * max(0, golpe(t, m, 11, 4)) + .22 * max(0, golpe(t, cl_, 11, 5))); EMI['n12'] = 1.6 + 4.5 * math.exp(-6 * max(0, t - cl_)); EMI['v12'] = .6 + 1.6 * math.exp(-3 * max(0, t - m))
        # Pipe se asoma detrás del muro, mira... y se agacha
        i = 25; b = P.paso(i); su = ss(m - .75, m - .35, t) - ss(m + 1.05, m + 1.30, t); su += .10 * golpe(t, m - .4, 12, 5); PIPE.location = (5.78, b.y, b.z + lerp(-2.6, -.35, su)); PIPE.rotation_euler = (0, .10 * su, -.42); pic.rotation_euler = (.12, .16 * S(PI * cl((t - m + .1) / .9)), -.10 + .45 * (ss(m - .25, m + .05, t) - ss(m + .6, m + .85, t))); PIPE.scale = (1.15,) * 3
        a = P.paso(9); z_ = eo(u / 2.2); camara((lerp(.2, .35, z_), a.y - lerp(14.0, 12.9, z_), a.z + 2.9), (.10, a.y + 3, a.z + lerp(5.0, 5.1, z_)), 53, ap=4.0, f=(-.9, a.y - .5, a.z + 4), t=t)
ORD = 'ABCDEFG'
def cual(t): return [k for k in ORD if t >= TL[k] - 1e-3][-1]
MOV = [x for x in list(col2.objects) if x.type in ('EMPTY',)] + [oc] + [x for a, al in H['aves'] for x in [a] + al]
for x in MOV: x.rotation_mode = 'XYZ'
def limpia(): [x.animation_data_clear() for x in list(col2.objects) + MOV if x.animation_data]
def clava(k, f0, f1):
    """fotogramas clave de la toma (con uno extra a cada lado para el desenfoque de movimiento)"""
    limpia(); KV = {}; VV = {}; EE = {}; cams = {}
    for f in range(f0 - 1, f1 + 2):
        toma(k, f / FPS); KV[f] = [(tuple(x.location), tuple(x.rotation_euler), tuple(x.scale)) for x in MOV]; VV[f] = dict(VIS); EE[f] = dict(EMI); cams[f] = (cam.angle, cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop)
    fs = sorted(KV); n = len(fs)
    for i, x in enumerate(MOV):
        A = [KV[f][i] for f in fs]
        if all(a == A[0] for a in A): x.location, x.rotation_euler, x.scale = A[0]; continue
        ac = bpy.data.actions.new('a'); x.animation_data_create(); x.animation_data.action = ac; ca = ac.fcurve_ensure_for_datablock
        for j, (dp) in enumerate(('location', 'rotation_euler', 'scale')):
            for c in range(3):
                W = [a[j][c] for a in A]
                if j == 1:
                    for h in range(1, n):
                        while W[h] - W[h - 1] > PI: W[h] -= 2 * PI
                        while W[h] - W[h - 1] < -PI: W[h] += 2 * PI
                fc = ca(x, dp, index=c); fc.keyframe_points.add(n); fc.keyframe_points.foreach_set('co', [v for f, w in zip(fs, W) for v in (f, w)]); fc.keyframe_points.foreach_set('interpolation', [1] * n); fc.update()
    return VV, EE, cams
r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.samples = SP; c.use_adaptive_sampling = True; c.adaptive_threshold = float(os.environ.get('AT', '.08')); c.adaptive_min_samples = 4; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = os.environ.get('DQ', 'BALANCED'); c.max_bounces = int(os.environ.get('MB', '3')); c.diffuse_bounces = 2; c.glossy_bounces = 1; c.use_light_tree = False; c.transmission_bounces = 1; c.transparent_max_bounces = 3; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.seed = 3
r.resolution_x = AN; r.resolution_y = AN * 16 // 9; r.use_persistent_data = True; r.use_simplify = False; c.auto_scrambling_distance = False; r.use_motion_blur = os.environ.get('MBL', '1') == '1'; r.motion_blur_shutter = .38; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; s.view_settings.view_transform = os.environ.get('VT', 'Khronos PBR Neutral'); s.view_settings.exposure = float(os.environ.get('EX', '.15')); r.threads_mode = 'AUTO'
P.luz(D + 'ph/' + os.environ.get('CIELO', 'kloofendal_48d_partly_cloudy_puresky') + '.hdr', float(os.environ.get('GIRA', '0')), float(os.environ.get('FU', '1.5')))
from bpy_extras.object_utils import world_to_camera_view as w2c
import random
if ',' in Q or 't=' in Q: FR = [round(float(x) * FPS) for x in Q.replace('t=', '').split(',')]
else: q_, _, e_ = Q.partition('/'); a, b = map(int, q_.split('-')); FR = list(range(a, b, int(e_ or 1)))
print('armado', round(time.time() - T0, 1), 's', flush=True); os.makedirs(O, exist_ok=True)
pend = [f for f in FR if not os.path.exists(f'{O}{f:05d}.png')]; ult = None
for f in pend:
    k = cual(f / FPS)
    if k != ult: L = [g for g in pend if cual(g / FPS) == k]; VV, EE, CC = clava(k, min(L), max(L)); ult = k
    for x, v in VV[f].items(): x.hide_render = not v
    for n, v in EE[f].items(): MATS[n].default_value = v
    cam.angle, cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop = CC[f]
    t = time.time(); s.frame_set(f); r.filepath = f'{O}{f:05d}.png'
    dg = bpy.context.evaluated_depsgraph_get(); pr = {}
    for n, ch in (('av', av), ('em', em), ('ab', ab)): q = w2c(s, oc, ch.cab.matrix_world.translation + Vector((0, 0, .7))); pr[n] = [round(q.x, 4), round(1 - q.y, 4), round(q.z, 2)]
    json.dump(pr, open(f'{O}{f:05d}.json', 'w')); bpy.ops.render.render(write_still=True); print('cuadro', f, k, round(time.time() - t, 1), 's', flush=True)
