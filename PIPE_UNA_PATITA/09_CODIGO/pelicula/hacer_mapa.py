"""Mapa de Mexico por piezas (Natural Earth, dominio publico): agrupa estados en regiones historicas y simplifica sin romper fronteras.
uso: hacer_mapa.py mex.geojson mapa_mexico.json"""
import json, sys, math, shapely
from shapely.geometry import shape, Polygon
from shapely.ops import unary_union
R = {'tij': ['Baja California', 'Baja California Sur'], 'jua': ['Chihuahua'], 'sin': ['Sonora', 'Sinaloa', 'Durango'], 'jal': ['Jalisco', 'Colima', 'Nayarit'], 'gol': ['Tamaulipas'], 'zet': ['Nuevo León', 'Coahuila'], 'blo': ['Guerrero', 'Morelos'],
     'cen': ['Zacatecas', 'San Luis Potosí', 'Aguascalientes', 'Guanajuato', 'Querétaro', 'Hidalgo', 'México', 'Distrito Federal', 'Tlaxcala', 'Puebla', 'Michoacán'], 'sur': ['Oaxaca', 'Veracruz', 'Tabasco', 'Chiapas', 'Campeche', 'Yucatán', 'Quintana Roo']}
f = {x['properties']['name']: shape(x['geometry']).buffer(0) for x in json.load(open(sys.argv[1]))['features']}
cx, cy, kx, E = -102.4, 23.9, math.cos(math.radians(23.9)), .108
nom = [k for k in f if k and any(k in v for v in R.values())]; P = [shapely.affinity.affine_transform(f[k], [kx * E, 0, 0, E, -cx * kx * E, -cy * E]) for k in nom]
P = dict(zip(nom, shapely.coverage_simplify(shapely.set_precision(P, 1e-5), .012)))
sal = {}
for r, v in R.items():
    u = unary_union([P[k].buffer(.0006, join_style=2) for k in v]); u = [u] if isinstance(u, Polygon) else list(u.geoms); u = [Polygon(p.exterior) for p in u if p.area > .0035]; g = max(u, key=lambda p: p.area); c = g.representative_point(); est = [list(map(lambda q: [round(q[0], 4), round(q[1], 4)], l.coords)) for k in v for p in ([P[k]] if isinstance(P[k], Polygon) else P[k].geoms) if p.area > .0035 for l in [p.exterior]]
    sal[r] = dict(p=[[[round(x, 4), round(y, 4)] for x, y in p.exterior.coords[:-1]] for p in u], c=[round(c.x, 4), round(c.y, 4)], e=est)
json.dump(sal, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: (len(v['p']), sum(map(len, v['p'])), v['c']) for k, v in sal.items()})
