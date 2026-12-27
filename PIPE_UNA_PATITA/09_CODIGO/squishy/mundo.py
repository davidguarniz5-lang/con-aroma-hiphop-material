"""El mundo 3D de Squishy Heist para el tráiler: islas flotantes de bloques, tarima brillante, portal, íconos, tarjeta VIP, logo oficial en relieve, squishies y monedas.
Pipe NO se modela: entra como su dibujo 2D original sobre una lámina (para que se refleje y dé sombra) y luego se compone nítido en el montaje."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import piezas as Z
from piezas import *
TX = ''
def nodos(n):
    m = Z._m[n] = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; return m, t.nodes, t.links
def luzmat(n, col, f=3.0):
    if n in Z._m: return Z._m[n]
    m, N, L = nodos(n); N.remove(N['Principled BSDF']); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col); e.inputs[1].default_value = f; L.new(e.outputs[0], N['Material Output'].inputs[0]); m['e'] = 1; return m
def fuerza(n, f): [setattr(q.inputs[1], 'default_value', f) for q in Z._m[n].node_tree.nodes if q.type == 'EMISSION']
def haz(n, col, f=.5):
    """luz volumétrica de mentira: transparente + emisión que se apaga hacia la punta y los bordes"""
    if n in Z._m: return Z._m[n]
    m, N, L = nodos(n); N.remove(N['Principled BSDF']); a = N.new('ShaderNodeAddShader'); t = N.new('ShaderNodeBsdfTransparent'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col); w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; i = N.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1; L.new(w.outputs[1], i.inputs[1]); p = N.new('ShaderNodeMath'); p.operation = 'POWER'; L.new(i.outputs[0], p.inputs[0]); p.inputs[1].default_value = 2.2
    c = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'], s.inputs[0]); q = N.new('ShaderNodeMath'); q.operation = 'POWER'; L.new(s.outputs[2], q.inputs[0]); q.inputs[1].default_value = 1.6; u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; L.new(p.outputs[0], u.inputs[0]); L.new(q.outputs[0], u.inputs[1]); v = N.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; v.name = 'f'; v.inputs[1].default_value = f; L.new(u.outputs[0], v.inputs[0]); L.new(v.outputs[0], e.inputs[1]); L.new(t.outputs[0], a.inputs[0]); L.new(e.outputs[0], a.inputs[1]); L.new(a.outputs[0], N['Material Output'].inputs[0]); return m
def halo(n, col, f=1.0, pot=2.0):
    """resplandor redondo (lámina con degradado)"""
    if n in Z._m: return Z._m[n]
    m, N, L = nodos(n); N.remove(N['Principled BSDF']); c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs[1].default_value = (-1, -1, 0); mp.inputs[3].default_value = (2, 2, 0); g = N.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; L.new(c.outputs['UV'], mp.inputs[0]); L.new(mp.outputs[0], g.inputs[0]); p = N.new('ShaderNodeMath'); p.operation = 'POWER'; L.new(g.outputs[1], p.inputs[0]); p.inputs[1].default_value = pot; v = N.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; v.name = 'f'; v.inputs[1].default_value = f; L.new(p.outputs[0], v.inputs[0]); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col); L.new(v.outputs[0], e.inputs[1]); t = N.new('ShaderNodeBsdfTransparent'); a = N.new('ShaderNodeAddShader'); L.new(t.outputs[0], a.inputs[0]); L.new(e.outputs[0], a.inputs[1]); L.new(a.outputs[0], N['Material Output'].inputs[0]); return m
def nivel(n, f): Z._m[n].node_tree.nodes['f'].inputs[1].default_value = f
def filo(m, col, f=1.4, b=.55):
    """borde que brilla (como los squishies del arte oficial)"""
    t = m.node_tree; N = t.nodes; L = t.links; b_ = N['Principled BSDF']; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = b; p = N.new('ShaderNodeMath'); p.operation = 'POWER'; L.new(w.outputs[1], p.inputs[0]); p.inputs[1].default_value = 3; v = N.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; v.inputs[1].default_value = f; L.new(p.outputs[0], v.inputs[0]); b_.inputs['Emission Color'].default_value = lin(col); L.new(v.outputs[0], b_.inputs['Emission Strength']); return m
ORO = lambda: mat('oro', '#ffc02e', .20, met=1, coat=.4); OROB = lambda: mat('oro_b', '#ffb81f', .28, met=.55, coat=.6, emi=.10)
# ------------------------------------------------------------------ formas
def extru(n, pts, prof, bis, m, p=None, loc=(0, 0, 0), rot=(0, 0, 0), huecos=(), res=3):
    """figura plana (x,z) con grosor hacia ±y y bisel"""
    c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = prof / 2; c.bevel_depth = bis; c.bevel_resolution = res
    for P in (pts, *huecos): s = c.splines.new('POLY'); s.points.add(len(P) - 1); s.points.foreach_set('co', [v for x, z in P for v in (x, z, 0, 1)]); s.use_cyclic_u = True
    o = obj(n, c, p, None, loc, (rot[0] + PI / 2, rot[1], rot[2])); c.materials.append(m); return o
FUENTE = None
def letras(n, txt, alto, m, p=None, loc=(0, 0, 0), prof=.12, bis=.022, off=0, esp=1.0, res=3):
    global FUENTE
    if FUENTE is None or FUENTE.name not in bpy.data.fonts: FUENTE = bpy.data.fonts.load(TX + 'lilita.ttf')
    c = bpy.data.curves.new(n, 'FONT'); c.body = txt; c.font = FUENTE; c.size = alto / .70; c.align_x = 'CENTER'; c.align_y = 'BOTTOM_BASELINE'; c.extrude = prof; c.bevel_depth = bis; c.bevel_resolution = res; c.offset = off - bis * .75; c.space_character = esp; o = obj(n, c, p, None, loc, (PI / 2, 0, 0)); c.materials.append(m); return o
class Texto:
    """texto 3D al estilo del logo: cara brillante, bisel y bloque negro detrás. Cada palabra entra con golpe propio"""
    def __init__(k, n, filas, p, col='oro', alto=.5, inter=1.42):
        k.n = nodo(n, p); k.pal = []; blanco = mat('t_blanco', '#ffffff', .30, coat=.4, emi=.80); oro = mat('t_oro', '#ffc400', .24, coat=.7, emi=.62); verde = mat('t_verde', '#2df07e', .22, coat=.8, emi=.42); negro = mat('t_negro', '#050707', .28, coat=.6); M = dict(oro=oro, blanco=blanco, verde=verde); y = 0; k.ancho = 0
        for nf, f in enumerate(filas):
            txt, cf, esc = (f + (col, 1))[:3] if isinstance(f, tuple) and len(f) < 3 else f if isinstance(f, tuple) else (f, col, 1); a = alto * esc; tm = letras('m', txt, a, blanco, prof=a * .13, bis=a * .03, esp=1.05); bpy.context.view_layer.update(); W = tm.dimensions.x; bpy.data.objects.remove(tm); ps = txt.split(' '); ws = []
            for q in ps: tm = letras('m', q, a, blanco, prof=a * .13, bis=a * .03, esp=1.05); bpy.context.view_layer.update(); ws.append(tm.dimensions.x); bpy.data.objects.remove(tm)
            g = (W - sum(ws)) / max(1, len(ps) - 1) if len(ps) > 1 else 0; g = max(g, a * .30); W = sum(ws) + g * (len(ps) - 1); x = -W / 2; k.ancho = max(k.ancho, W)
            for q, w in zip(ps, ws):
                h = nodo(n + '_' + q, k.n, (x + w / 2, 0, y)); letras('c_' + q, q, a, M[cf], h, (0, 0, 0), a * .13, a * .03, esp=1.05); letras('f_' + q, q, a, negro, h, (0, a * .17, 0), a * .20, a * .03, a * .115, esp=1.05, res=1); k.pal.append(h); x += w + g
            sig = filas[nf + 1] if nf + 1 < len(filas) else None; y -= (alto * (sig[2] if sig and len(sig) > 2 else 1)) * 1.0 + alto * (inter - 1)
    def anima(k, t, t0, fin=1e9, paso=.09, dur=.34, desde=2.6):
        """golpe de impacto: cada palabra cae grande desde la cámara, se pasa un poquito y queda"""
        ver = t0 - .01 <= t < fin; k.n.hide_render = True
        for i, h in enumerate(k.pal):
            u = (t - t0 - i * paso) / dur; v = ver and u > 0; s = 1 if u >= 1.6 else (desde + (1 - desde) * (1 - (1 - min(1, u)) ** 3) if u < 1 else 1 - .07 * S((u - 1) / .6 * PI)); q = (fin - t) / .16; s = max(.001, s * min(1, max(0, q))); h.scale = (s, s, s); h.rotation_euler = (0, 0, (1 - min(1, max(0, u))) * (.5 if i % 2 else -.5)); [setattr(c, 'hide_render', not v) for g in h.children for c in (g, *g.children) if c.hide_render == v]
def corona(n, p, r=.5, h=.42, loc=(0, 0, 0), puntas=5, m=None):
    g = nodo(n, p, loc); m = m or ORO(); V, F = [], []; ns = puntas * 12
    for i in range(ns):
        a = 2 * PI * i / ns; f = (i % 12) / 12; pic = abs(f - .5) * 2; alto = h * (.42 + .58 * (1 - pic) ** 1.15); ex = 1 + .16 * (alto / h)
        V += [(r * C(a), r * S(a), 0), (r * ex * C(a), r * ex * S(a), alto)]
    F = [(2 * i, 2 * ((i + 1) % ns), 2 * ((i + 1) % ns) + 1, 2 * i + 1) for i in range(ns)]; o = obj(n, malla(n, V, F), g, m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = r * .11; tubo(n + 'b', [(r * 1.03 * C(2 * PI * i / 40), r * 1.03 * S(2 * PI * i / 40), h * .08) for i in range(41)], h * .10, g, m, 10)
    for i in range(puntas): a = 2 * PI * (i + .5) / puntas; esfera(n + 'p', h * .135, g, m, (r * 1.16 * C(a), r * 1.16 * S(a), h * 1.04), ns=14)
    return g
PC = [(-1, -.62), (1, -.62), (1.12, .42), (.52, .0), (0, .78), (-.52, .0), (-1.12, .42)]
def moneda(n, p, r=.32, loc=(0, 0, 0)):
    g = nodo(n, p, loc); ci = [(r * C(2 * PI * i / 32), r * S(2 * PI * i / 32)) for i in range(32)]; ch = [(x * .80, y * .80) for x, y in ci]
    if 'mon_a' not in bpy.data.curves: extru('mon_a', ci, r * .24, r * .06, ORO(), g, huecos=[ch]); extru('mon_b', ch, r * .16, 0, mat('oro_o', '#e09a12', .3, met=.9), g); extru('mon_c', [(x * r * .44, (y - .02) * r * .44) for x, y in PC], r * .26, r * .03, ORO(), g); g['c'] = 1; bpy.data.curves[-1]
    else: [obj('mon', bpy.data.curves[q], g, None, (0, 0, 0), (PI / 2, 0, 0)) for q in ('mon_a', 'mon_b', 'mon_c')]
    return g
def squishy(n, p, col, borde, loc, r=.8, cara='feliz', rey=False, interr=False, rot=0):
    """gelatina con cara, como las del arte del juego"""
    g = nodo(n, p, loc); g.rotation_euler = (0, 0, rot); m = Z._m.get('sq_' + col) or filo(mat('sq_' + col, col, .10, coat=1, sss=.35), borde, 1.6); V, F = [], []; ns, nh = 48, 24
    perf = lambda b: (r * (1.0 + .16 * max(0, (b - .62) / .38) ** 1.2) * S(PI * .5 * min(1, b * 1.06)) ** .82, r * 1.22 * (C(PI * .5 * b) ** .80 if b < 1 else 0))
    for j in range(nh + 1):
        x, z = perf(j / nh)
        for i in range(ns): a = 2 * PI * i / ns; V.append((x * C(a) * (1 + .02 * S(3 * a)), x * .86 * S(a), z))
    k = len(V); V += [(V[-ns + i][0] * .9, V[-ns + i][1] * .9, -.02) for i in range(ns)]; F = [(j * ns + i, (j + 1) * ns + i, (j + 1) * ns + (i + 1) % ns, j * ns + (i + 1) % ns) for j in range(nh + 1) for i in range(ns)]; obj(n, malla(n, V, F), g, m); ne = mat('sq_negro', '#0a0608', .25, coat=.6)
    def sup(x, z):   # punto de la superficie frontal
        b = np.linspace(0, 1, 200); q = np.array([perf(v) for v in b]); rr = np.interp(-z, -q[:, 1], q[:, 0]); return -.86 * math.sqrt(max(.0001, rr * rr - x * x))
    if interr: letras(n + '?', '?', r * .82, mat('sq_blanco', '#ffffff', .3, coat=.5, emi=.9), g, (0, sup(0, r * .55) - .02, r * .18), r * .05, r * .02); return g
    for s in (-1, 1):
        x, z = s * r * .34, r * .58; y = sup(x, z)
        if cara == 'risa': tubo(n + 'o', [(x - s * r * .14, sup(x - s * .1 * r, z + .1 * r) - .01, z + r * .11), (x + 0 * s, y - .025, z), (x - s * r * .14, sup(x, z - .1 * r) - .01, z - r * .09)][::1], r * .032, g, ne, 8)
        else:
            esfera(n + 'o', r * .13, g, ne, (x, y - .005, z), (.92, .35, 1.28), 20, (0, 0, s * .32)); esfera(n + 'l', r * .035, g, mat('sq_luz', '#ffffff', .3, emi=1.5), (x + r * .035, y - r * .06, z + r * .07), ns=10)
            if cara in ('pillo', 'bravo'): tubo(n + 'c', [(x - s * r * .19, sup(x - s * r * .19, z + r * .12) - .03, z + r * .12), (x + s * r * .15, sup(x + s * r * .15, z + r * .27) - .02, z + r * .27)], [r * .035, r * .028], g, ne, 8)
    yb = sup(0, r * .42)
    if cara in ('risa', 'feliz'): h = nodo(n + 'b', g, (0, yb - .002, r * .40)); esfera(n + 'b1', r * .15, h, ne, (0, 0, 0), (1, .22, .82), 20); esfera(n + 'b2', r * .10, h, mat('sq_len', '#ff5b78', .4), (0, -r * .02, -r * .045), (.85, .2, .55), 16)
    else: d = -1 if cara == 'pillo' else 1; tubo(n + 'b', [(r * .12 * q, sup(r * .12 * q, r * .42) - .012, r * (.42 + d * .055 * (1 - q * q))) for q in (-1, -.6, -.2, .2, .6, 1)], r * .026, g, ne, 8)
    if rey: c = corona(n + '_cor', g, r * .46, r * .40, (r * .02, 0, r * 1.13)); c.rotation_euler = (-.10, .10, .3)
    return g
def arbol(V, F, M, x, y, z, e, rng, hoja):
    cubo(V, F, M, x, y, z + e * .8, e * .34, e * .34, e * 1.6, 3)
    for dx, dy, dz, w in ((0, 0, 2.2, 1.9), (0, 0, 3.0, 1.3), (.6, .2, 1.9, 1.1), (-.6, -.1, 2.1, 1.0)): cubo(V, F, M, x + dx * e, y + dy * e, z + dz * e, w * e, w * e, w * e * .8, hoja)
def cubo(V, F, M, x, y, z, a, b, c, m):
    k = len(V); V += [(x + i * a / 2, y + j * b / 2, z + h * c / 2) for i in (-1, 1) for j in (-1, 1) for h in (-1, 1)]; F += [tuple(k + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]; M += [m] * 6
def isla(n, p, loc, r, sem, arboles=2, cae=False):
    """isla flotante de bloques: pasto arriba, tierra y piedra que se afina hacia abajo"""
    g = np.random.default_rng(sem); V, F, M = [], [], []; e = r / 4.5; R = int(math.ceil(r / e))
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            d = math.hypot(i, j) / (r / e) + g.uniform(-.09, .09)
            if d > 1: continue
            up = e * (.5 if d < .5 and g.random() < .5 else 0); x, y = i * e, j * e; cubo(V, F, M, x, y, up - e * .2, e * .98, e * .98, e * .5, 0); cubo(V, F, M, x, y, up - e * .85, e * .97, e * .97, e * .9, 1); h = e * (1.2 + 4.6 * (1 - d) ** .8 * g.uniform(.75, 1.2)); cubo(V, F, M, x, y, -e * 1.2 - h / 2, e * .96, e * .96, h, 2)
    for q in range(arboles): a = g.uniform(0, 6.28); w = g.uniform(.1, .6) * r; arbol(V, F, M, w * C(a), w * S(a), e * .1, e * g.uniform(.8, 1.15), g, 4 if g.random() < .7 else 5)
    me = malla(n, V, F, False); me.polygons.foreach_set('material_index', M); o = obj(n, me, p, None, loc); [me.materials.append(q) for q in (mat('pasto', '#4fd13a', .75, sss=.1), mat('tierra', '#9a5f35', .9), mat('piedra', '#6b7590', .85), mat('tronco', '#7d4a28', .9), mat('hoja', '#2fae3c', .8, sss=.1), mat('hojam', '#a064f0', .8, sss=.1))]; me.polygons.foreach_set('material_index', M); return o
def engrane(n, p, r, m, dientes=9, loc=(0, 0, 0)):
    P = []
    for i in range(dientes): 
        for f, q in ((0, .78), (.18, 1), (.5, 1), (.68, .78)): a = 2 * PI * (i + f) / dientes; P.append((r * q * C(a), r * q * S(a)))
    return extru(n, P, r * .30, r * .045, m, p, loc, huecos=[[(r * .34 * C(2 * PI * i / 24), r * .34 * S(2 * PI * i / 24)) for i in range(24)]])
def superel(r, e=5, n=96): return [(r * math.copysign(abs(C(2 * PI * i / n)) ** (2 / e), C(2 * PI * i / n)), r * math.copysign(abs(S(2 * PI * i / n)) ** (2 / e), S(2 * PI * i / n))) for i in range(n)]
