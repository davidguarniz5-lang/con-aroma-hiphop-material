/* Actuación de PIPE en el tráiler: sus ilustraciones oficiales (2D) movidas con la voz. Pel.png(t) devuelve el cuadro con transparencia. */
const C = document.getElementById('c'), X = C.getContext('2d', { willReadFrequently: false }); C.width = 1240; C.height = 1400; const BX = 640, BY = 1340, K = .72;
let E, L, TL; const { ss, lerp, clamp } = Rig, N = (t, k) => Actor.N1(t, k), osc = U.osc, S = Math.sin, PI = Math.PI;
const cerca = (t, a, d = .18) => Math.exp(-(((t - a) / d) ** 2)), sube = (t, a, b, d = .16) => ss(a, a + d, t) * (1 - ss(b - d, b, t));
function plan() {
  const e = E; return [ // [desde, pose, extra(t, estado)]
    [-1, 'senala_abierto', (t, s) => { const w = t * 20; s.brazo = [-.25 + .5 * S(w), .15]; s.lean = -.10; s.mueve = [[560, 1560, 60, 200, 0, -46 * Math.max(0, S(w))], [1150, 1560, 60, 200, 0, -46 * Math.max(0, -S(w))]]; s.rest = .6; s.open = .75; s.wideEye = .6; s.earL -= .25; s.earR -= .25; }],
    [e.cae - .02, 'senala', (t, s) => { s.brazo = [.12 * S((t - e.cae) * 15) - .10, .12]; s.tongue = .5; }],
    [e.nec, 'ilusion', (t, s) => { s.wideEye = .8 + .3 * cerca(t, e.ayuden, .3); s.paws = [[-14 * S(t * 7), -34 - 16 * S(t * 9)], [14 * S(t * 7 + 1), -34 - 16 * S(t * 9 + 1.4)]]; }],
    [e.s2, 'senala', (t, s) => { s.brazo = [-.2, .2]; }],
    [e.portal - .06, 'senala_abierto', (t, s) => { const b = ss(e.portal - .06, e.portal + .22, t); s.brazo = [lerp(.1, -.62, b) + .05 * S(t * 6), .2 + .5 * b]; s.lookx = -1.1 * (1 - .7 * sube(t, e.roblox, e.ustedes)); s.looky = -.7; s.wideEye = .5; s.head -= .05 * b; }],
    [e.ustedes - .08, 'ilusion', (t, s) => { s.wideEye = .55; s.happy = sube(t, e.finh2 - .8, e.finh2 + .2); s.paws = [[-10, -20 - 14 * S(t * 7)], [10, -20 - 14 * S(t * 7 + 1)]]; }],
    [e.finh2 + .20, 'senala_abierto', (t, s) => { s.brazo = [-.55 + .10 * S(t * 7), .6]; s.lookx = -1.1; s.looky = -.6; s.wideEye = .7; s.rest = .45; s.open = Math.max(s.open, .42 + .12 * S(t * 7)); }],
    [e.s3, 'pensando', (t, s) => { s.lookx = -.4 + .8 * ss(e.s3 + .8, e.s3 + 1.6, t); s.looky = -.6; s.head += .05 * S(t * 2.2); }],
    [e.mascotas - .30, 'ilusion', (t, s) => { const Q = [[e.mascotas, -1.2, .3], [e.habilidades, -1.0, -.7], [e.poderes, -.4, -1.3], [e.mapas, .4, -1.3], [e.mejoras, 1.0, -.7], [e.mecanicas, 1.2, .3]]; let x = -.8, y = 0; Q.forEach(([a, u, v]) => { const k = ss(a - .10, a + .08, t); x = lerp(x, u, k); y = lerp(y, v, k); }); s.lookx = x; s.looky = y; s.head += .07 * x; s.wideEye = .45 + Q.reduce((r, q) => r + .5 * cerca(t, q[0] + .05, .12), 0); s.paws = [[-8, -18 + 22 * x], [8, -18 - 22 * x]]; }],
    [e.idea - .05, 'senala', (t, s) => { s.brazo = [-.4, .3]; s.rest = .5; s.open = .62; s.tongue = .4; }],
    [e.idea + .72, 'senala_abierto', (t, s) => { const b = ss(e.idea + .72, e.idea + .95, t), p = Math.abs(S((t - e.idea) * 5.2)); s.brazo = [lerp(-.6, -2.02, b) + .10 * p, .7 + .25 * p]; s.lookx = lerp(-.2, -.8, sube(t, e.idea + .8, e.idea + 1.9, .2)); s.looky = lerp(0, 1, sube(t, e.idea + .8, e.idea + 1.9, .2)); s.rest = .4; s.open = .40 + .12 * S(t * 9); s.wideEye = .5; }],
    [e.s4, 'senala_abierto', (t, s) => { s.brazo = [.05 + .10 * S(t * 11), .25]; s.wideEye = .5 + .4 * cerca(t, e.atencion + .1, .3); }],
    [e.sorpresa - .10, 'ilusion', (t, s) => { s.wideEye = 1.25 - .4 * ss(e.sorpresa + .5, e.sorpresa + 1, t); s.lookx = -1.1; s.looky = -.6; s.paws = [[-26, -52], [26, -52]]; s.rest = .8; s.open = Math.max(s.open, .75 * (1 - ss(e.sorpresa + .9, e.sorpresa + 1.1, t))); s.earL -= .22; s.earR -= .22; }],
    [e.personita - .10, 'senala_abierto', (t, s) => { const b = ss(e.hasta - .1, e.hasta + .15, t); s.brazo = [lerp(-.55, -.35, b) + .06 * S(t * 6.5), lerp(.55, .15, b)]; const m = .5 + .5 * S(t * 1.7); s.lookx = lerp(-1.1, .1, m); s.looky = lerp(-.5, 0, m); s.wideEye = .4; }],
    [e.regalar - .08, 'corazon', (t, s) => { s.heart = .06 * S(t * 12); }],
    [e.vip + .02, 'gafas', (t, s) => { s.arm = .05 * S(t * 8) * (1 - ss(e.vip + .6, e.vip + 1, t)); s.head += .05 * S(t * 3.9); s.rest = .3; s.open = Math.max(s.open, .34); s.tongue = .4; }],
    [e.s5, 'senala_abierto', (t, s) => { const b = ss(e.deja - .1, e.deja + .15, t), p = Math.abs(S((t - e.deja) * 5)); s.brazo = [lerp(-.2, -2.02, b) + .10 * p, .5 + .4 * b * p + .2]; s.looky = .9 * sube(t, e.abajo - .4, e.abajo + .5, .15); s.lookx = -.7 * sube(t, e.abajo - .4, e.abajo + .5, .15); s.wideEye = .45; }],
    [e.quien - .08, 'pensando', (t, s) => { s.looky = -.7; s.lookx = .3; }],
    [e.talvez - .08, 'ilusion', (t, s) => { s.wideEye = .7; s.happy = sube(t, e.nos - 1.0, e.nos - .1); s.paws = [[-12, -30 - 14 * S(t * 7)], [12, -30 - 14 * S(t * 7 + 1)]]; }],
    [e.nos - .10, 'senala', (t, s) => { s.brazo = [.13 * S((t - e.nos) * 14) - .06, .15]; s.tongue = .5; }],
    [e.finh5 + .12, 'senala_abierto', (t, s) => { s.brazo = [.12 * S((t - e.nos) * 14) - .06, .15]; const g = sube(t, e.finh5 + .42, e.finh5 + 1.0, .10); s.blink = [g, 0]; s.rest = .5; s.open = .5; s.tongue = .6; s.wideEye = .3; }]];
}
const SALTOS = e => [[e.ayuden, 40], [e.portal + .35, 46], [e.finh2 + .55, 50], [e.finh2 + 1.2, 38], [e.idea + .15, 60], [e.sorpresa + .02, 95], [e.vip + .10, 70], [e.s5 + .22, 50], [e.squishy, 60], [e.finh5 - .28, 70]];
const brinco = t => SALTOS(E).reduce((y, [a, h]) => { const u = (t - a) / .36; return u > 0 && u < 1 ? y - h * 4 * u * (1 - u) : y; }, 0), aplasta = t => SALTOS(E).concat([[E.cae - .36, 120]]).reduce((s, [a, h]) => { const u = t - a, k = h / 70; return s - (u > -.10 && u < 0 ? .09 * k * (1 + u / .10) : 0) + (u >= 0 && u < .36 ? .07 * k * S(u / .36 * PI * 1) : 0) - (u >= .36 ? .15 * k * Math.exp(-8 * (u - .36)) * Math.cos((u - .36) * 20) : 0); }, 1);
window.Pel = {
  async init() { await Rig.init('/capas'); TL = await (await fetch('/datos/timeline.json')).json(); E = await (await fetch('/datos/momentos.json')).json(); E.nec = TL.lines[0].words[1].t - .08; Actor.prep(TL); L = plan(); return { end: 45 }; },
  cuadro(t) {
    const w = Actor.swap(t, L.map(q => [q[0], q[1]]), 34), i = L.reduce((r, q, j) => t >= q[0] ? j : r, 0), corte = [E.s2, E.s3, E.s4, E.s5].some(c => Math.abs(L[i][0] - c) < .01), pr = [E.s2, E.s3, E.s4, E.s5].some(c => c > t && c - t < .15), s = Actor.state(t, { seed: 41, y: brinco }); L[i][2](t, s); let sy = w.sy, y = w.y; if (corte || i <= 1) { sy = 1; y = 0; } else if (pr) sy = 1;
    sy *= aplasta(t); s.sy = sy; s.sx = 1 / Math.sqrt(sy); const yy = y + brinco(t); X.setTransform(1, 0, 0, 1, 0, 0); X.clearRect(0, 0, 1240, 1400); const p = Rig.P[w.pose]; let dx = 0; if (w.pose.startsWith('senala')) dx = -40; Rig.draw(X, w.pose, s, BX + dx, BY, K, t); return { y: +(-yy).toFixed(2), p: w.pose, open: +s.open.toFixed(3) };
  },
  png(t) { const d = this.cuadro(t); return [d, C.toDataURL('image/png').split(',')[1]]; }
};
