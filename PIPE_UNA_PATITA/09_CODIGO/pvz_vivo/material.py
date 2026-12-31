"""Prepara el material original cuadro por cuadro: más nitidez (mismo dibujo, sin inventar nada) y la profundidad de cada imagen.
python material.py video.mp4 modelo_nitidez.pth salida/ lista.txt parte/total      lista: números de cuadro del video original"""
import sys, os, time, numpy as np, cv2, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
V, MO, O, LI, PA = sys.argv[1:6]; torch.set_num_threads(int(os.environ.get('H', '2'))); cv2.setNumThreads(1); [os.makedirs(O + k, exist_ok=True) for k in ('c', 'z')]
class Net(nn.Module):
    def __init__(s, nf=64, nc=16, up=4):
        super().__init__(); b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        b.append(nn.Conv2d(nf, 3 * up * up, 3, 1, 1)); s.body = nn.ModuleList(b); s.up = nn.PixelShuffle(up); s.k = up
    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.up(o).float() + F.interpolate(x.float(), scale_factor=s.k, mode='nearest')
n = Net(); d = torch.load(MO, map_location='cpu', weights_only=True); n.load_state_dict(d.get('params', d)); n.eval(); n = n.to(memory_format=torch.channels_last)
from transformers import AutoModelForDepthEstimation
P = AutoModelForDepthEstimation.from_pretrained('depth-anything/Depth-Anything-V2-Small-hf').eval(); me, de = (torch.tensor(q).view(1, 3, 1, 1) for q in ((.485, .456, .406), (.229, .224, .225))); a, b = map(int, PA.split('/')); L = [int(x) for x in open(LI).read().split()]; L = L[len(L) * a // b:len(L) * (a + 1) // b]; c = cv2.VideoCapture(V); pos = -1; t0 = time.time(); h = 0
for f in L:
    g = f'{O}c/{f:05d}.jpg'
    if os.path.exists(g): continue
    if f < pos or f - pos > 60 or pos < 0: c.set(1, max(0, f - 1)); pos = int(c.get(1))
    while pos <= f: ok, im = c.read(); pos += 1
    im = im[..., ::-1]
    with torch.inference_mode(), torch.autocast('cpu', dtype=torch.bfloat16):
        x = torch.from_numpy(cv2.resize(im, (486, 864), interpolation=cv2.INTER_AREA).copy()).permute(2, 0, 1)[None].float() / 255; y = n(x.contiguous(memory_format=torch.channels_last))[0].clamp(0, 1).permute(1, 2, 0).numpy(); t1 = time.time()
        z = torch.from_numpy(cv2.resize(im, (434, 770), interpolation=cv2.INTER_AREA).copy()).permute(2, 0, 1)[None].float() / 255; z = P(pixel_values=(z - me) / de).predicted_depth[0].float().numpy()
    y = cv2.resize((y * 255 + .5).astype(np.uint8), (1188, 2112), interpolation=cv2.INTER_AREA); np.save(f'{O}z/{f:05d}.npy', z.astype(np.float16)); Image.fromarray(y).save(g + '.t', 'JPEG', quality=94, subsampling=0); os.replace(g + '.t', g); h += 1
    if h % 20 == 1: print(f, h, len(L), round(time.time() - t0, 1), flush=True)
print('LISTO', PA, h, round(time.time() - t0, 1))
