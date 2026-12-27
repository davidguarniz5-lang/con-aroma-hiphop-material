/* RIG 2D DE PIPE — anima las ilustraciones oficiales sin redibujar al personaje.
   1) capa de cara (base + menton/boca + belfos + parpados) en el espacio de la ilustracion
   2) malla deformable en WebGL: cabeza, orejas, pompon, brazo, patas, respiracion, trazo vivo
   3) transformacion completa: saltos, estirar/encoger, inclinacion */
(function (g) {
  const INK = '#0b0708', FUR = '#fdebe6', CHIN = '#867274', CHIN_D = '#6f5c5f', MOUTH = '#1f060b', TONG = '#f96e86', TONG_D = '#e4506c';
  const ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const P = {}; let gl, glc, prog, loc, buf, ibuf, tex, face, fx;
  const load = u => new Promise((r, e) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => e(u); i.src = u; });
  async function init(dir) {
    const rig = await (await fetch(dir + '/rig.json')).json();
    await Promise.all(Object.entries(rig).map(async ([n, q]) => {
      const p = P[n] = { ...q, n }; p.base_img = await load(`${dir}/${n}_base.png`);
      if (q.lobes) p.lobes_img = await load(`${dir}/${n}_belfos.png`);
      p.eye_img = await Promise.all(q.eyes.map((_, i) => load(`${dir}/${n}_ojo${i}.png`)));
      if (q.apex) { const [ax, ay] = q.apex, [bx, by] = q.B, l = Math.hypot(bx - ax, by - ay); p.u = [(bx - ax) / l, (by - ay) / l]; p.v = [p.u[1], -p.u[0]]; if (p.v[0] < 0) p.v = [-p.v[0], -p.v[1]]; p.L = q.open ? 188 : Math.min(l, 200); if (n === 'corazon') p.L = 150; }
      const nx = Math.ceil(q.w / 24), ny = Math.ceil(q.h / 24), v = [], ix = []; for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) v.push(i / nx * q.w, j / ny * q.h);
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i; ix.push(a, a + 1, a + nx + 2, a, a + nx + 2, a + nx + 1); }
      if (q.brazo) p.brazo_img = await load(`${dir}/${n}_brazo.png`);
      if (q.manos) p.manos_img = await Promise.all([0, 1].map(i => load(`${dir}/${n}_pata${i}.png`)));
      p.grid = new Float32Array(v); p.idx = new Uint16Array(ix); p.out = new Float32Array(v.length * 2);
    }));
    glc = document.createElement('canvas'); glc.width = 1080; glc.height = 1920; gl = glc.getContext('webgl2', { premultipliedAlpha: true, antialias: false, preserveDrawingBuffer: true }); if (!gl) throw 'sin webgl2';
    const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o); return o; };
    prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, `#version 300 es
in vec4 a; uniform vec2 s; out vec2 uv; void main(){ uv=a.zw; gl_Position=vec4(a.xy/s*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);} `));
    gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, `#version 300 es
precision highp float; in vec2 uv; uniform sampler2D t; uniform vec4 k; uniform float al; out vec4 o; void main(){ vec4 c=texture(t,uv); c.rgb=mix(c.rgb,k.rgb*c.a,k.a); o=c*al; }`)); gl.linkProgram(prog); gl.useProgram(prog);
    loc = { a: gl.getAttribLocation(prog, 'a'), s: gl.getUniformLocation(prog, 's'), k: gl.getUniformLocation(prog, 'k'), al: gl.getUniformLocation(prog, 'al') };
    buf = gl.createBuffer(); ibuf = gl.createBuffer(); tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); face = document.createElement('canvas'); fx = face.getContext('2d', { willReadFrequently: false });
    return P;
  }

  /* ---------- boca: menton, interior y lengua, siempre DEBAJO de los belfos originales ---------- */
  function mouth(c, p, s) {
    const o = clamp(s.open || 0, 0, 1.25), w = s.wide || 0, r = s.round || 0, A = p.apex, u = p.u, v = p.v, L = p.L;
    const at = (d, x) => [A[0] + u[0] * d + v[0] * x, A[1] + u[1] * d + v[1] * x], pr = q => [(q[0] - A[0]) * u[0] + (q[1] - A[1]) * u[1], (q[0] - A[0]) * v[0] + (q[1] - A[1]) * v[1]];
    const l = pr(p.CL), rr = pr(p.CR), k = p.open ? .92 : 1, cl = [l[0] * k, l[1] * k], cr = [rr[0] * k, rr[1] * k], mid = (cl[1] + cr[1]) / 2;
    const drop = 46 * o - 6 * (s.puff || 0), nar = 1 - .10 * r + .05 * w, bot = L + drop;
    const a = at(cl[0] + drop * .55, mid + (cl[1] - mid) * nar), b = at(bot, mid), d = at(cr[0] + drop * .55, mid + (cr[1] - mid) * nar), hw = (cr[1] - cl[1]) / 2 * nar;
    c.lineCap = c.lineJoin = 'round';
    c.beginPath(); c.moveTo(...at(-10, 0)); c.lineTo(...a); c.bezierCurveTo(...at(lerp(cl[0], bot, .75) + drop * .3, cl[1] * nar + hw * .12), ...at(bot, mid - hw * .62), ...b); c.bezierCurveTo(...at(bot, mid + hw * .62), ...at(lerp(cr[0], bot, .75) + drop * .3, cr[1] * nar - hw * .12), ...d); c.closePath();
    const gr = c.createRadialGradient(...at(20, mid * .3), 10, ...at(20, mid * .3), L * .95); gr.addColorStop(0, CHIN_D); gr.addColorStop(.55, CHIN); gr.addColorStop(1, CHIN); c.fillStyle = gr; c.fill();
    c.beginPath(); c.moveTo(...a); c.bezierCurveTo(...at(lerp(cl[0], bot, .75) + drop * .3, cl[1] * nar + hw * .12), ...at(bot, mid - hw * .62), ...b); c.bezierCurveTo(...at(bot, mid + hw * .62), ...at(lerp(cr[0], bot, .75) + drop * .3, cr[1] * nar - hw * .12), ...d); c.strokeStyle = INK; c.lineWidth = 15; c.stroke();
    if (o > .03) {
      const gap = 14 + (p.n === 'corazon' ? 120 : 196) * o, t = clamp(.30 + .52 * o, 0, .92) * (1 + .22 * w - .30 * r), m = mid * clamp(gap / L, 0, 1);
      const pl = [cl[0] * t, cl[1] * t], q = [cr[0] * t, cr[1] * t], h2 = (q[1] - pl[1]) / 2, fl = .62 + .25 * w;
      const path = () => { c.beginPath(); c.moveTo(...at(-14, 0)); c.lineTo(...at(pl[0] - 8, pl[1] - 6)); c.bezierCurveTo(...at(Math.max(pl[0], gap * .8), pl[1] * .98), ...at(gap, m - h2 * fl), ...at(gap, m)); c.bezierCurveTo(...at(gap, m + h2 * fl), ...at(Math.max(q[0], gap * .8), q[1] * .98), ...at(q[0] - 8, q[1] + 6)); c.closePath(); };
      c.save(); path(); c.fillStyle = MOUTH; c.fill(); c.clip();
      const tg = clamp((o - .10) / .3, 0, 1), up = s.tongue || 0; if (tg > 0) {
        const cy = gap * (1.02 - .30 * tg - .16 * up), rx = h2 * (.80 - .12 * r), ry = gap * (.36 + .05 * w), ce = at(cy, m), an = Math.atan2(v[1], v[0]);
        c.beginPath(); c.ellipse(ce[0], ce[1], rx + 9, ry + 9, an, 0, 7); c.fillStyle = INK; c.globalAlpha = tg; c.fill(); c.beginPath(); c.ellipse(ce[0], ce[1], rx, ry, an, 0, 7); c.fillStyle = TONG; c.fill();
        c.beginPath(); c.ellipse(...at(cy - ry * .30, m - rx * .1), rx * .72, ry * .42, an, 0, 7); c.fillStyle = '#ff8fa3'; c.fill(); c.beginPath(); c.moveTo(...at(cy - ry * .95, m)); c.lineTo(...at(cy - ry * .15, m)); c.strokeStyle = TONG_D; c.lineWidth = 7; c.stroke(); c.globalAlpha = 1;
      }
      c.restore(); path(); c.strokeStyle = INK; c.lineWidth = 14; c.stroke();
    }
  }

  /* ---------- ojos: parpados con la forma exacta del ojo dibujado ---------- */
  function eyes(c, p, s) {
    p.eyes.forEach((e, i) => {
      const b = clamp(Array.isArray(s.blink) ? s.blink[i] : (s.blink || 0), 0, 1), hp = clamp(s.happy || 0, 0, 1), img = p.eye_img[i], an = e.a * Math.PI / 180, { rx, ry } = e;
      const X = (u, y) => [e.c[0] + u * rx * Math.cos(an) - y * Math.sin(an), e.c[1] + u * rx * Math.sin(an) + y * Math.cos(an)];
      const curve = (fn, u0 = -1, u1 = 1, N = 22) => { const q = []; for (let k = 0; k <= N; k++) { const u = lerp(u0, u1, k / N); q.push(X(u, fn(u))); } return q; };
      const tr = q => q.forEach((z, k) => k ? c.lineTo(...z) : c.moveTo(...z));
      const crescent = (fn, th) => { const a = curve(u => fn(u) - th * .5 * (1 - u * u * .85), -.80, .80), z = curve(u => fn(u) + th * .5 * (1 - u * u * .85), -.80, .80).reverse(); c.beginPath(); tr(a.concat(z)); c.closePath(); c.fillStyle = INK; c.fill(); c.strokeStyle = INK; c.lineWidth = 7; c.stroke(); };
      if (p.shut) {                                       // pose dormida: el ojo se ABRE
        const o = clamp(s.eyeOpen || 0, 0, 1) * (1 - b); if (o < .03) return;
        c.drawImage(img, e.o[0], e.o[1]); c.drawImage(img, e.o[0], e.o[1] - 14); const R = 60, up = u => -R * o * Math.sqrt(Math.max(0, 1 - u * u)) + 4, dn = u => R * lerp(.45, .92, o) * Math.sqrt(Math.max(0, 1 - u * u)) + 4;
        c.beginPath(); tr(curve(up, -.76, .76).concat(curve(dn, -.76, .76).reverse())); c.closePath(); c.fillStyle = INK; c.fill(); c.save(); c.clip(); const lx = s.lookx || 0; c.fillStyle = '#fff'; c.beginPath(); c.ellipse(...X(.12 + lx * .2, -24), 19, 13, an, 0, 7); c.fill(); c.beginPath(); c.arc(...X(-.28 + lx * .2, 20), 6, 0, 7); c.fill(); c.restore();
        c.beginPath(); tr(curve(up, -.80, .80)); c.strokeStyle = INK; c.lineWidth = 15; c.lineCap = 'round'; c.stroke(); return;
      }
      const open = u => -ry * 1.12 * Math.sqrt(Math.max(.05, 1 - .8 * u * u)), shut = u => ry * (.10 + .34 * (1 - u * u));
      if (b > .02) {
        const sd = (s.sad || 0) * (i ? 1 : -1) * ry * .42 * (1 - b * .6), f = u => lerp(open(u), shut(u), b) + sd * u; c.save(); if (b < .96) { c.beginPath(); tr(curve(f, -1.3, 1.3).concat([X(1.4, -ry * 2), X(-1.4, -ry * 2)])); c.closePath(); c.clip(); } c.drawImage(img, e.o[0], e.o[1]); c.restore();
        if (b < .96) { c.save(); c.beginPath(); tr(curve(f, -.84, .84)); c.strokeStyle = INK; c.lineWidth = 13; c.lineCap = 'round'; c.stroke(); c.restore(); } else crescent(shut, 27);
      }
      if (hp > .02 && b < .5) {                           // sonrisa con los ojos: sube el parpado inferior
        const lo = u => ry * 1.12 * Math.sqrt(Math.max(.05, 1 - .8 * u * u)), hs = u => -ry * (.42 - .52 * u * u) * 1.0, f = u => lerp(lo(u), hs(u), hp);
        c.save(); if (hp < .96) { c.beginPath(); tr(curve(f, -1.3, 1.3).concat([X(1.4, ry * 2), X(-1.4, ry * 2)])); c.closePath(); c.clip(); } c.drawImage(img, e.o[0], e.o[1]); c.restore();
        if (hp < .96) { c.beginPath(); tr(curve(f, -.82, .82)); c.strokeStyle = INK; c.lineWidth = 11; c.lineCap = 'round'; c.stroke(); } else crescent(hs, 30);
      }
    });
  }
  function blush(c, p, k) { p.eyes.forEach((e, i) => { const x = e.c[0] + (i ? 1 : -1) * 6, y = e.c[1] + e.ry * 1.75, g = c.createRadialGradient(x, y, 4, x, y, 62); g.addColorStop(0, `rgba(250,120,140,${.62 * k})`); g.addColorStop(.6, `rgba(250,140,155,${.4 * k})`); g.addColorStop(1, 'rgba(250,150,160,0)'); c.save(); c.translate(x, y); c.scale(1.15, .72); c.translate(-x, -y); c.fillStyle = g; c.fillRect(x - 80, y - 80, 160, 160); c.restore(); }); }

  /* patitas juntas: antebrazos de la misma sudadera + las patas originales. join 0..1, apret = apretoncito */
  function manos(c, p, s) {
    const j = s.join ?? 1, ap = s.apret || 0, X = 640 + (s.mx || 0), Y = 1010 + (s.my || 0), T = [[lerp(400, X - 62 + 5 * ap, j), lerp(900, Y, j), lerp(.1, .62, j)], [lerp(900, X + 66 - 5 * ap, j), lerp(1000, Y + 4, j), lerp(-.1, -.62, j)]], E = [[262, 1010], [1010, 1108]];
    c.lineCap = 'round'; c.lineJoin = 'round'; [1, 0].forEach(i => { const [x, y, r] = T[i], [ex, ey] = E[i], d = i ? 1 : -1, hx = x + d * 58, hy = y + 60, path = () => { c.beginPath(); c.moveTo(ex, ey); c.quadraticCurveTo((ex + hx) / 2 + d * 10, Math.max(ey, hy) + 62, hx, hy); };
      path(); c.strokeStyle = INK; c.lineWidth = 158; c.stroke(); path(); const g = c.createLinearGradient(0, y - 40, 0, y + 170); g.addColorStop(0, '#840d29'); g.addColorStop(1, '#5c071a'); c.strokeStyle = g; c.lineWidth = 128; c.stroke(); c.save(); c.globalAlpha = .55; c.beginPath(); c.moveTo((ex + hx) / 2 - 24, Math.max(ey, hy) + 40); c.quadraticCurveTo((ex + hx) / 2, Math.max(ey, hy) + 6, (ex + hx) / 2 + 30, Math.max(ey, hy) - 4); c.strokeStyle = INK; c.lineWidth = 9; c.stroke(); c.restore();
      c.save(); c.translate(hx - d * 14, hy - 14); c.rotate(Math.atan2(hy - 14 - y, d * (hx - x)) * d); c.restore(); const im = p.manos_img[i], q = p.manos[i]; c.save(); c.translate(x, y); c.rotate(r); c.drawImage(im, -q[2], -q[3]); c.restore(); });
  }

  /* brazo suelto: manga de la misma sudadera + puño y pata originales. brazo = [angulo, alargue 0..1] (0 = saludo original; negativo baja hacia afuera) */
  function brazo(c, p, s) {
    const [g, al] = s.brazo || [0, 0], B = p.brazo, [hx, hy] = B.h, a = B.a0 + g, L = 118 + 90 * (al || 0), x = hx + Math.cos(a) * L, y = hy + Math.sin(a) * L, dx = Math.cos(a), dy = Math.sin(a), cx = hx + dx * L * .5 + (s.codo || 0) * dy, cy = hy + dy * L * .5 - (s.codo || 0) * dx, path = () => { c.beginPath(); c.moveTo(hx, hy); c.quadraticCurveTo(cx, cy, x + dx * 30, y + dy * 30); };
    c.save(); c.lineCap = 'round'; c.save(); c.beginPath(); c.rect(0, 0, p.w, p.h); c.arc(hx + 40, hy + 25, 118, 0, 7, true); c.clip('evenodd'); path(); c.strokeStyle = INK; c.lineWidth = 262; c.stroke(); c.restore(); path(); c.strokeStyle = '#7a1026'; c.lineWidth = 220; c.stroke(); c.translate(x, y); c.rotate(g); c.drawImage(p.brazo_img, -B.piv[0], -B.piv[1]); c.restore();
  }

  /* ---------- malla ---------- */
  const hsh = (i, j, k) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) + Math.imul(k, 1274126177); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296 * 2 - 1; };
  function noise(x, y, k) { const i = Math.floor(x), j = Math.floor(y), a = ss(0, 1, x - i), b = ss(0, 1, y - j); return lerp(lerp(hsh(i, j, k), hsh(i + 1, j, k), a), lerp(hsh(i, j + 1, k), hsh(i + 1, j + 1, k), a), b); }
  function warp(p, s, t) {
    const G = p.grid, O = p.out, n = G.length / 2, fr = Math.floor(t * 8) % 4, boil = s.boil ?? 1.5, D = [];
    const rot = (px, py, a, wf) => { if (Math.abs(a) > 1e-5) { const ca = Math.cos(a), sa = Math.sin(a); D.push((q) => { const w = wf(q[0], q[1]); if (w <= 0) return; const dx = q[0] - px, dy = q[1] - py; q[0] += w * (dx * ca - dy * sa - dx); q[1] += w * (dx * sa + dy * ca - dy); }); } };
    const rad = (x, y, r1, r2) => (a, b) => 1 - ss(r1, r2, Math.hypot(a - x, b - y));
    const mov = (x, y, r1, r2, dx, dy, sc = 0) => { if (dx || dy || sc) { const f = rad(x, y, r1, r2); D.push(q => { const w = f(q[0], q[1]); if (w > 0) { q[0] += w * (dx + (q[0] - x) * sc); q[1] += w * (dy + (q[1] - y) * sc); } }); } };
    if (p.pom) { const [x, y, r] = p.pom, d = Math.hypot(x - p.bend[0], y - p.bend[1]); rot(...p.bend, s.pom || 0, rad(x, y, r * .9, Math.max(r * 1.5, d + 40))); }
    (p.ears || []).forEach((e, i) => { const left = e[0] < e[2]; rot(e[2], e[3], (left ? -1 : 1) * ((left ? s.earL : s.earR) || 0), rad(e[0], e[1], 85, 175)); });
    if (p.arm && s.arm) { const { p: q0, a, r } = p.arm, lx = a[0] - q0[0], ly = a[1] - q0[1], L = Math.hypot(lx, ly), ux = lx / L, uy = ly / L; rot(q0[0], q0[1], s.arm, (x, y) => { const dx = x - q0[0], dy = y - q0[1], tt = (dx * ux + dy * uy) / L, la = Math.abs(dx * uy - dy * ux); return ss(-.05, .45, tt) * (1 - ss(r * .85, r * 1.25, la)); }); }
    (p.feet || []).forEach((f, i) => rot(f[2], f[3], (i ? 1 : -1) * ((i ? s.footR : s.footL) || 0), rad(f[0], f[1], 130, 230)));
    if (p.tail && s.tail) rot(p.tail[2], p.tail[3], s.tail, rad(p.tail[0], p.tail[1], 70, 130));
    if (p.paws && s.paws) p.paws.forEach((q, i) => mov(q[0], q[1], 90, 210, s.paws[i] ? s.paws[i][0] : 0, s.paws[i] ? s.paws[i][1] : 0));
    if (s.mueve) s.mueve.forEach(q => mov(...q));   // levanta patas al caminar
    if (p.heart && s.heart) mov(p.heart[0], p.heart[1], p.heart[2], p.heart[2] * 1.4, 0, 0, s.heart);
    if (s.wideEye) p.eyes.forEach(e => mov(e.c[0], e.c[1], e.rx * .8, e.rx * 1.7, 0, -4 * s.wideEye, .13 * s.wideEye));
    if (s.lookx || s.looky) p.eyes.forEach(e => mov(e.c[0], e.c[1], e.rx * .3, e.rx * 1.25, 9 * (s.lookx || 0), 7 * (s.looky || 0)));
    if (s.smile && p.apex) [p.CL, p.CR].forEach((q, i) => mov(q[0] + (q[0] - p.apex[0]) * .45, q[1] + (q[1] - p.apex[1]) * .10, 60, 190, (i ? 1 : -1) * 7 * s.smile, -20 * s.smile));
    if (s.nose && p.apex) mov(p.apex[0] - p.u[0] * 190, p.apex[1] - p.u[1] * 190, 50, 130, 0, -7 * s.nose);
    const [nx, ny] = p.neck, ha = s.head || 0, ca = Math.cos(ha), sa = Math.sin(ha), hx = s.hx || 0, hy = s.hy || 0, br = s.breath || 0, base = p.base, HH = base - p.top;
    const q = [0, 0], M = s.M, W = p.w, H = p.h;
    for (let i = 0; i < n; i++) {
      const gx = q[0] = G[2 * i], gy = q[1] = G[2 * i + 1]; for (const f of D) f(q);
      const w = ss(ny + 95, ny - 190, q[1]) * (p.n === 'asomado' ? ss(150, 330, q[0] - (230 - q[1] * .084)) : 1), dx = q[0] - nx, dy = q[1] - (ny + 60);
      q[0] += w * (dx * ca - dy * sa - dx + hx); q[1] += w * (dx * sa + dy * ca - dy + hy);
      const h = (base - q[1]) / HH, be = Math.exp(-(((h - .30) / .22) ** 2)); q[0] += (q[0] - W / 2) * .013 * br * be; q[1] -= 9 * br * ss(.05, .6, h);
      if (boil) { q[0] += boil * noise(gx * .011, gy * .011, fr + 1); q[1] += boil * noise(gx * .011, gy * .011, fr + 11); }
      // cuerpo entero: origen en el centro de la base
      let x = q[0] - W / 2, y = q[1] - base; x += (s.lean || 0) * -y; x *= s.sx; y *= s.sy;
      O[4 * i] = M.a * x + M.c * y + M.e; O[4 * i + 1] = M.b * x + M.d * y + M.f; O[4 * i + 2] = gx / W; O[4 * i + 3] = gy / H;
    }
  }

  /* dibuja a PIPE: (x,y)=centro de la base en el lienzo, k=escala */
  function draw(ctx, name, st, x, y, k, t, o = {}) {
    const p = P[name], c = fx, s = { sx: 1, sy: 1, ...st }; if (face.width !== p.w || face.height !== p.h) { face.width = p.w; face.height = p.h; } else c.clearRect(0, 0, p.w, p.h);
    c.drawImage(p.base_img, 0, 0); if (p.apex) { mouth(c, p, s); c.drawImage(p.lobes_img, p.lobes[0], p.lobes[1]); } if (s.blush) blush(c, p, s.blush); eyes(c, p, s); if (p.manos_img) manos(c, p, s); if (p.brazo_img) brazo(c, p, s); if (o.paint) o.paint(c, p);
    if (o.clip) { c.save(); c.globalCompositeOperation = 'destination-in'; c.beginPath(); o.clip.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.closePath(); c.fillStyle = '#000'; c.fill(); c.restore(); }
    ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); ctx.scale((o.flip ? -1 : 1) * k, k); s.M = ctx.getTransform(); ctx.restore(); warp(p, s, t);
    const cw = ctx.canvas.width, ch = ctx.canvas.height; if (glc.width !== cw || glc.height !== ch) { glc.width = cw; glc.height = ch; }
    gl.viewport(0, 0, cw, ch); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, face); gl.generateMipmap(gl.TEXTURE_2D);
    gl.uniform2f(loc.s, cw, ch); gl.uniform4f(loc.k, ...(o.tint || [0, 0, 0, 0])); gl.uniform1f(loc.al, o.alpha ?? 1); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, p.out, gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(loc.a); gl.vertexAttribPointer(loc.a, 4, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibuf); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, p.idx, gl.DYNAMIC_DRAW); gl.drawElements(gl.TRIANGLES, p.idx.length, gl.UNSIGNED_SHORT, 0);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0); ctx.restore();
  }
  g.Rig = { init, draw, P, ss, lerp, clamp, noise, INK, load };
})(window);
