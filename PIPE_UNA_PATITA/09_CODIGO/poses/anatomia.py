"""Anatomia de cada pose oficial -> capas (belfos, frente, ojos) + rig.json. Coordenadas en pixeles de la pose a 4x."""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = sys.argv[1]; OUT = sys.argv[2]
FUR = np.array([253, 235, 230.])
def S(ox, oy, x0, y0, s): return lambda p: [round((p[0]-ox)/s+x0), round((p[1]-oy)/s+y0)]
R = {
 'sentado': dict(f=S(0, 0, 150, 420, .75), apex=(370, 335), CL=(250, 430), CR=(488, 440), B=(370, 483), lobes=[(200, 370), (510, 370)], eyes=[((172, 157), 97, 74, 4), ((592, 187), 92, 72, 8)],
   pom=(1170, 357, 130), bend=(1010, 300), ears=[(178, 595, 250, 640), (1130, 694, 1050, 700)], feet=[(198, 1468, 300, 1500), (1111, 1468, 1010, 1500)], neck=(650, 1165), top=60, base=1640),
 'saludo': dict(f=S(825, 0, 150, 250, .75), apex=(1250, 348), CL=(1143, 452), CR=(1328, 490), B=(1240, 526), lobes=[(1120, 370), (1360, 400)], open=1, eyes=[], pom=(1258, 411, 130), bend=(1129, 343),
   ears=[(343, 484, 430, 520), (1190, 685, 1120, 660)], arm=dict(p=(395, 985), a=(190, 735), b=(330, 940), r=190), tail=(262, 1492, 330, 1500), neck=(680, 1060), top=60, base=1660, handR=(1150, 1390, 1090, 1230)),
 'ladeado': dict(f=S(0, 600, 0, 350, .75), apex=(533, 888), CL=(452, 1012), CR=(624, 955), B=(548, 1022), lobes=[(430, 900), (620, 850)], eyes=[((277, 835), 98, 76, -28), ((607, 727), 62, 58, -10)],
   pom=(849, 234, 130), bend=(720, 230), ears=[(160, 777, 215, 690), (922, 514, 850, 540)], neck=(640, 960), top=70, base=1600),
 'pensando': dict(f=S(750, 600, 0, 300, .75), apex=(1245, 905), CL=(1172, 1070), CR=(1372, 985), B=(1278, 1080), lobes=[(1145, 950), (1340, 870)], front=[(1370, 1070), (1430, 1150)],
   eyes=[((1012, 842), 98, 108, -14), ((1333, 735), 92, 92, -8)], pom=(762, 202, 120), bend=(640, 235), ears=[(136, 773, 200, 680), (938, 434, 860, 470)], neck=(560, 1080), top=60, base=1510, tail=(80, 1480, 170, 1480)),
 'serio': dict(f=S(0, 0, 50, 350, .75), apex=(400, 312), CL=(302, 386), CR=(490, 393), B=(400, 425), lobes=[(270, 310), (530, 310)], eyes=[((232, 180), 98, 60, 5), ((568, 188), 96, 58, -4)],
   pom=(1000, 330, 125), bend=(900, 225), ears=[(131, 563, 220, 590), (1014, 582, 930, 600)], neck=(560, 990), top=60, base=1540, tail=(70, 1430, 140, 1440)),
 'musica': dict(f=S(825, 0, 0, 250, .75), apex=(1220, 293), CL=(1140, 362), CR=(1293, 405), B=(1225, 438), lobes=[(1120, 280), (1320, 310)], open=1, eyes=[], pom=(1059, 379, 110), bend=(974, 342), ears=[],
   feet=[(186, 1320, 290, 1360), (799, 1394, 700, 1400)], neck=(515, 935), top=60, base=1530),
 'asomado': dict(f=S(0, 637, 0, 350, .75), eyes=[((430, 1050), 104, 106, 20)], pom=(827, 594, 130), bend=(690, 560), ears=[(767, 954, 690, 880)], neck=(420, 1290), top=60, base=1760),
 'ilusion': dict(f=S(748, 637, 100, 250, .75), apex=(1165, 943), CL=(1050, 1022), CR=(1232, 1082), B=(1135, 1118), lobes=[(1050, 950), (1250, 990)], open=1, front=[(930, 1030), (1350, 1120)],
   eyes=[((1008, 783), 102, 80, 6), ((1360, 887), 92, 90, 14)], pom=(1219, 395, 130), bend=(1109, 314), ears=[(314, 325, 400, 370), (1109, 647, 1030, 610)],
   feet=[(222, 1367, 330, 1400), (1053, 1367, 950, 1400)], paws=[(351, 776, 330, 960), (924, 905, 960, 1080)], neck=(590, 985), top=60, base=1520),
 'corazon': dict(f=S(0, 0, 50, 350, .75), apex=(335, 275), CL=(262, 322), CR=(390, 335), B=(330, 385), lobes=[(250, 260), (440, 280)], front=[(320, 450), (187, 362), (140, 490), (470, 520), (60, 480), (560, 480)], eyes=[],
   pom=(1132, 464, 130), bend=(1037, 369), ears=[(176, 510, 260, 560), (1002, 658, 920, 640)], feet=[(176, 1284, 280, 1320), (879, 1301, 790, 1330)], heart=(475, 975, 330), neck=(500, 900), top=60, base=1440),
 'dormido': dict(f=S(862, 0, 50, 200, .62), eyes=[((1080, 243), 92, 74, 20), ((1373, 350), 100, 74, 17)], shut=1, pom=(1338, 494, 130), bend=(1235, 440), ears=[(268, 473, 330, 530)], neck=(760, 1050), top=60, base=1140),
 'gafas': dict(f=S(0, 600, 50, 350, .75), apex=(347, 940), CL=(302, 1045), CR=(500, 1017), B=(388, 1083), lobes=[(250, 980), (480, 870)], eyes=[], pom=(999, 288, 120), bend=(899, 300), ears=[(1039, 568, 960, 560)],
   arm=dict(p=(210, 1180), a=(200, 790), b=(210, 1060), r=150), neck=(600, 1130), top=60, base=1640),
 'espalda': dict(f=S(825, 600, 50, 0, .5), eyes=[], pom=(310, 450, 130), bend=(470, 380), ears=[(240, 670, 300, 610), (1050, 530, 980, 500)], tail=(496, 1430, 496, 1500), neck=(640, 960), top=60, base=1560),
}
def flood(im, seed, tol=34):
    x, y = seed; c = im[y-3:y+4, x-3:x+4, :3].reshape(-1, 3).mean(0); s = ndi.uniform_filter(im[..., :3], (3, 3, 1))
    m = np.abs(s-c).max(2) < tol; lab, _ = ndi.label(m); k = lab[y, x]
    if not k: raise SystemExit(f'semilla vacia {seed} {c}')
    r = ndi.binary_fill_holes(lab == k); return ndi.binary_opening(r, iterations=3) | (r & ndi.binary_erosion(r, iterations=1))
def disk(m, r): return ndi.distance_transform_edt(~m) <= r
def soft(m): return np.clip(ndi.gaussian_filter(m.astype(float), 1.2), 0, 1)
def crop_save(rgb, a, name):
    ys, xs = np.where(a > .01); x0, x1, y0, y1 = max(xs.min()-4, 0), xs.max()+5, max(ys.min()-4, 0), ys.max()+5
    Image.fromarray(np.dstack([rgb[y0:y1, x0:x1], a[y0:y1, x0:x1]*255]).clip(0, 255).astype(np.uint8)).save(f'{OUT}/{name}.png'); return [int(x0), int(y0)]
rig = {}
# pompon de repuesto para "serio" (la marca de enojo lo tapaba en la hoja)
src = np.array(Image.open(f'{D}/sentado.png')).astype(float); X, Y = np.meshgrid(np.arange(src.shape[1]), np.arange(src.shape[0]))
for n, d in R.items():
    im = np.array(Image.open(f'{D}/{n}.png')).astype(float); f = d.pop('f'); H, W = im.shape[:2]
    if n == 'serio':
        yy, xx = np.mgrid[0:H, 0:W]; kill = (xx > 905) & (yy > 180) & (yy < 480) & (np.hypot(xx-1000, yy-330) < 400) & ~((xx < 960) & (yy > 330)) & ~((xx < 935))
        im[kill & (im[..., :3].max(2) < 90), 3] = 0; im[(xx > 985) & (yy < 460), 3] = 0
        pm = (np.hypot((X-1170)/1.0, (Y-357)) < 122) & (src[..., 3] > 20); ys, xs = np.where(pm); P = src[ys.min():ys.max()+1, xs.min():xs.max()+1].copy(); P[..., 3] *= pm[ys.min():ys.max()+1, xs.min():xs.max()+1]
        P = np.array(Image.fromarray(P.astype(np.uint8)).resize((int(P.shape[1]*.95), int(P.shape[0]*.95)), Image.LANCZOS)).astype(float); y0, x0 = 330-P.shape[0]//2, 1010-P.shape[1]//2; y1 = y0+P.shape[0]; x1 = min(x0+P.shape[1], W); P = P[:, :x1-x0]
        a = P[..., 3:]/255; b = im[y0:y1, x0:x1]; ao = a+b[..., 3:]/255*(1-a); im[y0:y1, x0:x1, :3] = (P[..., :3]*a+b[..., :3]*b[..., 3:]/255*(1-a))/np.maximum(ao, 1e-4); im[y0:y1, x0:x1, 3:] = ao*255
        Image.fromarray(im.astype(np.uint8)).save(f'{D}/serio.png')
    q = dict(w=W, h=H)
    for k in ('pom', 'bend', 'ears', 'feet', 'neck', 'top', 'base', 'arm', 'tail', 'paws', 'heart', 'handR', 'shut', 'open'):
        if k in d: q[k] = d[k]
    if 'apex' in d:
        for k in ('apex', 'CL', 'CR', 'B'): q[k] = f(d[k])
        L = np.zeros((H, W), bool)
        for s in d['lobes']: L |= flood(im, f(s))
        top = disk(L, 19)
        if 'front' in d:
            Fm = np.zeros((H, W), bool)
            for s in d['front']: Fm |= flood(im, f(s), 40)
            top |= disk(Fm, 21)
        q['lobes'] = crop_save(im[..., :3], soft(top)*(im[..., 3]/255), f'{n}_belfos')
        # base sin boca: se borra la boca/menton originales y se redibujan animados
        ax, ay = q['apex']; cl, cr, B = map(np.array, (q['CL'], q['CR'], q['B'])); u = B-np.array([ax, ay]); ln = np.hypot(*u); u = u/ln; v = np.array([u[1], -u[0]]); hw = abs((cr-cl)@v)/2+34; mid = (cl+cr)/2
        yy, xx = np.mgrid[0:H, 0:W]; dx, dy = xx-(mid[0]*.5+(ax+B[0])*.25), yy-(ay+B[1])/2; a_, b_ = dx*v[0]+dy*v[1], dx*u[0]+dy*u[1]
        er = ((a_/hw)**2+(b_/(ln*.5+34))**2) < 1; er &= ~top; w = np.clip(ndi.gaussian_filter(er.astype(float), 3)*1.3, 0, 1)[..., None]; base = im.copy(); base[..., :3] = base[..., :3]*(1-w)+FUR*w
        # no tocar buzo ni trazo exterior del cuello
        hood = (im[..., 0] < 150) & (im[..., 1] < 60) & (im[..., 2] < 70) & (im[..., 0]-im[..., 1] > 40); keep = disk(ndi.binary_opening(hood, iterations=6), 24); base[keep] = im[keep]
        Image.fromarray(base.astype(np.uint8)).save(f'{OUT}/{n}_base.png')
    else: Image.fromarray(im.astype(np.uint8)).save(f'{OUT}/{n}_base.png')
    q['eyes'] = []
    for i, (c, rx, ry, an) in enumerate(d['eyes']):
        c = f(c); yy, xx = np.mgrid[0:H, 0:W]; t = np.radians(an); dx, dy = xx-c[0], yy-c[1]; a_, b_ = dx*np.cos(t)+dy*np.sin(t), -dx*np.sin(t)+dy*np.cos(t)
        zone = ((a_/(rx*1.32))**2+(b_/(ry*1.32))**2) < 1; dark = im[..., :3].max(2) < 95; m = dark & zone; lab, k = ndi.label(m); sz = ndi.sum(m, lab, range(1, k+1)); m = ndi.binary_fill_holes(lab == int(np.argmax(sz))+1)
        m = ndi.binary_opening(m, iterations=9) if not d.get('shut') else m; m = disk(m, 9); ys, xs = np.where(m); o = crop_save(np.zeros((H, W, 3))+FUR, soft(m), f'{n}_ojo{i}')
        cx, cy = float(xs.mean()), float(ys.mean()); px, py = xs-cx, ys-cy; A = px*np.cos(t)+py*np.sin(t); Bb = -px*np.sin(t)+py*np.cos(t)
        q['eyes'].append(dict(c=[round(cx), round(cy)], rx=round(float(np.abs(A).max())), ry=round(float(np.abs(Bb).max())), a=an, o=o)); print(n, i, q['eyes'][-1])
    rig[n] = q
json.dump(rig, open(f'{OUT}/rig.json', 'w'), indent=1)
