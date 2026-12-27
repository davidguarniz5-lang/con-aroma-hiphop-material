"""El pueblo de la escalera: plaza, 200 escalones, colinas, árboles, casas, torre y cielo."""
import bpy, math, random
from mathutils import Vector, noise
from piezas import *
import piezas as Z
R_, D_, N_ = .70, .95, 200; A_ = 4.6           # alto y fondo del escalón, cuántos, medio ancho
def paso(i): return Vector((0, (i - .5) * D_, max(0, i) * R_)) if i > 0 else Vector((0, (i - .5) * D_, 0))
def ladera(x, y):
    a = abs(x); b = max(0, y - .2) * R_ / D_; k = min(1, max(0, (a - A_) / 10)); h = b + k * (1.6 * noise.noise((x * .10, y * .08, 3)) + .5 * noise.noise((x * .3, y * .3, 9))) * min(1, y / 8); return h - .22 + k * 1.1 * min(1, max(0, y) / 6) - min(max(0, b * .85), max(0, a - (17 if x < 0 else 22)) * (1.5 if x < 0 else .8))
def inst(n, me, loc, rz=0, s=1, rot=None):
    o = bpy.data.objects.new(n, me); Z.COL.objects.link(o); o.location = loc; o.rotation_euler = rot or (0, 0, rz); o.scale = (s,) * 3 if not isinstance(s, tuple) else s; return o
def junta(n, L):
    """une objetos sueltos en una malla para repetirla barato"""
    V, F, MI, M = [], [], [], []; U = []
    dg = bpy.context.evaluated_depsgraph_get()
    for o in L:
        e = o.evaluated_get(dg); me = e.to_mesh(); b = len(V); w = o.matrix_world; V += [w @ v.co for v in me.vertices]; mm = o.data.materials[0]; k = M.index(mm) if mm in M else (M.append(mm) or len(M) - 1); ul = me.uv_layers.active
        for p in me.polygons: F.append([b + i for i in p.vertices]); MI.append(k); U += [tuple(ul.data[i].uv) if ul else (0, 0) for i in p.loop_indices]
        e.to_mesh_clear()
    q = bpy.data.meshes.new(n); q.from_pydata(V, [], F); [q.materials.append(m) for m in M]; q.polygons.foreach_set('material_index', MI); q.polygons.foreach_set('use_smooth', [True] * len(F)); l = q.uv_layers.new(); l.data.foreach_set('uv', [c for u in U for c in u]); q.update(); [bpy.data.objects.remove(o) for o in L]; return q
def follaje(n, bolas, hojas, seed, m, mi, tam=.34):
    """copa: bolas de relleno oscuro + miles de hojas en la superficie"""
    R = random.Random(seed); V, F, MI = [], [], []
    for c, r in bolas:
        b = len(V); ns = 14
        for j in range(8):
            for i in range(ns): a, h = 2 * PI * i / ns, PI * j / 7; q = r * .86; V.append((c[0] + q * S(h) * C(a), c[1] + q * S(h) * S(a), c[2] + q * C(h) * .9))
        for j in range(7):
            for i in range(ns): F.append((b + j * ns + i, b + (j + 1) * ns + i, b + (j + 1) * ns + (i + 1) % ns, b + j * ns + (i + 1) % ns)); MI.append(1)
    tot = sum(r * r for _, r in bolas)
    for c, r in bolas:
        for _ in range(int(hojas * r * r / tot)):
            d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); p = Vector(c) + d * r * R.uniform(.84, 1.06); u = (d.cross(Vector((R.random() - .5, R.random() - .5, 1)))).normalized(); w = (d.cross(u) + d * R.uniform(-.5, .9)).normalized(); t = tam * R.uniform(.7, 1.3); u *= t * .5; w *= t; b = len(V); V += [p - u * .2, p + u + w * .45, p + w, p - u + w * .45]; F.append((b, b + 1, b + 2, b + 3)); MI.append(0)
    q = bpy.data.meshes.new(n); q.from_pydata(V, [], F); q.materials.append(m); q.materials.append(mi); q.polygons.foreach_set('material_index', MI); q.update(); return q
def hoja_mat(n, a, b, tr=.35):
    m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; p = N['Principled BSDF']; g = N.new('ShaderNodeNewGeometry'); o = N.new('ShaderNodeObjectInfo'); q = N.new('ShaderNodeMath'); q.operation = 'ADD'; q2 = N.new('ShaderNodeMath'); q2.operation = 'FRACT'; L.new(g.outputs['Random Per Island'], q.inputs[0]); L.new(o.outputs['Random'], q.inputs[1]); L.new(q.outputs[0], q2.inputs[0]); r = N.new('ShaderNodeMix'); r.data_type = 'RGBA'; r.inputs[6].default_value = lin(a); r.inputs[7].default_value = lin(b); L.new(q2.outputs[0], r.inputs[0]); L.new(r.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .5
    t = N.new('ShaderNodeBsdfTranslucent'); L.new(r.outputs[2], t.inputs[0]); x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = tr; L.new(p.outputs[0], x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0]); return m
def crea(hd=1):
    R = random.Random(11); H = {}
    pav = mat('plaza', ph='concrete_pavers_02', coord='Object', esc=.105, tinte='#d8c6b4', brillo=1.09, contraste=.10, nor=1.5); hue = mat('huella_esc', ph='brushed_concrete', coord='Object', esc=.16, tinte='#fff4e4', brillo=1.24, contraste=.1, nor=.7); con = mat('contrahuella', ph='rock_wall_10', coord='Object', esc=.20, tinte='#d8c0a0', brillo=1.10, nor=1.3); mur = mat('muro', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#c98d58', nor=1); neg = mat('hierro', '#0d0e10', .32, met=.7, bump=.05); tie = mat('tierra', '#2f5a1c', .95, bump=.6, bn=3)
    caja('suelo', (150, 34, .6), None, pav, (0, -17 + .3, -.3), b=0)
    # escalera
    V, F = [], []; T = []
    for i in range(1, N_ + 1):
        y, z = (i - 1) * D_, i * R_; b = len(V); V += [(-A_, y, z - R_), (A_, y, z - R_), (A_, y, z - .1), (-A_, y, z - .1)]; F.append((b, b + 1, b + 2, b + 3))
    obj('contra', malla('contra', V, F, False), None, con)
    hj = caja('h', (A_ * 2, .24, .15), None, hue, (0, -D_ * .5 + .115, .012), b=.03, seg=2); bpy.context.view_layer.update(); hm = junta('hm', [hj])
    V, F = [], []
    for i in range(1, N_ + 1):
        b = len(V); y = (i - .5) * D_ - .065; z = i * R_ - .065; V += [(v.co.x, v.co.y + y, v.co.z + z) for v in hm.vertices]; F += [[b + k for k in p.vertices] for p in hm.polygons]
    o = obj('huellas', malla('huellas', V, F, True), None, hue); m = o.modifiers.new('w', 'WEIGHTED_NORMAL')
    V, F = [], []
    for i in range(1, N_ + 1): y, z = (i - 1) * D_, i * R_ - .012; b = len(V); V += [(-A_, y, z), (A_, y, z), (A_, y + D_, z), (-A_, y + D_, z)]; F.append((b, b + 1, b + 2, b + 3))
    obj('fondo', malla('fondo', V, F, False), None, con)
    # muros laterales inclinados y barandal
    L_ = N_ * D_; H_ = N_ * R_
    for s in (-1, 1):
        x0, x1 = s * A_, s * (A_ + .75); P = [(-.55, -.0), (-.55, 1.05), (.1, 1.35), (L_, H_ + 1.35), (L_, H_ - 2), (.4, -.0)]; V = [(x, y, z) for x in (x0, x1) for y, z in P]; n = 6; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
        q = obj('muro', malla('muro', V, F, False), None, mur); w = q.modifiers.new('b', 'BEVEL'); w.width = .07; w.segments = 3
        xm = s * (A_ + .38); tubo('pasam', [(xm, -.3, 3.1), (xm, .1, 3.35), (xm, L_, H_ + 3.35)], .085, None, neg, 10); tubo('pasam2', [(xm, -.3, 2.1), (xm, .1, 2.32), (xm, L_, H_ + 2.32)], .05, None, neg, 8); po = junta('poste', [caja('po', (.14, .14, 2.1), None, neg, (0, 0, 1.0), b=.02), caja('pb', (.34, .34, .10), None, neg, (0, 0, .05), b=.02)])
        for i in range(52): y = .1 + i * 3.8; inst('po', po, (xm, y, 1.30 + (y - .1) * R_ / D_))
        esfera('bola', .17, None, neg, (xm, -.3, 3.2), ns=16)
    # colinas
    for s in (-1, 1):
        nx, ny = 46, 120; V, F = [], []
        for j in range(ny + 1):
            for i in range(nx + 1): x = s * (A_ + .5 + 95 * (i / nx) ** 1.6); y = -.2 + 215 * (j / ny) ** 1.25; V.append((x, y, ladera(x, y)))
        for j in range(ny):
            for i in range(nx): a = j * (nx + 1) + i; F.append((a, a + 1, a + nx + 2, a + nx + 1))
        me = malla('colina', V, F); obj('colina', me, None, tie)
    caja('lejos', (900, 900, .2), None, tie, (0, 300, -1.2), b=0)
    # pasto: parches de hojas repetidos
    ho = [hoja_mat('pasto', '#3f8a1e', '#8cc63a', .4), hoja_mat('arbol', '#1f7a22', '#5fb52e', .35), hoja_mat('arbusto', '#176a24', '#3f9a34', .3)]; osc = mat('copa_int', '#0f3d14', .9)
    PA = []
    for q in range(3):
        V, F = [], []; r = random.Random(q)
        for _ in range(420):
            x, y, a = r.uniform(-1.3, 1.3), r.uniform(-1.3, 1.3), r.uniform(0, 6.28); h = r.uniform(.45, 1.15); w = r.uniform(.035, .06); d = r.uniform(.1, .42); ca, sa = C(a), S(a); b = len(V); V += [(x - sa * w, y + ca * w, -.1), (x + sa * w, y - ca * w, -.1), (x + sa * w * .7 + ca * d * .35, y - ca * w * .7 + sa * d * .35, h * .6), (x - sa * w * .7 + ca * d * .35, y + ca * w * .7 + sa * d * .35, h * .6), (x + ca * d, y + sa * d, h)]; F += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
        me = bpy.data.meshes.new('pasto'); me.from_pydata(V, [], F); me.materials.append(ho[0]); PA.append(me)
    n = 0; y = .8
    while y < 150:
        st = 1.35 if y < 40 else 2.3; an = 13 if y < 45 else 16; x = A_ + 1.0 + (1.0 if y < 40 else 2.4)
        while x < A_ + an + (10 if y < 25 else 0):
            for s in (-1, 1): X, Y = s * (x + R.uniform(-.8, .8)), y + R.uniform(-.8, .8); inst('p', PA[n % 3], (X, Y, ladera(X, Y)), R.uniform(0, 6.28), R.uniform(.9, 1.3) * (st / 1.7), None); n += 1
            x += st
        y += st
    # árboles y arbustos
    tron = mat('tronco', '#4a2c18', .9, bump=1, bn=5); AR = []
    for q in range(3):
        r = random.Random(20 + q); bo = [((0, 0, 9.5), 3.6)] + [((3.0 * C(a) * r.uniform(.8, 1.1), 3.0 * S(a) * r.uniform(.8, 1.1), 8.2 + r.uniform(-.8, 1.4)), r.uniform(2.2, 2.9)) for a in [2 * PI * i / 7 for i in range(7)]] + [((1.2, -.8, 12), 2.4), ((-1.3, .8, 11.6), 2.3)]; me = follaje('arbol', bo, 9000 if hd else 3000, q, ho[1], osc, .62); AR.append(me)
    tr = junta('tronco', [tubo('t', [(0, 0, -1), (.1, 0, 2), (-.1, .1, 5), (.1, 0, 9)], [.75, .5, .42, .3], None, tron, 12), tubo('t', [(0, 0, 4), (1.4, .3, 6.5), (2.4, .4, 8)], [.25, .2, .1], None, tron, 8), tubo('t', [(0, 0, 4.6), (-1.3, -.4, 6.8), (-2.2, -.6, 8)], [.25, .2, .1], None, tron, 8)]); H['AR'] = (AR, tr)
    def arbol(x, y, z, s): inst('ar', AR[R.randrange(3)], (x, y, z), R.uniform(0, 6.28), s); inst('tr', tr, (x, y, z), R.uniform(0, 6.28), s)
    for i in range(22):
        for s in (-1, 1):
            y = 9 + i * 8.6 + R.uniform(-2, 2); x = s * (A_ + 13 + R.uniform(-1.5, 3)); arbol(x, y, ladera(x, y) - .4, R.uniform(.85, 1.2)); x = s * (A_ + 24 + R.uniform(-3, 5)); arbol(x, y + 3, ladera(x, y + 3) - .4, R.uniform(1.0, 1.45))
            if i < 14: x = s * (A_ + 38 + R.uniform(-4, 6)); arbol(x, y, ladera(x, y) - .4, R.uniform(1.1, 1.6))
    AB = [follaje('arbusto', [((0, 0, .7), 1.0), ((.8, .2, .5), .75), ((-.7, -.2, .55), .8), ((.1, .7, .5), .7)], 2600 if hd else 900, 40 + q, ho[2], osc, .27) for q in range(2)]; H['AB'] = AB
    for i in range(46):
        for s in (-1, 1): y = 2.6 + i * 3.6 + R.uniform(-1, 1); x = s * (A_ + 2.4 + R.uniform(0, 7)); inst('ab', AB[i % 2], (x, y, ladera(x, y) - .1), R.uniform(0, 6.28), R.uniform(.65, 1.2))
    # jardineras con flores
    made = mat('jardinera', ph='brown_planks_03', coord='Object', esc=.25, tinte='#d8a06a', brillo=1.1); FL = []
    for c in ('#e23fd0', '#8b3fe8', '#ffc52a', '#ffffff', '#ff6fae'):
        pe = mat('fl' + c, c, .5, sss=.1); L = [esfera('p', .10, None, pe, (.095 * C(w), .095 * S(w), 0), (1, .62, .28), 9, (0, -.3, w)) for w in [2 * PI * i / 5 for i in range(5)]] + [esfera('p', .055, None, mat('fc', '#ffdf4a', .6), (0, 0, .02), ns=8)]; bpy.context.view_layer.update(); FL.append(junta('flor', L))
    for s in (-1, 1):
        cx = s * (A_ + 4.3); caja('jar', (5.8, 2.3, .62), None, made, (cx, -1.6, .31), b=.06); caja('jt', (5.4, 1.9, .1), None, mat('tierra_j', '#2c1a10', 1, bump=1, bn=6), (cx, -1.6, .60), b=0)
        for i in range(330): inst('f', FL[R.randrange(5)], (cx + R.uniform(-2.65, 2.65), -1.6 + R.uniform(-.92, .92), .74 + R.uniform(0, .22)), rot=(R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 6)), s=R.uniform(.9, 1.45))
        [inst('ph', PA[i % 3], (cx - 2.2 + i * .9, -1.6 + R.uniform(-.5, .5), .6), i, .32) for i in range(6)]
    # faroles
    vid = mat('vidrio_farol', '#fff3d8', .35, emi=.55); fa = junta('farol', [tubo('f', [(0, 0, 0), (0, 0, 9.2)], .15, None, neg, 12), caja('b', (.9, .9, .5), None, neg, (0, 0, .25), b=.08), tubo('b2', [(0, 0, .5), (0, 0, .9), (0, 0, 1.1)], [.32, .26, .16], None, neg, 14), tubo('v', [(0, 0, 9.2), (0, 0, 10.5)], [.36, .58], None, vid, 18), tubo('t', [(0, 0, 10.5), (0, 0, 10.62), (0, 0, 10.95)], [.68, .66, .12], None, neg, 18), tubo('an', [(0, 0, 9.05), (0, 0, 9.22)], [.40, .42], None, neg, 18)])
    for x, y in ((8.6, -5.4), (-8.6, -5.4), (8.8, -17), (-8.8, -17), (24, -8), (-24, -8), (25, -26), (-25, -26)): inst('fa', fa, (x, y, 0))
    # letrero, portón del parque y torre
    g = nodo('regla', None, (-7.2, -3.6, 0)); tubo('pt', [(0, .06, 0), (0, .06, 3.2)], .09, g, neg); caja('pn', (2.9, .12, 1.98), g, mat('tabla', '#4a3322', .7), (0, 0, 3.6), b=.05); lamina('pl', 2.8, 1.91, g, mat('regla', tex=TX_() + 'regla.png', ru=.6), (0, -.07, 3.6)); g.rotation_euler = (0, 0, -.12)
    y, z = L_ + 1, H_
    for s in (-1, 1): caja('col', (1.5, 1.5, 11), None, mur, (s * 5.2, y, z + 5.5), b=.08); caja('cap', (2, 2, .6), None, hue, (s * 5.2, y, z + 11.2), b=.08)
    caja('din', (13, 1.2, 1.2), None, mur, (0, y, z + 10.2), b=.08); caja('pq', (7.6, .3, 2.2), None, mat('tabla'), (0, y - .7, z + 8.4), b=.06); lamina('pqt', 7.4, 1.95, None, mat('parque', tex=TX_() + 'parque.png', ru=.6), (0, y - .88, z + 8.4)); caja('meseta', (120, 40, 3), None, tie, (0, y + 19.5, z - 1.4), b=0)
    vt = bpy.data.materials.new('torre'); vt.use_nodes = True; T = vt.node_tree; b = T.nodes['Principled BSDF']; br = T.nodes.new('ShaderNodeTexBrick'); tc = T.nodes.new('ShaderNodeTexCoord'); mp = T.nodes.new('ShaderNodeMapping'); T.links.new(tc.outputs['UV'], mp.inputs[0]); mp.inputs['Scale'].default_value = (12, 66, 1); T.links.new(mp.outputs[0], br.inputs[0]); br.offset = 0; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 1; br.inputs['Row Height'].default_value = 1; br.inputs['Mortar Size'].default_value = .09; br.inputs['Color1'].default_value = lin('#3f74b4'); br.inputs['Color2'].default_value = lin('#5b93cf'); br.inputs['Mortar'].default_value = lin('#c4ccd4'); T.links.new(br.outputs[0], b.inputs['Base Color']); rr = T.nodes.new('ShaderNodeMapRange'); T.links.new(br.outputs[1], rr.inputs[0]); rr.inputs[3].default_value = .12; rr.inputs[4].default_value = .6; T.links.new(rr.outputs[0], b.inputs['Roughness']); b.inputs['Metallic'].default_value = .35
    g = nodo('torre', None, (-80, 260, 0)); g.scale = (.70, .70, .66); g.rotation_euler = (0, 0, -.42); caja('t1', (44, 44, 268), g, vt, (0, 0, 134), b=0); bl = mat('blanco_t', '#d4d8dc', .5); caja('t2', (48, 48, 6), g, bl, (0, 0, 270), b=.3); caja('t3', (32, 32, 34), g, vt, (0, 0, 290), b=0); caja('t4', (34, 34, 3), g, bl, (0, 0, 308), b=.2); tubo('t5', [(0, 0, 309), (0, 0, 350)], [.9, .3], g, bl); lamina('t6', 36, 8.8, g, mat('torres', tex=TX_() + 'torres.png', emi=.4), (0, -22.3, 256)); [tubo('t7', [(x, -22.6, 0), (x, -22.6, 268)], .7, g, mat('oro', '#d9a62e', .3, met=1), 8) for x in (-3, 3)]
    # calle y casas de enfrente
    caja('acera', (170, 2, .35), None, hue, (0, -34.4, .0), b=.05); caja('calle', (170, 9, .1), None, mat('asfalto', ph='asphalt_02', coord='Object', esc=.10, brillo=.98, tinte='#8f9096'), (0, -40, -.04), b=0); [caja('raya', (2.6, .22, .02), None, mat('raya', '#e6e2d4', .7), (x, -40, .02), b=0) for x in range(-60, 61, 6)]; caja('acera2', (170, 1.6, .35), None, hue, (0, -45.2, .0), b=.05); caja('cesped', (220, 90, .3), None, tie, (0, -91, -.1), b=0)
    for i in range(900):
        x, y = R.uniform(-34, 34), R.uniform(-70, -46.6)
        if not any(abs(x - cx) < 7.4 and -61 < y < -48.6 for cx in (-20, 0, 20)): inst('p', PA[i % 3], (x, y, 0), R.uniform(0, 6), R.uniform(.7, 1.0))
    def casa(cx, col, tej, pu):
        c = mat('pared' + col, ph='painted_plaster_wall', coord='Object', esc=.15, tinte=col, brillo=1.1); w = mat('marco_b', '#ece8de', .6); y = -55; caja('ca', (13, 11, 7.2), None, c, (cx, y, 3.6), b=.05); caja('zo', (13.3, 11.3, .8), None, hue, (cx, y, .4), b=.06); fy = y + 5.5
        t = mat('teja' + tej, ph='roof_tiles_14', coord='UV', esc=(4, 2.4, 1), tinte=tej, brillo=1.35, nor=1.2); V = [(cx - 7.6, y + 6.7, 6.7), (cx + 7.6, y + 6.7, 6.7), (cx + 7.6, y, 11.4), (cx - 7.6, y, 11.4), (cx - 7.6, y - 6.7, 6.7), (cx + 7.6, y - 6.7, 6.7)]; o = obj('te', malla('te', V, [(1, 0, 3, 2), (3, 4, 5, 2)], False, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0), (1, 0)]), None, t); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .35; q.offset = 1; V = [(cx - 6.5, y + 5.5, 7.1), (cx - 6.5, y - 5.5, 7.1), (cx - 6.5, y, 11.0)]; obj('hs', malla('hs', V + [(2 * cx - a, b, d) for a, b, d in V], [(0, 1, 2), (5, 4, 3)], False), None, c); caja('ch', (1.5, 1.5, 3), None, mat('ladrillo', '#8a4632', .9, bump=.5, bn=8), (cx + 3.6, y - 1, 11.2), b=.05)
        for x, a, h, z, m in [(cx, 2.7, 5.2, 3.4, mat('puerta' + pu, pu, .45, bump=.1, bn=4))] + [(cx + s * 4, 2.6, 2.7, 4.2, mat('vidrio', '#1a3350', .05, coat=1)) for s in (-1, 1)]:
            caja('pu', (a, .3, h), None, m, (x, fy + .02, z), b=.03)
            for dx in (-1, 1): caja('ma', (.26, .5, h + .5), None, w, (x + dx * (a / 2 + .06), fy + .1, z), b=.03)
            caja('ma', (a + .7, .52, .3), None, w, (x, fy + .1, z + h / 2 + .12), b=.03); caja('ma', (a + .7, .7, .22), None, w, (x, fy + .16, z - h / 2 - .06), b=.03)
            if h < 3: caja('ma', (.12, .4, h), None, w, (x, fy + .06, z), b=.01); caja('ma', (a, .4, .12), None, w, (x, fy + .06, z), b=.01)
        esfera('pom', .12, None, mat('oro', '#d9a62e', .3, met=1), (cx - .95, fy + .28, 3.3)); caja('gr', (3.8, 1.8, .4), None, hue, (cx, fy + 1, .2), b=.05); [inst('ab', AB[i % 2], (cx + x, fy + 1.1, 0), i, .8) for i, x in enumerate((-5.4, -3.4, 3.4, 5.4))]; caja('sen', (2.6, 4, .12), None, hue, (cx, fy + 3.0, .06), b=.03)
    casa(0, '#e2a665', '#a8503a', '#8c3a20'); casa(-20, '#b9a7c9', '#8c4636', '#2f5b4a'); casa(20, '#8fb4c4', '#9a4a34', '#70301e')
    for x, y, s in ((-10.5, -31, .95), (10.5, -31, .95), (-17, -13, 1.0), (23, -21, 1.0), (-31, -30, 1.1), (31, -30, 1.1), (-10, -64, 1.2), (11, -65, 1.1), (30, -63, 1.2), (-31, -62, 1.2)): arbol(x, y, 0, s); caja('alc', (3.4, 3.4, .5), None, made, (x, y, .2), b=.08) if y > -33 else None
    # banca
    g = H['banca'] = nodo('banca', None, (-12.6, -9.5, 0)); g.rotation_euler = (0, 0, 1.15); [caja('b', (5.4, .42, .14), g, made, (0, -.1 + .5 * i, 1.75), b=.04) for i in range(-1, 2)]; [caja('b', (5.4, .12, .42), g, made, (0, .78 + .07 * i, 2.3 + .55 * i), (-.12, 0, 0), b=.04) for i in range(2)]; [caja('b', (.18, 1.4, 1.7), g, neg, (x, .2, .85), b=.04) for x in (-2.3, 2.3)]
    # aves
    H['aves'] = []; na = mat('ave', '#17181c', .8)
    for i in range(13):
        a = nodo('ave', None, (0, 0, 0)); al = []
        for s in (-1, 1): q = obj('ala', malla('ala', [(0, -.4, 0), (0, .5, 0), (s * 1.5, .35, 0), (s * 2.5, -.25, 0)], [(0, 1, 2, 3)], False), a, na); al.append(q)
        esfera('cu', .32, a, na, (0, 0, 0), (.7, 2.3, .7), 10); H['aves'].append((a, al))
    return H
def TX_(): return Z.TX
def luz(hdr, rot=0, fu=1, sol=(.60, -.62, .78), e=5.2, col='#ffdfb0', ang=.012):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; i = N.new('ShaderNodeTexEnvironment'); i.image = img(hdr); c = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value[2] = rot; L.new(c.outputs['Generated'], m.inputs[0]); L.new(m.outputs[0], i.inputs[0]); b = N['Background']; b.inputs[1].default_value = fu
    # el sol del cielo se recorta: la luz directa la pone la lámpara
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'DARKEN'; x.inputs[0].default_value = 1; x.inputs[7].default_value = (4, 4, 4, 1); L.new(i.outputs[0], x.inputs[6]); h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = 1.25; L.new(x.outputs[2], h.inputs['Color']); L.new(h.outputs[0], b.inputs[0])
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = e; l.angle = ang; l.color = lin(col)[:3]; o = obj('sol', l); o.rotation_euler = Vector(sol).to_track_quat('Z', 'Y').to_euler(); l2 = bpy.data.lights.new('rebote', 'SUN'); l2.energy = .9; l2.angle = 1.2; l2.color = lin('#ffe8cf')[:3]; o2 = obj('rebote', l2); o2.rotation_euler = Vector((-.5, .75, .55)).to_track_quat('Z', 'Y').to_euler(); return o
