"""tiempos de cada toma a partir de la voz: tiempos.py timeline.json tiempos.json"""
import json, sys
L = {l['k']: l['words'] for l in json.load(open(sys.argv[1]))['lines']}; w = lambda k, i, e='t': L[k][i][e]
T = dict(A=0, B=w('p1', 3) - .06, C=w('p2', 0) - .10, D=w('p2', 5) - .06, E=w('p3', 0) - .10, F=w('p4', 0) - .12, G=w('p5', 0) - .12, menos=w('p4', 3), mas=w('p5', 3), brilla=w('p3', 2), tres=w('p2', 3), doscientos=w('p2', len(L['p2']) - 1)); T['fin'] = round(w('p5', 4, 'e') + 1.45, 3); T['menos'] = max(T['menos'], T['F'] + .66); T['mas'] = max(T['mas'], T['G'] + .66)
json.dump(T, open(sys.argv[2], 'w'), indent=1); print(T)
