"""Piezas 3D estilo Roblox para Blender (bpy): materiales, cuerpos por secciones y personajes articulados.
Todos miran hacia -Y; el piso es z=0; 1 unidad = 1 'stud'."""
import bpy, math, random
from mathutils import Vector, Matrix, Euler
S, C, PI = math.sin, math.cos, math.pi
TX = PH = ''
_m = {}
def lin(h):
    if not isinstance(h, str): return (*h, 1)
    h = h.lstrip('#'); f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)
def img(p, dato=False):
    i = bpy.data.images.load(p, check_existing=True)
    if dato: i.colorspace_settings.name = 'Non-Color'
    return i
def mat(n, col='#ffffff', ru=.5, tex=None, ph=None, esc=1, met=0, sss=0, emi=0, bump=0, bn=30, alfa=False, tinte=None, coat=0, coord='UV', nor=1, var=0, brillo=1, contraste=0, gira=0):
    if n in _m: return _m[n]
    m = _m[n] = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(col); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = met; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .15
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12, .06, .04)
    def mapa():
        k = N.new('ShaderNodeTexCoord'); q = N.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (esc,) * 3 if not isinstance(esc, tuple) else esc; q.inputs['Rotation'].default_value[2] = gira; L.new(k.outputs[coord], q.inputs[0]); return q
    src = None
    if ph: tex = f'{PH}{ph}/c.jpg'
    if tex:
        q = mapa(); i = N.new('ShaderNodeTexImage'); i.image = img(tex); i.extension = 'MIRROR' if not ph and coord != 'UV' else 'REPEAT'; L.new(q.outputs[0], i.inputs[0]); src = i.outputs[0]
        if coord != 'UV': i.projection = 'BOX'; i.projection_blend = .15
        if alfa: L.new(i.outputs[1], b.inputs['Alpha'])
        if ph:
            for f, s in (('r', 'Roughness'), ('n', 'Normal')):
                import os
                p = f'{PH}{ph}/{f}.jpg'
                if not os.path.exists(p): continue
                j = N.new('ShaderNodeTexImage'); j.image = img(p, True); L.new(q.outputs[0], j.inputs[0])
                if coord != 'UV': j.projection = 'BOX'; j.projection_blend = .15
                if f == 'r': L.new(j.outputs[0], b.inputs[s])
                elif coord == 'UV': k = N.new('ShaderNodeNormalMap'); k.inputs[0].default_value = nor; L.new(j.outputs[0], k.inputs[1]); L.new(k.outputs[0], b.inputs[s])
                else: k = N.new('ShaderNodeBump'); k.inputs['Strength'].default_value = .5 * nor; k.inputs['Distance'].default_value = .08; L.new(i.outputs[0], k.inputs['Height']); L.new(k.outputs[0], b.inputs[s])
    if src and (tinte or brillo != 1 or contraste):
        if brillo != 1 or contraste: h = N.new('ShaderNodeBrightContrast'); h.inputs[1].default_value = brillo - 1; h.inputs[2].default_value = contraste; L.new(src, h.inputs[0]); src = h.outputs[0]
        if tinte: x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L.new(src, x.inputs[6]); x.inputs[7].default_value = lin(tinte); src = x.outputs[2]
    if var:
        o = N.new('ShaderNodeObjectInfo'); h = N.new('ShaderNodeHueSaturation'); r = N.new('ShaderNodeMapRange'); L.new(o.outputs['Random'], r.inputs[0]); r.inputs[3].default_value = 1 - var; r.inputs[4].default_value = 1 + var; L.new(r.outputs[0], h.inputs['Value'])
        if src: L.new(src, h.inputs['Color'])
        else: h.inputs['Color'].default_value = lin(col)
        src = h.outputs[0]
    if src: L.new(src, b.inputs['Base Color'])
    if emi:
        if src: L.new(src, b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value = lin(col)
        b.inputs['Emission Strength'].default_value = emi
    if bump: z = N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = bn; z.inputs['Detail'].default_value = 4; k = N.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump; k.inputs['Distance'].default_value = .05; q = N.new('ShaderNodeTexCoord'); L.new(q.outputs['Object'], z.inputs[0]); L.new(z.outputs[0], k.inputs['Height']); L.new(k.outputs[0], b.inputs['Normal'])
    return m
COL = None
def obj(n, me, p=None, m=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(n, me); (COL or bpy.context.scene.collection).objects.link(o); o.location = loc; o.rotation_euler = rot
    if p: o.parent = p
    if m and me: me.materials.clear(); me.materials.append(m)
    return o
def nodo(n, p=None, loc=(0, 0, 0)): o = obj(n, None, p, None, loc); o.empty_display_size = .1; return o
def malla(n, V, F, suave=True, uv=None):
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); me.update()
    if suave: me.polygons.foreach_set('use_smooth', [True] * len(F))
    if uv: l = me.uv_layers.new(); [setattr(l.data[i], 'uv', uv[me.loops[i].vertex_index]) for i in range(len(me.loops))]
    return me
def uv_caja(me, ej=None):
    """proyección de caja: frente/atrás en x-z, lados en y-z, normalizada al tamaño de la pieza"""
    P = [v.co for v in me.vertices]; a = [min(p[i] for p in P) for i in range(3)]; b = [max(p[i] for p in P) for i in range(3)]; d = [max(1e-6, b[i] - a[i]) for i in range(3)]; l = me.uv_layers.new() if not me.uv_layers else me.uv_layers[0]
    for f in me.polygons:
        n = f.normal
        for k in f.loop_indices:
            c = P[me.loops[k].vertex_index]
            if abs(n.z) > .8: u = ((c.x - a[0]) / d[0], (c.y - a[1]) / d[1])
            elif abs(n.x) > abs(n.y) * 1.2: u = ((c.y - a[1]) / d[1], (c.z - a[2]) / d[2])
            else: u = ((c.x - a[0]) / d[0], (c.z - a[2]) / d[2])
            l.data[k].uv = u
def loft(n, secs, p=None, m=None, loc=(0, 0, 0), e=5, nseg=40, sub=1, tapa=.12, uv=True):
    """secs: (z, medio ancho x, medio fondo y[, cx, cy]) — sección superelíptica; e alto = más cuadrado"""
    Q = [tuple(s) + (0, 0) if len(s) == 3 else tuple(s) for s in secs]
    if tapa:
        def re(s, k, dz): return (s[0] + dz, s[1] - k, s[2] - k, s[3], s[4])
        lo = [re(Q[0], tapa * q, tapa * (1 - math.sqrt(max(0, 1 - q * q)))) for q in (1, .7, .38, .12)]; lo = [(Q[0][0] + tapa * (1 - math.sqrt(1 - (1 - i / 4) ** 2)) if 0 else Q[0][0] + tapa * (1 - S(PI / 2 * i / 4)), Q[0][1] - tapa * (1 - C(PI / 2 * (1 - i / 4)) ) if 0 else Q[0][1] - tapa * (1 - S(PI / 2 * i / 4 + 0)) if 0 else Q[0][1] - tapa * (1 - math.sqrt(1 - (1 - i / 4) ** 2)), Q[0][2] - tapa * (1 - math.sqrt(1 - (1 - i / 4) ** 2)), Q[0][3], Q[0][4]) for i in range(5)]
        lo = [(Q[0][0] + tapa * (i / 4), *s[1:]) for i, s in enumerate(lo)]
        hi = [(Q[-1][0] - tapa * (i / 4), Q[-1][1] - tapa * (1 - math.sqrt(1 - (1 - i / 4) ** 2)), Q[-1][2] - tapa * (1 - math.sqrt(1 - (1 - i / 4) ** 2)), Q[-1][3], Q[-1][4]) for i in range(4, -1, -1)]
        me_ = [s for s in Q[1:-1] if Q[0][0] + tapa < s[0] < Q[-1][0] - tapa]; Q = lo + me_ + hi
    V, F = [], []
    for z, hx, hy, cx, cy in Q:
        for i in range(nseg):
            a = 2 * PI * (i + .5) / nseg; c, s = C(a), S(a); r = (abs(c) ** e + abs(s) ** e) ** (-1 / e); V.append((cx + hx * r * c, cy + hy * r * s, z))
    k = len(Q)
    for j in range(k - 1):
        for i in range(nseg): a, b = j * nseg + i, j * nseg + (i + 1) % nseg; F.append((a, b, b + nseg, a + nseg))
    F += [tuple(range(nseg - 1, -1, -1)), tuple((k - 1) * nseg + i for i in range(nseg))]
    me = malla(n, V, F); me.polygons[-1].use_smooth = me.polygons[-2].use_smooth = False
    if uv: uv_caja(me)
    return obj(n, me, p, m, loc)
def caja(n, t, p=None, m=None, loc=(0, 0, 0), rot=(0, 0, 0), b=.04, seg=3, uv='caja'):
    x, y, z = [v / 2 for v in t]; V = [(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = malla(n, V, F, bool(b)); uv_caja(me); o = obj(n, me, p, m, loc, rot)
    if b: q = o.modifiers.new('b', 'BEVEL'); q.width = b; q.segments = seg; q.harden_normals = False; w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = False
    return o
def esfera(n, r, p=None, m=None, loc=(0, 0, 0), esc=(1, 1, 1), ns=24, rot=(0, 0, 0)):
    V, F = [], []; h = ns // 2
    for j in range(h + 1):
        for i in range(ns): a, b = 2 * PI * i / ns, PI * j / h; V.append((r * S(b) * C(a) * esc[0], r * S(b) * S(a) * esc[1], r * C(b) * esc[2]))
    for j in range(h):
        for i in range(ns): a, b = j * ns + i, j * ns + (i + 1) % ns; F.append((a, a + ns, b + ns, b))
    me = malla(n, V, F); uv_caja(me); me.validate(); return obj(n, me, p, m, loc, rot)
def tubo(n, P, R, p=None, m=None, ns=12, loc=(0, 0, 0)):
    """tubo por puntos P con radios R (lista o número)"""
    P = [Vector(q) for q in P]; R = R if isinstance(R, (list, tuple)) else [R] * len(P); V, F = [], []; up = Vector((.13, .97, .2))
    for i, q in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = d.cross(up).normalized(); b = d.cross(a)
        for k in range(ns): w = 2 * PI * k / ns; V.append(q + (a * C(w) + b * S(w)) * R[i])
    for i in range(len(P) - 1):
        for k in range(ns): a, b = i * ns + k, i * ns + (k + 1) % ns; F.append((a, a + ns, b + ns, b))
    F += [tuple(range(ns)), tuple((len(P) - 1) * ns + ns - 1 - k for k in range(ns))]
    me = malla(n, V, F); uv_caja(me); return obj(n, me, p, m, loc)
def lamina(n, w, h, p, m, loc, rot=(0, 0, 0), curva=0):
    k = 12 if curva else 1; V, F, U = [], [], []
    for j in range(2):
        for i in range(k + 1): x = (i / k - .5) * w; V.append((x, curva * (2 * x / w) ** 2 if curva else 0, (j - .5) * h)); U.append((i / k, j))
    for i in range(k): F.append((i, i + 1, i + k + 2, i + k + 1))
    return obj(n, malla(n, V, F, True, U), p, m, loc, rot)
def saldo(ps, quien, vs, w, loc, rot=(0, 0, 0)):
    """tablerito de saldo en el pecho; una lámina por valor, se enciende la que toca"""
    g = nodo(quien + '_saldo', ps, loc); g.rotation_euler = rot; D = {}
    for v in vs:
        s = nodo(f'{quien}_{v}', g); c = caja(f'{quien}_{v}_c', (w * .96, .09, w * .46), s, mat('plast_negro', '#0b0a0b', .35), (0, .03, 0), b=.04)
        l = lamina(f'{quien}_{v}_l', w, w / 2, s, mat('saldo_' + v, tex=f'{TX}saldo_{v}.png', ru=.3, emi=1.5, alfa=True), (0, -.035, 0)); D[v] = [c, l]
    return g, D
class Cuerpo:
    """esqueleto: raiz > cadera > (torso > cabeza, brazos) y piernas; ángulos en radianes. pit>0 = hacia adelante (-Y)"""
    def __init__(k, n, hip, l1, l2, hx, hom, codo, cab, esc=1):
        k.n = n; k.raiz = nodo(n); k.raiz.scale = (esc,) * 3; k.hip = hip; k.l1 = l1; k.l2 = l2; k.hx = hx; k.esc = esc; k.cad = nodo(n + '_cad', k.raiz, (0, 0, hip)); k.tor = nodo(n + '_tor', k.cad); k.cab = nodo(n + '_cab', k.tor, (0, 0, cab - hip)); k.br, k.an, k.mu, k.pi = [], [], [], []; k.sg = nodo(n + '_x', k.cad)
        for s in (-1, 1):
            b = nodo(f'{n}_br{s}', k.tor, (s * hom[0], 0, hom[1] - hip)); a = nodo(f'{n}_an{s}', b, (0, 0, -codo)); k.br.append(b); k.an.append(a)
            m = nodo(f'{n}_mu{s}', k.cad, (s * hx, 0, 0)); r = nodo(f'{n}_ro{s}', m, (0, 0, -l1)); f = nodo(f'{n}_to{s}', r, (0, 0, -l2)); k.pi.append((m, r, f))
        k.S = {}; k.tob = hip - l1 - l2
    def pose(k, p=(0, 0, 0), rz=0, cad=None, tor=(0, 0, 0), cab=(0, 0, 0), br=((0, 0, 0), (0, 0, 0)), an=(0, 0), pies=None, lat=0):
        """pies: [(dy adelante, z, pit)] respecto a la raíz (en studs del personaje)"""
        k.raiz.location = p; k.raiz.rotation_euler = (0, 0, rz); h = cad or (0, 0, 0); k.cad.location = (h[0], h[1], k.hip + h[2]); k.cad.rotation_euler = (0, lat, 0)
        k.tor.rotation_euler = (tor[0], tor[1], tor[2]); k.cab.rotation_euler = (cab[0], cab[1], cab[2])
        for i, s in enumerate((-1, 1)):
            q = br[i]; k.br[i].rotation_euler = Euler((-q[0], -s * q[1], s * q[2]), 'XYZ'); k.an[i].rotation_euler = (-an[i], 0, 0)
            m, r, f = k.pi[i]; dy, z, pit = pies[i] if pies else (0, 0, 0); y = -dy - h[1]; v = k.hip + h[2] - (z + k.tob); d = min(math.hypot(y, v), (k.l1 + k.l2) * .9995); a = math.atan2(-y, v); c = math.acos(max(-1, min(1, (k.l1 ** 2 + d * d - k.l2 ** 2) / (2 * k.l1 * d)))); g = math.acos(max(-1, min(1, (k.l2 ** 2 + d * d - k.l1 ** 2) / (2 * k.l2 * d))))
            m.rotation_euler = (-(a + c), 0, 0); r.rotation_euler = (c + g, 0, 0); f.rotation_euler = (a - g - pit, 0, 0)
    def objetos(k):
        L = []; f = lambda o: (L.append(o), [f(c) for c in o.children]); f(k.raiz); return L
def avatar(n='avatar'):
    k = Cuerpo(n, 2.36, .92, .86, .50, (1.36, 4.36), .92, 4.86); t = -k.hip
    neg = mat('tela_negra', '#0a0a0b', .72, bump=.25, bn=60); jean = mat('jean_negro', tex=TX + 'jean.png', ru=.82, brillo=1.02, nor=.6); bota = mat('bota', '#0b0b0c', .34, bump=.12, bn=14, coat=.25); piel = mat('piel_blanca', '#dfe0e2', .5, sss=.08)
    brz = mat('m_brazo', tex=TX + 'brazo.png', ru=.5); ant = mat('m_ante', tex=TX + 'ante.png', ru=.5); cie = mat('cielo', tex=TX + 'cielo.png', ru=.42, coord='Object', esc=.62, coat=.3, emi=.03); mon = mat('montura', '#101012', .22, coat=.6)
    for i, s in enumerate((-1, 1)):
        m, r, f = k.pi[i]
        loft('muslo', [(-1.02, .40, .46), (-.5, .43, .49), (.30, .46, .50)], m, jean, e=5); loft('canilla', [(-.90, .43, .48), (-.45, .40, .45), (.12, .40, .46)], r, jean, e=5)
        loft('bota', [(-.58, .49, .68, 0, -.10), (-.42, .49, .68, 0, -.10), (-.16, .46, .60, 0, -.05), (.12, .44, .50, 0, 0)], f, bota, e=6, tapa=.07); caja('suela', (1.0, 1.42, .1), f, mat('suela', '#050505', .7), (0, -.10, -.54), b=.03)
        b, a = k.br[i], k.an[i]
        loft('brazo', [(-.98, .335, .36), (-.70, .37, .40), (-.30, .37, .42), (.05, .42, .46), (.32, .36, .42), (.44, .26, .32)], b, brz, e=3.4, tapa=.10).scale = (1.12, 1.08, 1)
        loft('ante', [(-.80, .43, .47), (-.45, .39, .42), (.10, .345, .37)], a, ant, e=3.6, tapa=.05).scale = (1.12, 1.08, 1)
        h = nodo(f'{n}_mano{s}', a, (0, 0, -.82)); k.mu.append(h); loft('palma', [(-.52, .22, .30, s * -.02, -.04), (-.28, .31, .36), (.10, .31, .34)], h, piel, e=3, tapa=.12); loft('dedos', [(-.17, .20, .16), (.17, .22, .16)], h, piel, (s * -.04, -.27, -.48), e=3, tapa=.09); loft('pulgar', [(-.19, .10, .11), (.17, .11, .12)], h, piel, (s * -.29, -.18, -.24), e=3, tapa=.07)
    cam = mat('camiseta', tex=TX + 'camiseta.png', ru=.74); loft('torso', [(2.62 + t, .86, .50), (3.05 + t, .84, .48), (3.55 + t, .98, .52), (4.05 + t, 1.17, .56), (4.62 + t, 1.17, .52), (4.80 + t, .95, .44)], k.tor, cam, e=5, tapa=.06)
    loft('ruedo', [(2.18 + t, 1.03, .66), (2.45 + t, .98, .62), (2.72 + t, .89, .54)], k.tor, neg, e=5, tapa=.04)
    # pañoleta: cuello con pliegues y pico al frente
    V, F = [], []; nu, nv = 96, 26
    for j in range(nv + 1):
        v = j / nv
        for i in range(nu):
            a = 2 * PI * i / nu; fr = max(0, -S(a)) ; c, s = C(a), S(a); e = 3.2; r = (abs(c) ** e + abs(s) ** e) ** (-1 / e); hx = .80 + .30 * v ** 1.3; hy = .70 + .14 * v; z = 5.42 - .92 * v - (.72 * fr ** 5 * v ** 1.5); pl = .050 * S(9 * v + 2.6 * fr * C(a * 1) ** 2 * 3 + 1.2 * S(2 * a)) * S(PI * min(1, v * 1.15)) + .030 * S(17 * v + 3 * a) * v; ce = .05 * fr ** 6 * v; V.append(((hx + pl) * r * c, (hy + pl) * r * s - ce, z + t))
    for j in range(nv):
        for i in range(nu): a, b = j * nu + i, j * nu + (i + 1) % nu; F.append((a, a + nu, b + nu, b))
    o = obj('panoleta', malla('panoleta', V, F), k.tor, mat('panoleta', '#0f0f12', .70, bump=.10, bn=50)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05; q.offset = 1; q = o.modifiers.new('u', 'SUBSURF'); q.levels = q.render_levels = 1
    # cabeza, gafas, pelo, sombrero y cuernos: todo con el mismo cielo
    z0 = -4.86; c = k.cab; loft('cabeza', [(4.75 + z0, .66, .62), (5.0 + z0, .76, .68), (6.05 + z0, .76, .68)], c, cie, e=3.4, tapa=.16)
    for s in (-1, 1):
        P = []; w, h = .335, .25
        for i in range(33): a = 2 * PI * i / 32; e = 3.2; r = (abs(C(a)) ** e + abs(S(a)) ** e) ** (-1 / e); P.append((s * .405 + w * r * C(a), -.79 + .05 * (abs(s * .405 + w * r * C(a)) / .8) ** 2, 5.60 + z0 + h * r * S(a) * (1 if S(a) > 0 else 1.12)))
        tubo('aro', P, .043, c, mon, 10); tubo('patilla', [(s * .76, -.74, 5.70 + z0), (s * .84, -.55, 5.72 + z0), (s * .84, .1, 5.70 + z0)], .04, c, mon, 8); lamina('lente', .62, .46, c, mat('lente', '#dff0ff', .05, tex=TX + 'cielo.png', coord='Object', esc=.5, coat=1, emi=.12), (s * .405, -.765, 5.59 + z0))
    tubo('puente', [(-.10, -.80, 5.66 + z0), (0, -.83, 5.70 + z0), (.10, -.80, 5.66 + z0)], .055, c, mon, 10)
    R = random.Random(4); P = []
    def mecha(a, z1, lar, an, cae, sal=0):
        n_ = 7; V, F = [], []; ca, sa = C(a), S(a); e = 3.0; r = (abs(ca) ** e + abs(sa) ** e) ** (-1 / e); bx, by = .80 * r * ca, .73 * r * sa; tx, ty = -sa, ca; tw = R.uniform(-.25, .25)
        for i in range(n_): u = i / (n_ - 1); w = an * (1 - u ** 1.6) + .004; o_ = .05 + sal * u ** 1.4 + .06 * S(PI * u); px, py = bx + ca * o_ + tx * tw * u, by + sa * o_ + ty * tw * u; pz = z1 - lar * u ** (1.15 if cae else 1); V += [(px - tx * w, py - ty * w, pz), (px + ca * .055, py + sa * .055, pz + .012), (px + tx * w, py + ty * w, pz)]
        for i in range(n_ - 1): F += [(i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3), (i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4)]
        o = obj('mecha', malla('mecha', V, F, False), c, cie); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .035
    for i in range(30):
        a = 2 * PI * (i + R.uniform(-.2, .2)) / 30; fr = -S(a)
        if fr > .72: lar = R.uniform(.40, .62); mecha(a, 6.12 + z0, lar, .15, 1, .03)
        else: mecha(a, 6.10 + z0, R.uniform(.85, 1.30), .19, 1, R.uniform(.08, .28)); mecha(a + .1, 5.86 + z0, R.uniform(.7, 1.0), .16, 1, R.uniform(.15, .36))
    for s in (-1, 1): mecha(-PI / 2 + s * .30, 6.08 + z0, .92, .17, 1, .05)
    esfera('copete', .84, c, cie, (0, .02, 6.02 + z0), (1, .92, .42), 28)
    tubo('ala', [(1.0 * C(2 * PI * i / 40), .92 * S(2 * PI * i / 40), 6.22 + z0) for i in range(41)], .10, c, cie, 10)
    perla = mat('perla', '#dcecff', .06, met=.35, coat=1)
    for x, w, h in ((0, .62, 1.06), (-.60, .36, .92), (.60, .36, .92)):
        caja('torre', (w, .34 if x else .5, h), c, cie, (x, -.18 if not x else -.10, 6.22 + h / 2 + z0), b=.025)
        for j in range(3 if not x else 0): esfera('perla', .055, c, perla, (.20 - .16 * j, -.45, 7.16 - .20 * j + z0 - .06), ns=14)
    [esfera('perla', .055, c, perla, (x, -.98 + .05 * abs(x), 6.24 + z0), ns=14) for x in (-.44, -.22, 0, .22, .44)]
    for s in (-1, 1):
        f = lambda *q: [(s * x, y, z + z0) for x, y, z in q]
        tubo('cuerno', f((.72, 0, 6.20), (.98, 0, 6.62), (1.18, -.02, 6.98), (1.24, -.03, 7.30), (1.27, -.05, 7.66)), [.16, .135, .11, .09, .055], c, cie, 12)
        tubo('punta', f((1.17, -.02, 6.96), (1.38, -.05, 7.22), (1.45, -.08, 7.56)), [.10, .085, .045], c, cie, 10); tubo('punta', f((1.23, 0, 7.24), (1.07, -.05, 7.42), (1.00, -.09, 7.62)), [.085, .07, .04], c, cie, 10)
        o = esfera('oreja', .30, c, cie, (s * 1.08, .02, 6.28 + z0), (.42, .30, 1.15), 18, (0, s * .62, 0))
    # bolsita amarilla
    g = nodo('bolsa', k.tor, (-.66, -.70, 2.28 + t)); am = mat('bolsa', '#d8d42a', .45, bump=.3, bn=8); esfera('b', .19, g, am, (0, 0, -.10), (1, .75, 1.05), 20); tubo('b2', [(0, 0, .06), (0, 0, .12), (0, 0, .20)], [.10, .055, .12], g, am); rj = mat('cinta', '#b3121c', .4); tubo('b3', [(.06 * C(a * .7), .06 * S(a * .7), .115) for a in range(10)], .018, g, rj, 8); tubo('b4', [(-.05, -.135, .0), (.03, -.15, -.10), (-.03, -.15, -.18)], .014, g, rj, 6)
    # muñequito del hombro (lado derecho de la imagen)
    h = k.mini = nodo('mini', k.tor, (1.36, -.02, 4.80 + t)); h.scale = (1.16,) * 3; T = lambda q, r=.5: mat('m_' + q, tex=TX + q + '.png', ru=r); mb = mat('mini_blanco', '#ececec', .5); mn = mat('mini_negro', '#121213', .5)
    [caja('mp', (.14, .16, .24), h, T('mini_pant'), (s * .082, 0, .12), b=.012) for s in (-1, 1)]; caja('ms', (.34, .20, .34), h, T('mini_saco'), (0, 0, .41), b=.02)
    for s in (-1, 1): q = nodo('mbz', h, (s * .17, 0, .54)); q.rotation_euler = (0, -s * .62, 0); caja('mb', (.12, .14, .28), q, T('mini_pant'), (s * .05, 0, -.14), b=.02); caja('mm', (.11, .13, .08), q, mb, (s * .05, 0, -.31), b=.03)
    loft('mc', [(.60, .15, .15), (.92, .16, .16)], h, mb, e=3, tapa=.04); lamina('mr', .30, .27, h, T('mini_rostro', .3), (0, -.162, .77), curva=.03)
    o = tubo('ala2', [(0, 0, .90), (0, 0, .93), (0, 0, .96)], [.36, .37, .345], h, mb, 28); loft('copa', [(.95, .20, .20), (1.26, .235, .235)], h, T('mini_copa'), e=2.2, tapa=.03); tubo('cin', [(0, 0, .955), (0, 0, 1.0)], .208, h, mn, 28)
    gr = mat('cuernito', '#8b8a88', .7)
    for s in (-1, 1): tubo('q', [(s * .20, 0, 1.0), (s * .33, 0, 1.18), (s * .34, 0, 1.40)], [.03, .025, .012], h, gr, 7); tubo('q', [(s * .32, 0, 1.17), (s * .43, 0, 1.28)], [.02, .01], h, gr, 6); tubo('q', [(s * .34, 0, 1.28), (s * .26, -.02, 1.42)], [.018, .008], h, gr, 6)
    tubo('pluma', [(.21, -.08, 1.0), (.27, -.1, 1.15), (.31, -.1, 1.30)], [.03, .03, .01], h, mat('pluma', '#b01e2a', .6), 8)
    return k
def vecino(n, piel, sup, pan, zap='#141416', cara='feliz', pelo=None, pcol='#16110f', extra=None, manga=None, texs=None):
    """personaje de bloques redondeados, 5.2 studs de alto"""
    k = Cuerpo(n, 2.0, .92, .84, .5, (1.36, 3.62), .84, 4.02); t = -k.hip; P = mat('piel_' + piel, piel, .5, sss=.10); U = texs or mat('sup_' + sup, sup, .78, bump=.18, bn=70); G = mat('pan_' + pan, pan, .8, bump=.18, bn=70); Z = mat('zap_' + zap, zap, .35); M = U if manga is None else mat('sup_' + manga, manga, .78)
    for i, s in enumerate((-1, 1)):
        m, r, f = k.pi[i]; loft('muslo', [(-1.0, .43, .46), (.10, .48, .49)], m, G, e=6); loft('canilla', [(-.86, .43, .46), (.12, .44, .47)], r, G, e=6); loft('pie', [(-.24, .47, .66, 0, -.14), (.05, .46, .60, 0, -.08), (.16, .44, .48)], f, Z, e=5, tapa=.08)
        b, a = k.br[i], k.an[i]; loft('brazo', [(-.92, .37, .39), (-.2, .41, .43), (.36, .37, .41)], b, U, e=4, tapa=.12); loft('ante', [(-.62, .36, .38), (.12, .37, .39)], a, M, e=4, tapa=.08); h = nodo(f'{n}_m{s}', a, (0, 0, -.66)); k.mu.append(h); loft('mano', [(-.42, .27, .33), (.10, .30, .33)], h, P, e=3, tapa=.12); loft('pulg', [(-.16, .09, .10), (.14, .10, .11)], h, P, (s * -.27, -.16, -.16), e=3, tapa=.06)
    loft('torso', [(1.90 + t, .96, .50), (2.6 + t, .97, .51), (4.0 + t, 1.0, .52)], k.tor, U, e=7, tapa=.12)
    loft('cuello', [(3.95 + t, .34, .32), (4.12 + t, .34, .32)], k.tor, P, e=2.4, tapa=0)
    c = k.cab; loft('cab', [(.02, .60, .58), (1.24, .62, .60)], c, P, e=3, tapa=.22); k.cara = lamina('cara', 1.12, 1.12, c, mat('cara_' + cara, tex=f'{TX}cara_{cara}.png', alfa=True, ru=.45), (0, -.612, .62), curva=.055)
    H = mat('pelo_' + pcol, pcol, .72, bump=.3, bn=9)
    if pelo == 'copete':
        esfera('p', .68, c, H, (0, .14, 1.02), (1.02, .98, .48)); R = random.Random(2)
        for i in range(15): a = R.uniform(-1, 1); y = R.uniform(-.55, .45); tubo('m', [(a * .5, y, 1.20), (a * .55 + .05, y - .16, 1.46), (a * .5 + .22, y - .36, 1.52)], [.20, .15, .02], c, H, 9)
        for s in (-1, 1): caja('pat', (.10, .5, .5), c, H, (s * .60, .15, .82), b=.04)
    if pelo == 'mono':
        esfera('p', .70, c, H, (0, .16, .96), (1.02, .98, .62)); esfera('mo', .34, c, H, (0, .34, 1.58), (1, 1, .9)); [tubo('m', [(-.62 + .2 * i, -.50 + .02 * abs(i - 3), 1.02), (-.5 + .17 * i, -.2, 1.44), (0, .3, 1.55)], [.09, .13, .06], c, H, 9) for i in range(7)]
    if pelo == 'largo': esfera('p', .70, c, H, (0, .15, .96), (1.04, .99, .60)); loft('l', [(-.75, .64, .20, 0, .52), (.9, .68, .26, 0, .46)], c, H, e=3); [loft('l', [(-.35, .12, .26, s * .64, .1), (1.0, .14, .38, s * .62, .06)], c, H, e=3) for s in (-1, 1)]
    if pelo == 'corto': esfera('p', .69, c, H, (0, .14, .99), (1.02, .98, .50))
    return k
def corbata(k, col='#1b2350'):
    t = -k.hip; m = mat('corbata', col, .5, bump=.1); w = mat('cuello_b', '#dfe9f2', .7); V = [(-.13, 0, .02), (.13, 0, .02), (.085, 0, -.16), (.20, 0, -1.12), (0, 0, -1.42), (-.20, 0, -1.12), (-.085, 0, -.16)]
    o = obj('corb', malla('corb', V, [(0, 1, 2, 6), (6, 2, 3, 4, 5)], False), k.tor, m, (0, -.555, 3.94 + t)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .06; q.offset = 0; q = o.modifiers.new('b', 'BEVEL'); q.width = .02; q.segments = 2
    for s in (-1, 1): caja('cue', (.42, .07, .20), k.tor, w, (s * .24, -.50, 3.95 + t), (.2, s * .38, 0), b=.03)
    caja('bols', (.42, .05, .40), k.tor, mat('bolsillo', '#4c98d4', .78), (-.52, -.535, 3.35 + t), b=.03); caja('bol', (.05, .05, .34), k.tor, mat('boli', '#14161c', .3), (-.60, -.58, 3.50 + t), b=.015); caja('cint', (1.96, 1.05, .16), k.tor, mat('cintur', '#0d0c0c', .35), (0, 0, 2.02 + t), b=.03); caja('heb', (.26, .05, .16), k.tor, mat('hebilla', '#c9b46a', .3, met=1), (0, -.54, 2.02 + t), b=.02)
def saco(k, col='#6a35b0'):
    t = -k.hip; loft('blusa', [(1.95 + t, .27, .04, 0, -.525), (3.2 + t, .27, .04, 0, -.53), (4.0 + t, .30, .04, 0, -.525)], k.tor, mat('blusa', '#b9b6b2', .8, bump=.2, bn=60), e=6, tapa=.02); m = mat('sup_' + col)
    for s in (-1, 1): caja('sol', (.13, .09, 2.02), k.tor, m, (s * .31, -.555, 2.98 + t), (0, s * .012, 0), b=.035)
    [esfera('bt', .05, k.tor, mat('boton', '#e6d9a8', .3), (.32, -.615, z + t), ns=12) for z in (2.3, 2.7, 3.1)]
def flor(p, loc=(0, 0, 0)):
    g = nodo('flor', p, loc); v = mat('tallo', '#2f7d2a', .6); a = mat('petalo', '#ffc21a', .55, sss=.1); tubo('t', [(0, 0, -.45), (.02, 0, .3), (0, 0, 1.10)], .035, g, v, 8); f = nodo('ff', g, (0, -.02, 1.14)); f.rotation_euler = (1.0, .15, 0)
    for i in range(10): w = 2 * PI * i / 10; esfera('pe', .17, f, a, (.23 * C(w), .23 * S(w), 0), (1, .48, .18), 12, (0, -.25, w))
    esfera('ce', .125, f, mat('centro', '#5a3212', .8, bump=.6, bn=30), (0, 0, .03), (1, 1, .5), 14); h = esfera('ho', .16, g, v, (.13, 0, .35), (1, .4, .12), 12, (0, -.5, 0)); return g
def gafas(k, col='#0e0e10'):
    m = mat('montura', '#101012', .22, coat=.6)
    for s in (-1, 1):
        P = []
        for i in range(29): a = 2 * PI * i / 28; e = 3.6; r = (abs(C(a)) ** e + abs(S(a)) ** e) ** (-1 / e); P.append((s * .30 + .245 * r * C(a), -.69 + .04 * abs(C(a)), .74 + .17 * r * S(a)))
        tubo('aro', P, .038, k.cab, m, 9); tubo('pat', [(s * .55, -.66, .78), (s * .64, -.45, .80), (s * .64, .1, .80)], .035, k.cab, m, 7)
    tubo('pu', [(-.07, -.69, .78), (0, -.71, .80), (.07, -.69, .78)], .035, k.cab, m, 8)
def pipe3d(n='pipe'):
    """Pipe en versión bloque: pug beige, hocico gris oscuro, gorro rojo y hoodie vino tinto. Sentado, 2.3 studs"""
    k = nodo(n); B = mat('pipe_beige', '#eed9c4', .62, sss=.12, bump=.12, bn=40); G = mat('pipe_hocico', '#5a5054', .6, bump=.1, bn=40); O = mat('pipe_oreja', '#3b3336', .65); V = mat('pipe_hoodie', '#6b0f22', .85, bump=.3, bn=60); R = mat('pipe_gorro', '#c8142a', .8, bump=.25, bn=50); W = mat('pipe_blanco', '#f4f0ea', .9, bump=.6, bn=14); N = mat('pipe_nariz', '#120d0f', .22, coat=.7)
    loft('cuerpo', [(.10, .56, .50, 0, .10), (.6, .54, .46, 0, .06), (1.10, .42, .38)], k, V, e=3, tapa=.16); lamina('huella', .46, .46, k, mat('huella', tex=TX + 'pipe_huella.png', ru=.85), (0, -.455, .62), (.16, 0, 0), curva=.05)
    for s in (-1, 1):
        loft('pata', [(0, .17, .30, s * .42, -.32), (.26, .16, .28, s * .42, -.30)], k, B, e=3, tapa=.09); loft('manga', [(.22, .15, .16, s * .40, -.32), (.95, .17, .18, s * .40, -.10)], k, V, e=3, tapa=.07); loft('mano', [(.06, .16, .19, s * .38, -.40), (.28, .15, .16, s * .39, -.36)], k, B, e=3, tapa=.07); tubo('cord', [(s * .12, -.40, 1.02), (s * .13, -.47, .86), (s * .12, -.49, .78)], .022, k, W, 7)
    tubo('capucha', [(.46 * C(2 * PI * i / 24), .42 * S(2 * PI * i / 24) + .02, 1.10) for i in range(25)], .12, k, V, 12); tubo('cola', [(0, .5, .30), (.05, .66, .46), (0, .70, .64), (-.10, .62, .68), (-.10, .55, .58)], [.10, .10, .09, .08, .05], k, B, 10)
    c = k_c = nodo(n + '_cab', k, (0, -.04, 1.12)); loft('cab', [(0, .56, .50), (.95, .58, .52)], c, B, e=3, tapa=.20)
    for s in (-1, 1):
        loft('belfo', [(.10, .20, .17, s * .17, -.60), (.46, .17, .16, s * .13, -.58)], c, G, e=2.4, tapa=.10); esfera('ojo', .185, c, N, (s * .335, -.475, .58), (1, .45, 1.08), 24); esfera('luz', .045, c, mat('brillito', '#ffffff', .2, emi=1.2), (s * .335 - .055, -.565, .655), (1, .5, 1), 12); loft('oreja', [(.18, .06, .15, s * .66, -.02), (.66, .08, .20, s * .61, .02), (.80, .05, .14, s * .54, .02)], c, O, e=2.6, tapa=.05); tubo('ceja', [(s * .20, -.525, .80), (s * .33, -.535, .84), (s * .44, -.50, .80)], .025, c, mat('pipe_ceja', '#b79c8c', .7), 7)
    esfera('nariz', .11, c, N, (0, -.745, .47), (1.15, .6, .8), 18); loft('hoc', [(.06, .14, .12, 0, -.56), (.48, .13, .15, 0, -.57)], c, G, e=2.4, tapa=.06)
    tubo('ribete', [(.60 * C(2 * PI * i / 28), .54 * S(2 * PI * i / 28), .96 + .05 * S(2 * PI * i / 28)) for i in range(29)], .125, c, W, 12); tubo('gorro', [(0, 0, .95), (0, .02, 1.18), (.06, .04, 1.40), (.22, .06, 1.56), (.44, .06, 1.56), (.62, .04, 1.42)], [.55, .48, .36, .24, .15, .07], c, R, 24); esfera('pompon', .15, c, W, (.70, .03, 1.34), ns=16)
    return k, c
