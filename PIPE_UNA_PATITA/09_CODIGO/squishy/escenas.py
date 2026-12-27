"""Arma las 5 escenas del tráiler, las anima y las renderiza con Cycles. Reanudable.
python escenas.py datos/ salida/ ancho muestras  t=1.2,3.4 | f=0-1350/1 [par/total]"""
import sys, os, json, math, time; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import bpy; from mathutils import Vector, Matrix; import numpy as np
import piezas as Z, mundo as W; from piezas import *; from mundo import *
D, O, AN, SP, QUE = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; PAR = [int(v) for v in (sys.argv[6] if len(sys.argv) > 6 else '0/1').split('/')]; W.TX = D + '../tx/'; E = json.load(open(D + 'momentos.json')); FPS = 30; JU = D + '../juego2/'; PI_ = D + '../pipe/'; os.makedirs(O, exist_ok=True)
cl = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(cl((x - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k; eo = lambda k: 1 - (1 - cl(k)) ** 3
def brinca(t, t0, d=.42, p=.16):   # aparece con rebote
    u = (t - t0) / d; return .001 if u <= 0 else (1 + p) * eo(u / .6) if u < .6 else 1 + p * math.cos((u - .6) * 9) * math.exp(-(u - .6) * 5)
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; Z._m.clear()
ESC = {k: nodo('esc_' + k) for k in ('base', 's1', 's2', 's3', 's4', 's5')}
# ------------------------------------------------------------ cámara, luces y cielo
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); s.collection.objects.link(cam); s.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.angle = math.radians(44); TV = math.tan(math.radians(22)); HUD = nodo('hud', cam)
def en_pantalla(o, x, y, d): o.location = ((x - .5) * 2 * d * TV * 9 / 16, (.5 - y) * 2 * d * TV, -d); o.rotation_euler = (-PI / 2, 0, 0)
def ancho_en(d): return 2 * d * TV * 9 / 16
def luz(n, a, co): l = bpy.data.lights.new(n, 'AREA'); l.size = a; l.color = co; o = bpy.data.objects.new(n, l); s.collection.objects.link(o); return o
def apunta(o, p, t): o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
LK, LF, LV, LO, LA = luz('clave', 3, (1, .94, .86)), luz('relleno', 5, (.62, .88, 1)), luz('verde', 2.2, (.20, 1, .50)), luz('oro', 2.2, (1, .74, .24)), luz('arriba', 4, (1, 1, 1)); sol = bpy.data.lights.new('sol', 'SUN'); sol.angle = .1; so = bpy.data.objects.new('sol', sol); s.collection.objects.link(so); so.rotation_euler = (.75, .15, .5)
apunta(LK, (-3.5, -7, 6.5), (0, 0, 1.6)); apunta(LF, (5, -6, 3), (0, 0, 1.6)); apunta(LV, (-4.6, 3.4, 4.2), (0, 0, 1.4)); apunta(LO, (4.6, 3.4, 4.6), (0, 0, 1.4)); apunta(LA, (0, 1, 8), (0, .5, 0))
w = s.world = bpy.data.worlds.new('w'); w.use_nodes = True; wt = w.node_tree; bg = wt.nodes['Background']; tc = wt.nodes.new('ShaderNodeTexCoord'); sx = wt.nodes.new('ShaderNodeSeparateXYZ'); mr = wt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -.35; mr.inputs[2].default_value = .75; cr = wt.nodes.new('ShaderNodeValToRGB'); wt.links.new(tc.outputs['Generated'], sx.inputs[0]); wt.links.new(sx.outputs[2], mr.inputs[0]); wt.links.new(mr.outputs[0], cr.inputs[0]); wt.links.new(cr.outputs[0], bg.inputs[0]); CR = cr.color_ramp; CR.elements.new(.32); CR.elements.new(.52)
def cielo(cs, f): [setattr(e, 'color', c) for e, c in zip(CR.elements, cs)]; bg.inputs[1].default_value = f
mz = lambda A, B, k: [tuple(lerp(a, b, k) for a, b in zip(p, q)) for p, q in zip(A, B)]; CI = lambda *h: [lin(x) for x in h]
CS1, CS2, CS3, CS4, CS5 = CI('#04302f', '#0c7f6f', '#0a5a68', '#04182c'), CI('#0b5f7a', '#38d6c8', '#1c8fd8', '#0b3a8c'), CI('#0a4a7c', '#2fd8e0', '#1580d8', '#0a2c78'), CI('#032118', '#0c5a36', '#07402c', '#021410'), CI('#0a6a44', '#8fe06a', '#22b88a', '#0a5c78')
# ------------------------------------------------------------ tarima, islas, monedas, partículas
B = ESC['base']; loft('tarima', [(-.5, 4.55, 4.55), (-.25, 4.95, 4.95), (0, 5, 5)], B, mat('piso', '#0b4a44', .13, coat=1, bump=.03, bn=6), e=2, nseg=96, tapa=.05); aro = lambda n, r, g, z, m, p=B: tubo(n, [(r * C(2 * PI * i / 96), r * S(2 * PI * i / 96), z) for i in range(97)], g, p, m, 10)
aro('aro1', 4.98, .075, .0, ORO()); aro('aro2', 4.60, .022, .008, luzmat('neon_v', '#2cff9a', 2.6)); aro('aro3', 2.55, .018, .008, luzmat('neon_o', '#ffcf4a', 2.2)); aro('aro4', 5.0, .05, -.28, luzmat('neon_t', '#27e6ff', 2.4))
for i in range(24): a = 2 * PI * i / 24; lamina('raya', .03, 1.7, B, luzmat('raya', '#1fae9a', .55), (3.55 * C(a), 3.55 * S(a), .006), (-PI / 2, 0, a - PI / 2))
ISL = [isla('isla', B, l, r, 10 + i, a) for i, (l, r, a) in enumerate([((-7.2, 15, 3.2), 2.6, 3), ((7.6, 17, 5.4), 2.9, 3), ((-3.6, 26, 8.6), 2.6, 2), ((4.6, 30, 1.6), 3.6, 4), ((-11, 24, -.6), 3.6, 4), ((11.5, 24, .2), 3.4, 3), ((.6, 36, 12.5), 3.2, 2)])]; ISZ = [o.location.z for o in ISL]
HAL = lamina('halo_f', 26, 26, B, halo('halo_f', '#7dffd0', .8, 1.6), (0, 40, 5)); rg = np.random.default_rng(4); PA = []; 
for i in range(70): m = ('pv', 'po', 'pb')[i % 3]; luzmat('pv', '#58ffb0', 5); luzmat('po', '#ffd45a', 5); luzmat('pb', '#d8fff6', 5); o = esfera('part', 1, B, Z._m[m], ns=8) if i < 3 else obj('part', PA[i % 3][0].data, B, None); r = rg.uniform(.010, .028); o.scale = (r,) * 3; PA.append((o, rg.uniform(-4.2, 4.2), rg.uniform(-4.5, 7), rg.uniform(0, 7), rg.uniform(.15, .5), rg.uniform(0, 6)))
SOM = lamina('sombra', 2.5, 1.3, B, None, (0, 0, .012), (-PI / 2, 0, 0))
m, N, L = nodos('sombra'); pr = N['Principled BSDF']; N.remove(pr); hc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs[1].default_value = (-1, -1, 0); mp.inputs[3].default_value = (2, 2, 0); gd = N.new('ShaderNodeTexGradient'); gd.gradient_type = 'SPHERICAL'; L.new(hc.outputs['UV'], mp.inputs[0]); L.new(mp.outputs[0], gd.inputs[0]); mx = N.new('ShaderNodeMixShader'); tb = N.new('ShaderNodeBsdfTransparent'); df = N.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value = (0, .01, .01, 1); q = N.new('ShaderNodeMath'); q.name = 'f'; q.operation = 'MULTIPLY'; q.inputs[1].default_value = .95; q.use_clamp = True; L.new(gd.outputs[1], q.inputs[0]); L.new(q.outputs[0], mx.inputs[0]); L.new(tb.outputs[0], mx.inputs[1]); L.new(df.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0]); SOM.data.materials.append(m)
# ------------------------------------------------------------ Pipe (dibujo original): solo reflejo y sombra; la imagen nítida se pone en el montaje
CW, CH, BX, BY = 1240, 1400, 640, 1340; UP = 3.0 / 1180; pm, N, L = nodos('pipe2d'); N.remove(N['Principled BSDF']); pim = N.new('ShaderNodeTexImage'); pim.extension = 'CLIP'; em = N.new('ShaderNodeEmission'); em.inputs[1].default_value = .9; tb = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); L.new(pim.outputs[0], em.inputs[0]); L.new(pim.outputs[1], mx.inputs[0]); L.new(tb.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0])
PN = nodo('pipe_n'); PL = lamina('pipe_l', CW * UP, CH * UP, PN, pm, ((CW / 2 - BX) * UP, 0, (BY - CH / 2) * UP)); PL.visible_camera = os.environ.get('VERPIPE') == '1'
# ------------------------------------------------------------ 1: entrada
A = ESC['s1']; RA = [tubo('rayo', [(-9 + i * .9, .5 * S(i * .5 + j), .25 * S(i * .7 + j)) for i in range(11)], [.004 + .05 * S(PI * i / 10) for i in range(11)], A, luzmat('rayo%d' % j, c, 4.5), 8) for j, c in enumerate(('#35ff8e', '#ffcf3a', '#7dffe0'))]
ONDA = aro('onda', 1, .03, .02, luzmat('onda', '#7dffb8', 8), A); T1 = Texto('t1', [('¡NECESITO', 'blanco', 1), ('TU AYUDA!', 'oro', 1.16)], HUD, alto=.42)
# ------------------------------------------------------------ 2: portal con el juego de verdad
A = ESC['s2']; PO = nodo('portal', A, (0, 4.6, 3.05)); R_ = 2.62; se = superel(R_, 7); tubo('marco', [(x, 0, z) for x, z in se + se[:1]], .19, PO, OROB(), 14); tubo('marco2', [(x * 1.085, .06, z * 1.085) for x, z in se + se[:1]], .10, PO, mat('marco_p', '#14695a', .3, coat=.6), 12); tubo('neon', [(x * .945, -.12, z * .945) for x, z in se + se[:1]], .035, PO, luzmat('neon_p', '#4dffc8', 6), 10)
for a in range(4): x, z = R_ * (.985 if a in (0, 2) else 0) * (1 if a == 0 else -1), R_ * (1.0 if a in (1, 3) else 0) * (1 if a == 1 else -1); esfera('gema', .23, PO, mat('gema', '#22e08a', .08, coat=1, emi=.8), (x, -.12, z), ns=20)
c = corona('cor_p', PO, .52, .44, (0, 0, R_ + .17)); jm, N, L = nodos('juego'); N.remove(N['Principled BSDF']); jim = N.new('ShaderNodeTexImage'); em2 = N.new('ShaderNodeEmission'); em2.inputs[1].default_value = 1.0; L.new(jim.outputs[0], em2.inputs[0]); L.new(em2.outputs[0], N['Material Output'].inputs[0])
V = [(0, 0, 0)] + [(x * .955, 0, z * .955) for x, z in se]; U = [(.5 + v[0] / (2 * R_ * .955), .5 + v[2] / (2 * R_ * .955)) for v in V]; n_ = len(se); PAN = obj('pantalla', malla('pantalla', V, [(0, 1 + (i + 1) % n_, 1 + i) for i in range(n_)], True, U), PO, jm, (0, .02, 0)); REM = nodo('rem', PO, (0, -.02, 0)); 
rm, N, L = nodos('remolino'); N.remove(N['Principled BSDF']); hc = N.new('ShaderNodeTexCoord'); wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'RINGS'; wv.rings_direction = 'Y'; wv.inputs['Scale'].default_value = .9; wv.inputs['Distortion'].default_value = 9; wv.inputs['Detail'].default_value = 3; wv.inputs['Detail Scale'].default_value = .8; L.new(hc.outputs['Object'], wv.inputs[0]); cr2 = N.new('ShaderNodeValToRGB'); cr2.color_ramp.elements[0].color = lin('#0a7bd8'); cr2.color_ramp.elements[1].color = lin('#d8fff0'); cr2.color_ramp.elements.new(.5).color = lin('#1fe0a0'); L.new(wv.outputs[1], cr2.inputs[0]); e3 = N.new('ShaderNodeEmission'); e3.inputs[1].default_value = 1.8; L.new(cr2.outputs[0], e3.inputs[0]); L.new(e3.outputs[0], N['Material Output'].inputs[0]); RD = obj('remolino', PAN.data.copy(), REM, None); RD.data.materials.clear(); RD.data.materials.append(rm)
DES = lamina('destello', 9, 9, PO, halo('destello', '#c8ffe8', 0, 1.5), (0, -.4, 0)); T2 = Texto('t2', [('ESTAMOS CREANDO', 'blanco', .80), ('SQUISHY HEIST', 'oro', 1.10)], HUD, alto=.34)
CLIPS = [(1.6, 'camino'), (4.0, 'plaza'), (15.55, 'entra a su base'), (26.65, 'recoge monedas'), (33.0, 'squishies')]; CT = [E['portal'] + .30, E['roblox'] + .25, E['ustedes'] + .15, E['finh2'] - .15, E['finh2'] + 1.35, 99]
SQ2 = [squishy('sq_v2', A, '#3fe03c', '#d8ffb8', (-1.75, .9, 0), .50, 'feliz', rot=.25), squishy('sq_a2', A, '#2196ff', '#c0f0ff', (-.62, 1.9, 0), .56, 'risa', rot=.1)]
# ------------------------------------------------------------ 3: ideas alrededor de Pipe
A = ESC['s3']; IC = []; 
def icono(x, y, d, t0): g = nodo('icono', HUD); en_pantalla(g, x, y, d); lamina('halo_i', 1.9, 1.9, g, halo('halo_i', '#dffff6', .85, 2.2), (0, .8, 0)); h = nodo('ico', g); IC.append((g, h, t0, (x, y, d))); return h
h = icono(.150, .485, 7.4, E['mascotas']); squishy('i_mas', h, '#19d6c6', '#d8fffa', (0, 0, -.42), .46, interr=True); [esfera('orejita', .13, h, Z._m['sq_#19d6c6'], (q * .24, .0, .08), (1, .8, 1.3), 16) for q in (-1, 1)]
h = icono(.185, .290, 7.4, E['habilidades']); extru('rayo_i', [(-.10, .56), (.26, .56), (.08, .12), (.34, .12), (-.20, -.60), (-.04, -.10), (-.32, -.10)], .20, .04, mat('i_rayo', '#ffd21f', .2, met=.2, coat=1, emi=.55), h); 
h = icono(.385, .180, 7.4, E['poderes']); esfera('orbe', .27, h, filo(mat('orbe', '#7a3cff', .08, coat=1, emi=.0), '#d9b8ff', 3.2), ns=32); esfera('orbe2', .13, h, luzmat('orbe2', '#f4e6ff', 5), (0, -.17, 0), ns=16); AN_ = [nodo('anillo', h) for _ in range(2)]; [tubo('anillo', [(.45 * C(2 * PI * i / 48), .45 * S(2 * PI * i / 48), 0) for i in range(49)], .022, q, luzmat('an%d' % j, ('#4fe8ff', '#ff7bf0')[j], 4), 8) for j, q in enumerate(AN_)]
h = icono(.620, .180, 7.6, E['mapas']); isla('mini', h, (0, 0, .02), .46, 5, 1); tubo('asta', [(.10, -.12, .1), (.10, -.12, .68)], .018, h, ORO(), 8); extru('bandera', [(0, 0), (.34, -.11), (0, -.24)], .03, .006, mat('bandera', '#ff3b52', .4, coat=.5, emi=.25), h, (.11, -.12, .68))
h = icono(.808, .300, 7.4, E['mejoras']); extru('escudo', [(0, .44), (.20, .36), (.40, .34), (.40, .02), (.30, -.22), (0, -.44), (-.30, -.22), (-.40, .02), (-.40, .34), (-.20, .36)], .14, .045, mat('escudo', '#1f86ff', .18, coat=1, met=.2), h); extru('flecha', [(0, .29), (.23, .02), (.10, .02), (.10, -.24), (-.10, -.24), (-.10, .02), (-.23, .02)], .12, .02, mat('i_flecha', '#e8fff2', .2, coat=1, emi=.7), h, (0, -.10, 0))
h = icono(.872, .455, 7.4, E['mecanicas']); G1 = engrane('eng1', h, .33, OROB(), 9, (-.08, 0, .06)); G2 = engrane('eng2', h, .23, mat('i_plata', '#8fe9ff', .22, met=.8, coat=.5, emi=.06), 8, (.32, -.03, -.26))
T3 = Texto('t3', [('¡TU IDEA', 'oro', 1.22), ('PUEDE LLEGAR', 'blanco', .86), ('AL JUEGO!', 'verde', 1.10)], HUD, alto=.36)
GL = nodo('globo', HUD); en_pantalla(GL, .195, .565, 6.4); GB = nodo('globo2', GL); rr = [(x * .50, z * .33) for x, z in superel(1, 4.5, 60)]; i0 = min(range(60), key=lambda i: math.hypot(rr[i][0] + .16, rr[i][1] + .33)); rr[i0] = (-.24, -.55); extru('globo', rr, .13, .035, mat('globo', '#ffffff', .25, coat=.8, emi=.42), GB); [esfera('punto', .062, GB, mat('punto', '#13b96a', .3, emi=.5), (q * .21, -.11, 0), ns=16) for q in (-1, 0, 1)]
FL = nodo('fle', HUD); en_pantalla(FL, .5, .71, 5.6); FB = nodo('fle2', FL); PF = [(0, -.34), (.30, .0), (.13, .0), (.13, .34), (-.13, .34), (-.13, .0), (-.30, .0)]; extru('fl_a', PF, .10, .03, mat('fl', '#35ff8e', .2, coat=1, emi=.95), FB); extru('fl_b', [(x * 1.2, z * 1.17) for x, z in PF], .14, .02, mat('t_negro', '#050707'), FB, (0, .06, 0))
# ------------------------------------------------------------ 4: escenario VIP
A = ESC['s4']; V, F = [], []; n_ = 120
for j in range(2):
    for i in range(n_ + 1): a = PI * (1.12 * i / n_ - .06); r = 6.2 + .16 * S(i * 1.05); V.append((r * C(a) * 1.0, 1.4 + r * S(a) * .85, -.4 + j * 11))
obj('telon', malla('telon', V, [(i, i + 1, i + n_ + 2, i + n_ + 1) for i in range(n_)]), A, mat('telon', '#067a45', .62, coat=.1)); arco = [(3.0 * C(PI * i / 60), 0, 3.4 + 3.0 * S(PI * i / 60)) for i in range(61)]; AR = nodo('arco', A, (0, 4.0, 0)); arco = [(3.0, 0, .0)] + arco + [(-3.0, 0, .0)]; tubo('arco1', arco, .20, AR, ORO(), 14); tubo('arco2', [(x * .88, -.05, z * .985 - .0) for x, y, z in arco], .045, AR, luzmat('arco_n', '#3dff9c', 5), 8); BO = []
for i in range(3, 58, 2): x, y, z = arco[i + 1]; o = esfera('bombillo', .085, AR, luzmat('bomb%d' % (i // 2 % 2), '#ffe7a0', 6), (x, -.20, z), ns=12)
for i in range(8): 
    for q in (-1, 1): esfera('bombillo', .085, AR, Z._m['bomb%d' % (i % 2)], (q * 3.0, -.20, .3 + i * .42), ns=12)
for i, (r, h_) in enumerate(((2.35, .16), (1.95, .32))): loft('grada%d' % i, [(0, r, r), (h_, r, r)], A, mat('grada', '#0a6a42', .16, coat=1), (0, 3.2, 0), e=2, nseg=80, tapa=.03); tubo('grada_o', [(r * C(2 * PI * k / 80), 3.2 + r * S(2 * PI * k / 80), h_) for k in range(81)], .045, A, ORO(), 8)
HZ = []
for i, x in enumerate((-4.2, -2.4, 2.4, 4.2)): g = nodo('haz', A, (x, 4.6, 9.2)); loft('haz', [(-11, 1.7, 1.7), (0, .10, .10)], g, haz('haz%d' % (i % 2), ('#4dffa8', '#ffd76a')[i % 2], .55), e=2, nseg=40, tapa=0); HZ.append((g, x))
CA = nodo('carta', HUD); en_pantalla(CA, .655, .455, 6.6); CR_ = nodo('carta_g', CA); cw, ch_ = 1.62, 1.02; rc = lambda a, b, r=.12: [(sx_ * (a / 2 - r) + r * C(w0 + k * PI / 16), sz_ * (b / 2 - r) + r * S(w0 + k * PI / 16)) for sx_, sz_, w0 in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 1.5 * PI)) for k in range(9)]
extru('carta_o', rc(cw, ch_), .05, .022, mat('oro_c', '#ffc12b', .16, met=.9, coat=1, emi=.10), CR_); [extru('carta_v', rc(cw - .16, ch_ - .16, .08), .02, .004, mat('carta_v', '#04552f', .14, coat=1, met=.35), CR_, (0, q * .045, 0)) for q in (-1, 1)]; tubo('carta_n', [(x, 0, z) for x, z in rc(cw + .07, ch_ + .07, .14)] + [(cw / 2 + .035, 0, ch_ / 2 - .105)], .014, CR_, luzmat('carta_n', '#fff0a8', 9), 8); tubo('carta_f', [(x, -.062, z) for x, z in rc(cw - .27, ch_ - .27, .05)] + [(cw / 2 - .135, -.062, ch_ / 2 - .185)], .008, CR_, ORO(), 6)
letras('vip_t', 'VIP', .40, mat('vip_t', '#ffc62e', .15, met=.6, coat=1, emi=.42), CR_, (0, -.085, -.20), .035, .014, esp=1.08); extru('vip_c', [(x * .17, z * .15) for x, z in PC], .05, .012, mat('vip_t', ''), CR_, (0, -.085, .32)); letras('vip_s', 'SQUISHY HEIST', .085, mat('vip_s', '#ffffff', .3, emi=.8), CR_, (0, -.07, -.35), .006, 0, esp=1.08)
x_ = nodo('atras', CR_); x_.rotation_euler = (0, 0, PI); extru('vip_c2', [(x * .36, z * .32) for x, z in PC], .05, .014, Z._m['vip_t'], x_, (0, -.085, .02)); HC = lamina('halo_c', 3.6, 3.6, CA, halo('halo_c', '#ffd75a', .9, 1.8), (0, .5, 0)); T4b = Texto('t4b', [('HASTA EL 31', 'blanco', 1), ('DE DICIEMBRE', 'verde', 1)], HUD, alto=.215, inter=1.34); T4 = Texto('t4', [('¡VIP GRATIS!', 'oro', 1)], HUD, alto=.46)
MO = [(moneda('mon', A, rg.uniform(.13, .24)), rg.uniform(-2.6, 2.6), rg.uniform(.6, 3.2), rg.uniform(0, 1), rg.uniform(1.1, 1.9), rg.uniform(0, 6)) for _ in range(22)]
# ------------------------------------------------------------ 5: logo oficial en relieve
A = ESC['s5']; LG = nodo('logo', HUD); en_pantalla(LG, .5, .235, 7.4); LH = nodo('logo2', LG); bo = np.load(W.TX + 'logo_borde.npy'); LWp, LHp = 2355, 1431; lw = ancho_en(7.4) * .90; e_ = lw / LWp; pts = [((x - LWp / 2) * e_, (LHp / 2 - y) * e_) for x, y in bo]; extru('logo_b', pts, .20, .03, mat('logo_b', '#08090c', .22, coat=1), LH, (0, .15, 0)); extru('logo_o', [(x * 1.0, z * 1.0) for x, z in pts], .10, .055, OROB(), LH, (0, .24, 0)); lm, N, L = nodos('logo_t'); pb = N['Principled BSDF']; li = N.new('ShaderNodeTexImage'); li.image = bpy.data.images.load(W.TX + 'logo.png'); pb.inputs['Base Color'].default_value = (.01, .01, .01, 1); L.new(li.outputs[0], pb.inputs['Emission Color']); L.new(li.outputs[1], pb.inputs['Alpha']); pb.inputs['Emission Strength'].default_value = .97; pb.inputs['Roughness'].default_value = .4; pb.inputs['Specular IOR Level'].default_value = 0; lamina('logo_f', LWp * e_, LHp * e_, LH, lm, (0, .012, 0)); HL = lamina('halo_l', 6.4, 5.0, LG, halo('halo_l', '#fff0a0', .7, 1.7), (0, .9, 0))
ES_ = [tubo('estela', [((1.72 + .10 * j) * C(a) * 1.0, 1.1 + .5 * S(a), .95 * S(a) * (1 if j else -1) + .05) for a in np.linspace(.3 + j * 2.6, 4.4 + j * 2.6, 40)], [.004 + .03 * S(PI * i / 39) ** .7 for i in range(40)], LH, luzmat('estela', '#ffd24a', 5), 8) for j in range(2)]
SQ5 = [squishy('rey', A, '#ffb414', '#fff2b0', (2.05, 1.5, 0), .80, 'pillo', True, rot=-.25), squishy('azul', A, '#1f8dff', '#c8f2ff', (-2.0, 1.7, 0), .70, 'risa', rot=.25), squishy('verde', A, '#3fe03c', '#dcffc0', (-3.1, 3.0, 0), .6, 'feliz', rot=.3), squishy('morado', A, '#a22cff', '#ecc8ff', (3.2, 3.2, 0), .62, 'bravo', rot=-.3)]
T5a = Texto('t5a', [('COMENTA', 'blanco', 1), ('TU IDEA', 'oro', 1.22)], HUD, alto=.40); T5b = Texto('t5b', [('CONSTRUYAMOS', 'blanco', .80), ('SQUISHY HEIST', 'oro', 1), ('JUNTOS', 'verde', .92)], HUD, alto=.34)
CO5 = [(moneda('mon5', A, rg.uniform(.10, .18)), rg.uniform(-2.8, 2.8), rg.uniform(.6, 3.6), rg.uniform(0, 1), rg.uniform(.9, 1.6), rg.uniform(0, 6)) for _ in range(12)]
TXT = [(T1, .5, .150, 6.4, .86), (T2, .5, .105, 6.4, .88), (T3, .5, .130, 6.4, .80), (T4, .5, .215, 6.4, .91), (T4b, .262, .535, 6.4, .455), (T5a, .5, .16, 6.4, .80), (T5b, .5, .125, 6.4, .84)]
for T, x, y, d, an in TXT: en_pantalla(T.n, x, y, d); k = an * ancho_en(d) / T.ancho; T.n.scale = (k,) * 3
def fija():
    dg = bpy.context.evaluated_depsgraph_get(); H = {}
    for o in list(bpy.data.objects):
        if o.type in ('CURVE', 'FONT') or (o.type == 'MESH' and o.modifiers):
            k = o.data.name if o.type != 'MESH' else o.name
            if k not in H: H[k] = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
            if o.type == 'MESH': o.modifiers.clear(); o.data = H[k]
            else:
                n = bpy.data.objects.new(o.name + '_m', H[k]); s.collection.objects.link(n); n.parent = o; o['malla'] = 1
    for o in list(bpy.data.objects):
        if o.get('malla'): e = bpy.data.objects.new(o.name + '_e', None); s.collection.objects.link(e); e.parent = o.parent; e.matrix_parent_inverse = o.matrix_parent_inverse; e.location = o.location; e.rotation_euler = o.rotation_euler; e.scale = o.scale; CAM[o.name] = e; [setattr(c, 'parent', e) for c in list(o.children)]; bpy.data.objects.remove(o)
CAM = {}; bpy.context.view_layer.update(); n1, n2 = G1.name, G2.name; fija(); G1, G2 = CAM[n1], CAM[n2]
def sub(o): L = []; [L.extend([c] + sub(c)) for c in o.children]; return L
GR = {k: sub(v) for k, v in ESC.items()}; GR['s1'] += sub(T1.n); GR['s2'] += sub(T2.n); GR['s3'] += [q for g in IC for q in sub(g[0])] + sub(T3.n) + sub(GL) + sub(FL); GR['s4'] += sub(CA) + sub(T4.n) + sub(T4b.n); GR['s5'] += sub(LG) + sub(T5a.n) + sub(T5b.n)
VIS = {}
def ver(L, si): [setattr(o, 'hide_render', not si) for o in L if o.hide_render == si]
# ------------------------------------------------------------ animación (función pura del tiempo)
for m_ in Z._m.values():   # las lucecitas se ven y se reflejan, pero no se calculan como lámparas (mucho más rápido, sin ruido)
    try: m_.cycles.emission_sampling = 'NONE'
    except Exception: pass
for o in bpy.data.objects:
    if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('halo', 'haz', 'destello', 'sombra')): o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
    elif o.type == 'MESH' and o.name.startswith('part'): o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
wt.nodes['Background']; w.cycles.sampling_method = 'NONE'
CORT = [0, E['s2'], E['s3'], E['s4'], E['s5'], 99]; PJ = json.load(open(PI_ + 'pipe.json')) if os.path.exists(PI_ + 'pipe.json') else None
def poncam(D_, az, el, x=0, z=.194, rol=0, y=0):
    m = Vector((x, y, z * D_)); p = m + Vector((D_ * S(az) * C(el), -D_ * C(az) * C(el), D_ * S(el))); p += Vector((.02 * S(T_ * 1.7), 0, .02 * S(T_ * 2.1 + 1))); cam.location = p; q = (m - p).to_track_quat('-Z', 'Y').to_euler(); q.rotate_axis('Z', rol); cam.rotation_euler = q
def estado(t, f):
    global T_; T_ = t; e = next(i for i in range(5) if t < CORT[i + 1]); k = ('s1', 's2', 's3', 's4', 's5')[e]; u = t - CORT[e]
    for i in range(5): ver(GR['s%d' % (i + 1)], i == e)
    ver([*ISL, HAL], e != 3); px, py, pz, ph = 0, 0, 0, 1.0
    for o, z, i in zip(ISL, ISZ, range(9)): o.location.z = z + .22 * S(t * .7 + i * 1.7)
    for o, x, y, z, v, q in PA: o.location = (x + .3 * S(t * .6 + q), y, (z + v * t) % 7.5); r = .010 + .018 * (.5 + .5 * S(t * 2.5 + q * 3)); o.scale = (r,) * 3
    if e == 0:
        ap = ss(.10, .55, t); cielo(CS1, .10 + 1.0 * ap); LK.data.energy = 620 * ss(.45, .95, t); LF.data.energy = 130 * ap; LV.data.energy = 900 * ap; LO.data.energy = 850 * ap; LA.data.energy = 90 * ap; sol.energy = 1.3 * ap; fuerza('neon_v', .05 + 3.0 * ss(.12, .30, t)); fuerza('neon_o', .05 + 2.6 * ss(.22, .42, t)); fuerza('neon_t', .05 + 2.6 * ss(.3, .5, t)); fuerza('raya', .02 + .6 * ap); nivel('halo_f', .75 * ap)
        for j, o in enumerate(RA): q = (t - .06 - j * .10) / .62; o.hide_render = not 0 < q < 1; o.location = (lerp(-7, 13, q), -2.2 + j * 1.6, 1.4 + j * .95 + .5 * S(q * 3)); o.rotation_euler = (0, .12 * (j - 1), .1 * j)
        # entra corriendo desde la derecha del fondo y salta a cámara
        c = E['cae']; P = [(.16, (5.4, 7.0)), (.44, (3.0, 5.6)), (.68, (1.2, 4.0)), (c, (0, 0))]
        if t < P[0][0]: px, py, pz = 5.4, 7, 0; ver([SOM], False)
        elif t < c:
            for (a, A_), (b, B_) in zip(P, P[1:]):
                if a <= t < b: q = (t - a) / (b - a); px, py = lerp(A_[0], B_[0], q), lerp(A_[1], B_[1], q); pz = 4 * q * (1 - q) * (.55 if b < c else 1.35)
        g = t - c; ver([ONDA], 0 <= g < .55); r = .5 + 5.2 * eo(max(0, g) / .55); ONDA.scale = (r, r, max(.1, 1 - g * 1.6) * 1.4); fuerza('onda', max(0, 9 * (1 - g / .55)))
        z = eo((t - .72) / .42); D_ = lerp(11.5, 8.2, z) + .35 * math.exp(-max(0, g) * 6) * S(max(0, g) * 22) * (g > 0) - .16 * max(0, u - 1.2); poncam(D_, .10 * S(t * .8) + .06, .06, rol=.012 * S(t * 2)); T1.anima(t, E['ayuden'] - .05, E['s2'] - .02, paso=.10)
    elif e == 1:
        cielo(CS2, 1.0); LK.data.energy = 560; LF.data.energy = 200; LV.data.energy = 700; LO.data.energy = 650; LA.data.energy = 120; sol.energy = 2.4; fuerza('neon_v', 2.6); fuerza('neon_o', 2.2); fuerza('neon_t', 2.4); fuerza('raya', .5); nivel('halo_f', .7)
        ab = brinca(t, E['portal'] - .1, .55, .10); PO.scale = (ab, ab, ab); i = max([j for j in range(len(CLIPS)) if t >= CT[j]] or [-1]); REM.rotation_euler = (0, -t * 2.2, 0); des = 0
        ver([PAN], i >= 0); ver([RD], i < 0)
        if i >= 0: n = int((CLIPS[i][0] + (t - CT[i])) * 30) + 1; jim.image = foto(f'{JU}{n:05d}.jpg', 'juego'); des = max(0, 1 - (t - CT[i]) / .24) * 1.7
        else: des = max(0, 1 - (t - E['portal'] + .1) / .4) * 1.2 if t > E['portal'] - .1 else 0
        if i + 1 < len(CLIPS) and CT[i + 1] - t < .10: des = max(des, 1.7 * (1 - (CT[i + 1] - t) / .10))
        nivel('destello', des); em2.inputs[1].default_value = 1.0
        z = ss(E['roblox'] - .3, E['finh2'] + .3, t); D_ = lerp(9.4, 10.2, ss(0, 1.2, u)) - 1.0 * z; az = lerp(-.17, .15, ss(0, E['s3'] - E['s2'], u)); poncam(D_, az, .055, z=lerp(.205, .215, z)); q = ss(E['portal'] - .15, E['portal'] + .45, t); px, py = lerp(0, 1.0, q), lerp(0, -.35, q); ph = lerp(1, .82, q); T2.anima(t, E['roblox'] + .05, E['s3'] - .02, paso=.11)
        for o, j in zip(SQ2, range(2)): b = brinca(t, E['portal'] + .5 + .15 * j, .5); y = 1 + .07 * S(t * 7 + j * 2); o.scale = (b / y ** .5, b / y ** .5, b * y); o.location.z = .28 * abs(S(t * 3.5 + j))
    elif e == 2:
        cielo(CS3, 1.0); LK.data.energy = 560; LF.data.energy = 260; LV.data.energy = 800; LO.data.energy = 520; LA.data.energy = 130; sol.energy = 2.0; fuerza('neon_v', 2.6); fuerza('neon_o', 2.2); fuerza('neon_t', 3); fuerza('raya', .7); nivel('halo_f', .8); id_ = E['idea']; sa = ss(id_ - .25, id_ + .15, t); ph = .94; px = .55 * ss(id_ + .45, id_ + .8, t); ver([ISL[0], ISL[1], ISL[2], ISL[6]], False)
        poncam(lerp(10.4, 9.6, ss(0, 7, u)) - .5 * sa, .13 * S(u * .62 - .5), .06); 
        for j, (g, h, t0, (x, y, d)) in enumerate(IC): b = brinca(t, t0 - .08, .46, .20) * (1 - sa); act = math.exp(-max(0, t - t0) * 1.6); h.scale = (max(.001, b * (.98 + .16 * act)),) * 3; h.rotation_euler = (.10 * S(t * 1.7 + j), 0, .45 * S(t * 1.25 + j * 1.3) + 5.5 * math.exp(-max(0, t - t0) * 5)); en_pantalla(g, lerp(x, .5, sa), lerp(y, .30, sa) + .008 * S(t * 2.1 + j * 1.9), d); ver(sub(g), b > .01)
        G1.rotation_euler = (PI / 2, t * 1.5, 0); G2.rotation_euler = (PI / 2, -t * 1.5 * 9 / 8 + .2, 0); AN_[0].rotation_euler = (.9 + t * 1.6, .3, 0); AN_[1].rotation_euler = (-.8, .5 + t * 1.9, 0); T3.anima(t, id_, E['s4'] - .02, paso=.13); b = brinca(t, id_ + .75, .45, .2); GB.scale = (b,) * 3; GB.rotation_euler = (0, .07 * S(t * 5), .18 * S(t * 1.8)); ver(sub(GL), b > .01); b = brinca(t, id_ + 1.05, .4, .2); FB.scale = (b,) * 3; FB.location = (0, 0, -.10 * abs(S(t * 5.2))); ver(sub(FL), b > .01); FL.location.y = (.5 - .795) * 2 * 5.6 * TV; FL.location.x = (.195 - .5) * ancho_en(5.6)
    elif e == 3:
        so_ = E['sorpresa']; k0 = ss(so_ - .25, so_ + .15, t); cielo(CS4, .9); LK.data.energy = lerp(300, 620, k0); LF.data.energy = 130; LV.data.energy = lerp(500, 1000, k0); LO.data.energy = lerp(350, 1300, k0); LA.data.energy = lerp(80, 260, k0); sol.energy = .5; fuerza('neon_v', 3); fuerza('neon_o', 3); fuerza('neon_t', 2); fuerza('raya', .5); al = int(t * 7.6) % 2; fuerza('bomb0', 2 + 6 * al * k0 + 1); fuerza('bomb1', 2 + 6 * (1 - al) * k0 + 1); fuerza('arco_n', 1 + 4.5 * k0); [nivel('haz%d' % j, .10 + .52 * k0) for j in (0, 1)]
        for j, (g, x) in enumerate(HZ): g.rotation_euler = (.10 + .05 * S(t * 1.1 + j), .20 * S(t * 1.25 + j * 1.5) + x * .055, 0)
        poncam(lerp(10.6, 9.3, eo(u / 1.4)) - .06 * u, lerp(-.16, .12, ss(0, 11, u)), .06, z=.20); q = ss(so_ - .35, so_ + .15, t); px, py, ph = lerp(0, 1.10, q), 0, lerp(1, .82, q)
        b = brinca(t, so_ - .06, .6, .14); v = max(0, t - so_); gi = 12.57 * math.exp(-v * 2.2) + .42 * S(v * 1.15); fl = .25 * math.exp(-((t - E['vip']) / .22) ** 2); CR_.scale = (b * (1 + fl),) * 3; CR_.rotation_euler = (.06 * S(t * 1.6), .05 * S(t * 1.3), gi); en_pantalla(CA, lerp(.36, .335, 0), .385 + .008 * S(t * 1.9), 6.6); ver(sub(CA), b > .01); nivel('halo_c', (.55 + .12 * S(t * 3)) * min(1, b) + 2.2 * math.exp(-((t - so_ - .05) / .16) ** 2) + 1.8 * fl / .25)
        T4b.anima(t, E['hasta'], E['s5'] - .02, paso=.13); T4.anima(t, E['vip'] - .04, E['s5'] - .02, paso=.14, desde=3.2); ll = max(0, t - so_)
        for o, x, y, f0, v, q in MO: z = 8.6 - ((ll * v * 1.9 + f0 * 9) % 9); o.location = (x, y, z); o.rotation_euler = (t * 2.4 + q, .4, t * 3.1 + q); ver(sub(o), ll > 0 and z < 8.6 - 9 * f0 + ll * 40 and (ll * v * 1.9 + f0 * 9 > 9 or f0 * 9 < ll * v * 1.9 + .01 or ll > .35))
    else:
        cielo(CS5, 1.0); LK.data.energy = 600; LF.data.energy = 220; LV.data.energy = 900; LO.data.energy = 950; LA.data.energy = 150; sol.energy = 2.2; fuerza('neon_v', 2.8); fuerza('neon_o', 2.8); fuerza('neon_t', 2.2); fuerza('raya', .6); nivel('halo_f', .8); n0 = E['nos'] - .10; k0 = ss(n0, n0 + .3, t)
        ph = .95 - .08 * k0; ver([ISL[2], ISL[6]], False); poncam(lerp(10.2, 9.1, eo(u / 1.3)) - .05 * u + .45 * k0, .10 * S(u * .55), .055, z=.194 + .006 * k0); T5a.anima(t, E['deja'] + .1, E['talvez'] - .12, paso=.13); T5b.anima(t, E['talvez'], n0 - .06, paso=.13); b = brinca(t, n0, .55, .12); v = max(0, t - n0); LH.scale = (b,) * 3; LH.rotation_euler = (.05 * S(t * 1.4) + .5 * math.exp(-v * 5), 0, .20 * S(v * 1.5) + 1.4 * math.exp(-v * 4.5)); ver(sub(LG), b > .01); nivel('halo_l', .5 * min(1, b) + 2.0 * math.exp(-((t - n0 - .12) / .15) ** 2) + 1.4 * math.exp(-((t - 44.25) / .22) ** 2))
        for o, j in zip(ES_, (0, 1)): o.rotation_euler = (0, .10 * S(t * 1.6 + j * 2), 0)
        for o, j in zip(SQ5, range(4)): b = brinca(t, E['s5'] + .15 + .12 * j, .5); y = 1 + .08 * S(t * 6.8 + j * 1.6); o.scale = (b / y ** .5, b / y ** .5, b * y); o.location.z = (.30 + .25 * k0) * abs(S(t * 3.4 + j * .8))
        for o, x, y, f0, v, q in CO5: o.location = (x, y, 7.5 - ((max(0, t - n0) * v * 1.7 + f0 * 8) % 8)); o.rotation_euler = (t * 2.2 + q, .4, t * 2.9 + q); ver(sub(o), t > n0 + .1)
    for T, x, y, d, an in TXT: T.n.rotation_euler = (-PI / 2 + .05 * S(t * 1.5), 0, .11 * S(t * 1.25 + y * 9)); 
    # Pipe
    if PJ: pz += PJ[min(f, len(PJ) - 1)].get('y', 0) * UP * ph
    PN.location = (px, py, pz); PN.scale = (ph,) * 3; bpy.context.view_layer.update(); q = cam.matrix_world.to_3x3(); PN.rotation_euler = (q @ Matrix.Rotation(-PI / 2, 3, 'X')).to_euler(); g = f'{PI_}m/{f:05d}.png'; g = g if os.path.exists(g) else D + '../tx/pipe_prueba.png'; pim.image = foto(g, 'pipe'); SOM.location = (px, py + .05, .012); k = 1 / (1 + pz * .8); SOM.scale = (ph * k,) * 3
    if e or t >= .16: ver([SOM], True)
    bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; a = wv(s, cam, Vector((px, py, pz))); b = wv(s, cam, Vector((px, py, pz)) + cam.matrix_world.to_3x3().col[1] * ph); return dict(x=a.x, y=1 - a.y, k=(b.y - a.y) * UP, e=e)
def foto(p, n, _c={}):
    v = _c.get(n)
    if v and v[0] == p: return v[1]
    i = bpy.data.images.load(p)
    if v: bpy.data.images.remove(v[1])
    _c[n] = (p, i); return i
# ------------------------------------------------------------ render
r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.samples = SP; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 1; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_adaptive_sampling = False; c.use_light_tree = False; c.caustics_reflective = False; r.resolution_x = AN; r.resolution_y = AN * 16 // 9; r.use_persistent_data = True; s.view_settings.view_transform = 'Khronos PBR Neutral'; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 20
if __name__ == '__main__':
    if QUE[0] == 't': FR = [int(round(float(x) * FPS)) for x in QUE[2:].split(',')]
    else: a, p = (QUE[2:] + '/1').split('/')[:2]; a, b = map(int, a.split('-')); FR = list(range(a, b, int(p)))
    for f in FR[PAR[0]::PAR[1]]:
        g = f'{O}{f:05d}.png'
        if os.path.exists(g) and QUE[0] != 't': continue
        t0 = time.time(); d = estado(f / FPS, f); r.filepath = g + '.tmp.png'; bpy.ops.render.render(write_still=True); json.dump(d, open(f'{O}{f:05d}.json', 'w')); os.replace(g + '.tmp.png', g); print('cuadro', f, round(time.time() - t0, 1), 's', flush=True)
