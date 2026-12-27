"""La torre de Don Torres: lobby, elevador de cristal y la escalera exterior en zigzag"""
import random, os
from cine import *; from reparto import *; import cine as K, pueblo as P
NOCHE = os.environ.get('NOCHE') == '1'; R = random.Random(7); PISO = 4.2; ALTO = 100 * PISO; ORM = mat('oro_t', '#e0a024', .24, met=.95, coat=.3); NEG = mat('negro_t', '#101116', .35, met=.4)
pav = mat('plaza', ph='concrete_pavers_02', coord='Object', esc=.105, tinte='#d8c6b4', brillo=1.09, contraste=.10, nor=1.5); caja('suelo', (90, 70, .6), None, pav, (2, 5, -.3), b=0)
# fachada de vidrio
def fachada_mat():
    m = bpy.data.materials.new('vidrio_t'); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = N['Principled BSDF']; k = N.new('ShaderNodeTexCoord'); br = N.new('ShaderNodeTexBrick'); br.offset = 0; L.new(k.outputs['UV'], br.inputs[0])
    for n, v in (('Scale', 1), ('Brick Width', 1), ('Row Height', 1), ('Mortar Size', .045), ('Mortar Smooth', .0)): br.inputs[n].default_value = v
    br.inputs['Color1'].default_value = lin('#2f66a8'); br.inputs['Color2'].default_value = lin('#7fa9cf'); br.inputs['Mortar'].default_value = lin('#dfe5ea'); L.new(br.outputs[0], b.inputs['Base Color'])
    for o, a, z in (('Roughness', .07, .45), ('Metallic', .62, .1)): r = N.new('ShaderNodeMapRange'); L.new(br.outputs[1], r.inputs[0]); r.inputs[3].default_value = a; r.inputs[4].default_value = z; L.new(r.outputs[0], b.inputs[o])
    if NOCHE:
        v = N.new('ShaderNodeTexWhiteNoise'); f = N.new('ShaderNodeVectorMath'); f.operation = 'FLOOR'; L.new(k.outputs['UV'], f.inputs[0]); L.new(f.outputs[0], v.inputs[0]); g = N.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .62; L.new(v.outputs[0], g.inputs[0]); q = N.new('ShaderNodeMath'); q.operation = 'SUBTRACT'; q.use_clamp = True; L.new(g.outputs[0], q.inputs[0]); L.new(br.outputs[1], q.inputs[1]); w = N.new('ShaderNodeMath'); w.operation = 'MULTIPLY'; w.inputs[1].default_value = 1.3; L.new(q.outputs[0], w.inputs[0]); L.new(w.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = lin('#ffc777')
    return m
VT = fachada_mat(); XT, YT = 15, 30
def cara_(n, x0, y0, x1, y1, z0, z1):
    w = math.hypot(x1 - x0, y1 - y0) / 3.0; h = (z1 - z0) / PISO; return obj(n, malla(n, [(x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1)], [(0, 1, 2, 3)], False, [(0, 0), (w, 0), (w, h), (0, h)]), None, VT)
cara_('f1', -XT, 0, XT, 0, 8.4, ALTO); cara_('f2', XT, 0, XT, YT, 0, ALTO); cara_('f3', XT, YT, -XT, YT, 0, ALTO); cara_('f4', -XT, YT, -XT, 0, 0, ALTO)
for x in (-XT, XT):
    for y in (0, YT): caja('esq', (.7, .7, ALTO + 2), None, mat('blanco_t', '#d4d8dc', .5), (x, y, ALTO / 2), b=.05)
caja('techo', (32, 32, 2.4), None, mat('blanco_t'), (0, 15, ALTO + 1.2), b=.2); caja('tec2', (20, 20, 16), None, VT, (0, 15, ALTO + 10), b=0); tubo('ant', [(0, 15, ALTO + 18), (0, 15, ALTO + 48)], [.8, .15], None, NEG)
# lobby
cre = mat('crema_t', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#f0e2c8', brillo=1.12); caja('lob', (30, .4, 8.4), None, cre, (0, .2, 4.2), b=.02); caja('zoc', (30, .5, 1.6), None, NEG, (0, .05, .8), b=.03); vo = mat('vidrio_o', '#0e1a2a', .04, met=.3, coat=1)
for x in (0, 11): caja('pta', (4.6, .3, 5.6), None, vo, (x, -.1, 2.8), b=.02); caja('mpt', (5.2, .4, .3), None, ORM, (x, -.12, 5.75), b=.04); [caja('mpt', (.3, .4, 5.8), None, ORM, (x + s * 2.45, -.12, 2.9), b=.04) for s in (-1, 1)]; caja('mpt', (.12, .36, 5.6), None, ORM, (x, -.12, 2.8), b=.02)
caja('mar', (31, 3.4, .8), None, ORM, (0, -1.5, 8.6), b=.08); caja('mar2', (31, .3, .5), None, NEG, (0, -3.1, 8.05), b=.04)
for x in (4.2, 14.6, -14.6): caja('col', (.75, .75, 8.4), None, ORM, (x, -2.8, 4.2), b=.06)
cap = mat('alfombra_r', '#b80d16', .92, bump=.5, bn=26); caja('alf', (6.4, 26, .10), None, cap, (0, -14, .05), b=.03)
hb = [P.hoja_mat('arbusto_t', '#176a24', '#3f9a34', .3), P.hoja_mat('pasto_t', '#3f8a1e', '#8cc63a', .4), P.hoja_mat('arbol_t', '#1f7a22', '#5fb52e', .35)]; osc = mat('copa_int', '#0f3d14', .9); AB = P.follaje('arb', [((0, 0, .7), 1.0), ((.5, .2, .9), .75), ((-.5, -.2, .9), .8)], 2600, 3, hb[0], osc, .24); mac = mat('maceta', '#e6ddcc', .6, bump=.15, bn=20)
for x, y in ((-3.9, -3.6), (3.9, -5.4), (8.4, -4.5), (-12.6, -3.8)): caja('mac', (1.9, 1.9, 1.7), None, mac, (x, y, .85), b=.1); P.inst('ab', AB, (x, y, 1.5), x, 1.05)
# terreno
tie = mat('tierra', '#3f7a24', .95, bump=.6, bn=3, var=0); V, F = [], []; n = 60
for j in range(n + 1):
    for i in range(n + 1): x, y = (i / n - .5) * 1500, (j / n - .5) * 1500; d = math.hypot(x, y - 10); V.append((x, y, -.7 + max(0, d - 90) * .06 * (P.noise.noise((x * .006, y * .006, 1)) + .35)))
for j in range(n):
    for i in range(n): a = j * (n + 1) + i; F.append((a, a + 1, a + n + 2, a + n + 1))
obj('campo', malla('campo', V, F), None, tie)
AR = P.follaje('arbolt', [((0, 0, 9), 3.6)] + [((3.0 * C(a), 3.0 * S(a), 8.2), 2.6) for a in [2 * PI * i / 7 for i in range(7)]] + [((1.0, -.8, 11.6), 2.4), ((-1.2, .8, 11.2), 2.3)], 3600, 1, hb[2], osc, .85); TR = junta('tronco', [tubo('t', [(0, 0, -1), (.1, 0, 2), (-.1, .1, 5), (.1, 0, 9)], [.75, .5, .42, .3], None, mat('tronco', '#4a2c18', .9, bump=1, bn=5), 10)])
alt = lambda x, y: -.7 + max(0, math.hypot(x, y - 10) - 90) * .06 * (P.noise.noise((x * .006, y * .006, 1)) + .35)
for i in range(520):
    a, d = R.uniform(0, 6.28), 62 + 420 * R.random() ** .8; x, y = d * C(a), 10 + d * S(a)
    e = R.uniform(.9, 1.6); P.inst('ar', AR, (x, y, alt(x, y) - .3), R.uniform(0, 6), e); P.inst('tr', TR, (x, y, alt(x, y) - .3), 0, e)
PG = []
for q in range(2):
    V, F = [], []; r = random.Random(q)
    for _ in range(420): x, y, a = r.uniform(-1.3, 1.3), r.uniform(-1.3, 1.3), r.uniform(0, 6.28); h = r.uniform(.45, 1.15); w = r.uniform(.035, .06); d = r.uniform(.1, .42); ca, sa = C(a), S(a); b = len(V); V += [(x - sa * w, y + ca * w, -.1), (x + sa * w, y - ca * w, -.1), (x + sa * w * .7 + ca * d * .35, y - ca * w * .7 + sa * d * .35, h * .6), (x - sa * w * .7 + ca * d * .35, y + ca * w * .7 + sa * d * .35, h * .6), (x + ca * d, y + sa * d, h)]; F += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
    me = bpy.data.meshes.new('pasto'); me.from_pydata(V, [], F); me.materials.append(hb[1]); PG.append(me)
for i in range(5200):
    a, d = R.uniform(0, 6.28), 48 + 190 * R.random() ** .7; x, y = d * C(a), 5 + d * S(a)
    if (abs(x - 2) > 45 or abs(y - 5) > 35) and math.hypot(x - 32, y + 96) > 26: P.inst('p', PG[i % 2], (x, y, alt(x, y) - .1), R.uniform(0, 6), R.uniform(1.8, 3.4))
# escalera exterior: 22 escalones por tramo, pegada a la pared derecha
RS, DS, NS = .62, 1.0, 22; HF = NS * RS; XE = 17.75; Y0 = 2.0; NF = int((ALTO - 1) // HF); tab = mat('tablon', ph='brown_planks_07', coord='Object', esc=.30, tinte='#c89a62', brillo=1.18, nor=1.2)
L = [caja('es', (4.5, 1.04, .34), None, tab, (0, (i - .5) * DS, i * RS - .17), b=.05, seg=2) for i in range(1, NS + 1)] + [caja('de', (4.7, 4.6, .34), None, tab, (0, NS * DS + 2.2, HF - .17), b=.05, seg=2)]
L += [caja('po', (.13, .13, 3.6), None, NEG, (2.1, (i - .5) * DS, i * RS + 1.5), b=.02, seg=1) for i in range(1, NS + 1, 2)] + [caja('vi', (.22, .34, math.hypot(NS * DS, HF)), None, NEG, (x, NS * DS / 2 + .3, HF / 2 - .55), (math.atan2(-NS * DS, HF), 0, 0), b=.02, seg=1) for x in (-1.7, 1.7)] + [caja('ba', (.10, .10, math.hypot(NS * DS, HF)), None, NEG, (2.1, NS * DS / 2 - .1, HF / 2 + 3.3), (math.atan2(-NS * DS, HF), 0, 0), b=.02, seg=1)]
bpy.context.view_layer.update(); TRA = junta('tramo', L); FL = []
for k in range(NF): par = k % 2 == 0; FL.append(P.inst('tramo', TRA, (XE, Y0 if par else Y0 + NS * DS + 4.4, k * HF), 0 if par else PI)); FL[-1].scale = (1 if par else -1, 1, 1)
def pt(k): return (XE, Y0, k * HF)
paso = lambda i, t: Vector((0, (i - .5) * DS, i * RS)) if i > 0 else Vector((0, (i - .5) * DS, 0))
def E(k, x, i, dz=0): return Vector((XE + x, Y0 + (i - .5) * DS, k * HF + i * RS + dz))
TOP = NF - 1 if (NF - 1) % 2 == 0 else NF - 2; P80 = int(80 * PISO // HF) // 2 * 2
def letrero(n, tx, w, h, p, rz=0, pie=0):
    g = nodo(n, None, p); g.rotation_euler = (0, 0, rz); caja(n + 'c', (w + .24, .16, h + .24), g, ORM if 'elev' in tx[0] else mat('tabla', '#4a3322', .7), (0, 0, 0), b=.05); D = {q: [lamina(n + q, w, h, g, mat(q, tex=f'{Z.TX}{q}.png', ru=.5), (0, -.095, 0))] for q in tx}
    if pie: caja(n + 'p', (.26, .2, pie), g, mat('tabla_r', '#8a5a2c', .5), (0, .05, -h / 2 - pie / 2), b=.04); caja(n + 'b', (1.9, .9, .2), g, mat('tabla_r'), (0, .05, -h / 2 - pie + .1), b=.05)
    return g, D
e = E(TOP, -2.05, 19.6, 3.6); letrero('l100', ['t_letrero100'], 1.9, .95, (e.x + .9, e.y, e.z)); e = E(P80, -2.0, 6.5, 4.4); letrero('l80', ['t_letrero80'], 1.9, .95, (XT + .5, e.y, e.z), PI / 2)
gente()
LE, LD = letrero('lelev', ['t_elevador', 't_elev_abuela'], 3.9, 2.8, (-11.6, -9.0, 4.6), 0, 3.2)
# elevador
EV = mueve(nodo('elev', None, (-7, -4.2, 0))); CA = nodo('cabina', EV); rc = 2.75
for s in (-1, 1): caja('riel', (.62, .62, ALTO), EV, ORM, (s * 3.35, .4, ALTO / 2), b=.05)
for x in (-.9, .9): caja('rielc', (.16, .3, ALTO), EV, NEG, (x, 2.9, ALTO / 2), b=.02)
def anillo(n, r, z0, z1, p, m, ns=56, a0=0, a1=2 * PI): k = ns if a1 - a0 > 6.2 else ns; V = [(r * C(a0 + (a1 - a0) * i / k), r * S(a0 + (a1 - a0) * i / k), z) for z in (z0, z1) for i in range(k + 1)]; return obj(n, malla(n, V, [(i, i + 1, k + 2 + i, k + 1 + i) for i in range(k)]), p, m)
vi = mat('vidrio_c', '#e2f2f8', .03, coat=1); vi.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .06; tubo('piso_c', [(0, 0, .02), (0, 0, .55)], [rc + .12, rc + .12], CA, ORM, 48); tubo('alf_c', [(0, 0, .5), (0, 0, .60)], [rc - .12, rc - .12], CA, cap, 48); GL = [anillo('vid', rc, .55, 7.3, CA, vi, 24, -PI / 2 - .62, -PI / 2 + .62)]; anillo('vid2', rc, .55, 7.3, CA, vi, 48, -PI / 2 + .62, 1.5 * PI - .62)
for z in (1.0, 1.7, 6.6, 7.2): tubo('aro', [(rc * C(2 * PI * i / 48), rc * S(2 * PI * i / 48), z) for i in range(49)], .075, CA, ORM, 8)
loft('domo', [(7.25, rc + .22, rc + .22), (7.8, rc + .16, rc + .16), (8.4, rc - .35, rc - .35), (8.9, rc - 1.3, rc - 1.3), (9.05, .5, .5)], CA, ORM, e=2, nseg=48, tapa=.08); tubo('bola', [(0, 0, 9.0), (0, 0, 9.5)], [.35, .12], CA, ORM, 16); anillo('fon', rc - .05, .55, 7.3, CA, mat('fondo_c', '#cfe0ea', .4), 20, PI / 2 - .45, PI / 2 + .45)
PU = nodo('puerta', CA); caja('poste', (.26, .26, 6.9), PU, ORM, (0, -rc, 4.0), b=.04)
for a in (-2.45, -.69): caja('mont', (.2, .2, 6.9), CA, ORM, (rc * C(a), rc * S(a), 4.0), b=.03)
TP = nodo('tpiso', CA, (-1.7, -rc - .10, 7.75)); caja('tpc', (2.7, .22, 1.14), TP, ORM, (0, .06, 0), b=.05); PD = {i: [lamina(f'tp{i}', 2.5, .987, TP, mat(f't_piso{i}', tex=f'{Z.TX}t_piso{i}.png', emi=.8, ru=.3), (0, -.065, 0))] for i in (1, 2, 3, 35, 36, 80, 100)}
l = bpy.data.lights.new('luz_c', 'POINT'); l.energy = 260; l.color = lin('#fff0d2')[:3]; l.shadow_soft_size = .8; obj('luz_c', l, CA, None, (0, -.3, 6.7)); LUZ['c'] = l
BA = mueve(nodo('base_e', None, (-7, -4.2, 0))); caja('tar', (8.4, 7.4, .5), BA, NEG, (0, -.3, .2), b=.06)
for i, a in enumerate((-2.5, -2.0, -1.14, -.64)): tubo('pp', [(4.0 * C(a), 3.6 * S(a) - .2, .4), (4.0 * C(a), 3.6 * S(a) - .2, 2.0)], .07, BA, ORM, 10); esfera('ppb', .13, BA, ORM, (4.0 * C(a), 3.6 * S(a) - .2, 2.05), ns=12)
for a, b in ((-2.5, -2.0), (-2.0, -1.14), (-1.14, -.64)): tubo('cuerda', [(4.0 * C(a + (b - a) * u), 3.6 * S(a + (b - a) * u) - .2, 1.85 - .9 * u * (1 - u) * 4 * .5) for u in [i / 10 for i in range(11)]], .08, BA, mat('cuerda', '#c8142a', .6), 8)
# letras TORRES
fu = bpy.data.fonts.load(Z.TX + '../Montserrat.ttf'); cu = bpy.data.curves.new('torres', 'FONT'); cu.body = 'TORRES'; cu.font = fu; cu.size = 7.6; cu.extrude = .35; cu.offset = .22; cu.align_x = 'CENTER'; q = obj('torres', cu, None, None, (3.0, -.6, ALTO - 17.2), (PI / 2, 0, 0)); cu.materials.append(mat('letras', '#ffc62a', .35, emi=.55))
to = torres(['o9800000', 'v9800001', 'o9800001', 'v9800002', 'o9800002', 'v9800396', 'v9801024', 'v9801695', 'o9802000', 'o9801999', 'r9801999', 'r9801998', 'r9801200', 'r9801199', 'r9801198', 'r9801197', 'n9800000', 'v9800898', 'v9800899', 'v9800900', 'v9800901', 'v9800902', 'r9800906', 'r9800905', 'r9800904', 'r9800903', 'r9799900'], ('picaro', 'orgullo', 'sonrisota', 'enojado', 'esfuerzo', 'triste', 'preocupado', 'asombro'))
em = senor(['n46'], ('preocupado', 'triste')); ab = abuela(['n0'], ('abuela', 'abuela_picara', 'abuela_viva'), con_flor=False)
go = mat('gota', '#7fd0f8', .05, coat=1, emi=.25); GO = []
for i in range(4): g = nodo(f'gota{i}', to.cab); esfera('g', .085, g, go, (0, 0, 0), (1, .55, 1), 12); tubo('g2', [(0, 0, .04), (0, 0, .20)], [.065, .005], g, go, 10); GO.append(g)
def gotas(t, si=True):
    ver([o for g in GO for o in sub(g)], si)
    for i, g in enumerate(GO): u = (t * .75 + i * .27) % 1; x = (-.44, .47, -.60, .60)[i]; g.location = (x, -.66 if i < 2 else -.42, 1.02 - .85 * u * u); g.scale = (min(1, u * 6) * min(1, (1 - u) * 5) + .01,) * 3
H = None; cielo_ = K.cielo(rot=2.2 if NOCHE else 0, fu=1.35 if NOCHE else 1.5, nombre='qwantani_dusk_2_puresky' if NOCHE else 'kloofendal_48d_partly_cloudy_puresky', **(dict(e=3.0, col='#ffab6a', sol=(.62, -.70, .36), ang=.03) if NOCHE else {}))
F_ = lambda f: f / FPS
def base(t, piso=1, z=0, tel=False, gota=False, ev=None, ver_f=None, luz=1):
    muestra(PD, piso); CA.location = (0, 0, z); EV.location = ev or (-7, -4.2, 0); BA.location = EV.location; BA.location[2] = 0; ver(to.tel, tel); gotas(t, gota); PU.rotation_euler = (0, 0, 0); ver(GL, True); LUZ['c'].energy = 260 * luz; muestra(LD, 't_elevador'); LE.rotation_euler = (0, 0, 0); to.capa.rotation_euler = (.10 + .05 * S(t * 2.6), 0, .03 * S(t * 2))
    if ver_f is not None: ver(FL, True); ver(FL[ver_f:], False)
    else: ver(FL, True)
def villano(t, x, y, z, rz=0, f=0, **kw):
    """Don Torres frotándose las manos, satisfecho"""
    r = .10 * S(t * 9 + f); kw.setdefault('br', ((.98 + r * .5, .02, -.58), (.98 - r * .5, .02, -.58))); kw.setdefault('an', (1.25 + r, 1.25 - r)); kw.setdefault('cab', (.05 + .04 * S(t * 3), .07 * S(t * 2.2), .10 * S(t * 1.6))); parado(to, x, y, z, rz, t, f, **kw)
def tramo(t, k, n0, f0, per, n, sube, vals, base_, x=0, evs=None, **kw):
    ini, ev = marcha(n0, F_(f0), F_(per), n, sube); q = Pasos(ini, ev, .26, paso); f = PI * (t - F_(f0)) / F_(per); br = kw.pop('br', None); kw.setdefault('cab', (.05 + .05 * S(2 * f), .05 * C(f), -.10 * C(f))); kw.setdefault('tor', (-.14 if sube else .03, .04 * C(f), .12 * C(f)))
    q.pon(to, t, x, sube, sua=F_(per) * .55, tr=(pt(k), 0), br=br or ((-.70 * C(f), .34, 0), (.70 * C(f), .34, 0)), an=(.6, .6), lat=.04 * C(f), **kw); saldo_en(to, t, vals, base_); to.capa.rotation_euler = (.16 + .10 * S(2 * f), 0, .05 * C(f))
@T(16)
def _(t, u, d): base(t); cara(to, 'picaro' if u < .62 else 'orgullo'); sal(to, 'o9800000'); villano(t, 0, -9, 0, .10); z = eo(u / d); camara((lerp(-1.4, -.9, z), lerp(-27, -25, z), 3.6), (-.1, -9, 5.0), 40, ap=3.4, f=(0, -9.7, 4), t=t)
@T(17)
def _(t, u, d): base(t, luz=1.3); cara(to, 'picaro'); sal(to, 'o9800000'); villano(t, -7, -4.2, .6, .10); z = eo(u / d); camara((lerp(-9.6, -9.0, z), lerp(-23.0, -21.4, z), 3.4), (-6.9, -4.2, 4.9), 42, ap=4, f=(-7, -5, 4), t=t)
@T(18)
def _(t, u, d):
    h = 9.5 * ss(.35, d + .7, u) ** 1.2; f = 1 if h < 1.6 else 2 if h < 4.6 else 3; base(t, f, h, luz=1.3); cara(to, 'picaro' if u < .5 else 'orgullo'); sal(to, 'o9800000'); villano(t, -7, -4.2, .6 + h, .06, cab=(-.10 * ss(.4, .9, u), .06 * S(t * 2), 0)); camara((-8.2, -16.8, 3.9 + h * .97), (-6.95, -4.2, 4.8 + h), 42, ap=3.2, f=(-7, -5, 4 + h), t=t)
@T(19)
def _(t, u, d): h = lerp(120, 200, u / d); base(t, 36, h); sal(to, 'o9800000'); villano(t, -7, -4.2, .6 + h); camara((32, -96, 2.6), (3 + 1.5 * u, 0, 178), 66, t=t)
@T(20)
def _(t, u, d): h = ALTO - 7.5 - 6 * (1 - eo(u / .8)); base(t, 100, h, luz=1.6); cara(to, 'orgullo'); sal(to, 'o9800000'); villano(t, -7, -4.2, .6 + h, .25); camara((-9.2 + .5 * u, -27.0, ALTO - 11.5), (-5.2, -3, ALTO - 7.4), 48, t=t)
@T(21, 22)
def _(t, u, d): base(t, 100, ALTO - 8, ver_f=TOP + 1); cara(to, 'orgullo'); tramo(t, TOP, 17, 897, 12, 6, 0, [(F_(909), 'v9800001', 'o9800001', .32), (F_(921), 'v9800002', 'o9800002', .32)], 'o9800000'); a = E(TOP, 0, 16).lerp(E(TOP, 0, 14), cl(u / 1.05)); camara((XE + .5, a.y - 7.6, a.z - 3.4), (XE + .1, a.y, a.z + 3.6), 56, t=t)
@T(22)
def _(t, u, d): i = F_(INI[21]); K.TOMAS[21](t, t - i, F_(FIN[22]) - i)      # sigue la toma 21 (dos cuadros)
@T(23)
def _(t, u, d): base(t, 36, 150); camara((150, -190 + 5 * u, 96), (6, 0, 104 + 2 * u), 40, t=t)
@T(24)
def _(t, u, d):
    base(t); cara(to, 'sonrisota'); m = F_(977); tramo(t, 0, 5, 960, 9.6, 5, 0, [(m, 'v9800396', 'v9800396', 1), (m + .05, 'v9801024', 'v9801024', 1), (m + .11, 'v9801695', 'v9801695', 1), (F_(983), 'o9802000', 'o9802000', 9)], 'o9800002', paso_=0) if False else tramo(t, 0, 5, 960, 9.6, 5, 0, [(m, 'v9800396', 'v9800396', 1), (m + .05, 'v9801024', 'v9801024', 1), (m + .11, 'v9801695', 'v9801695', 1), (F_(983), 'o9802000', 'o9802000', 9)], 'o9800002')
    camara((XE + .6, lerp(-14.2, -13.4, u / d), 3.0), (XE + .1, 2.5, 4.6), 46, ap=4, f=(XE, 3, 4), t=t)
@T(25)
def _(t, u, d): base(t); cara(em, 'preocupado' if u < 1.1 else 'triste'); sal(em, 'n46'); k = ss(.7, 1.1, u); parado(em, -14.6, -9.4, 0, .62, t, cab=(lerp(-.10, .25, k), 0, .20 - .1 * k), br=((.12, .18, 0), (.35 * (1 - k), .18, 0)), an=(.2, .3)); camara((-13.3, lerp(-27.0, -26.0, u / d), 3.9), (-12.9, -8, 4.7), 38, ap=4, f=(-12.6, -9.4, 4), t=t)
@T(26)
def _(t, u, d): base(t, luz=1.3); cara(to, 'orgullo' if int(t * 5) % 3 else 'picaro'); sal(to, 'o9802000'); parado(to, -7, -10.4, 0, .05, t, br=((.35 + .12 * S(t * 5), 1.15 + .10 * S(t * 4), 0), (1.0 + .1 * S(t * 7), .05, -.5)), an=(.75, 1.4), cab=(.02 + .06 * S(t * 7), .08 * S(t * 3.2), .12 * S(t * 2.4)), tor=(0, .03 * S(t * 3), .06 * S(t * 2.4))); camara((-7.4, lerp(-26.4, -25.2, u / d), 3.7), (-6.95, -9, 4.3), 36, ap=3, f=(-7, -11, 4), t=t)
@T(93)
def _(t, u, d): f = t * FPS; k = 1 if not (3475 < f < 3480 or 3487 < f < 3490 or 3496 < f) else .02; base(t, 1, 0, luz=1.4 * k); EMI['t_piso1'] = .8 if k == 1 else .05; CA.rotation_euler = (0, 0, 0); camara((-9.8, lerp(-22.4, -21.6, u / d), 3.5), (-6.9, -4.2, 5.2), 42, t=t)
@T(96)
def _(t, u, d):
    m = F_(3640); z0 = 35.4 * PISO; h = z0 + (3.0 * cl(u / (m - F_(K.INI[96]))) if t < m else 3.0 + .30 * golpe(t, m, 20, 4)); base(t, 35 if h < z0 + .55 else 36, h, luz=1.3 if t < m else (.25 if int(t * 13) % 3 == 0 else 1.0)); k = ss(m, m + .25, t); cara(to, 'orgullo' if t < m else 'asombro'); sal(to, 'o9800000')
    if t < m: villano(t, -7, -4.2, .6 + h, .20)
    else: parado(to, -7, -4.2, .6 + h, .20, t, br=((.5 * k, .75 * k, 0), (.5 * k, .75 * k, 0)), an=(.8, .8), cab=(-.12 * k, .10 * golpe(t, m, 14, 2), .55 * S((t - m) * 5) * k), lat=.10 * golpe(t, m, 15, 3))
    camara((-8.7, -23.5, z0 + 4.6), (-6.9, -4.2, z0 + 6.0 + 1.2 * cl(u / d)), 44, t=t, mano=.02 + .10 * max(0, golpe(t, m, 20, 5)))

@T(97)
def _(t, u, d): h = 36.1 * PISO; base(t, 36, h, tel=True, luz=.9 if int(t * 11) % 5 else .5); k = ss(F_(3676), F_(3682), t); cara(to, 'preocupado' if u > .25 else 'asombro'); sal(to, 'o9800000'); parado(to, -6.55, -4.1, .6 + h, .10, t, br=((2.05 * k + .1, .30, .0), (.25, .42, 0)), an=(.3 + 1.6 * k, .5), cab=(-.04 + .03 * S(t * 17), -.10 * k, .10 * S(t * 6))); camara((-5.6, -15.2, h + 4.6), (-6.95, -4.2, h + 4.3), 38, ap=2.6, f=(-6.8, -5, h + 4), t=t, mano=.04)
@T(99)
def _(t, u, d): base(t); m = F_(3766); k = cl((t - m + .16) / .34); a = PI * ss(0, 1, k); muestra(LD, 't_elevador' if k < .5 else 't_elev_abuela'); LE.rotation_euler = (0, 0, a if k < .5 else a - PI); camara((lerp(-12.3, -11.9, u / d), lerp(-20.4, -19.4, u / d), 4.0), (-11.6, -8.6, 4.5), 40, ap=5, t=t)
@T(100)
def _(t, u, d): base(t); cara(to, 'enojado'); tramo(t, 6, 6, 3788, 12, 5, 1, [(F_(3788), 'r9801999', 'o9801999', .3), (F_(3800), 'r9801998', 'r9801998', 1)], 'o9802000'); a = E(6, 0, 5).lerp(E(6, 0, 8), u / d); camara((XE - .3, a.y + 10.4, a.z + 10.8), (XE, a.y - 1.2, a.z + 2.6), 50, ap=5, f=(XE, a.y, a.z + 4), t=t)
@T(100.5)
def _(t, u, d): base(t); gotas(t, True); cara(to, 'esfuerzo'); tramo(t, 16, 9, 3824, 11, 4, 1, [(F_(3824), 'r9801199', 'r9801199', 1), (F_(3831), 'r9801198', 'r9801198', 1), (F_(3837), 'r9801197', 'r9801197', 1)], 'r9801200', agacha=.08); a = E(16, 0, 8).lerp(E(16, 0, 11), u / d); camara((XE - .2, a.y + 10.8, a.z + 8.6), (XE + .1, a.y - 2, a.z + 3.6), 50, ap=5, f=(XE, a.y, a.z + 4), t=t)
@T(101)
def _(t, u, d): base(t, 100, ALTO - 8, ver_f=TOP + 1); gotas(t, True); cara(to, 'esfuerzo'); tramo(t, TOP, 13, 3850, 12, 4, 1, [], 'r9801197', br=((-.2, .5, 0), (-.2, .5, 0)), agacha=.18, tor=(-.34, .08 * S(t * 6), 0), cab=(.12, .1 * S(t * 6), 0)); a = E(TOP, 0, 13); camara((XE + 4.6, a.y - 9.0, a.z + 3.4), (XE - .1, a.y + 2, a.z + 3.6), 48, t=t)
@T(102)
def _(t, u, d): base(t, 100, ALTO - 8, ver_f=TOP + 1); cara(to, 'triste'); tramo(t, TOP, 18, 3894, 17, 6, 0, [(F_(3894), 'v9800001', 'v9800001', 1), (F_(3911), 'v9800002', 'v9800002', 3)], 'n9800000', cab=(-.06, .05, 0)) if t > F_(3872) else tramo(t, TOP, 18, 3894, 17, 6, 0, [], 'n9800000'); a = E(TOP, 0, 17).lerp(E(TOP, 0, 15.4), cl(u / d)); camara((XE - .5, a.y - 8.0, a.z - 3.6), (XE - .1, a.y, a.z + 4.0), 58, t=t)
@T(103)
def _(t, u, d): base(t); cara(to, 'feliz_' if 0 else 'orgullo'); tramo(t, 14, 17, 3928, 8, 12, 0, [(F_(3936), 'v9800899', 'v9800899', 1), (F_(3944), 'v9800900', 'v9800900', 1), (F_(3952), 'v9800901', 'v9800901', 1), (F_(3960), 'v9800902', 'v9800902', 1)], 'v9800898'); a = E(14, 0, lerp(16.8, 12.4, u / d)); camara((XE + 14.0, a.y - 3.4, a.z + 3.2), (XE, a.y - .2, a.z + 3.4), 36, t=t, mano=.03)
@T(103.5)
def _(t, u, d): base(t); gotas(t, True); cara(to, 'esfuerzo'); tramo(t, 12, 8, 3973, 7.6, 5, 1, [(F_(3973), 'r9800905', 'r9800905', 1), (F_(3981), 'r9800904', 'r9800904', 1), (F_(3988), 'r9800903', 'r9800903', 1)], 'r9800906', agacha=.08, tor=(-.26, 0, .1 * S(t * 12))); a = E(12, 0, 7).lerp(E(12, 0, 10.4), u / d); camara((XE - .2, a.y + 10.0, a.z + 7.6), (XE + .1, a.y - 2, a.z + 3.9), 48, ap=5, f=(XE, a.y, a.z + 4), t=t, mano=.04)
@T(104)
def _(t, u, d): base(t, 36, 210); camara((165, -235 + 4 * u, 44), (3, 0, 128), 44, t=t)
def derrotado(t, k=P80, i=6, br=None, **kw):
    a = E(k, 0, i); to.pose((XE, a.y - .1, a.z - 2 * RS), 0, (0, 0, 2 * RS + .44 - to.hip + .03 * S(t * 5)), pies=[(1.30, 0, 0), (1.30, 0, 0)], br=br or ((.30 + .05 * S(t * 5), .95, 0), (.30 + .05 * S(t * 5), .95, 0)), an=(1.7, 1.7), tor=(.04 + .03 * S(t * 5), 0, 0), **kw); to.capa.rotation_euler = (-.05, 0, 0); return a
@T(105)
def _(t, u, d): base(t, 80, 80 * PISO, ver_f=P80 + 3); gotas(t, True); cara(to, 'triste'); sal(to, 'n9800000'); a = derrotado(t, cab=(-.14 + .05 * S(t * 5), .10 * S(t * 1.8), .12 * S(t * 1.4))); camara((XE + 2.6, a.y - 13.6 + .4 * u, a.z - 2.4), (XE - .1, a.y + .6, a.z + 3.3), 52, t=t)
@T(106)
def _(t, u, d): base(t, 80, 80 * PISO, ver_f=P80 + 1); gotas(t, True); cara(to, 'asombro' if u < .9 else 'triste'); sal(to, 'n9800000'); k = ss(.35, .65, u) - ss(.95, 1.25, u); a = derrotado(t, br=((.35, .95 + .55 * k, 0), (.35, .95 + .55 * k, 0)), cab=(-.10 - .25 * k, .06 * S(t * 9), 0)); to.raiz.location[2] += .12 * k; camara((XE - .4, a.y - 11.2, a.z - 3.0), (XE - .05, a.y + .6, a.z + 3.6), 54, t=t)
EV8 = (XE + 7.6, Y0 + 8.5, 0)
@T(107)
def _(t, u, d): a = E(P80, 0, 6); h = a.z - 1.6 - 5.0 * (1 - eo(u / .75)); base(t, 80, h, ev=EV8, ver_f=P80 + 3, luz=1.5); gotas(t, True); cara(to, 'triste'); sal(to, 'n9800000'); derrotado(t, cab=(-.05, 0, .55 * ss(.35, .7, u))); cara(ab, 'abuela_picara'); parado(ab, EV8[0], EV8[1], h + .6, -.5, t); sal(ab, 'n0'); camara((XE + 4.6, a.y - 22.5, a.z - .6), (XE + 3.7, a.y + 3, a.z + 4.2), 50, t=t)
def abuela_cabina(t, abre, br=None, an=None, cab=None):
    a = E(P80, 0, 6); h = a.z - 1.6; base(t, 80, h, ev=EV8, ver_f=P80 + 3, luz=2.4); PU.rotation_euler = (0, 0, 1.0 * abre); ver(GL, abre < .5); cara(ab, 'abuela_picara'); parado(ab, EV8[0] + .05, EV8[1] - .2, h + .6, -.02, t, br=br or ((.05, .34, 0), (.05, .34, 0)), an=an or (.2, .2), cab=cab or (.04, .05 * S(t * 2), .05 * S(t * 1.5))); sal(ab, 'n0'); return h
@T(108)
def _(t, u, d): h = abuela_cabina(t, ss(.0, .5, u)); camara((EV8[0] - .3, EV8[1] - lerp(13.6, 12.4, eo(u / d)), h + 4.4), (EV8[0] - .05, EV8[1], h + 3.7), 38, t=t)
@T(109)
def _(t, u, d): k = ss(.20, .45, u); n = .06 * S(t * 11); h = abuela_cabina(t, 1, br=((.45 * k, .34 + .85 * k, 0), (.05, .34, 0)), an=(.2 + .75 * k, .2), cab=(.05 + n, .09 * S(t * 3), .08 * S(t * 2))); camara((EV8[0] - .1, EV8[1] - lerp(11.8, 11.0, u / d), h + 4.5), (EV8[0], EV8[1], h + 3.9), 38, t=t)
@T(110)
def _(t, u, d): a = E(P80, 0, 6); base(t, 80, a.z - 1.6, ev=EV8, ver_f=P80 + 3); gotas(t, True); cara(to, 'triste'); saldo_en(to, t, [(F_(4221), 'r9799900', 'r9799900', 9)], 'n9800000'); derrotado(t, cab=(-.04, -.06, lerp(.35, .05, ss(.1, .5, u)))); camara((XE - 1.0, a.y - 11.0, a.z + 2.4), (XE, a.y + .3, a.z + 3.2), 40, ap=3.4, f=(XE, a.y - .5, a.z + 4), t=t)
