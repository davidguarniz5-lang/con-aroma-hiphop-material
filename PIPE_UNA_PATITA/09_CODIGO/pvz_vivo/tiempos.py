"""Guion técnico: qué toma ORIGINAL va con cada palabra de Pipe, a qué velocidad, con qué cámara y qué transición.
python tiempos.py datos/  -> momentos.json + cuadros.txt (solo los fotogramas originales que hacen falta)"""
import sys, json, re, unicodedata
D = sys.argv[1]; T = json.load(open(D + 'timeline.json')); L = {l['k']: l for l in T['lines']}; nz = lambda w: re.sub('[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c)))
def P(k, w, n=0): return [q['t'] for q in L[k]['words'] if nz(q['w']) == w][n]
def F(k, w, n=0): return [q['e'] for q in L[k]['words'] if nz(q['w']) == w][n]
ini = lambda k, d=.17: L[k]['t'] - d
fin = round(L['k12']['e'] + 1.7, 3); DE, IZ, CE = [.735, 1800, 640], [.245, 1800, 620], [.50, 1815, 800]
Q = [  # id, entra, anclas (segundo del video -> segundo del original), luz, transición, cámara, zoom dentro de la imagen, Pipe, extras
 ('s1', 0, [[0, 0]], 'cian', 'abre', dict(yaw=[-7, 7], pit=[2.5, -2], s=[.88, .92]), (0, -.35, 1, 1.05), [.50, 1815, 860], {}),
 ('s2', ini('k2'), [[ini('k2'), 2.4334], [P('k2', 'zombis') - .05, 2.4334], [P('k2', 'zombis') + .22, 2.56], [P('k2', 'inteligentes') + .15, 2.74], [P('k2', 'mirenlos'), 3.75]], 'cian', 'giro', dict(yaw=[9, -5], pit=[2, -2], s=[.86, .90]), (0, -.30, 1.0, 1.03), [.185, 1800, 560], dict(paso=1, liso=146)),
 ('s3', P('k2', 'mirenlos') - .14, [[P('k2', 'mirenlos') - .14, 4.02], [ini('k3'), 7.2]], 'dia', 'tunel', dict(yaw=[-8, 6], pit=[-4, 3], s=[.88, .93]), (0, 0, 1, 1.05), DE, dict(modo='relieve', hr=.6)),
 ('s4', ini('k3'), [[ini('k3'), 7.35], [P('k3', 'estos') - .14, 8.8]], 'dia', 'latigo', dict(yaw=[8, -3], pit=[2, 0], s=[.88, .92]), (.10, -.12, 1.0, 1.10), IZ, dict(dir=1)),
 ('s5', P('k3', 'estos') - .14, [[P('k3', 'estos') - .14, 8.94], [P('k3', 'y') - .12, 10.46]], 'dia', 'latigo', dict(yaw=[-8, 4], pit=[0, 2], s=[.88, .92]), (.05, -.20, 1.0, 1.08), IZ, dict(dir=1)),
 ('s6', P('k3', 'y') - .12, [[P('k3', 'y') - .12, 10.56], [ini('k4'), 12.18]], 'dia', 'latigo', dict(yaw=[7, -7], pit=[-2, 2], s=[.87, .93]), (0, -.10, 1.0, 1.08), DE, dict(dir=1, paso=1, modo='relieve', hr=.62)),
 ('s7', ini('k4'), [[ini('k4'), 12.28], [P('k4', 'escaleras') - .05, 12.95], [P('k4', 'y') - .10, 13.46]], 'dia', 'giro', dict(yaw=[-8, 5], pit=[3, -2], s=[.87, .92]), (.05, -.15, 1.0, 1.08), IZ, dict(paso=1)),
 ('s8', P('k4', 'y') - .10, [[P('k4', 'y') - .10, 13.53], [P('k4', 'y', 1) - .12, 14.33]], 'dia', 'latigo', dict(yaw=[7, -5], pit=[-4, 1], s=[.87, .92], y=[.02, -.02]), (.05, -.30, 1.0, 1.10), IZ, dict(dir=1, paso=1)),
 ('s9', P('k4', 'y', 1) - .12, [[P('k4', 'y', 1) - .12, 14.42], [ini('k5'), 16.34]], 'morado', 'tunel', dict(yaw=[-7, 6], pit=[-3, 3], s=[.88, .94]), (.02, .05, 1.0, 1.14), DE, dict(modo='relieve', hr=.6, muro=1)),
 ('s10', ini('k5'), [[ini('k5'), 16.45], [P('k5', 'patio') + .1, 18.4], [P('k5', 'sin') - .12, 21.15]], 'dia', 'giro', dict(yaw=[9, -8], pit=[4, -2], s=[.88, .95]), (0, 0, 1.0, 1.03), DE, dict(paso=1, modo='relieve', hr=.40)),
 ('s11', P('k5', 'sin') - .12, [[P('k5', 'sin') - .12, 21.24], [P('k6', 'amanece') - .06, 23.29]], 'noche', 'tunel', dict(yaw=[-7, 3], pit=[2, -1], s=[.87, .91]), (.26, -.15, 1.10, 1.17), [.76, 1800, 600], dict(paso=1)),
 ('s12', P('k6', 'amanece') - .06, [[P('k6', 'amanece') - .06, 23.36], [P('k6', 'y', 1) - .12, 25.13]], 'dia', 'corte', dict(yaw=[3, 9], pit=[-1, -3], s=[.91, .95]), (.26, -.15, 1.17, 1.27), [.76, 1800, 600], dict(paso=1)),
 ('s13', P('k6', 'y', 1) - .12, [[P('k6', 'y', 1) - .12, 25.30], [ini('k7', .22), 28.32]], 'dia', 'latigo', dict(yaw=[8, -6], pit=[-2, 3], s=[.87, .93]), (-.42, .5, 1.06, 1.14), [.165, 1800, 520], dict(dir=-1, modo='relieve', hr=.6)),
 ('s14', ini('k7', .22), [[ini('k7', .22), 28.46], [ini('k8', .14), 29.92]], 'cian', 'giro', dict(yaw=[-9, 5], pit=[2, -2], s=[.86, .90]), (0, .02, 1.0, 1.10), IZ, dict(paso=1)),
 ('s15', ini('k8', .14), [[ini('k8', .14), 30.3], [P('k8', 'el') - .12, 34.3]], 'dia', 'tunel', dict(yaw=[-7, 7], pit=[3, -2], s=[.88, .93]), (0, -.05, 1.0, 1.04), DE, dict(modo='relieve', hr=.5)),
 ('s16', P('k8', 'el') - .12, [[P('k8', 'el') - .12, 34.9], [P('k8', 'pega'), 37.35], [P('k8', 'nuca') + .35, 38.25], [ini('k9'), 39.02]], 'dia', 'latigo', dict(yaw=[7, -7], pit=[-2, 2], s=[.88, .94]), (.05, -.18, 1.0, 1.12), DE, dict(dir=1, paso=1, modo='relieve', hr=.5)),
 ('s17', ini('k9'), [[ini('k9'), 39.12], [P('k9', 'explosiones') + .40, 39.76], [P('k9', 'vuelan') - .07, 40.16]], 'dia', 'giro', dict(yaw=[7, -4], pit=[2, -1], s=[.87, .92]), (.02, .0, 1.0, 1.10), DE, dict(paso=1, modo='relieve', hr=.7)),
 ('s18', P('k9', 'vuelan') - .07, [[P('k9', 'vuelan') - .07, 40.84], [P('k9', 'horda') + .02, 41.44], [P('k9', 'y') - .10, 42.5]], 'noche', 'latigo', dict(yaw=[-7, 6], pit=[-2, 2], s=[.88, .93]), (.03, .0, 1.0, 1.05), IZ, dict(dir=1, paso=1, modo='relieve', hr=.5)),
 ('s19', P('k9', 'y') - .10, [[P('k9', 'y') - .10, 42.86], [P('k9', 'ni') - .16, 43.46], [ini('k10'), 44.62]], 'noche', 'latigo', dict(yaw=[7, -7], pit=[2, -2], s=[.88, .94]), (0, .02, 1.0, 1.05), DE, dict(dir=1, paso=1, modo='relieve', hr=.5)),
 ('s20', ini('k10'), [[ini('k10'), 44.75], [P('k10', 'la', 1) - .10, 46.62]], 'noche', 'giro', dict(yaw=[-9, 1], pit=[-3, 0], s=[.86, .92]), (0, .05, 1.0, 1.16), IZ, dict(paso=1)),
 ('s21', P('k10', 'la', 1) - .10, [[P('k10', 'la', 1) - .10, 46.78], [L['k11']['t'], 49.0], [P('k11', 'si', 1) - .12, 51.06]], 'dia', 'corte', dict(yaw=[1, 9], pit=[0, -3], s=[.92, .88]), (0, .02, 1.16, 1.02), IZ, {}),
 ('s22', P('k11', 'si', 1) - .12, [[P('k11', 'si', 1) - .12, 51.18], [P('k11', 'te', 1) - .02, 52.76]], 'noche', 'tunel', dict(yaw=[-6, 6], pit=[3, -2], s=[.88, .95]), (0, -.08, 1.0, 1.10), IZ, dict(paso=1, modo='relieve', hr=.5)),
 ('s23', P('k11', 'te', 1) - .02, [[P('k11', 'te', 1) - .02, 52.86], [P('k11', 'despedaza') + .55, 53.35], [ini('k12', .20), 54.2]], 'morado', 'corte', dict(yaw=[6, -4], pit=[-2, 1], s=[.95, .89]), (0, -.10, 1.08, 1.0), IZ, dict(paso=1, modo='relieve', hr=.6)),
 ('s24', ini('k12', .20), [[ini('k12', .20), 54.94], [P('k12', 'chao') + .35, 55.58], [fin, 55.76]], 'noche', 'giro', dict(yaw=[-7, 7], pit=[2, -2], s=[.88, .92]), (0, .06, 1.0, 1.03), [.50, 1820, 740], dict(paso=1, modo='relieve', hr=.6)),
]
PL = []
for i, (n, t0, src, luz, ent, cam, zoom, pipe, ex) in enumerate(Q):
    t1 = Q[i + 1][1] if i + 1 < len(Q) else fin; f = [s for _, s in src]; PL.append(dict(id=n, t0=round(t0, 3), t1=round(t1, 3), src=[[round(a, 3), b] for a, b in src], f0=round(min(f) * 60), f1=round(max(f) * 60), tipo=luz, ent=ent, cam=cam, zoom=zoom, pipe=pipe, **ex))
at = lambda n, s: next(a[0] + (b[0] - a[0]) * (s - a[1]) / (b[1] - a[1]) for p in PL if p['id'] == n for a, b in zip(p['src'], p['src'][1:]) if a[1] <= s <= b[1])
B = [[at('s17', 39.76), 1.0, '#ffb020'], [at('s18', 41.45), 1.0, '#ffb020'], [at('s19', 43.47), .9, '#ffb020'], [at('s23', 52.87), 1.35, '#c070ff']]
AM, VE, RO, CR = [255, 214, 60], [44, 120, 30], [150, 40, 24], [255, 236, 200]
E = dict(fin=fin, planos=PL, bums=B, rotulos=[['PUNTO 1', 150, 330, L['k2']['t'], P('k2', 'zombis') + .1, AM, VE], ['PUNTO 2', 150, 330, L['k7']['t'], P('k7', 'sabotaje') + .02, AM, VE], ['SABOTAJE', 150, 330, P('k7', 'sabotaje') + .02, L['k7']['e'] + .1, CR, RO]],
         logo=[0, P('k1', 'si') - .06], si=[P('k1', 'si') - .06, P('k1', 'tuviera') - .02], tuviera=[P('k1', 'tuviera') - .02, P('k1', 'sentido') - .02], sentido=[P('k1', 'sentido') - .02, 99], soy=P('k1', 'soy'), vengo=P('k1', 'vengo'), w={k: {nz(q['w']) + (str(n) if n else ''): q['t'] for n, q in [(sum(nz(z['w']) == nz(q['w']) for z in l['words'][:j]), q) for j, q in enumerate(l['words'])]} for k, l in L.items()}, l={k: [l['t'], l['e']] for k, l in L.items()})
json.dump(E, open(D + 'momentos.json', 'w'), ensure_ascii=False, indent=1)
fr = {5, 90, 102, 138, 145} | set(range(24, 136, 4))
for p in PL[1:]:
    a, b = round(p['t0'] * 30), round(p['t1'] * 30) + 1
    for n in range(a, b):
        t = n / 30; q = p['src']; i = min(max([j for j in range(len(q)) if q[j][0] <= t + 1e-6] or [0]), len(q) - 2); k = max(0, min(1, (t - q[i][0]) / max(1e-3, q[i + 1][0] - q[i][0]))); s = p.get('paso', 2); f = int(round((q[i][1] + (q[i + 1][1] - q[i][1]) * k) * 60 / s)) * s; fr.add(max(p['f0'], min(p['f1'], f)))
mid = [round((p['f0'] + p['f1']) / 4) * 2 for p in PL[1:]]; fr = sorted(fr); open(D + 'cuadros.txt', 'w').write(' '.join(map(str, fr))); print('dura', fin, '| fotogramas originales', len(fr)); print('\n'.join(f"{p['id']} {p['t0']:.2f}-{p['t1']:.2f} vel {(p['src'][-1][1]-p['src'][0][1])/(p['t1']-p['t0']):.2f} {p['ent']}" for p in PL)); print(B)
