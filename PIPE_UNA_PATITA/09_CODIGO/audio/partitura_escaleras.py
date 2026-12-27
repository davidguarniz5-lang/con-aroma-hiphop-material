"""Música y sonido de la prueba de las escaleras. Tema ORIGINAL en Do mayor, juguetón; no usa la música ni la voz del video de referencia.
uso: partitura_escaleras.py <datos> <salida>   (datos: voz_limpia.wav, timeline.json, cues.json = tiempos de cada toma)"""
import sys; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] if '/' in sys.argv[0] else '.')
from efectos import *
bus['bajo'] = np.zeros((N, 2)); BPM = 124; b = 60 / BPM; M = put
def marimba(m, v=1): n = int(.55 * SR); k = np.arange(n) / SR; w = f(m); return v * .5 * (np.sin(pi2 * w * k) * np.exp(-k / .16) + .30 * np.sin(pi2 * 3.93 * w * k) * np.exp(-k / .045)) * np.minimum(1, k / .002)
def silbo(m, d, v=1): n = int((d + .06) * SR); k = np.arange(n) / SR; ph = pi2 * np.cumsum(f(m) * (1 + .006 * np.sin(pi2 * 5.6 * k) * np.clip(k - .1, 0, 1))) / SR; return v * .3 * (np.sin(ph) + .08 * np.sin(2 * ph)) * np.minimum(1, k / .02) * np.clip((d + .06 - k) / .05, 0, 1)
def palma(v=1): n = int(.16 * SR); k = np.arange(n) / SR; return v * .5 * filt(rn(n), 'band', [1000, 3600]) * (np.exp(-k / .007) + .6 * np.exp(-np.maximum(0, k - .02) / .045) * (k >= .02))
AC = [(36, [64, 67, 72]), (33, [64, 69, 72]), (29, [65, 69, 72]), (31, [62, 67, 71])]
MEL = [(0, 76), (.5, 79), (1, 84), (2, 83), (2.5, 79), (3, 76), (4, 76), (4.5, 72), (5, 81), (6, 79), (6.5, 76), (7, 72), (8, 77), (8.5, 81), (9, 84), (10, 81), (10.5, 77), (11, 81), (12, 79), (12.5, 83), (13, 86), (14, 83), (15, 79)]
z = c.fin - 1.25; k = 0
while k * b / 2 < z:
    t = k * b / 2; B, ch = AC[(k // 8) % 4]; p = k % 8; q = .55 if c.E <= t < c.F else 1      # respira cuando brilla el saldo
    if p in (0, 3, 6): M('bajo', t, bajo(B + (7 if p == 6 else 0), b * .5, 1), .8 * q)
    if p % 2: [M('guit', t, pizz(m, 1), .6, -.25 + .25 * i) for i, m in enumerate(ch)]
    if q == 1:
        if p in (0, 4): M('perc', t, bombo(1), .85)
        if p in (2, 6): M('perc', t, palma(.9), .55, -.1)
        M('perc', t, shaker(.7 if p % 2 else .4), .5, .3)
    k += 1
for r in range(3):
    for q, m in MEL:
        t = (q + 16 * r) * b
        if t < z and not c.E <= t < c.F: M('piano', t, marimba(m, 1), .7, .18); M('tromp', t, silbo(m, b * .4, 1), .35, -.2)
for t, ns in ((c.mas, [72, 76, 79]), (c.fin - 1.02, [60, 64, 67, 72])): [M('piano', t + .02 * i, marimba(m, 1), .9, 0) for i, m in enumerate(ns)]
M('bajo', c.fin - 1.02, bajo(36, .7, 1), .9); M('perc', c.fin - 1.02, bombo(1), .9)
# sonidos: cada uno responde a algo que se ve
def pisa(t, g=.5, p=0): GG(t, golpe(92, .11, .5), g, p); X(t, filt(rn(int(.06 * SR)), 'band', [500, 2600]) * np.exp(-np.arange(int(.06 * SR)) / SR / .014), g * .5, p)
def menos(t, g=.4): [X(t + q, bip(w, .10, 1.6), g, .1) for q, w in ((0, 392), (.09, 294))]
def clin(t, g=.5): [X(t + q, campana(m, .9, 1), g, .15) for q, m in ((0, 88), (.07, 95))]; moneda(t, g * .7, .2)
[pajaro(t, .20, p, w) for t, p, w in ((.08, -.6, 2900), (1.0, .5, 3300), (4.5, -.4, 2700), (8.2, .6, 3100), (11.0, -.5, 2900))]; brisa(0, c.fin, .30, 200, 900)
per = (c.C - c.B) / 4.1
for j in range(-1, 4):
    t = c.B + .62 * per + j * per
    if c.B < t < c.C: pisa(t, .75, .1)
    if j >= 0 and c.B < t < c.C - .1: menos(t, .42)
[cruza(t - .10, .22, .16, a, h) for t, a, h in ((c.B, 500, 2600), (c.C, 2400, 600), (c.D, 400, 2200), (c.E, 2200, 500), (c.F, 500, 2400), (c.G, 2400, 600))]
X(c.tres, campana(79, .6, .8), .16); X(c.doscientos, pop(220, 520, .16), .4); [X(c.doscientos + .05 * i, campana(72 + 2 * i, .3, .6), .06, -.4 + .1 * i) for i in range(8)]
crece(c.brilla + .1, .5, .25); [X(c.brilla + .03 * i, campana(m, 1.3, .9), .13, -.3 + .2 * i) for i, m in enumerate((76, 79, 84, 88))]; zumba(c.brilla, c.F - .05, .10, 220)
pisa(c.menos - .20, .7); pisa(c.menos + .04, .8); menos(c.menos + .02, .62); X(c.menos + .22, silbo(67, .10, 1.), .30); X(c.menos + .34, silbo(62, .22, 1.), .30)
pisa(c.mas - .20, .7); pisa(c.mas + .02, .8); clin(c.mas + .02, .60); X(c.mas + .10, pop(400, 900, .12), .4); pisa(c.mas + .36, .6); [moneda(c.mas + .5 + .09 * i, .22 - .03 * i, -.3 + .2 * i) for i in range(4)]
X(c.mas - .42, pop(520, 880, .09), .32, .75); X(c.mas - .30, pop(640, 980, .08), .22, .75); X(c.mas + 1.14, pop(880, 420, .10), .32, .75)   # Pipe se asoma y se esconde
from mezcla_voz import *
mezclar([(0, 0), (c.fin - .3, 0), (c.fin, -4)], bajada=8, cola=.35)
