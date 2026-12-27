"""La casa de la familia: sala con el sillón, litera de los niños y comedor con el calendario"""
from verde import *; from reparto import *
import random; R = random.Random(2); noche('#5a6a8a', .75)
par_ = mat('pared_c', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#f6dcb0', brillo=1.16); mad = mat('madera_c', ph='laminate_floor_02', coord='Object', esc=.16, tinte='#e08a4a', brillo=1.05); osc = mat('madera_o', ph='brown_planks_07', coord='Object', esc=.25, tinte='#a2553a', brillo=.95); pue = mat('puerta_c', '#7a3c1e', .42, bump=.2, bn=6, coat=.2); neg = mat('hierro', '#0d0e10', .32, met=.7); mor = mat('sillon', '#6a35a8', .85, bump=.35, bn=70); mor2 = mat('sillon2', '#7d45be', .85, bump=.35, bn=70); oro = mat('oro_c', '#d9a62e', .3, met=1); bla = mat('sabana', '#f4f1ea', .85, bump=.25, bn=8); azu = mat('pared_a', ph='painted_plaster_wall', coord='Object', esc=.12, tinte='#7f97a8', brillo=.95); lit = mat('litera', '#6a1f16', .38, bump=.25, bn=7, coat=.3); pan = mat('pantalla', '#ffe2a8', .7, emi=2.6)
def lampara(x, y, n, alto=8.6, e=420):
    tubo('la', [(x, y, 0), (x, y, alto - 1)], .10, None, oro, 10); tubo('lb', [(x, y, 0), (x, y, .18)], [.9, .8], None, oro, 24); tubo('lp', [(x, y, alto - 1.3), (x, y, alto + .4)], [1.25, .80], None, pan, 28); foco_(n, (x, y - .2, alto + .9), None, e, '#ffb964', .5, 'POINT'); foco_(n + '2', (x, y, alto - 1.9), None, e * .8, '#ffb964', .5, 'POINT')
# ---- sala
caja('piso', (46, 70, .5), None, mad, (0, -21, -.25), b=0); caja('fondo', (46, .5, 17), None, par_, (0, 8.2, 8.5), b=0); caja('izq', (.5, 40, 17), None, par_, (-15.5, -6, 8.5), b=0); caja('der', (.5, 40, 17), None, par_, (17.5, -6, 8.5), b=0); caja('techo', (46, 40, .5), None, mat('techo_c', '#d9bd92', .8), (0, -6, 17.2), b=0); caja('zoc', (46, .2, .7), None, osc, (0, 7.9, .35), b=.03); caja('cor', (46, .3, .5), None, osc, (0, 7.9, 16.6), b=.05)
RE, DE, X0 = .62, 1.12, -7.0; NE = 10; HP = NE * RE
for i in range(1, NE + 1): x = X0 + (i - .5) * DE; caja('esc', (DE, 3.6, i * RE), None, mad, (x, 6.2, i * RE / 2), b=.02); caja('hue', (DE + .12, 3.75, .14), None, osc, (x - .05, 6.15, i * RE + .02), b=.03)
XP = X0 + NE * DE; caja('plat', (17.5 - XP, 3.6, HP), None, mad, ((17.5 + XP) / 2, 6.2, HP / 2), b=.02); caja('plh', (17.5 - XP, 3.75, .14), None, osc, ((17.5 + XP) / 2, 6.15, HP + .02), b=.03)
for i in range(0, NE + 1, 2): x = X0 + (i - .5) * DE; tubo('bar', [(x, 4.5, max(0, i) * RE), (x, 4.5, i * RE + 2.9)], .09, None, neg, 8)
tubo('pas', [(X0 - .5 * DE, 4.5, 2.9), (XP - .5 * DE, 4.5, HP + 2.9), (XP + .4, 4.5, HP + 2.9)], .13, None, neg, 10)
def puerta(x, y, z, w=3.0, h=6.4): caja('pu', (w, .25, h), None, pue, (x, y, z + h / 2), b=.04); [caja('pm', (w * .7, .1, h * q), None, mat('puerta_c2', '#6a3218', .45), (x, y - .14, z + h * c), b=.05) for q, c in ((.36, .72), (.36, .26))]; [caja('mr', (.3, .45, h + .3), None, osc, (x + s * (w / 2 + .12), y, z + h / 2), b=.03) for s in (-1, 1)]; caja('mr', (w + .6, .45, .32), None, osc, (x, y, z + h + .15), b=.03); esfera('po', .16, None, oro, (x + w / 2 - .4, y - .3, z + h * .47))
puerta(8.4, 7.9, HP); rotulo('rec', ['t_recamara'], 3.5, 1.9, (8.4, 7.75, HP + 8.2), emi=.05)
for x, z, w, h, c in ((-10.5, 9.6, 2.6, 3.2, '#d8894a'), (-6.6, 11.0, 2.0, 2.4, '#5f8f6a'), (-3.0, 12.6, 1.8, 1.8, '#c9a24a')): caja('cu', (w, .2, h), None, osc, (x, 7.85, z), b=.05); caja('cu2', (w - .5, .22, h - .5), None, mat('lien' + c, c, .8, bump=.6, bn=3), (x, 7.8, z), b=.02)
g = SIL = nodo('sillon', None, (0, 0, 0)); caja('ba', (15.2, 3.2, 1.1), g, mor, (0, 1.5, .75), b=.25); caja('es', (15.2, 1.2, 3.8), g, mor, (0, 2.6, 2.5), b=.45, seg=5); [caja('br', (1.3, 3.6, 2.9), g, mor, (s * 8.1, 1.2, 1.65), b=.45, seg=5) for s in (-1, 1)]; [caja('co', (2.94, 2.6, .62), g, mor2, (-5.9 + 2.95 * i, 1.0, 1.42), b=.22, seg=4) for i in range(5)]; [caja('co', (2.94, .8, 2.3), g, mor2, (-5.9 + 2.95 * i, 1.9, 2.9), (-.12, 0, 0), b=.30, seg=4) for i in range(5)]; [tubo('pt', [(x, y, 0), (x, y, .3)], .18, g, neg, 10) for x in (-7.8, 7.8) for y in (-.9, 2.6)]
def tapete(x, y, w, h, m): lamina('tap', w, h, None, m, (x, y, .05), (-PI / 2, 0, 0)); caja('tapb', (w + .1, h + .1, .06), None, mat('borde_t', '#6a1410', .95), (x, y, .015), b=.02)
tapete(0, -7.0, 17, 11, mat('t_alfombra', tex=f'{Z.TX}t_alfombra.png', ru=.95)); lampara(-11.8, 3.4, 'l1', 9.4, 520); lampara(12.6, 1.8, 'l3', 8.4, 300)
caja('mes', (2.4, 2.4, 2.0), None, osc, (-11.8, -1.2, 1.0), b=.08); tubo('mat', [(-11.8, -1.2, 2.0), (-11.8, -1.2, 2.5), (-11.8, -1.2, 2.9)], [.5, .7, .62], None, mat('barro_c', '#c8602c', .7), 20)
foco_('k1', (-10, -19, 15), (1, 2, 3), 6200, '#ffdcae', 5); foco_('k2', (13, -17, 10), (0, 2, 4), 1300, '#a8c0ff', 6)
# ---- cuarto de la litera
B = 60
caja('piso2', (34, 70, .5), None, mad, (B, -21, -.25), b=0); caja('fon2', (34, .5, 16), None, par_, (B, 8.2, 8), b=0); caja('d2', (.5, 34, 16), None, par_, (B + 10.5, -4, 8), b=0); caja('i2', (.5, 34, 16), None, par_, (B - 13, -4, 8), b=0); caja('t2', (34, 34, .5), None, mat('techo_c'), (B, -4, 15.8), b=0)
def litera(cx, y, cart=True, esc=1):
    for x in (-6.2, 6.2):
        for yy in (-2.2, 2.4): caja('po', (.55, .55, 11.2), None, lit, (cx + x, y + yy, 5.6), b=.06)
    for z in (1.6, 6.9):
        [caja('la', (12.4, .32, 1.0), None, lit, (cx, y + yy, z), b=.06) for yy in (-2.2, 2.4)]; [caja('lb', (.32, 4.6, 1.0), None, lit, (cx + x, y + .1, z), b=.06) for x in (-6.2, 6.2)]; caja('col', (11.9, 4.2, .85), None, bla, (cx, y + .1, z + .7), b=.25, seg=4); caja('cob', (7.2, 4.35, .30), None, mat('cobija', '#4a7ab8', .9, bump=.4, bn=40), (cx + 2.2, y + .1, z + 1.05), b=.12, seg=4); caja('alm', (2.6, 3.0, .7), None, bla, (cx - 4.4, y + .1, z + 1.35), b=.30, seg=5)
    [caja('ba', (12.4, .22, .35), None, lit, (cx, y - 2.2, z), b=.04) for z in (8.6, 9.5)]; [caja('esl', (.22, .3, 7.6), None, lit, (cx + 4.4 + s * .75, y - 2.65, 4.4), b=.03) for s in (-1, 1)]; [caja('esp', (1.5, .22, .22), None, lit, (cx + 4.4, y - 2.65, .9 + i * 1.15), b=.03) for i in range(7)]
    if cart: rotulo('pn', ['t_pornoche'], 3.5, 2.1, (cx - .2, y - 2.55, 9.6), emi=.35, marco='#d89a3c')
litera(B - 1.2, 4.6); lm = nodo('apl', None, (B + 5.0, 1.8, 8.2)); esfera('bo', .55, lm, pan, (0, 0, 0)); tubo('bp', [(0, .3, .2), (0, .8, .3)], .10, lm, oro, 8); foco_('l2', (B + 4.6, .2, 8.2), None, 420, '#ffc074', .5, 'POINT'); tubo('tr', [(B - .5, -6.2, .02), (B - .5, -6.2, .10)], [5.2, 5.1], None, mat('tapete_a', '#e8b838', .95, bump=.8, bn=40), 48); esfera('pel', .9, None, mat('pelota', '#e84a2c', .35, coat=.4), (B + 4.8, -8.6, .9)); foco_('k3', (B - 9, -19, 14), (B, 3, 4), 5600, '#ffddb0', 5); foco_('k4', (B + 9.5, -17, 8), (B, 2, 4), 1000, '#a8c0ff', 5)
for x, z, c in ((-9.6, 8.6, '#3aa0d8'), (7.9, 11.4, '#58b45a')): caja('po', (2.6, .1, 3.4), None, mat('afi' + c, c, .6), (B + x, 7.9, z), b=.02); esfera('po2', .75, None, mat('afi2', '#ffd84a', .6), (B + x, 7.85, z + .3), (1, .1, 1), 20)
# ---- comedor
D = -60
caja('piso3', (40, 70, .5), None, mad, (D, -21, -.25), b=0); wy = 4.2
caja('p1', (16, .6, 16), None, par_, (D + 7.6, wy, 8), b=.03); caja('p2', (10, .6, 16), None, par_, (D - 12.2, wy, 8), b=.03); caja('p3', (6.8, .56, 5.6), None, par_, (D - 3.8, wy, 13.2), b=0); [caja('mrc', (.5, .9, 10.4), None, osc, (D + x, wy, 5.2), b=.05) for x in (-.55, -7.15)]; caja('mrc', (7.2, .9, .5), None, osc, (D - 3.85, wy, 10.5), b=.05)
caja('fon3', (30, .5, 16), None, azu, (D - 4, 17, 8), b=0); caja('i3', (.5, 13, 16), None, azu, (D - 15, 10.6, 8), b=0); caja('t3', (40, 44, .5), None, mat('techo_c'), (D, -2, 16.2), b=0); caja('d3', (.5, 40, 16), None, par_, (D + 13.5, -4, 8), b=0); litera(D - 4.5, 13.4)
KG = nodo('cale', None, (D + 3.9, wy - .36, 7.9)); KD = {f't_cal{i}': [lamina(f'cal{i}', 4.6, 6.44, KG, mat(f't_cal{i}', tex=f'{Z.TX}t_cal{i}.png', ru=.65), (0, -.03, 0), curva=.02)] for i in range(6)}; caja('calp', (4.6, .03, 6.44), KG, mat('papel', '#f3eee2', .8), (0, .03, 0), b=0); esfera('chi', .14, KG, neg, (0, -.10, 3.45), ns=14)
MS = nodo('mesa', None, (D - 1.6, -3.4, 0)); ME = sub(MS); mt = mat('t_mantel', tex=f'{Z.TX}t_mantel.png', ru=.85); caja('ta', (12.4, 5.6, .3), MS, osc, (0, 0, 2.15), b=.05); caja('tm', (12.6, 5.8, .10), MS, mt, (0, 0, 2.36), b=.04); lamina('tm2', 12.6, 5.8, MS, mt, (0, 0, 2.42), (-PI / 2, 0, 0)); lamina('tm3', 12.6, 1.0, MS, mt, (0, -2.92, 1.88)); [caja('pt', (.4, .4, 2.1), MS, osc, (x, y, 1.05), b=.04) for x in (-5.8, 5.8) for y in (-2.4, 2.4)]
por = mat('porcelana', '#f6f4ee', .15, coat=.8)
def plato(x, y):
    tubo('pl', [(x, y, 2.43), (x, y, 2.47), (x, y, 2.56)], [.55, .8, 1.0], MS, por, 32); tubo('ar', [(x - .15, y, 2.52), (x - .15, y, 2.78)], [.55, .52], MS, mat('arepa', '#f0b84a', .75, bump=.6, bn=8), 24); esfera('hu', .26, MS, mat('huevo', '#ffcf2e', .3), (x + .45, y - .2, 2.62), (1, 1, .5), 16); esfera('hu2', .42, MS, mat('huevo_b', '#fffaf0', .4), (x + .45, y - .2, 2.57), (1, 1, .2), 16)
plato(-3.4, .2); plato(1.4, .2); [tubo('va', [(x, y, 2.43), (x, y, 3.5)], [.30, .36], MS, vv, 20) for vv in [mat('vaso', '#dff2f8', .03, coat=1)] for x, y in ((4.0, .4), (-5.4, .2))]; vv = bpy.data.materials['vaso']; vv.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .22; [tubo('ju', [(x, y, 2.46), (x, y, 3.1)], [.27, .30], MS, mat('jugo', '#ff9a2a', .2), 18) for x, y in ((4.0, .4), (-5.4, .2))]
tubo('jar', [(5.2, 1.5, 2.43), (5.2, 1.5, 3.0), (5.2, 1.5, 3.9), (5.2, 1.5, 4.3)], [.45, .62, .40, .48], MS, mat('jarra', '#3a7ac0', .2, coat=.6), 24)
MES = [o for o in sub(MS) if o.type == 'MESH']; SILL = []
for x in (-3.4, 1.4): g = nodo('sil', MS, (x, 3.6, 0)); caja('sa', (2.4, 2.2, .3), g, osc, (0, 0, 1.5), b=.05); caja('sr', (2.4, .25, 3.4), g, osc, (0, 1.05, 3.2), b=.08); [caja('sp', (.25, .25, 1.5), g, osc, (a, b, .75), b=.03) for a in (-1, 1) for b in (-.9, .9)]; MES += [o for o in sub(g) if o.type == 'MESH']
V_ = Verde(2500); [P.inst('ab', V_.AB, (D + 6.6, 1.6, 1.0), 1, 1.2)]; tubo('mac', [(D + 6.6, 1.6, 0), (D + 6.6, 1.6, 1.3)], [.7, 1.0], None, mat('barro_c'), 22)
foco_('k5', (D - 10, -20, 14.5), (D, 2, 5), 6200, '#ffe0b8', 5); foco_('k6', (D + 11, -17, 8), (D, 2, 5), 1100, '#b0c4ff', 5); foco_('k7', (D - 4, 10, 14.5), (D - 4, 12, 0), 900, '#a8c4e8', 4); foco_('l5', (D - .5, -2, 13), None, 330, '#ffc37c', .6, 'POINT')
gente()
av = protagonista(['n12', 'o12', 'n600']); ab = abuela(['n3', 'v9930', 'g10000'], ('dormido', 'abuela_risa', 'abuela_viva'), con_flor=False)
pa = gente_('pa', (), ('dormido',), piel='#8a5230', sup='#3a3f4c', pan='#1c1d24', pelo='copete', pcol='#120e0c'); ma = gente_('ma', (), ('dormido',), piel='#d9a57e', sup='#c23a3a', pan='#23283a'); pelo_largo(ma, '#7a2a14')
ni = gente_('ni', ['n4'], ('dormido', 'enojado', 'risa', 'esfuerzo'), esc=.90, piel='#d9a57e', sup='#7c8088', pan='#2f4f9a', zap='#d02a1c', pelo='corto', pcol='#7a4420', w=.86, loc=(.0, -.70, 3.2 - 2)); ro = gente_('ro', ['n2'], ('enojado', 'triste', 'preocupado', 'esfuerzo'), esc=.96, piel='#e0b48c', sup='#a8241c', pan='#23314e', zap='#f0eee8', w=.86, loc=(.30, -.70, 3.0 - 2)); pelo_picos(ro, '#e8261c')
loft('cam', [(1.94 - 2, .34, .05, 0, -.52), (3.9 - 2, .30, .05, 0, -.53)], ro.tor, mat('camiseta', '#f2efe8', .8), e=6, tapa=.02)
AL = [mueve(nodo(f'alm{i}')) for i in range(2)]
for a in AL: caja('al', (2.5, .85, 1.7), a, bla, (0, 0, 0), b=.36, seg=6)
PL = [mueve(nodo(f'plu{i}')) for i in range(9)]; [esfera('pl', .16, g, mat('pluma_al', '#fffdf6', .9), (0, 0, 0), (1.6, .25, .6), 10) for g in PL]
def base(cal=0, mesa=False):
    muestra(KD, f't_cal{cal}'); ver(MES, mesa); av.mini.rotation_euler = (0, 0, 0); [a.__setattr__('location', (0, 0, -60)) for a in AL + PL]
@T(9)
def _(t, u, d): base(); LUZ['l1'].energy = 520 * (1 + .02 * S(t * 9)); camara((lerp(2.2, 2.6, u / d), lerp(-18.4, -17.6, u / d), 8.4), (4.6, 8, 9.0), 44, t=t)
def duermen(t):
    apaga(av); apaga(ab); apaga(ni); r = lambda f: S(t * 1.9 + f)
    for c, x, cb, f, z in ((pa, -5.9, (.10, .30, 0), 0, 1.70), (ma, -2.95, (.12, -.28, 0), 1, 1.70), (av, 0, (.12, .22, .06), 2, 1.72), (ni, 2.95, (.16, -.34, 0), 3, 1.95), (ab, 5.9, (.10, -.26, 0), 4, 1.70)): sentado(c, x, .38, z, 0, t, f, sep=1.0, cab=(cb[0] + .03 * r(f), cb[1], cb[2]), tor=(-.02 + .02 * r(f), cb[1] * .25, 0), br=((.42, .06, -.25), (.42, .06, -.25)), an=(.75, .75))
    for c in (pa, ma, ni, ab): cara(c, 'dormido')
@T(10)
def _(t, u, d): base(); duermen(t); camara((lerp(13.6, 13.2, u / d), -21.0, 10.0), (.2, 0, 4.6), 46, t=t)
@T(11)
def _(t, u, d): base(); duermen(t); camara((lerp(4.2, 3.9, u / d), lerp(-15.6, -14.8, u / d), 5.6), (-.1, .6, 3.9), 40, ap=3.6, f=(0, 0, 4), t=t)
def almohada(i, c, giro): m = c.mu[1]; bpy.context.view_layer.update(); p = c.raiz.location; a = AL[i]; return a
def pelea(t, u):
    w = 2 * PI * 1.55; a = S(w * u); b = S(w * u + PI); g = lambda x: max(0, x); cara(ni, 'enojado' if a < 0 else 'esfuerzo'); cara(ro, 'enojado' if b < 0 else 'esfuerzo')
    sentado(ni, B - 2.6, 1.9, 2.55, .75, t, sep=.95, br=((.55 + .7 * a, .2, -.2), (.55 + .7 * a, .2, -.2)), an=(.6, .6), tor=(-.10 - .16 * a, 0, .25 * a), cab=(.05 + .12 * g(-b), 0, .1 * a)); ni.raiz.location[2] = .0; sal(ni, 'n4')
    parado(ro, B + 1.7, -1.4, 0, -1.25, t, br=((.55 + .7 * b, .2, -.2), (.55 + .7 * b, .2, -.2)), an=(.6, .6), tor=(-.06 - .16 * b, 0, .25 * b), cab=(.05 + .12 * g(-a), 0, 0), pies=[(.35, 0, 0), (-.35, 0, 0)], agacha=.06); sal(ro, 'n2')
    for i, (c, q, L) in enumerate(((ni, a, 1.9), (ro, b, 1.9))):
        rz = c.raiz.rotation_euler[2]; l = c.raiz.location; e = c.esc; an = .55 + .7 * q + .45; r = 2.7 * e; AL[i].location = (l[0] + S(rz) * r * S(an), l[1] - C(rz) * r * S(an), l[2] + (3.7 * e if i else 3.6 * e) - r * C(an)); AL[i].rotation_euler = (-(an - 1.2), .1 * S(t * 20), rz)
    for i, g in enumerate(PL): v = (u * 1.1 + i * .23) % 1.4; h = random.Random(i); g.location = (B - .9 + (h.uniform(-1.6, 1.6)) * v, -.6 + h.uniform(-1.8, .8) * v, 4.6 + 1.5 * v - 2.3 * v * v + .1 * S(t * 7 + i)); g.rotation_euler = (t * 3 + i, t * 2.3 + i, 0)
@T(12)
def _(t, u, d): base(); pelea(t, u); camara((B - 1.2, lerp(-18.6, -17.6, u / d), 4.8), (B - .5, 1.5, 5.0), 40, t=t, mano=.05)
@T(13)
def _(t, u, d):
    base(); cara(ro, 'triste' if u > .3 else 'preocupado'); sal(ro, 'n2'); k = ss(.2, .6, u); parado(ro, B + 1.5, -4.6, 0, .05, t, cab=(lerp(0, .24, k), 0, .10 * S(t * 1.4)), tor=(-.08 * k, 0, 0), br=((.05, .10, 0), (.05, .10, 0)), an=(.10, .10)); cara(ni, 'risa'); sal(ni, 'n4'); q = abs(S(t * 7)); sentado(ni, B - 4.6, 1.9, 2.55, .35, t, sep=.95, br=((1.9 + .5 * q, .5, 0), (1.9 + .5 * q, .5, 0)), an=(.5, .5), cab=(-.08, 0, .1 * S(t * 7)))
    AL[0].location = (B - 4.6, 1.2, 7.6 + .5 * q); AL[0].rotation_euler = (.2, .15 * S(t * 7), .35); camara((B - .2, lerp(-26.0, -24.4, u / d), 5.2), (B + .2, 0, 6.6), 42, t=t)
@T(35)
def _(t, u, d): base(0); k = ss(.15, .5, u); sal(av, 'o12' if .12 < u else 'n12', .06 * (.5 + .5 * S(t * 7)) * k); parado(av, D - 2.4, -1.0, 0, .08, t, cab=(-.05, .10 * S(t * 2.6) * k, .28 * ss(.5, .8, u)), br=((.05, .20 + .12 * k, 0), (.05, .20 + .12 * k, 0)), an=(.2 + .5 * k, .2 + .5 * k), tor=(0, .04 * S(t * 2.6), 0)); camara((D + .3, lerp(-25.4, -24.4, u / d), 5.4), (D + .8, 2, 6.0), 42, t=t)
@T(36)
def _(t, u, d): f = t * FPS; base(sum(f >= q for q in (1451, 1455, 1459, 1463, 1467))); KG.rotation_euler = (0, 0, 0); camara((D + 3.3, lerp(-10.6, -9.6, eo(u / d)), 7.0), (D + 3.6, 4, 7.3), 40, t=t)
@T(77)
def _(t, u, d):
    base(5, True); m = F_(2738); k = ss(m, m + .25, t); cara(ab, 'abuela_viva' if t < m else 'abuela_risa'); saldo_en(ab, t, [(m, 'g10000', 'g10000', 9)], 'v9930'); sal(av, 'n600'); sentado(av, D - 4.6, .0, 1.62, .06, t, sep=.9, br=((lerp(.75, 1.7, k), .30, -.1), (lerp(.75, 1.7, k), .30, -.1)), an=(lerp(1.1, .4, k) + .15 * S(t * 12) * k,) * 2, cab=(.05 - .14 * k, .06 * S(t * 9) * k, -.25)); sentado(ab, D - .2, .0, 1.62, -.04, t, sep=.9, br=((.85, .15, -.1), (.85 + .3 * k, .2, -.1)), an=(1.1, 1.1 + .2 * S(t * 10) * k), cab=(.04 - .10 * k, .07 * S(t * 8) * k, .22)); camara((D + .6, lerp(-22.4, -21.0, u / d), 9.4), (D - 1.9, 0, 5.2), 42, t=t)
