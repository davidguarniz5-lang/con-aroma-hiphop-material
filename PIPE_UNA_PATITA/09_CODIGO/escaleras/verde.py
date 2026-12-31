"""Vegetación, aves, faroles y utilidades que comparten los escenarios"""
import random
from cine import *; import cine as K, pueblo as P; from pueblo import junta
class Verde:
    def __init__(k, hojas=6000, sem=4):
        k.R = random.Random(sem); k.oh = [P.hoja_mat('arbusto_v', '#176a24', '#3f9a34', .3), P.hoja_mat('arbol_v', '#1f7a22', '#5fb52e', .35), P.hoja_mat('pasto_v', '#3f8a1e', '#8cc63a', .4)]; co = mat('copa_int', '#0f3d14', .9)
        k.AR = [P.follaje('arbolv%d' % q, [((0, 0, 9.4), 3.6)] + [((3.0 * C(a), 3.0 * S(a), 8.2 + .5 * S(a * 3 + q)), 2.6) for a in [2 * PI * i / 7 for i in range(7)]] + [((1.0, -.8, 11.9), 2.4), ((-1.2, .8, 11.4), 2.3)], hojas, q, k.oh[1], co, .62) for q in range(2)]; tr = mat('tronco', '#4a2c18', .9, bump=1, bn=5)
        k.TR = junta('tronco', [tubo('t', [(0, 0, -1), (.1, 0, 2), (-.1, .1, 5), (.1, 0, 9)], [.75, .5, .42, .3], None, tr, 10), tubo('t', [(0, 0, 4), (1.4, .3, 6.5), (2.4, .4, 8)], [.25, .2, .1], None, tr, 8), tubo('t', [(0, 0, 4.6), (-1.3, -.4, 6.8), (-2.2, -.6, 8)], [.25, .2, .1], None, tr, 8)])
        k.AB = P.follaje('arbv', [((0, 0, .7), 1.0), ((.6, .2, .8), .75), ((-.6, -.2, .8), .8), ((.1, .5, .6), .7)], 2600, 3, k.oh[0], co, .24); k.PG = []
        for q in range(2):
            V, F = [], []; r = random.Random(q)
            for _ in range(420): x, y, a = r.uniform(-1.3, 1.3), r.uniform(-1.3, 1.3), r.uniform(0, 6.28); h = r.uniform(.45, 1.15); w = r.uniform(.035, .06); d = r.uniform(.1, .42); ca, sa = C(a), S(a); b = len(V); V += [(x - sa * w, y + ca * w, -.1), (x + sa * w, y - ca * w, -.1), (x + sa * w * .7 + ca * d * .35, y - ca * w * .7 + sa * d * .35, h * .6), (x - sa * w * .7 + ca * d * .35, y + ca * w * .7 + sa * d * .35, h * .6), (x + ca * d, y + sa * d, h)]; F += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
            me = bpy.data.meshes.new('pastov'); me.from_pydata(V, [], F); me.materials.append(k.oh[2]); k.PG.append(me)
        k.tierra = mat('tierra', '#3f7a24', .95, bump=.6, bn=3)
    def arbol(k, x, y, e=1, z=0): P.inst('ar', k.AR[k.R.randrange(2)], (x, y, z), k.R.uniform(0, 6), e); P.inst('tr', k.TR, (x, y, z), 0, e)
    def arbusto(k, x, y, e=1, z=0): P.inst('ab', k.AB, (x, y, z), k.R.uniform(0, 6), e)
    def pasto(k, x0, x1, y0, y1, n, a=.9, b=1.4, z=-.05, no=None):
        for i in range(n):
            x, y = k.R.uniform(x0, x1), k.R.uniform(y0, y1)
            if no and any(p[0] < x < p[1] and p[2] < y < p[3] for p in no): continue
            P.inst('p', k.PG[i % 2], (x, y, z), k.R.uniform(0, 6), k.R.uniform(a, b))
    def farol(k, L):
        neg = mat('hierro', '#0d0e10', .32, met=.7); fav = mat('vidrio_farol', '#fff3d8', .35, emi=.55); fa = junta('farol', [tubo('f', [(0, 0, 0), (0, 0, 8.6)], .14, None, neg, 12), caja('b', (.9, .9, .5), None, neg, (0, 0, .25), b=.08), esfera('v', .52, None, fav, (0, 0, 9.0), ns=18)]); [P.inst('fa', fa, (x, y, 0)) for x, y in L]
class Aves:
    def __init__(k, n=11):
        k.L = []
        for i in range(n):
            a = nodo('ave'); al = [obj('ala', malla('ala', [(0, -.4, 0), (0, .5, 0), (s * 1.5, .35, 0), (s * 2.5, -.25, 0)], [(0, 1, 2, 3)], False), a, mat('ave', '#17181c', .8)) for s in (-1, 1)]; esfera('cu', .32, a, mat('ave'), (0, 0, 0), (.7, 2.3, .7), 10); k.L.append((a, al)); mueve(a, *al)
    def vuela(k, t, cx, cy, cz, r=22):
        for i, (a, al) in enumerate(k.L): q_ = random.Random(i); w = .24 + .1 * q_.random(); an = q_.uniform(0, 6.28) + t * w; q = r * q_.uniform(.5, 1.5); a.location = (cx + q * C(an) * 1.4, cy + q * S(an), cz + q_.uniform(-6, 9)); a.rotation_euler = (0, 0, an); f = .5 * S(t * 11 + i * 2); al[0].rotation_euler = (0, f, 0); al[1].rotation_euler = (0, -f, 0)
    def guarda(k): [a.__setattr__('location', (0, 0, -60)) for a, _ in k.L]
def rotulo(n, tx, w, h, p, rz=0, par=None, esp=.16, marco='#4a3322', emi=.12):
    g = nodo(n, par, p); g.rotation_euler = (0, 0, rz); caja(n + 'c', (w + .24, esp, h + .24), g, mat('marco' + marco, marco, .55), (0, 0, 0), b=.05); return g, {q: [lamina(n + q, w, h, g, mat(q, tex=f'{Z.TX}{q}.png', ru=.5, emi=emi), (0, -esp / 2 - .02, 0))] for q in tx}
def apaga(k): muestra(k.sd, None); k.sv = None
def noche(col='#27324a', f=.35): s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = lin(col); b.inputs[1].default_value = f
def foco_(n, p, m, e, col, t, tipo='AREA'):
    l = bpy.data.lights.new(n, tipo); l.energy = e; l.color = lin(col)[:3]
    if tipo == 'AREA': l.shape = 'DISK'; l.size = t
    else: l.shadow_soft_size = t
    o = obj(n, l, None, None, p)
    if tipo == 'AREA': o.rotation_euler = (Vector(m) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    LUZ[n] = l; return o
F_ = lambda f: f / FPS
