"""Música y sonido ORIGINALES de «Plantas contra Zombis, si tuviera sentido»: travesura de jardín en Do menor (pizzicato, marimba, clarinete y percusión de madera).
No usa ni imita las melodías del juego. Cada tramo encaja en compases enteros entre dos momentos del video. uso: partitura_pvz_vivo.py <datos> <salida> [carpeta de canciones: reemplazan la musica original]"""
import sys, os; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] if '/' in sys.argv[0] else '.')
from efectos import *; import math
bus['bajo'] = np.zeros((N, 2)); M = put; kt = lambda d: np.arange(int(d * SR)) / SR; Z = {p['id']: p['t0'] for p in c.planos}; W = c.w; B = [q[0] for q in c.bums]; at = lambda n, s: next(a[0] + (b[0] - a[0]) * (s - a[1]) / (b[1] - a[1]) for p in c.planos if p['id'] == n for a, b in zip(p['src'], p['src'][1:]) if a[1] <= s <= b[1])
def marimba(m, v=1, d=.7): k = kt(d); w = f(m); return v * .42 * (np.sin(pi2 * w * k) * np.exp(-k * 7) + .34 * np.sin(pi2 * w * 3.93 * k) * np.exp(-k * 26) + .10 * np.sin(pi2 * w * 9.6 * k) * np.exp(-k * 60)) * np.minimum(1, k / .0015)
def clar(m, d, v=1): k = kt(d + .07); ph = pi2 * np.cumsum(f(m) * (1 + .004 * np.sin(pi2 * 5.2 * k) * np.clip((k - .18) * 5, 0, 1))) / SR; return v * .26 * sum(np.sin(h * ph) * a for h, a in ((1, 1), (2, .10), (3, .46), (4, .06), (5, .24), (7, .12))) * np.minimum(1, k / .022) * np.clip((d + .07 - k) / .07, 0, 1)
def madera(w=900, v=1): k = kt(.12); return v * .5 * (np.sin(pi2 * w * k) + .5 * np.sin(pi2 * w * 2.41 * k)) * np.exp(-k / .018)
def hh(v=1, d=.05): k = kt(d); return v * .22 * filt(rn(len(k)), 'high', 7000) * np.exp(-k / (d * .33))
def palma(v=1): k = kt(.20); return v * .6 * filt(rn(len(k)), 'band', [900, 5200]) * (np.exp(-k / .006) + .75 * np.exp(-np.maximum(0, k - .018) / .055) * (k >= .018))
def plato(v=1, d=1.8): k = kt(d); return v * .5 * filt(rn((len(k), 2)), 'high', 3800) * np.exp(-k / (d * .28))[:, None]
Cm, Ab, Fm, G7, Bb, Eb = (36, (60, 63, 67)), (32, (60, 63, 68)), (41, (60, 65, 68)), (31, (59, 62, 65)), (34, (58, 62, 65)), (39, (58, 63, 67)); PA = [Cm, Ab, Fm, G7]; PB = [Cm, Bb, Ab, G7]
ME = [[(0, 72), (.75, 75), (1.5, 74), (2, 72), (2.5, 67), (3, 68), (3.5, 67)], [(0, 68), (1, 72), (1.5, 75), (2, 74), (3, 72)], [(0, 77), (.75, 75), (1.5, 74), (2, 72), (2.5, 74), (3, 75)], [(0, 74), (.5, 71), (1, 67), (2, 71), (2.5, 74), (3, 79)]]
def tramo(t0, t1, prog=PA, niv=1, voz='marimba', meta=2.2, off=0, disco=0):
    """niv 0: solo pizzicato en puntillas; 1: con percusión; 2: todo"""
    n = max(1, round((t1 - t0) / meta)); L = (t1 - t0) / n; b = L / 4
    for j in range(n):
        bj, ch = prog[(j + off) % len(prog)]; T0 = t0 + j * L
        for i in range(8):
            t = T0 + i * b / 2 + (b * .07 if i % 2 else 0)   # un poco de balanceo
            if i % 4 == 0: M('bajo', t, bajo(bj + 12 + (7 if i == 4 else 0), b * .55, 1), .8); M('guit', t, pizz(bj + 24 + (7 if i == 4 else 0), 1), .8, -.2)
            if i % 2 == 0 and i % 4 != 0 or (niv > 1 and i in (3, 7)): [M('guit', t, pizz(m, .8), .5, .25 + .1 * q) for q, m in enumerate(ch)]
            if niv > 0:
                if i % 4 == 0 or disco and i % 2 == 0: M('perc', t, bombo(1), .85)
                if i % 4 == 2: M('perc', t, palma(1) if niv > 1 or disco else chasquido(1), .55, .08)
                M('perc', t, shaker(.9 if i % 2 else .55), .8, .3)
                if disco and i % 2: M('perc', t, hh(1, .10), .9, -.2)
            elif i in (0, 3, 6): M('perc', t, madera((980, 740, 860)[i // 3], .6), .5, .2 - .2 * (i // 3))
        if voz:
            for q, m in ME[(j + off) % 4]:
                t = T0 + q * b + (b * .07 if q % 1 else 0)
                if voz in ('marimba', 'ambos'): M('piano', t, marimba(m, 1), .8, -.15)
                if voz in ('clar', 'ambos'): M('tromp', t, clar(m if voz == 'clar' else m - 12, b * .55, 1), .7, .15)
def remate(t, ns, v=1): [M('guit', t, pizz(m, 1), .9 * v) for m in ns]; [M('piano', t, marimba(m + 12, 1), .7 * v) for m in ns]; M('perc', t, bombo(1), v); M('perc', t, plato(.55, 1.1), .5 * v)
# --- música
remate(.02, (48, 60, 63, 67)); tramo(.02, c.si[0], [Cm, Ab], 2, 'ambos', 1.7); tramo(c.si[0], c.soy - .02, [G7], 0, None, 1.5); remate(c.soy, (48, 63, 67, 72)); tramo(c.soy, Z['s2'], [Cm, G7], 2, 'marimba', 1.12)
tramo(Z['s2'], Z['s4'], PA, 1, 'clar'); tramo(Z['s4'], Z['s6'], PA, 2, 'marimba', 1.47); tramo(Z['s6'], Z['s7'], [Cm, Bb], 2, 'marimba', 1.35, 0, 1); tramo(Z['s7'], Z['s9'], [Ab, G7], 2, 'ambos', 1.4, 2); tramo(Z['s9'], Z['s10'], [Cm], 0, None, 2.0)
tramo(Z['s10'], Z['s11'], PB, 2, 'ambos', 2.05); dron(Z['s11'], Z['s12'], [48, 55, 60, 63], .36, .5); tramo(Z['s11'], Z['s12'], [Cm, Ab], 0, None, 1.64); tramo(Z['s12'], Z['s13'], [Eb], 1, 'marimba', 2.2); tramo(Z['s13'], Z['s14'], [Fm, G7], 0, 'marimba', 1.5, 2)
tramo(Z['s14'], Z['s15'], [Ab, G7], 1, 'clar', 1.22, 2); tramo(Z['s15'], Z['s17'], PA, 1, 'marimba', 1.84); tramo(Z['s17'], B[0] - .10, [Cm], 0, None, 1.2); tramo(Z['s18'], B[1] - .05, [Fm], 1, None, .8); tramo(B[1] + .30, B[2] - .06, [G7], 0, None, 1.3); tramo(B[2] + .25, Z['s20'], [Cm], 2, 'marimba', 1.5)
dron(Z['s20'], B[3] - .10, [36, 43, 48, 51], .8, .8); tramo(Z['s20'], Z['s21'], [Cm], 0, None, 2.4); tramo(Z['s21'], Z['s22'], [Ab, Fm], 1, 'clar', 2.26, 1); agudo(Z['s22'], B[3] - .05, 79, .5); agudo(Z['s22'], B[3] - .05, 80, .4); t = Z['s22']; q = .34
while t < B[3] - .12: u = (t - Z['s22']) / (B[3] - Z['s22']); M('perc', t, bombo(.5 + .4 * u), .8); M('guit', t, pizz(48 + int(u * 7), 1), .6); t += q; q = max(.10, q * .93)
z = Z['s24']; tramo(z + .10, c.fin - 1.35, [Cm, G7], 2, 'ambos', 1.6); e = c.fin - 1.35; remate(e, (36, 48, 60, 63, 67), 1.1); [M('piano', e + .13 * i, marimba(m, 1), .8, -.3 + .2 * i) for i, m in enumerate((79, 82, 84, 91))]
# --- sonidos: cada uno responde a algo que se ve
def hojas(t, g): k = kt(.42); X(t, filt(rn(len(k)), 'band', [1800, 8200]) * (.35 + .65 * np.abs(np.sin(pi2 * 11 * k + 2 * np.sin(pi2 * 3 * k)))) * np.hanning(len(k)), g)
def metal(): k = kt(.45); return sum(np.sin(pi2 * w * k) * a for w, a in ((2380, 1), (3710, .6), (5240, .35))) * np.exp(-k / .10) * np.minimum(1, k / .004)
def titular(q):
    """el sonido de cada título según cómo entra"""
    t, e, n = q[2], q[8], len(q[1])
    if e == 'golpe': letrero(t + .13); X(t + .13, filt(rn(int(.1 * SR)), 'band', [200, 1800]) * np.exp(-kt(.1) / .02), .26)
    elif e in ('salta', 'baila', 'cosquilla', 'escalera'): [X(t + .045 * i, marimba(72 + (0, 3, 7, 10, 12, 15, 19, 22, 24, 27, 31, 34, 36, 39)[i], .8, .3), .11, -.4 + .8 * i / n) for i in range(min(n, 14))]; e == 'escalera' and [X(t + .045 * i, madera(520 + 70 * i, .7), .14, .2) for i in range(n)]
    elif e == 'cae': [GG(t + .05 * i + .16, golpe(118 + 6 * i, .10, .4), .16, -.3 + .6 * i / n) for i in range(n)]
    elif e == 'desliza': X(t - .02, soplo(.36, 700, 5200, .5, 1.6), .24, -.3); GG(t + .30, golpe(100, .12, .35), .24)
    elif e in ('flota', 'crece'): k = kt(.5); X(t, np.sin(pi2 * np.cumsum((300 if e == 'crece' else 420) + 420 * (k / .5) ** 2 + 22 * np.sin(pi2 * 8 * k)) / SR) * np.hanning(len(k)), .11)
    elif e == 'brota': piedra(t, .5, .3); GG(t + .24, golpe(76, .16, .3), .3)
def recorrido(a, b, n=9, w=1500, g=.055): [X(a + (b - a) * i / n, madera(w + 40 * i, .7), g * 2, .7 - 1.4 * i / n) for i in range(n)]
def salto(t, g=.26): X(t, pop(260, 700, .16), g)
CAN = sys.argv[3] if len(sys.argv) > 3 else None
if CAN: marimba = lambda m, v=1, d=.7: np.zeros(int(d * SR))   # sin notas afinadas encima de las canciones
def brillo(t, g=.08, b=84): CAN or [X(t + .035 * i, campana(b + m, .9, .9), g, -.5 + .2 * i) for i, m in enumerate((0, 3, 7, 12, 15))]
def letrero(t): X(t - .08, soplo(.13, 500, 3000, .5, 1.6), .16); GG(t, golpe(96, .16, .35), .45)
brillo(.10, .08); [letrero(q) for q in (.05, c.si[0], c.tuviera[0], c.sentido[0])]; [titular(q) for q in c.titulos]; brillo(W['k2']['inteligentes'], .06)
X(W['k2']['mirenlos'] - .02, campana(91, .5, 1), .07); X(W['k2']['mirenlos'] + .42, soplo(.30, 900, 2400, .4, 1.5), .10, .3); X(W['k2']['tontos'], soplo(.20, 3800, 700, .5, 1.8), .30); X(W['k2']['tontos'] + .02, filt(rn(int(.2 * SR)), 'band', [900, 4200]) * np.exp(-kt(.2) / .06), .16)
recorrido(W['k5']['cruzan'] - .10, W['k5']['cruzan'] + .85); recorrido(W['k6']['orillita'] - .22, W['k6']['orillita'] + .78, 9, 1250); recorrido(W['k8']['pega'] - .50, W['k8']['pega'] - .04, 6, 1700)
[X(B[0] - q, madera(900 + 260 * i, 1), .20) for i, q in enumerate((.92, .62, .36, .18, .08))]; X(W['k10']['petaseta'], campana(60, 1.2, 1), .10); brillo(W['k10']['logica'], .06)
for p in c.planos[1:]:
    a = p['t0']
    if p['ent'] == 'pasto': hojas(a - .30, .34); hojas(a + .02, .26); GG(a + .02, golpe(74, .2, .25), .30)
    elif p['ent'] in ('sube', 'baja'): u = p['ent'] == 'sube'; X(a - .15, soplo(.38, 500 if u else 4200, 4200 if u else 500, .6, 1.6), .38); GG(a + .22, golpe(90, .15, .3), .26)
    elif p['ent'] == 'barrido': X(a - .10, soplo(.36, 1200, 7000, .5, 1.9), .34, -.2); X(a + .02, metal(), .10, .2)
    elif p['ent'] == 'iris': k = kt(.36); X(a - .03, np.sin(pi2 * np.cumsum(240 + 520 * (k / .36) ** .6) / SR) * np.exp(-k / .11), .16); X(a - .02, soplo(.34, 600, 3600, .5, 1.6), .20)
    elif p['ent'] in ('amanece', 'anochece'): X(a - .16, soplo(.62, 400, 2600, .5, 1.3), .16); brillo(a + .06, .055, 84 if p['ent'] == 'amanece' else 75)
    elif p['ent'] == 'destello': X(a - .02, plato(.5, .7), .20)
    elif p['ent'] == 'latigo': X(a - .15, soplo(.34, 700, 5200, .6, 1.7), .40, .3 * p.get('dir', 1)); GG(a + .24, golpe(84, .16, .3), .28)
    elif p['ent'] == 'tunel': X(a - .30, riser(.32, 1), .34); GG(a, golpe(50, .5, .15), .60); X(a, soplo(.5, 3600, 300, .6, 1.4), .30)
    elif p['id'] != 's23': brillo(a, .07); X(a - .05, soplo(.4, 900, 4600, .5, 1.8), .18)
zumba(Z['s4'], Z['s5'], .10, 62); zumba(Z['s4'], Z['s5'], .05, 124); [GG(Z['s5'] + .12 + .21 * i, golpe(104, .10, .5), .20, (-1) ** i * .3) for i in range(6)]
[X(q, madera(620 + 90 * i, 1), .22, .2) for i, q in enumerate((at('s7', 12.55), at('s7', 12.75), at('s7', 12.95), at('s7', 13.12), at('s7', 13.28)))]
k = kt(.55); X(Z['s8'] + .15, np.sin(pi2 * np.cumsum(520 + 380 * k / .55 + 30 * np.sin(pi2 * 9 * k)) / SR) * np.hanning(len(k)), .10); aire(Z['s8'] + .1, .9, .16, 500, 1500)
piedra(Z['s9'] + .25, 1.5, .55); [X(Z['s9'] + .3 + .24 * i, filt(rn(int(.12 * SR)), 'band', [250, 1500]) * np.exp(-kt(.12) / .03), .5, (-1) ** i * .3) for i in range(6)]
grillos(Z['s11'], Z['s12'], .20); pajaro(Z['s12'] + .1, .20, .4); pajaro(Z['s13'] + .3, .14, -.4, 2900); brisa(Z['s10'], Z['s11'], .22); grillos(Z['s18'], Z['s21'], .16); grillos(Z['s22'], B[3], .22); brisa(Z['s13'], Z['s14'], .2)
def disparo(t, g=.22): X(t, pop(190, 420, .09), g, -.4)
def choca(t, g=.3): X(t, pop(520, 150, .10), g, .2); X(t, filt(rn(int(.07 * SR)), 'band', [500, 2600]) * np.exp(-kt(.07) / .014), g, .2)
[disparo(Z['s10'] + .3 + .27 * i, .13) for i in range(20)]; [disparo(Z['s15'] + .3 + .4 * i, .2) for i in range(5)]; disparo(at('s16', 35.6)); choca(at('s16', 36.05)); disparo(at('s16', 37.3)); choca(at('s16', 37.6), .42); choca(W['k8']['pega'] + .02, .3); choca(W['k8']['nuca'] + .02, .34)
for i, b in enumerate(B[:3]):
    k = kt(b - [Z['s17'], Z['s18'], Z['s19']][i]); X(b - len(k) / SR, filt(rn(len(k)), 'high', 4200) * (np.arange(len(k)) / len(k)) ** 1.5, .20); estalla(b, .95, 52); X(b + .12, plato(.5, 1.0), .22)
X(at('s18', 41.62), campana(96, .8, 1), .12, .1); X(at('s18', 41.62) + .09, campana(101, .9, 1), .12, .1)
subgrave(Z['s20'], Z['s21'], .5, 41); X(at('s21', 47.95), pop(300, 900, .14), .34); letrero(at('s21', 48.0)); [X(at('s21', 48.9) + .09 * i, chasquido(1), .30) for i in range(4)]; GG(at('s21', 50.05), golpe(58, .5, .2), .7); dron(at('s21', 50.05), Z['s22'], [36, 42], .8, .1)
crece(B[3] - .02, 1.3, .45); estalla(B[3], 1.35, 36); GG(B[3] + .06, golpe(32, 1.6, .1), 1.2); trueno(B[3] + .10, .75, 2.4); X(B[3], plato(1, 2.2), .34); [moneda(B[3] + .55 + .17 * i, .06, -.4 + .2 * i) for i in range(5)]
[(X(at('s24', 55.10) + .085 * i, madera(430 + 60 * i, 1), .34, -.4 + .2 * i), GG(at('s24', 55.10) + .085 * i, golpe(120, .1, .4), .25)) for i in range(5)]
[salto(q, .24) for q in (W['k1']['soy'], W['k3']['prohibidos'], W['k4']['vuelan'], W['k5']['estan'], W['k7']['sabotaje'], W['k10']['petaseta'], W['k12']['chao'], c.fin - 1.9)]; brillo(W['k12']['siganme'], .08, 87)
if CAN:
    for k in ('piano', 'cuerdas', 'guit', 'perc', 'bajo', 'tromp'): bus[k][:] = 0
    bus['cancion'] = np.zeros((N, 2)); G = [(0, 'menu'), (Z['s4'], 'mini'), (Z['s11'], 'noche'), (Z['s12'], 'zen'), (Z['s15'], 'mini'), (Z['s20'], 'niebla'), (Z['s24'], 'menu'), (c.fin, '')]; pos = {}
    for (a, n), (b, _) in zip(G, G[1:]):   # cada cancion sigue donde iba; fundido de .4 s en el cambio de escena
        x = sf.read(f'{CAN}/{n}.wav')[0]; L = int((b - a + .4) * SR); o = pos.get(n, 0); x = x[o:o + L].copy(); pos[n] = o + L; k = int(.4 * SR); x /= np.sqrt((x ** 2).mean()); a and np.multiply(x[:k], np.linspace(0, 1, k)[:, None] ** .5, x[:k]); x[-k:] *= np.linspace(1, 0, k)[:, None] ** .5; i = int(a * SR); x = x[:N - i]; bus['cancion'][i:i + len(x)] += x
from mezcla_voz import *
mezclar([(0, 0), (Z['s2'], -.5), (B[0], 0), (Z['s20'], -1), (Z['s22'], 1), (B[3] - .1, 2), (B[3], -6), (z, 0), (z + .4, .5), (c.fin, 1)], dict(piano=-27.5, guit=-26.5, perc=-26.5, bajo=-26.5, tromp=-31.5, cuerdas=-31.5, det=-28, amb=-36), bajada=7, cola=.5, golpes=-6.5)
