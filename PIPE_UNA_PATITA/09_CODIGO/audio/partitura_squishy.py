"""Música y sonido ORIGINALES del tráiler de Squishy Heist: aventura de videojuego en Do mayor (sintetizadores brillantes, percusión moderna, subida antes del VIP y final con firma sonora). Sin grabaciones ajenas.
Con CANCION=<carpeta con drums.wav, bass.wav y other.wav> usa esa pista (sin voces) en lugar de la música original; los efectos quedan iguales. La canción no va en el repositorio.
uso: partitura_squishy.py <datos> <salida>   (datos: voz_limpia.wav, timeline.json, cues.json = momentos.json)"""
import sys, os; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] if '/' in sys.argv[0] else '.')
from efectos import *; import math
CA = os.environ.get('CANCION'); _camp = campana; campana = lambda m, *a: _camp(m - 4 if CA else m, *a)   # las campanitas pasan al tono de la canción
bus['bajo'] = np.zeros((N, 2)); M = put; kt = lambda d: np.arange(int(d * SR)) / SR
def sierra(m, d, v=1, corte=3200, n=5):   # acorde brillante, ancho
    k = kt(d + .12); o = np.zeros((len(k), 2))
    for i in range(n):
        w = f(m) * 2 ** ((i - n // 2) * 7 / 1200); p = (i - n // 2) / (n // 2) * .8; s = sum(np.sin(pi2 * w * h * k + i * 1.7 + h) / h for h in range(1, max(2, min(14, int(7000 / w))))); o[:, 0] += s * (1 - p); o[:, 1] += s * (1 + p)
    return v * .10 * filt(o, 'low', corte) * (np.minimum(1, k / .008) * np.clip((d + .12 - k) / .12, 0, 1))[:, None]
def gota8(m, d=.22, v=1): k = kt(d); w = f(m); q = np.sign(np.sin(pi2 * w * k)) * .5 + np.sin(pi2 * w * k); return v * .30 * filt(q, 'low', 4200) * np.exp(-k / (d * .38)) * np.minimum(1, k / .002)   # nota de videojuego
def solista(m, d, v=1): k = kt(d + .08); ph = pi2 * np.cumsum(f(m) * (1 + .005 * np.sin(pi2 * 5.6 * k) * np.clip((k - .12) * 6, 0, 1))) / SR; return v * .28 * (np.sin(ph) + .45 * np.sin(2 * ph) + .22 * np.sin(3 * ph) + .10 * np.sin(4 * ph)) * np.minimum(1, k / .010) * np.clip((d + .08 - k) / .08, 0, 1)
def grave(m, d, v=1): k = kt(d); w = f(m); return v * .5 * filt(np.tanh(1.6 * (np.sin(pi2 * w * k) + .5 * np.sin(pi2 * 2 * w * k) + .3 * np.sin(pi2 * 3 * w * k))), 'low', 900) * np.minimum(1, k / .004) * np.clip((d - k) / .04, 0, 1)
def bom(v=1): k = kt(.30); return v * np.sin(pi2 * np.cumsum(50 * (1 + 3.4 * np.exp(-k / .022))) / SR) * np.exp(-k / .11)
def palma(v=1): k = kt(.20); return v * .6 * filt(rn(len(k)), 'band', [900, 5200]) * (np.exp(-k / .006) + .75 * np.exp(-np.maximum(0, k - .018) / .055) * (k >= .018))
def hh(v=1, d=.05): k = kt(d); return v * .24 * filt(rn(len(k)), 'high', 7200) * np.exp(-k / (d * .33))
def plato(v=1, d=1.8): k = kt(d); return v * .5 * filt(rn((len(k), 2)), 'high', 3800) * np.exp(-k / (d * .28))[:, None]
PR = [(41, (65, 69, 72, 76)), (43, (67, 71, 74, 79)), (45, (64, 69, 72, 76)), (36, (64, 67, 72, 79))]
TE = [[(0, 81), (.5, 84), (1, 88), (2, 86), (2.5, 84), (3, 81)], [(0, 83), (.5, 86), (1, 91), (2, 88), (3, 86)], [(0, 84), (.5, 88), (1, 93), (2, 91), (2.5, 88), (3, 84)], [(0, 88), (1, 86), (1.5, 84), (2, 79), (3, 84)]]
def tramo(t0, comp, compases, nivel, fin):
    b = comp / 4
    for n in range(compases):
        B, ch = PR[n % 4]; T0 = t0 + n * comp
        for i in range(16):   # semicorcheas
            t = T0 + i * b / 4
            if t >= fin - .02: return
            if i % 4 == 0: M('perc', t, bom(1), .95)
            if i in (4, 12) and nivel > 0: M('perc', t, palma(1), .62, .05)
            if i % 2 == 0: M('perc', t, hh(1 if i % 4 == 2 else .5, .09 if i % 4 == 2 else .04), .8, .3)
            elif nivel > 1: M('perc', t, hh(.35, .03), .8, -.3)
            if i % 4 != 0 and i % 2 == 0 or i in (3, 11): M('bajo', t, grave(B, b * .42, 1), .85)
            M('guit', t, gota8(ch[(0, 2, 1, 3)[i % 4]] + (12 if i % 8 > 5 else 0), .2, 1), .55 if nivel else .8, .5 * math.sin(i * 1.1))
            if i in (0, 3, 6, 10, 13) and nivel > 0: [M('cuerdas', t, sierra(m, b * (.62 if i in (0, 3, 6) else .5), 1, 2600 + 900 * nivel), .55, 0) for m in ch]
        if nivel > 1 or n % 4 == 3 or n < 2:
            for q, m in TE[n % 4]:
                if T0 + q * b < fin - .05: M('tromp', T0 + q * b, solista(m, b * .55, 1), .75, -.1); M('tromp', T0 + q * b + b * .75, solista(m, b * .3, 1), .18, .5)

# --- 0-1 s: energía que nace; 1 s: aterriza y entra la música
dron(0, 1.15, [48, 55, 60], .8, .4); tramo(1.0, 2.0, 6, 1, c.s3); tramo(c.s3, 2.0, 6, 1, c.idea); tramo(c.idea + .02, 2.0, 2, 2, c.s4 - .08)
# --- sorpresa: la música se detiene, sube la tensión, estalla
for i, m in enumerate((57, 64, 69, 72)): M('cuerdas', c.s4, sierra(m, c.sorpresa - c.s4 - .20, 1, 1500), .55)
t = c.s4 + .10; paso = .26
while t < c.sorpresa - .16: u = (t - c.s4) / (c.sorpresa - c.s4); M('perc', t, palma(.35 + .5 * u), .5, .1); M('guit', t, gota8(69 + int(u * 17), .12, 1), .5 + .4 * u); t += paso; paso = max(.055, paso * .87)
L = (c.nos - c.sorpresa) / 8; tramo(c.sorpresa, L, 8, 2, c.nos); tramo(c.nos, L, 1, 2, c.nos + L)
z = c.nos + L   # cierre fuerte con firma sonora
[M('cuerdas', z, sierra(m, 1.05, 1, 5200), .75) for m in (48, 60, 64, 67, 72)]; M('bajo', z, grave(36, 1.0, 1), 1.0); M('perc', z, bom(1), 1.1); M('perc', z, plato(.8, 1.4), .7)
[(X(z + .30 + .095 * i, campana(m, 1.0, 1), .20, -.3 + .2 * i), M('tromp', z + .30 + .095 * i, gota8(m, .30, 1), .9)) for i, m in enumerate((79, 84, 88, 91))]
[M('perc', q, plato(.7), .5) for q in (1.0, c.s3, c.idea, c.sorpresa, c.vip, c.nos)]
# --- sonidos: cada uno responde a algo que se ve
def cae(t, g=.8): GG(t, golpe(64, .40, .35), g); X(t, filt(rn(int(.09 * SR)), 'band', [300, 2200]) * np.exp(-np.arange(int(.09 * SR)) / SR / .02), g * .5)
def brillo(t, g=.10, b=84): [X(t + .035 * i, campana(b + m, .9, .9), g, -.5 + .2 * i) for i, m in enumerate((0, 4, 7, 12, 16))]
def salto(t, g=.3): X(t, pop(260, 700, .16), g)
X(.05, soplo(.85, 180, 4200, .6, 1.6), .55); X(.10, .5 * np.sin(pi2 * np.cumsum(90 * 6 ** (kt(.8) / .8)) / SR) * np.hanning(len(kt(.8))), .35); salto(.55, .35); cae(1.0, 1.0); brillo(1.02, .08)
def letrero(t, n=2): [(X(t + .11 * i - .10, soplo(.13, 500, 3000, .5, 1.6), .16, (-1) ** i * .4), GG(t + .11 * i, golpe(96, .16, .35), .42)) for i in range(n)]
letrero(c.ayuden, 2); letrero(c.roblox + .02, 2); letrero(c.idea, 3); letrero(c.hasta + .05, 2); letrero(c.vip, 2); letrero(c.deja + .1, 2); letrero(c.talvez, 3)
for a in (c.s2, c.s3, c.s4, c.s5): X(a - .24, soplo(.42, 260, 3600, .6, 1.5), .42); GG(a, golpe(58, .4, .12), .55)
zumba(c.portal, c.portal + .7, .10, 160); brillo(c.portal + .28, .11, 79); GG(c.portal + .30, golpe(50, .6, .1), .6)
for q in (c.roblox + .25, c.ustedes + .15, c.finh2 - .15, c.finh2 + 1.35): X(q - .06, soplo(.20, 900, 4200, .5, 1.5), .20); X(q, campana(91, .5, .7), .07)
for i, k in enumerate(('mascotas', 'habilidades', 'poderes', 'mapas', 'mejoras', 'mecanicas')): X(c.__dict__[k], pop(300 + 60 * i, 760 + 90 * i, .13), .42, (-.5, -.4, -.15, .2, .45, .5)[i]); X(c.__dict__[k] + .05, campana((72, 74, 76, 79, 81, 84)[i], .7, .9), .11, (-.5, -.4, -.15, .2, .45, .5)[i])
crece(c.sorpresa - .03, 1.75, .62); GG(c.sorpresa, golpe(42, .9, .12), 1.2); brillo(c.sorpresa + .02, .13); [moneda(c.sorpresa + .12 + .10 * i, .24 - .013 * i, -.6 + .13 * i) for i in range(10)]
[moneda(c.vip + .15 + .11 * i, .18, .6 - .15 * i) for i in range(8)]; GG(c.vip, golpe(48, .6, .15), .8); [moneda(q, .09, p) for q, p in ((28.4, -.5), (29.5, .4), (31.1, -.2), (33.9, .5), (34.6, -.4))]
salto(c.s5 + .06); cae(c.s5 + .45, .5); [X(c.abajo + .12 * i, pop(700 - 120 * i, 460 - 80 * i, .10), .25) for i in range(3)]
crece(c.nos - .02, .8, .28); GG(c.nos, golpe(46, .7, .12), .95); brillo(c.nos + .03, .13); X(44.40, soplo(.5, 600, 5200, .6, 1.8), .22); brillo(44.45, .07, 88)
if CA:   # (segundo del video, segundo de la canción): cae Pipe -> golpe; sorpresa -> pausa con melodía y golpe en el VIP; sigue en la misma cuadrícula de compases
    from scipy.signal import resample_poly
    CO = 1.45455; P0 = [(0, 35.48), (c.s4 - .05, 77.13 - (c.sorpresa - c.s4) - .05), (c.sorpresa + 5 * CO, 77.13 + 21 * CO), (c.fin, None)]
    pz = sum(sf.read(f'{CA}/{k}.wav')[0] for k in ('drums', 'bass', 'other')); pz = resample_poly(pz, 160, 147, axis=0); pz = filt(pz, 'high', 32); bus['cancion'] = np.zeros((N, 2)); x = int(.012 * SR)
    for (a, q), (z_, _) in zip(P0, P0[1:]):
        n = int((z_ - a) * SR) + x; y = pz[int(q * SR):int(q * SR) + n].copy(); e = np.ones(n); e[:x] = np.linspace(0, 1, x); e[-x:] = np.linspace(1, 0, x); i = int(a * SR); k = min(n, N - i); bus['cancion'][i:i + k] += (y * e[:, None])[:k]
    kk = np.arange(N) / SR; bus['cancion'] *= np.interp(kk, [0, .9, 1.0, z - .02, z + .55, 45], [.35, .5, 1, 1, .25, 0])[:, None]; w_ = bus['cancion'][int(SR):int(23 * SR)]; bus['cancion'] *= .1 / np.sqrt((w_ ** 2).mean())
    for q in ('cuerdas', 'guit', 'perc', 'bajo', 'tromp', 'piano'): bus[q][:] = 0
from mezcla_voz import *
if CA: mezclar([(0, 0), (c.s4, 0), (c.sorpresa, .5), (c.nos, 1), (c.fin, 1)], dict(det=-28.5, cancion=float(os.environ.get('NIVEL', 2.5))), bajada=float(os.environ.get('BAJADA', 7)), cola=.35, golpes=-8); sys.exit()
mezclar([(0, -1), (.95, 0), (c.s4, 0), (c.s4 + .1, -2), (c.sorpresa - .1, .5), (c.sorpresa, 2), (c.s5, 1), (c.nos, 1.5), (c.fin, 1.5)], dict(cuerdas=-28.5, guit=-31, perc=-24.5, bajo=-26, tromp=-31, det=-27.5), bajada=6, cola=.35, golpes=-6)
