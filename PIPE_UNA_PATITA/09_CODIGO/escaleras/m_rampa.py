"""La rampa gratis de la colina: Don Torres le pone escalones"""
from m_pueblo import *; import m_pueblo as Q; from verde import rotulo, foco_, apaga
XR0 = P.A_ + .80; XR1 = XR0 + 3.7; XC = (XR0 + XR1) / 2; PE = P.R_ / P.D_; ANG = math.atan(PE); rz_ = lambda y: max(0, y + .6) * PE; LR = 118
LAM = []
for o in list(bpy.data.collections['mundo'].objects):
    x, y, _ = o.location; b = o.name.split('.')[0]
    if b in ('p', 'ab', 'pl') and XR0 - 1.2 < x < XR1 + .9 and y > -.4: bpy.data.objects.remove(o)
    elif b in ('p', 'ab') and XR1 < x < XR1 + 3.4 and -.4 < y < 9: o.scale = [q * (.62 if b == 'p' else .8) for q in o.scale]
    elif b in ('ar', 'tr') and abs(x - 10.5) < .1 and abs(y + 31) < .1: bpy.data.objects.remove(o)
    elif b in ('f', 'ph') and 5 < x < 12 and -3 < y < 0: o.location.x += 4.9
    elif b in ('jar', 'jt') and max(v.co.x for v in o.data.vertices) + x > 5: o.location.x += 4.9
    elif b == 'fa' and 8 < x < 9: o.location = (16.5, y, 0) if y < -10 else (11.9, -6.4, 0); LAM.append(o)
    elif b.startswith('colina'):
        for v in o.data.vertices:
            if 0 < v.co.x < XR1 + .5: v.co.z = min(v.co.z, rz_(v.co.y) - .55)
bl = mat('rampa_b', ph='concrete_floor_worn_001', coord='Object', esc=.12, tinte='#fbf7ee', brillo=1.75, contraste=.35, nor=.6); am = mat('raya_am', '#f0b81c', .5); mu = mat('muro'); made = mat('esc_m', ph='brown_planks_07', coord='Object', esc=.3, tinte='#8a5030', brillo=.95)
def prisma(n, x0, x1, P_, m, b=.03):
    k = len(P_); V = [(x, y, z) for x in (x0, x1) for y, z in P_]; o = obj(n, malla(n, V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], False), None, m)
    if b: q = o.modifiers.new('b', 'BEVEL'); q.width = b; q.segments = 2
    return o
prisma('ramp', XR0, XR1, [(-.6, -.02), (LR, rz_(LR)), (LR, rz_(LR) - 1.2), (.6, -.3)], bl); [prisma('ray', x, x + .16, [(-.55, .035), (LR, rz_(LR) + .018), (LR, rz_(LR) - .02), (-.5, 0)], am, 0) for x in (XR0 + .16, XR1 - .32)]
prisma('mur', XR1, XR1 + .5, [(-.9, -.02), (-.9, .55), (LR, rz_(LR) + .75), (LR, rz_(LR) - 2), (.6, -.3)], mu, .06)
for y in range(8, LR, 10): caja('jun', (3.7, .10, .03), None, mat('junta_r', '#a59c8c', .9), (XC, y, rz_(y) + .004), (ANG, 0, 0), b=0)
for y in (13, 47, 71): P.inst('abr', H['AB'][0], (XR1 - .7, y, rz_(y) - .1), y, .62)
# escalones de madera que tapan la rampa
DS_ = 1.0
def peldano(i, n='pel'): y0 = -.6 + (i - 1) * DS_; z1 = i * DS_ * PE + .06; return [caja(n, (3.62, DS_ + .10, DS_ * PE + .55), None, made, (XC, y0 + DS_ / 2, z1 - (DS_ * PE + .55) / 2), b=.04, seg=2)]
PEL = []
for i in range(1, 8): g = nodo('ep%d' % i, None, (XC, -.6 + (i - .5) * DS_, (i - 1) * DS_ * PE - .2)); q = peldano(i)[0]; q.parent = g; q.location = [a - b for a, b in zip(q.location, g.location)]; mueve(g); PEL.append((g, q))
RES = [P.inst('pers', P.junta('persm', peldano(1, 'pr')), (0, (i - 1) * DS_, (i - 1) * DS_ * PE)) for i in [8]]; RES += [P.inst('pers', RES[0].data, (0, (i - 1) * DS_, (i - 1) * DS_ * PE)) for i in range(9, 112)]
xs = XR1 + 1.75; PS = tubo('ps', [(xs, -.75, 0), (xs, -.75, 5.0)], .11, None, neg, 10); g = g_s = nodo('sen', None, (xs, -.92, 4.35)); caja('sc', (2.75, .14, 1.85), g, mat('marco_s', '#f4f1ea', .5), (0, 0, 0), b=.05); SN = {q: [lamina(q, 2.55, 1.67 if q == 't_rampa' else 1.15, g, mat(q, tex=f'{Z.TX}{q}.png', ru=.45, emi=.3), (0, -.09, 0))] for q in ('t_rampa', 't_escalera')}; NEG = caja('sn', (2.6, .03, 1.7), g, mat('negro_s', '#0d0c0e', .5), (0, -.055, 0), b=0)
to = torres(['n9802000'], ('orgullo', 'enojado', 'serio', 'picaro', 'esfuerzo')); ma = nodo('mart', to.mu[0], (0, 0, -.30)); caja('mm', (.17, 1.75, .17), ma, mat('mango', '#a8662e', .6), (0, -.55, 0), b=.05); caja('mh', (1.15, .42, .42), ma, mat('acero_m', '#8f969e', .28, met=1), (0, -1.38, 0), b=.06); caja('mb', (.18, .46, .46), ma, mat('oro_m', '#e0a82a', .25, met=1), (.42, -1.38, 0), b=.04); MAR = sub(ma)
em2 = senor(['o46'], ('sonrisota', 'risa'), 'em2')
psR = lambda i, t: Vector((0, -.1 + i * .8, rz_(-.1 + i * .8)))
def base(t, esc=0, letra='t_rampa', todo=False, plaza=0, cartel=True):
    fondo(t, plaza, 0); ver([PS] + sub(g_s), cartel); ver(LAM, not todo); muestra(SN, letra if cartel else None); ver([NEG], cartel and letra == 't_escalera'); ver(RES, todo); ver(MAR, False)
    for i, (g, q) in enumerate(PEL): on = todo or i < esc; ver([q], on); g.scale = (1, 1, 1)
FA = -ANG * .9
def en_rampa(c, y, rz, t, **kw): parado(c, kw.pop('x', XC), y, rz_(y), rz, t, **kw)
@T(47)
def _(t, u, d):
    base(t); q = abs(S(t * 5)); parado(av, XC - 1.0, -6.2, 0, PI - .18, t, br=((.1, .2, 0), (1.72 + .06 * S(t * 4), .16, 0)), an=(.2, .10), cab=(-.14, 0, -.10 + .06 * S(t * 2))); cara(ab, 'abuela_viva'); con_flor(ab, False); apaga(ab); parado(ab, XC + 1.55, -6.6, 0, PI + .30, t, 1, br=((.55 + .15 * q, .2, 0), (.55 + .15 * q, .2, 0)), an=(1.0, 1.0), cab=(-.16, .05 * S(t * 3), .12))
    camara((lerp(1.9, 2.2, u / d), lerp(-41.5, -39.5, u / d), 4.8), (4.7, 0, 10.6), 42, t=t)
def martilla(t, hits, y):
    """levanta el martillo y lo descarga en cada golpe"""
    p = 2.35
    for h in hits:
        a = F_(h)
        if t >= a - .10: p = lerp(2.35, .95, ss(a - .10, a, t)); p = lerp(p, 2.35, ss(a + .06, a + .30, t))
    return p
@T(48)
def _(t, u, d):
    base(t, 2); ver(MAR, True); p = martilla(t, (1836, 1848), 0); cara(to, 'esfuerzo'); en_rampa(to, 8.4, 0, t, br=((p, .35, 0), (.9, .45, -.3)), an=(.45, .9), tor=(-.06 - .10 * (p < 1.4), 0, 0), pies=[(0, 0, FA), (0, 0, FA)]); s_ = 4.6 * eo(u / .62); camina(av, s_, XC + .7, -9.4, PI, L=1.55, alto=.5, braceo=.9); camara((XC + 1.0, lerp(-28.4, -27.2, u / d), 9.0), (XC + .8, 2, 5.9), 40, t=t)
@T(49)
def _(t, u, d):
    HI = (1858, 1870, 1882); base(t, 2, cartel=False); ver(MAR, True)
    for i, (g, q) in enumerate(PEL):
        if 2 <= i <= 4: a = F_(HI[i - 2]); ver([q], t >= a - .04); k = ss(a - .04, a + .05, t); g.scale = (1, 1, lerp(.05, 1.0, k) + .22 * golpe(t, a + .05, 26, 9))
    p = martilla(t, HI, 0); cara(to, 'esfuerzo' if p < 1.7 else 'enojado'); ini, ev = marcha(5, F_(1862), F_(12), 3, 1, dur=.7); q = Pasos(ini, ev, .12, lambda i, t: Vector((0, 4.0 + (i - 5) * .55, rz_(4.0 + (i - 5) * .55)))); q.pon(to, t, XC, 0, sua=.2, br=((p, .30, .1), (.95 + .1 * S(t * 6), .55, -.4)), an=(.35, 1.05), tor=(-.10 - .14 * (1 - cl((p - .95) / 1.4)), 0, .14), cab=(.18, .05 * S(t * 7), .10))
    y = lerp(3.5, 4.7, u / d); camara((XC + 7.2, y - 10.6, rz_(y) + .3), (XC + .2, y, rz_(y) + 1.9), 47, t=t, mano=.05)
@T(50)
def _(t, u, d):
    base(t, 5); ver(MAR, True); q = S(t * 11); cara(to, 'enojado' if S(t * 14) > -.3 else 'serio'); y = 6.3; en_rampa(to, y, .02, t, br=((.55 + .05 * S(t * 3), .75, 0), (1.05 + .22 * S(t * 7), .45, -.35)), an=(.5, 1.25 + .15 * S(t * 7)), tor=(-.05, .03 * S(t * 4), .05 * S(t * 3)), cab=(.06 + .05 * q, .05 * S(t * 5), .07 * S(t * 3.4)), pies=[(0, 0, FA), (0, 0, FA)]); camara((XC + .3, lerp(-7.4, -6.6, u / d), rz_(y) + 2.6), (XC + .1, y, rz_(y) + 2.3), 44, ap=5, f=(XC, y - .6, rz_(y) + 3), t=t)
@T(51)
def _(t, u, d):
    base(t, plaza=1); c = em2; cara(c, 'sonrisota'); sal(c, 'o46'); per = .30; n0 = 27; ini, ev = marcha(n0, F_(INI[51]) - .1, per, 6, 1, dur=.95); q = Pasos(ini, ev, .3, psR); f = PI * (t - F_(INI[51]) + .1) / per; q.pon(c, t, XC, 1, sua=per * .7, br=((-.8 * C(f), .28, 0), (.8 * C(f), .28, 0)), an=(.55, .55), tor=(-.05, .05 * C(f), .12 * C(f)), cab=(.10, .07 * C(f), -.08 * C(f)), lat=.05 * C(f)); y = -.1 + .8 * (n0 + u / per); camara((XC + .9, y + 11.2, rz_(y) + 13.0), (XC + .1, y, rz_(y) + 3.0), 38, ap=5, f=(XC, y + .6, rz_(y) + 3.5), t=t)
@T(52)
def _(t, u, d):
    base(t, 7, 't_escalera', True); cara(to, 'picaro' if u < .42 else 'orgullo'); r = .12 * S(t * 13); parado(to, XC - .9, -5.4, 0, .06, t, br=((.62 + r, .10, -.62), (.62 - r, .10, -.62)), an=(1.35, 1.35), cab=(.05, .10 * S(t * 4), .06 * S(t * 3)), tor=(-.03, .04 * S(t * 4), 0)); camara((XC + 1.3, lerp(-23.0, -21.8, u / d), 5.2), (XC + 1.0, 0, 6.6), 42, t=t)
