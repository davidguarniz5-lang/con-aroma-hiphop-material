"""El parque de la cima: la banca, la flor amarilla y el recuerdo del abuelo"""
from verde import *; from reparto import *
import random; R = random.Random(6); V_ = Verde(7000); AV = Aves(7); K.cielo(rot=2.6)
pav = mat('plaza', ph='concrete_pavers_02', coord='Object', esc=.105, tinte='#d8c6b4', brillo=1.09, contraste=.10, nor=1.5); neg = mat('hierro', '#0d0e10', .32, met=.7); ban = mat('banca_p', ph='brown_planks_03', coord='Object', esc=.3, tinte='#8a5436', brillo=1.0); pie = mat('piedra', ph='rock_wall_10', coord='Object', esc=.25, tinte='#e6d0b0', brillo=1.25)
caja('sen', (120, 13.5, .5), None, pav, (0, -5.6, -.25), b=0); caja('campo', (900, 700, .4), None, V_.tierra, (0, 200, -.35), b=0); caja('campo2', (900, 90, .4), None, V_.tierra, (0, -58, -.35), b=0)
V_.pasto(-34, 34, 1.4, 5.5, 520, 1.0, 1.7, no=[(-6.6, -3.6, 2.0, 5.0)]); V_.pasto(-44, 44, 5.5, 40, 1500, 1.4, 2.6); V_.pasto(-30, 30, -20, -12.6, 420, .8, 1.3); V_.pasto(-5.8, 5.4, 1.2, 2.2, 60, .7, 1.1)
g = BN = nodo('banca', None, (-1.4, -.6, 0)); g.rotation_euler = (0, 0, PI / 2); [caja('b', (6.4, .46, .18), g, ban, (0, -.35 + .5 * i, 1.72), b=.04) for i in range(-1, 3)]; [caja('b', (6.4, .15, .48), g, ban, (0, 1.12 + .08 * i, 2.35 + .60 * i), (-.12, 0, 0), b=.04) for i in range(3)]; [caja('b', (.3, 2.0, 1.66), g, neg, (x_, .2, .83), b=.05) for x_ in (-2.8, 2.8)]; [caja('b2', (.24, .24, 2.6), g, neg, (x_, 1.24, 2.7), (-.12, 0, 0), b=.04) for x_ in (-2.8, 2.8)]
for x, y, e in ((-7.5, 17, 1.0), (6.5, 24, 1.05), (15, 19, 1.1), (-19, 21, 1.2), (26, 27, 1.3), (-31, 30, 1.4), (0.5, 38, 1.2), (12, 42, 1.4), (-13, 41, 1.4), (36, 38, 1.5)): V_.arbol(x, y, e)
for i in range(70): x, y = R.uniform(-110, 110), R.uniform(55, 150); V_.arbol(x, y, R.uniform(1.0, 1.7))
[V_.arbusto(x, y, e) for x, y, e in ((-12, 6.5, 1.6), (-9.6, 7.6, 1.2), (9.5, 7.0, 1.2), (13, 6.4, 1.6), (4.8, 12, 1.4), (-3.4, 12.5, 1.3), (19, 9, 1.8))]; V_.farol([(-6.6, 3.6), (17.6, 5.2), (31, 2), (-24, 2)])
g = nodo('fuente', None, (7.6, 10.5, 0)); tubo('fu', [(0, 0, 0), (0, 0, .5), (0, 0, .7), (0, 0, 2.7), (0, 0, 3.1), (0, 0, 3.6)], [1.1, 1.0, .45, .35, .7, 2.1], g, pie, 32); tubo('ag', [(0, 0, 3.44), (0, 0, 3.52)], [1.95, 1.95], g, mat('agua', '#6fc4e0', .04, coat=1), 32); tubo('ma', [(0, 0, 0), (0, 0, .7)], [3.3, 3.3], g, pie, 36); tubo('ma2', [(0, 0, .6), (0, 0, .74)], [2.95, 2.95], g, mat('agua'), 36); PJ = [mueve(nodo(f'pj{i}')) for i in range(2)]
for q in PJ: esfera('pc', .34, q, mat('pajaro', '#e8503a', .6), (0, 0, .3), (.8, 1.25, .85), 14); esfera('ph', .22, q, mat('pajaro'), (0, -.32, .62), ns=12); tubo('pp', [(0, -.52, .60), (0, -.72, .57)], [.06, .01], q, mat('pico', '#ffb52a', .5), 8); caja('pa', (.26, .5, .06), q, mat('pajaro2', '#a8301e', .6), (0, .52, .40), (.3, 0, 0), b=.02)
FL = []
for c in ('#e23fd0', '#8b3fe8', '#ffc52a', '#ffffff', '#ff6fae'): pe = mat('fl' + c, c, .5, sss=.1); L = [esfera('p', .13, None, pe, (.12 * C(w), .12 * S(w), 0), (1, .62, .28), 9, (0, -.3, w)) for w in [2 * PI * i / 5 for i in range(5)]] + [esfera('p', .07, None, mat('fc', '#ffdf4a', .6), (0, 0, .02), ns=8)]; FL.append(junta('flor', L))
for i in range(330): x, y = R.uniform(-22, 24), R.uniform(1.6, 9); P.inst('f', FL[R.randrange(5)], (x, y, R.uniform(.8, 1.5)), rot=(R.uniform(-.6, .2), R.uniform(-.4, .4), R.uniform(0, 6)), s=R.uniform(.9, 1.5))
# girasoles que la abuela ha dejado cada año sobre la banca
gir = []
for i in range(4): f = flor(None, (-1.9 + .34 * i, -3.0 - .16 * (i % 2), 1.98)); f.rotation_euler = (1.35, .15 * i, 1.9 + .28 * i); f.scale = (1.25,) * 3; gir += sub(f)
# la torre al fondo
vt = bpy.data.materials.new('torre_l'); vt.use_nodes = True; T_ = vt.node_tree; b = T_.nodes['Principled BSDF']; br = T_.nodes.new('ShaderNodeTexBrick'); tc = T_.nodes.new('ShaderNodeTexCoord'); T_.links.new(tc.outputs['UV'], br.inputs[0]); br.offset = 0
for q, v in (('Scale', 1), ('Brick Width', 1), ('Row Height', 1), ('Mortar Size', .06)): br.inputs[q].default_value = v
br.inputs['Color1'].default_value = lin('#3f74b4'); br.inputs['Color2'].default_value = lin('#6f9fd0'); br.inputs['Mortar'].default_value = lin('#cfd6dc'); T_.links.new(br.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .2; b.inputs['Metallic'].default_value = .35
TG = nodo('torre', None, (-27, 150, -4)); TG.rotation_euler = (0, 0, .5); TO = []
for (x0, y0), (x1, y1) in (((-15, -15), (15, -15)), ((15, -15), (15, 15)), ((15, 15), (-15, 15)), ((-15, 15), (-15, -15))): TO.append(obj('tf', malla('tf', [(x0, y0, 0), (x1, y1, 0), (x1, y1, 210), (x0, y0, 210)], [(0, 1, 2, 3)], False, [(0, 0), (12, 0), (12, 70), (0, 70)]), TG, vt))
for x in (-3, 3): TO.append(tubo('tr', [(x, -15.4, 0), (x, -15.4, 210)], .5, TG, mat('oro_p', '#d9a62e', .3, met=1), 8))
es = mat('esc_l', '#6a4a2c', .7)
for i in range(16): z0 = i * 13; a, c = ((15.6, -15), (15.6, 15)) if i % 2 == 0 else ((15.6, 15), (15.6, -15)); TO.append(tubo('te', [(a[0], a[1], z0), (c[0], c[1], z0 + 13)], .7, TG, es, 6))
gente()
av = protagonista(['n600', 'n0']); ab = abuela(['n9800', 'v9800', 'g9800'], ('abuela', 'abuela_risa', 'abuela_viva', 'dormido'))
abu = gente_('abu', (), ('risa', 'feliz'), piel='#e6c0a0', sup='#6a3a22', pan='#2a201c', pelo='corto', pcol='#c9ccd0', manga='#6a3a22'); gafas(abu); [tubo('fle', [(-.62, -.05 + .1 * i, 1.0), (-.70, -.15 + .1 * i, .55)], [.13, .06], abu.cab, mat('pelo_#c9ccd0'), 8) for i in range(3)]; [tubo('fle', [(.62, -.05 + .1 * i, 1.0), (.70, -.15 + .1 * i, .55)], [.13, .06], abu.cab, mat('pelo_#c9ccd0'), 8) for i in range(3)]
for i in range(4):
    for j in range(3): x, z = -.66 + .44 * i, .55 + .55 * j; o = obj('ro', malla('ro', [(x, -.535, z - .26), (x + .20, -.535, z), (x, -.535, z + .26), (x - .20, -.535, z)], [(0, 1, 2, 3)], False), abu.tor, mat('rombo', '#b8763c' if 1 else '', .8))
loft('cue', [(1.55, .36, .05, 0, -.50), (1.98, .30, .05, 0, -.51)], abu.tor, mat('camisa_a', '#f2ece0', .8), e=3, tapa=.02); fa = flor(abu.mu[1], (0, -.12, -.25)); FA = sub(fa); fa.scale = (1.25,) * 3; ab.fl.scale = (1.25,) * 3
em = senor(['n3'], ('feliz',)); m1 = gente_('m1', ['n10'], ('feliz',), piel='#e6bd98', sup='#d9c8d6', manga='#a6a2b4', pan='#2d5a9c', w=1.0); pelo_largo(m1, '#7a2a14'); FI = [gente_('q%d' % i, [v], ('feliz', 'risa')[i % 2:], piel=PAL[i][0], sup=PAL[i][1], pan=PAL[i][2], pelo=PAL[i][3], pcol=PAL[i][4]) for i, v in enumerate(('n17', 'n0', 'n7', 'n14', 'n17', 'n5', 'n9', 'n12'))]
PIPE, PIC = pipe3d(); K.ELENCO['pipe'] = PIPE; TOR_ = [o for o in TO]
def base(t, torre=False, flores=True):
    ver(TOR_, torre); ver(gir, flores); ver(FA, False); ver(sub(BN), True); con_flor(ab, True); AV.vuela(t, 10, 90, 46, 22); av.mini.rotation_euler = (0, .04 * S(t * 3), .1 * S(t * 1.7))
    for i, q in enumerate(PJ): h = .5 * max(0, S(t * 5 + i * 2)) ** 3; q.location = (7.6 + (1.7 if i else -1.6), 10.4 - i * .9, 3.62 + h); q.rotation_euler = (.35 * max(0, S(t * 7 + i)), 0, (-1.2 if i else 1.0) + .3 * S(t * 2 + i))
AX, AY = -1.2, -.6
def abu_banca(t, rz=PI / 2, **kw): sentado(ab, AX, AY, 1.66, rz, t, sep=1.0, **kw)
def recuerdo(t, m):
    """el abuelo entrega la flor: pasa de su mano a la de ella"""
    k = ss(m - .75, m - .1, t); e = ss(m + .05, m + .55, t); con_flor(ab, t >= m); ver(FA, t < m); cara(ab, 'abuela_viva' if t > m - .4 else 'abuela'); cara(abu, 'risa' if t > m - .2 else 'feliz'); apaga(ab)
    p, a = lerp(lerp(.45, 1.15, k), .42, e), lerp(.30, 1.75, e); abu_banca(t, br=((p, .10, -.12 - .16 * e), (.45, .12, 0)), an=(a, .55), cab=(-.10 + .14 * e + .04 * S(t * 2), .10 * e, -.12)); ab.fl.rotation_euler = (p + a - .22 * e, 0, 0)
    parado(abu, AX + 3.95, AY - .05, 0, -PI / 2 - .10, t, br=((.05, .16, 0), (lerp(.2, 1.10, k) - .7 * ss(m + .3, m + .8, t), .10, .1)), an=(.2, .55), cab=(.12, 0, .05 * S(t * 2)), tor=(-.10 * k, 0, 0)); fa.rotation_euler = (1.62, 0, 0)
@T(29)
def _(t, u, d): base(t, flores=False); recuerdo(t, F_(1195)); camara((lerp(.9, 1.0, u / d), lerp(-20.4, -19.4, u / d), 3.8), (.7, 0, 4.5), 40, ap=5, f=(1, -.6, 4), t=t)
@T(30)
def _(t, u, d): base(t, flores=False); recuerdo(t, F_(1195)); cara(ab, 'abuela_viva' if u < .8 else 'dormido'); camara((lerp(1.0, 1.1, u / d), lerp(-13.4, -12.4, u / d), 4.2), (.75, 0, 4.4), 40, ap=3.6, f=(1, -.6, 4), t=t)
def huele(t, u, saluda=99):
    k = ss(.1, .55, u) * (1 - .55 * ss(1.0, 1.4, u)); w = ss(saluda, saluda + .3, u); p, a = lerp(.50, .44, k), lerp(1.35, 1.82, k); abu_banca(t, br=((p, .10, -.18 - .12 * k), (.45 + 1.5 * w, .12 + .3 * w, 0)), an=(a, .55 + .35 * S(t * 11) * w), cab=(lerp(-.02, .14, k), .08 * S(t * 1.8), -.10 * k), tor=(-.05 * k, 0, .03 * S(t * 1.8))); ab.fl.rotation_euler = (p + a - .30 * k, .05 * S(t * 2.3), 0); cara(ab, 'dormido' if .35 < u < 1.05 else 'abuela_viva')
@T(31)
def _(t, u, d): base(t); huele(t, u); apaga(ab); camara((lerp(.5, .6, u / d), lerp(-20.0, -18.8, u / d), 3.9), (.4, 0, 4.6), 40, ap=5, f=(-1, -.6, 4), t=t)
@T(79)
def _(t, u, d): base(t); huele(t, u); sal(ab, 'n9800'); camara((lerp(2.0, 1.8, u / d), lerp(-18.6, -17.6, u / d), 3.7), (.3, 0, 4.5), 40, ap=5, f=(-1, -.6, 4), t=t)
@T(80)
def _(t, u, d):
    base(t, True); m = F_(2904); cara(ab, 'abuela_viva' if t < m else 'abuela_risa'); saldo_en(ab, t, [(m, 'g9800', 'g9800', 9)], 'v9800'); abu_banca(t, PI / 2 - .55, br=((.42 + .5 * ss(m, m + .2, t), .14, -.05), (.42 + .5 * ss(m, m + .2, t), .14, 0)), an=(.5, .5), cab=(-.10, .05 * S(t * 2), .30)); con_flor(ab, False); sal(av, 'n600'); k = ss(m - .1, m + .15, t); parado(av, AX + 4.6, AY - .5, 0, -PI / 2 + .30, t, br=((.05 + 1.2 * k, .2, 0), (.05, .2, 0)), an=(.2 + .4 * k, .2), cab=(.10, .06 * S(t * 2.5), -.05))
    PIPE.location = (-4.9, 3.9, .02); PIPE.rotation_euler = (0, 0, .45); PIC.rotation_euler = (.04 * S(t * 2), .08 * S(t * 3), .2 + .3 * ss(.4, .9, u)); camara((lerp(4.4, 4.1, u / d), lerp(-20.4, -19.4, u / d), 3.4), (.4, 0, 5.4), 44, t=t)
@T(81)
def _(t, u, d):
    base(t, flores=False); ver(sub(BN), False); sal(em, 'n3'); sal(m1, 'n10'); parado(em, -2.1, -9.4, 0, -PI / 2 - .55, t, 1, cab=(0, 0, .10 * S(t))); parado(m1, 1.5, -7.4, 0, -PI / 2 + .45, t, 2, cab=(.02 * S(t * 2), .04 * S(t * 1.5), .08 * S(t * 1.3)))
    for i, k in enumerate(FI): sal(k, k.sal0); q = .06 * abs(S(t * (3 + i % 3) + i)); parado(k, (-3.7, 4.4, -1.8, 3.1, .1, -4.9, 5.4, 1.5)[i], (-3.2, -4.6, -1.4, -1.2, -3.6, -.2, -1.6, .6)[i], q, (.5, -.5, .35, -.25, -.7, .1, -.45, -.6)[i], t, i)
    camara((lerp(-.5, -.1, u / d), lerp(-23.2, -22.4, u / d), 4.6), (.1, -7, 5.0), 37, ap=5, f=(0, -8, 4), t=t)
