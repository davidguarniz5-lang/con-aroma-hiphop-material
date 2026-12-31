"""Separa la hoja oficial (4x) en 12 poses con fondo transparente + elementos sueltos (corazones, notas, Zzz...)."""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
src, out = sys.argv[1], sys.argv[2]
im = np.array(Image.open(src).convert('RGB')).astype(np.float32); H, W, _ = im.shape
Y = im@np.array([.299, .587, .114], np.float32); sat = im.max(2)-im.min(2)
light = (ndi.uniform_filter(Y, 3) > 205) & (sat < 30)                    # papel y sombra del piso
# relleno desde el borde: el trazo negro de la ilustracion lo detiene
seed = np.zeros((H, W), bool); seed[0], seed[-1], seed[:, 0], seed[:, -1] = 1, 1, 1, 1
bg = ndi.binary_propagation(seed & light, mask=light)
fg = ~bg; lab, n = ndi.label(fg); sz = ndi.sum(fg, lab, range(1, n+1)); obj = ndi.find_objects(lab)
B = dict(sentado=(15, 10, 355, 410), saludo=(355, 10, 695, 410), corazon=(665, 70, 1000, 412), ladeado=(995, 30, 1254, 418), dormido=(5, 440, 402, 768), pensando=(400, 420, 660, 805),
         serio=(665, 435, 965, 805), musica=(960, 435, 1254, 805), asomado=(30, 800, 268, 1228), ilusion=(295, 825, 625, 1192), espalda=(650, 825, 945, 1207), gafas=(955, 815, 1254, 1212))
def save(mask, box, name):
    x0, y0, x1, y1 = box; m = mask[y0:y1, x0:x1]; c = im[y0:y1, x0:x1].copy(); y = Y[y0:y1, x0:x1]
    core = ndi.binary_erosion(m, iterations=3); a = np.where(core, 1.0, np.clip((238-y)/(238-95), 0, 1))
    a[~ndi.binary_dilation(m, iterations=2)] = 0
    # descontaminar el borde: el color sale del trazo interior mas cercano
    idx = ndi.distance_transform_edt(~core, return_distances=False, return_indices=True); c2 = c[idx[0], idx[1]]; w = core[..., None]; c = np.where(w, c, np.minimum(c, c2*.6+c*.4))
    Image.fromarray(np.dstack([c, a*255]).clip(0, 255).astype(np.uint8)).save(f'{out}/{name}.png')
meta = {}; used = set()
for name, b in B.items():
    x0, y0, x1, y1 = [v*4 for v in b]; ids = np.unique(lab[y0:y1, x0:x1]); ids = [i for i in ids if i and sz[i-1] > 900]
    ins = []
    for i in ids:
        s = obj[i-1]; cy, cx = (s[0].start+s[0].stop)/2, (s[1].start+s[1].stop)/2
        if x0 <= cx <= x1 and y0 <= cy <= y1: ins.append(i)
    main = max(ins, key=lambda i: sz[i-1]); s = obj[main-1]; pad = 60
    bx = (max(0, s[1].start-pad), max(0, s[0].start-pad), min(W, s[1].stop+pad), min(H, s[0].stop+pad)); save(lab == main, bx, name)
    ex = []
    for k, i in enumerate(sorted(ins, key=lambda i: -sz[i-1])[1:]):
        s = obj[i-1]; b2 = (max(0, s[1].start-8), max(0, s[0].start-8), min(W, s[1].stop+8), min(H, s[0].stop+8)); nm = f'x_{name}_{k}'; save(lab == i, b2, nm); ex.append([nm, *b2])
    meta[name] = dict(box=bx, extras=ex); print(name, bx, bx[2]-bx[0], bx[3]-bx[1], [e[0] for e in ex])
json.dump(meta, open(f'{out}/meta.json', 'w'), indent=1)
