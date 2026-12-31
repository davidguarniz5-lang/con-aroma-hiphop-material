"""Une los cuadros: subtítulos palabra por palabra, -1/+1 que flotan sobre la cabeza y acabado de cine. montaje.py cuadros/ timeline.json tiempos.json fuente.ttf audio.wav salida.mp4 [paso]"""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Q, TLf, Tf, F, AU, OUT = sys.argv[1:7]; ST = int(sys.argv[7]) if len(sys.argv) > 7 else 1; W, H, FPS = 1080, 1920, 30; T = json.load(open(Tf)); W_ = [w for l in json.load(open(TLf))['lines'] for w in l['words']]; N = round(T['fin'] * FPS)
def fnt(z, _c={}):
    if z not in _c: _c[z] = ImageFont.truetype(F, z); _c[z].set_variation_by_axes([900])
    return _c[z]
CL = {'pueblo', 'escalón', 'peso', 'tres', 'pesos', 'sábado', 'doscientos', 'saldo', 'pecho', 'menos', 'más', 'abuela', 'precio', 'subir', 'clinc'} | (set() if 'resta' in T else {'brilla'})
def texto(t, z, col, bo=9, k=1.0, a=1.0):
    f = fnt(z); b = f.getbbox(t, stroke_width=bo); im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 48)); d = ImageDraw.Draw(im); p = (20 - b[0], 16 - b[1]); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).text((p[0], p[1] + 9), t, font=f, fill=(0, 0, 0, 150), stroke_width=bo, stroke_fill=(0, 0, 0, 150)); im = Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)), im); ImageDraw.Draw(im).text(p, t, font=f, fill=col, stroke_width=bo, stroke_fill=(12, 10, 12, 255))
    if abs(k - 1) > .004: im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BICUBIC)
    if a < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    return im
def pon(c, im, x, y): c.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)
def brillo(im, cx, cy, w, h, f, col=(255, 122, 18)):
    """el letrero se enciende: pantalla naranja, halo cercano y luz que se riega por el cuerpo. cx, cy, w, h en fracciones del cuadro"""
    if f < .02: return
    k = 4; w_, h_ = W // k, H // k; R = [(cx - w / 2) * w_, (cy - h / 2) * h_, (cx + w / 2) * w_, (cy + h / 2) * h_]; m = Image.new('L', (w_, h_)); ImageDraw.Draw(m).rounded_rectangle(R, 5, fill=255); q = lambda s: np.asarray(m.filter(ImageFilter.GaussianBlur(s)), np.float32) / 255
    g = q(2.5) * .62 + q(12) * .55 + q(34) * .60; g = np.asarray(Image.fromarray((g * 140).clip(0, 255).astype('uint8')).resize((W, H), Image.BICUBIC), np.float32) / 140 * f; b = np.asarray(im, np.float32); im.paste(Image.fromarray((255 - (255 - b) * (1 - (g[..., None] * np.array(col, np.float32) / 255).clip(0, 1))).clip(0, 255).astype('uint8')))
def chispas(im, p, u):
    """destellos dorados que saltan del letrero cuando suena el clinc"""
    k = 1 / 3; g = Image.new('RGB', (W // 3, H // 3)); d = ImageDraw.Draw(g); R = np.random.default_rng(5); cx, cy = (p[0] - .025) * W * k, (p[1] + .175) * H * k; v = max(0, 1 - u / .5)
    for i in range(22):
        a = R.uniform(0, 6.283); q = R.uniform(150, 330) * (1 - np.exp(-6 * u)); x = cx + (np.cos(a) * (q + 70)) * k; y = cy + (np.sin(a) * (q * .6 + 25) + 260 * u * u) * k; s = R.uniform(5, 13) * v * (.7 + .3 * np.sin(40 * u + i)); c = (255, int(R.uniform(170, 225)), 70)
        d.polygon([(x, y - s), (x + s * .22, y - s * .22), (x + s, y), (x + s * .22, y + s * .22), (x, y + s), (x - s * .22, y + s * .22), (x - s, y), (x - s * .22, y - s * .22)], fill=c)
    gl = np.asarray(g.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BICUBIC), np.float32) * 1.3 + np.asarray(g.resize((W, H), Image.BICUBIC), np.float32); b = np.asarray(im, np.float32); im.paste(Image.fromarray((255 - (255 - b) * (1 - gl.clip(0, 255) / 255)).astype('uint8')))
per = T.get('paso', (T['C'] - T['B']) / 4.1); E0 = T.get('resta', T['B'] + .62 * per); EV = [(E0 + j * per, 'em', '-1', -1) for j in range(3)] + [(T['menos'], 'av', '-1', -1), (T['mas'], 'av', '+1', 1)]; TOM = [T[k] for k in 'ABCDEFG'] + [T['fin']]
yy, xx = np.mgrid[0:H, 0:W]; vi = (1 - .26 * np.clip((((xx / W - .5) * 1.25) ** 2 + ((yy / H - .5) * 1.12) ** 2) * 2.1 - .18, 0, 1))[..., None].astype(np.float32)
SOLO = [int(x) for x in sys.argv[8].split(',')] if len(sys.argv) > 8 else None
ff = None if SOLO else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS / ST), '-i', '-', '-i', AU, '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in SOLO or range(0, N, ST):
    t = n / FPS; im = Image.open(f'{Q}{n:05d}.png').convert('RGB'); pr = json.load(open(f'{Q}{n:05d}.json'))
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    p = im.resize((W // 4, H // 4), Image.BILINEAR); a = np.asarray(p, np.float32); a = np.clip(a - 205, 0, 50) * 1.5; g = np.asarray(Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC), np.float32); x = np.asarray(im, np.float32); x = 255 - (255 - x) * (255 - g * .75) / 255; im = Image.fromarray((x * vi).clip(0, 255).astype('uint8'))
    k = max(i for i in range(7) if t >= TOM[i] - 1e-6)
    for t0, q, s, lado in EV:
        u = (t - t0) / .85
        if not 0 <= u < 1 or not TOM[k] - 1e-6 <= t0 < TOM[k + 1]: continue
        e = 1 + .45 * np.exp(-9 * u) * np.cos(16 * u) if u > 0 else .4; X, Y, _ = pr[q]; an = 190 if q == 'em' else 235; tx = texto(s, 128, (255, 44, 44, 255) if s[0] == '-' else (58, 226, 84, 255), 11, e, min(1, (1 - u) * 3.2)); pon(im, tx, min(W - 110, max(110, X * W + lado * an)), Y * H - 10 - 170 * (1 - (1 - u) ** 2))
    if k == 2: brillo(im, pr['ab'][0] - .118, pr['ab'][1] + .163, .21, .062, .42 + .22 * np.cos((t - T['C']) * 9))
    if k == 4: v = min(1, max(0, (t - T['brilla'] + .08) / .5)); z_ = pr['av'][2]; brillo(im, pr['av'][0] + .002, pr['av'][1] + 3.03 / z_, 3.4 / z_, .92 / z_, v * v * (3 - 2 * v) * (.92 + .10 * np.sin(t * 20)))
    if t >= T.get('clinc', 1e9): brillo(im, pr['av'][0] - .014, pr['av'][1] + .172, .185, .05, 1.15 * np.exp(-3.2 * (t - T['clinc'])), (255, 190, 40))
    if 0 <= t - T.get('clinc', 1e9) < .5: chispas(im, pr['av'], t - T['clinc'])
    c = [w for w in W_ if w['t'] - .03 <= t]
    if c and t < c[-1]['e'] + .35:
        w = c[-1]; s = ''.join(h for h in w['w'].lower() if h.isalpha() or h in 'áéíóúñ'); u = t - w['t'] + .03; pon(im, texto(s, 84, (255, 48, 48, 255) if s in CL else (255, 255, 255, 255), 9, 1 + .22 * np.exp(-u * 26)), W / 2, H * (.74 if k == 4 else .70))
    if SOLO: im.save(f'{OUT}_{n:05d}.jpg', quality=90); continue
    ff.stdin.write(im.tobytes())
if not SOLO: ff.stdin.close(); ff.wait()
print('listo', OUT)
