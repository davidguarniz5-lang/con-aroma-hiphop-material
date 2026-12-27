"""Motor de las tomas: arma un mundo, anima por fotogramas clave (con desenfoque de movimiento) y renderiza con Cycles. Reanudable.
uso: python cine.py <mundo> <datos/> <salida/> <ancho> <muestras> <tomas: 14,15 | t=segundos,... | 14/6 (uno de cada 6)>"""
import sys, os, json, math, time, subprocess; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import bpy
from mathutils import Vector, Matrix, Euler
import piezas as Z, pueblo as P
from piezas import *
from cortes import INI, FIN
FPS = 30; s = None; TOMAS = {}; ELENCO = {}; MOVX = []; VIS = {}; EMI = {}; LUZ = {}; FUERA = (0, -500, -60)
cl = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(cl((x - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k
def eo(k): k = cl(k); return 1 - (1 - k) ** 3
def golpe(t, t0, f=9, d=5): return 0 if t < t0 else math.exp(-d * (t - t0)) * S(f * (t - t0))
def salto(t, t0, dur=.34, h=.34): return max(0, S(PI * cl((t - t0) / dur))) * h
def resp(t, f=0): return .012 * S(t * 2.4 + f)
def T(*ns):
    def d(f): [TOMAS.__setitem__(n, f) for n in ns]; return f
    return d
def mueve(*L): MOVX.extend(L); return L[0]
def muestra(d, v): [VIS.__setitem__(o, k == v) for k, L in d.items() for o in L]
def ver(L, si): [VIS.__setitem__(o, si) for o in L]
def sub(o): L = [o]; [L.extend(sub(c)) for c in o.children]; return L
def esconde(k): (k.raiz if hasattr(k, 'raiz') else k).location = FUERA
# ------- cámara
cam = oc = foco = None
def camara(p, m, fov, rol=0, ap=0, f=None, t=0, mano=.02):
    p = Vector(p) + Vector((S(t * 1.7) * mano, C(t * 1.3 + 1) * mano, S(t * 2.1 + 2) * mano)); m = Vector(m) + Vector((S(t * 1.1 + 3), 0, S(t * 1.9))) * mano * .6; oc.location = p; q = (m - p).to_track_quat('-Z', 'Y').to_euler(); q.rotate_axis('Z', rol); oc.rotation_euler = q; cam.angle = math.radians(fov); cam.dof.use_dof = ap > 0; cam.dof.focus_distance = ((Vector(f) if f else m) - p).length; cam.dof.aperture_fstop = ap or 8
# ------- saldos y caras
def texturas(nombres):
    F = [n for n in nombres if not os.path.exists(f'{Z.TX}saldo_{n}.png')]
    if F: subprocess.run([os.environ.get('PY2D', 'python3'), AQUI + '/rotulos.py', Z.TX, Z.TX + '../Montserrat.ttf', 'saldo:' + ','.join(F)], check=True)
def saldos(k, vs, w=1.0, loc=None, rot=(0, 0, 0)):
    texturas(vs); g = nodo(k.n + '_saldo', k.tor, loc or (0, -.70, 3.10 - k.hip)); g.rotation_euler = rot; k.sg2 = g; k.sd = {}; k.sw = {}
    for v in vs:
        L = len(f'{int(v[1:]):,}') + 1; ra = 2 if L < 6 else 900 / 384 if L < 8 else 1240 / 384; h = w / 2 * (.86 if ra > 3 else 1); a = nodo(f'{k.n}_{v}', g); c = caja(f'{k.n}_{v}_c', (h * ra * .96, .09, h * .92), a, mat('plast_negro', '#0b0a0b', .35), (0, .03, 0), b=.04)
        l = lamina(f'{k.n}_{v}_l', h * ra, h, a, mat('saldo_' + v, tex=f'{Z.TX}saldo_{v}.png', ru=.3, emi=.7, alfa=True), (0, -.035, 0)); k.sd[v] = [c, l]; k.sw[v] = (h * ra, h)
    k.sal0 = vs[0] if vs else None
def sal(k, v, p=0): k.sv = v; muestra(k.sd, v); k.sg2.scale = (1 + p,) * 3
def caras(k, ns):
    k.fc = {}; z = k.cara.location; bpy.data.objects.remove(k.cara)
    for n in ns: k.fc[n] = [lamina(f'{k.n}_cara_{n}', 1.12, 1.12, k.cab, mat('cara_' + n, tex=f'{Z.TX}cara_{n}.png', alfa=True, ru=.45), (0, -.612, .62), curva=.055)]
    k.cara0 = ns[0]
def cara(k, n): muestra(k.fc, n)
def saldo_en(k, t, lista, base):
    """lista: [(t, 'r11', 'n11', seg)] cambia el saldo en t; el color dura seg y luego vuelve a normal"""
    v = base; p = 0
    for t0, a, b, d in lista:
        if t >= t0: v = a if t < t0 + d else b; p = .28 * max(0, golpe(t, t0, 11, 5))
    sal(k, v, p)
# ------- pasos
class Pasos:
    """cada pie va de escalón a escalón y se queda quieto donde pisa. paso(i, t) da el punto del escalón i (puede moverse: escalera eléctrica)"""
    def __init__(k, ini, ev, arr=.30, paso=None): k.ini = ini; k.ev = ev; k.arr = arr; k.paso = paso or (lambda i, t: P.paso(i))
    def pie(k, i, t):
        a = k.ini[i]
        for t0, t1, f, e in k.ev:
            if f != i or t < t0: continue
            if t >= t1: a = e; continue
            u = (t - t0) / (t1 - t0); q = u * u * (3 - 2 * u); p0, p1 = k.paso(a, t), k.paso(e, t); sube = e > a; y = lerp(p0.y, p1.y, q if not sube else ss(.12, 1, u)); z = lerp(p0.z, p1.z, eo(u * 1.35) if sube else ss(.30, 1, u)) + k.arr * S(PI * u) * (1 if sube else .7); return y, z, (.45 * S(PI * u) if sube else -.30 * S(PI * u))
        p = k.paso(a, t); return p.y, p.z, 0
    def base(k, c, t):
        F = [k.pie(i, t) for i in (0, 1)]; y = (F[0][0] + F[1][0]) / 2; L = (c.l1 + c.l2) * .985; zs = [f[1] + c.tob + math.sqrt(max(.05, L * L - (f[0] - y) ** 2)) for f in F]; return y, min(zs)
    def pon(k, c, t, x, mira=0, sua=.17, tr=None, **kw):
        """mira: 1 = hacia arriba de la escalera (+Y), 0 = hacia abajo (-Y). tr = (origen, giro) de la escalera"""
        W = [(j / 5 * sua, math.exp(-(j / 5) ** 2 * 1.6)) for j in range(-5, 6)]; B = [k.base(c, t + d) for d, _ in W]; sw = sum(w for _, w in W); y = sum(b[0] * w for b, (_, w) in zip(B, W)) / sw; zh = sum(b[1] * w for b, (_, w) in zip(B, W)) / sw - .03; y += kw.pop('ade', 0); ag = kw.pop('agacha', 0); dz = kw.pop('salta', 0); gi = kw.pop('gira', 0)
        F = [k.pie(i, t) for i in (0, 1)]; z = (F[0][1] + F[1][1]) / 2; sg = 1 if mira else -1; pies = [((f[0] - y) * sg, f[1] - z, f[2]) for f in F]; rz = (PI if mira else 0) + gi; q = Vector((x, y, z + dz))
        if tr: q = Vector(tr[0]) + Matrix.Rotation(tr[1], 3, 'Z') @ q; rz += tr[1]
        c.pose(tuple(q), rz, (0, 0, min(0, zh - z - c.hip) - ag), pies=pies, **kw); return q
def acuestas(a, b, dx=.55, dz=1.55, atras=1.05, t=0, cuelga=0, **kw):
    """b va montado en la espalda de a"""
    rz = a.raiz.rotation_euler[2]; l = a.raiz.location; h = a.cad.location[2] - a.hip; b.pose((l[0] - S(rz) * atras + C(rz) * dx, l[1] + C(rz) * atras + S(rz) * dx, l[2] + dz + h), rz, (0, 0, .02 * S(t * 9)), pies=[(.15, .25, -.3)] * 2 if cuelga else [(1.05, .75, .5)] * 2, br=((1.1, .16, .1), (1.1, .10, .1)) if cuelga else ((1.38, .06, .30), (1.38, .06, .30)), an=(.62, .62), **kw)
    for i, s_ in enumerate((-1, 1)): b.pi[i][0].rotation_euler[1] = 0 if cuelga else -s_ * .62
def marcha(n0, t0, per, n, sube=1, ini=None, dur=.9, pie0=0):
    """serie de n pasos alternados que terminan en t0, t0+per...; devuelve (ini, eventos)"""
    g = 1 if sube else -1; return (ini or (n0, n0 - g) if not pie0 else ini or (n0 - g, n0)), [(t0 + j * per - per * dur, t0 + j * per, (j + (1 if not pie0 else 0)) % 2, n0 + g * (j + 1)) for j in range(n)]
def camina(c, d, x, y, rz, L=1.2, z=0, alto=.34, **kw):
    """caminar en plano: d = distancia recorrida; el pie de apoyo no resbala"""
    pies = []
    for q in (0, .5):
        a = (d / (2 * L) + q) % 1
        if a < .5: pies.append((L * (.5 - 2 * a), 0, 0))
        else: u = (a - .5) * 2; pies.append((lerp(-L / 2, L / 2, u * u * (3 - 2 * u)), alto * S(PI * u), .5 * S(PI * u) * (1 - 1.6 * u)))
    f = PI * d / L; m = max(abs(pies[0][0]), abs(pies[1][0])); LL = (c.l1 + c.l2) * .99; h = min(0, math.sqrt(LL * LL - min(m, L / 2) ** 2) + c.tob - c.hip); sw = kw.pop('braceo', .55); b0 = kw.pop('br', None)
    kw.setdefault('tor', (-.05, 0, .10 * C(f))); kw.setdefault('cab', (.03, 0, -.08 * C(f))); kw.setdefault('an', (.35 + .2 * C(f), .35 - .2 * C(f)))
    c.pose((x + S(rz) * d, y - C(rz) * d, z), rz, (0, 0, h - .03), pies=pies, br=b0 or ((-sw * C(f), .12, 0), (sw * C(f), .12, 0)), lat=.02 * S(f), **kw)
def parado(c, x, y, z, rz, t, f=0, **kw): kw.setdefault('br', ((.04, .16 + .02 * S(t * 1.9 + f), 0), (.04, .16 + .02 * S(t * 1.9 + f + 1), 0))); kw.setdefault('an', (.16, .16)); kw.setdefault('cab', (.02 * S(t * 1.3 + f), 0, .05 * S(t * .9 + f))); c.pose((x, y, z), rz, (0, 0, resp(t, f) - kw.pop('agacha', 0)), **kw)
def sentado(c, x, y, z, rz, t, f=0, sep=.95, cuelga=0, **kw):
    """z = altura del asiento"""
    kw.setdefault('br', ((.45, .12, 0), (.45, .12, 0))); kw.setdefault('an', (.55, .55)); kw.setdefault('cab', (.04 * S(t * 1.3 + f), 0, .06 * S(t * .9 + f))); h = z + .42 - c.hip; c.pose((x, y, 0), rz, (0, 0, h + resp(t, f)), pies=[(sep, cuelga, .1 * bool(cuelga)), (sep, cuelga, .1 * bool(cuelga))], **kw)
# ------- render
def proy(v): from bpy_extras.object_utils import world_to_camera_view as w; q = w(s, oc, v); return q.x, 1 - q.y, q.z
def datos():
    R = {}
    for n, k in ELENCO.items():
        if not hasattr(k, 'cab') or k.raiz.location.z < -40: continue
        x, y, z = proy(k.cab.matrix_world @ Vector((0, 0, .75))); r = dict(c=[round(x, 4), round(y, 4), round(z, 2)])
        if getattr(k, 'sv', None): w, h = k.sw[k.sv]; M = k.sg2.matrix_world; a = proy(M @ Vector((-w / 2, 0, h / 2))); b = proy(M @ Vector((w / 2, 0, -h / 2))); r['s'] = [round(v, 4) for v in (a[0], a[1], b[0], b[1])]; r['v'] = k.sv
        R[n] = r
    for n, o in getattr(sys.modules['cine'], 'MARCAS', {}).items(): x, y, z = proy(o.matrix_world.translation); R['_' + n] = dict(c=[round(x, 4), round(y, 4), round(z, 2)])
    return R
MARCAS = {}
def previa():
    for k in ELENCO.values():
        esconde(k)
        if getattr(k, 'fc', None): cara(k, k.cara0)
        if getattr(k, 'sd', None): sal(k, k.sal0)
def clava(n, f0, f1, MOV):
    for x in MOV:
        if x.animation_data: x.animation_data_clear()
    KV, VV, EE, CC, LL = {}, {}, {}, {}, {}; t0, t1 = INI[n] / FPS, FIN[n] / FPS
    for f in range(f0 - 1, f1 + 2):
        previa(); t = f / FPS; TOMAS[n](t, t - t0, t1 - t0); KV[f] = [(tuple(x.location), tuple(x.rotation_euler), tuple(x.scale)) for x in MOV]; VV[f] = dict(VIS); EE[f] = dict(EMI); CC[f] = (cam.angle, cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop); LL[f] = {k: (l.energy, tuple(l.color)) for k, l in LUZ.items()}
    fs = sorted(KV); m = len(fs)
    for i, x in enumerate(MOV):
        A = [KV[f][i] for f in fs]
        if all(a == A[0] for a in A): x.location, x.rotation_euler, x.scale = A[0]; continue
        ac = bpy.data.actions.new('a'); x.animation_data_create(); x.animation_data.action = ac; ca = ac.fcurve_ensure_for_datablock
        for j, dp in enumerate(('location', 'rotation_euler', 'scale')):
            for c in range(3):
                W = [a[j][c] for a in A]
                if j == 1:
                    for h in range(1, m):
                        while W[h] - W[h - 1] > PI: W[h] -= 2 * PI
                        while W[h] - W[h - 1] < -PI: W[h] += 2 * PI
                fc = ca(x, dp, index=c); fc.keyframe_points.add(m); fc.keyframe_points.foreach_set('co', [v for f, w in zip(fs, W) for v in (f, w)]); fc.keyframe_points.foreach_set('interpolation', [1] * m); fc.update()
    fuera = {o for k in ELENCO.values() for r in [k.raiz if hasattr(k, 'raiz') else k] if all(KV[f][MOV.index(r)][0][2] < -40 for f in fs) for o in sub(r)}
    for k in ELENCO.values(): [setattr(o, 'hide_render', o in fuera) for o in sub(k.raiz if hasattr(k, 'raiz') else k)]
    return VV, EE, CC, LL, fuera
def nucleo(D, O, AN, SP):
    """prepara la escena vacía"""
    global s, cam, oc
    Z.TX, Z.PH = D + 'tx/', D + 'ph/'; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.samples = SP; c.use_adaptive_sampling = True; c.adaptive_threshold = float(os.environ.get('AT', '.08')); c.adaptive_min_samples = 4; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.use_light_tree = False; c.transmission_bounces = 1; c.transparent_max_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.seed = 3
    r.resolution_x = AN; r.resolution_y = AN * 16 // 9; r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .38; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.exposure = .15; r.threads_mode = 'AUTO'
    for n in ('mundo', 'gente'): q = bpy.data.collections.new(n); s.collection.children.link(q)
    Z.COL = bpy.data.collections['mundo']; cam = bpy.data.cameras.new('cam'); cam.sensor_fit = 'VERTICAL'; oc = obj('cam', cam); s.camera = oc; cam.clip_end = 3000
def gente(): Z.COL = bpy.data.collections['gente']
def tablero(n, vs, w, p, loc, rot=(0, 0, 0), emi=1.2):
    """pantalla de cifras suelta: {valor: [objetos]} para usar con muestra()"""
    texturas(vs); g = nodo(n, p, loc); g.rotation_euler = rot; D = {}
    for v in vs: L = len(f'{int(v[1:]):,}') + 1; ra = 2 if L < 6 else 900 / 384 if L < 8 else 1240 / 384; h = w / 3.23; D[v] = [lamina(f'{n}_{v}', h * ra, h, g, mat('saldo_' + v, tex=f'{Z.TX}saldo_{v}.png', ru=.3, emi=emi, alfa=True), (0, 0, 0))]
    return g, D
def cielo(rot=0, fu=1.5, nombre='kloofendal_48d_partly_cloudy_puresky', **k): return P.luz(f'{Z.PH}{nombre}.hdr', rot, fu, **k)
def rueda(O, Q):
    MOV = [x for x in bpy.data.collections['gente'].objects if x.type == 'EMPTY'] + [oc] + MOVX; MOV = list(dict.fromkeys(MOV))
    for x in MOV: x.rotation_mode = 'XYZ'
    cual = lambda f: max((a, n) for n, a in INI.items() if a <= f)[1]; FR = []
    if Q.startswith('t='): FR = [round(float(x) * FPS) for x in Q[2:].split(',')]
    else:
        for q in Q.split(','): a, _, e = q.partition('/'); a = float(a); FR += list(range(INI[a] + (int(e) // 3 if e else 0), FIN[a], int(e or 1)))
    os.makedirs(O, exist_ok=True); pend = [f for f in FR if not os.path.exists(f'{O}{f:05d}.png')]; ult = None
    for f in pend:
        n = cual(f)
        if n != ult: L = [g for g in pend if cual(g) == n]; VV, EE, CC, LL, fuera = clava(n, min(L), max(L), MOV); ult = n
        for x, v in VV[f].items():
            if x not in fuera and x.hide_render == v: x.hide_render = not v
        for m, v in EE[f].items(): [setattr(q.inputs['Emission Strength'], 'default_value', v) for q in bpy.data.materials[m].node_tree.nodes if q.type == 'BSDF_PRINCIPLED']
        for k, (e, co) in LL[f].items(): LUZ[k].energy = e; LUZ[k].color = co
        cam.angle, cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop = CC[f]; t = time.time(); s.frame_set(f); bpy.context.view_layer.update(); json.dump(datos(), open(f'{O}{f:05d}.json', 'w')); s.render.filepath = f'{O}{f:05d}.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(f'{O}{f:05d}.tmp.png', f'{O}{f:05d}.png'); print('cuadro', f, 'toma', n, round(time.time() - t, 1), 's', flush=True)
if __name__ == '__main__':
    import importlib; sys.modules['cine'] = sys.modules['__main__']; m, D, O, AN, SP, Q = sys.argv[1:7]; t0 = time.time(); nucleo(D, O, int(AN), int(SP)); importlib.import_module('m_' + m); print('armado', round(time.time() - t0, 1), 's', flush=True); rueda(O, Q)
