/* Actuación de PIPE en «Plantas contra Zombis, si tuviera sentido»: sus ilustraciones oficiales (2D) movidas con la voz.
   A la derecha señala la escena; a la izquierda la mira y reacciona. Pel.png(t) devuelve el cuadro con transparencia. */
const C = document.getElementById('c'), X = C.getContext('2d', { willReadFrequently: false }); C.width = 1240; C.height = 1400; const BX = 640, BY = 1340, K = .72;
let E, L, TL, W, B, Z; const { ss, lerp, clamp } = Rig, S = Math.sin, PI = Math.PI;
const cerca = (t, a, d = .18) => Math.exp(-(((t - a) / d) ** 2)), sube = (t, a, b, d = .16) => ss(a, a + d, t) * (1 - ss(b - d, b, t));
const senala = (a, b, v = 6) => (t, s) => { s.brazo = [lerp(.1, a, 1) + .07 * S(t * v), b]; s.lookx = -1.1 * (.55 + .45 * S(t * 1.3)); s.looky = -.65; s.wideEye = .5; };
const mira = (x, y, w = .5) => (t, s) => { s.lookx = x; s.looky = y; s.wideEye = w; };
function plan() {
  const { k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12 } = W, F = k => E.l[k][1]; return [ // [desde, pose, extra(t, estado)]
    [-1, 'senala_abierto', (t, s) => { s.brazo = [-.45 + .30 * S(t * 13), .45]; s.wideEye = .7; s.looky = -.8; s.lookx = -.2; s.rest = .45; s.open = Math.max(s.open, .42); s.tongue = .4; s.earL -= .2; s.earR -= .2; }],
    [k1.si - .08, 'pensando', (t, s) => { s.lookx = -.5; s.looky = -.9; s.head += .05 * S(t * 3); }],
    [k1.soy - .10, 'saludo', (t, s) => { s.arm = .22 * S((t - k1.soy) * 15); s.rest = .4; s.tongue = .5; }],
    [k1.vengo - .05, 'senala_abierto', (t, s) => { s.brazo = [-.35 + .14 * S(t * 11), .3]; s.wideEye = .55; s.rest = .3; }],
    [Z.s2, 'senala_abierto', (t, s) => { s.brazo = [.05 + .10 * S(t * 8), .15]; s.lookx = .9 * ss(k2.zombis - .1, k2.zombis + .1, t); s.looky = -.6; s.wideEye = .5; }],
    [k2.inteligentes - .10, 'ilusion', (t, s) => { s.lookx = 1.0; s.looky = -.6; s.wideEye = 1.0 - .4 * ss(k2.inteligentes + .4, k2.inteligentes + .9, t); s.paws = [[-14, -34 - 10 * S(t * 7)], [14, -34 - 10 * S(t * 7 + 1)]]; }],
    [k2.mirenlos - .10, 'pensando', (t, s) => { s.lookx = -.9 + .7 * ss(k2.mirenlos + .3, k2.mirenlos + 1.1, t); s.looky = -.5; s.head += .05 * S(t * 2.4); }],
    [k2.no - .08, 'senala_abierto', (t, s) => { s.brazo = [-.15 + .32 * S((t - k2.no) * 12), .2]; s.lookx = 0; s.wideEye = .3; }],
    [Z.s4, 'gafas', (t, s) => { s.head += .06 * S(t * 5.4); s.lean = .05 * S(t * 2.7); s.rest = .25; }],
    [Z.s5, 'ilusion', (t, s) => { const q = t * 13; s.lookx = 1; s.looky = -.6; s.wideEye = .6; s.paws = [[-16 * S(q), -40 - 26 * S(q)], [16 * S(q), -40 + 26 * S(q)]]; }],
    [Z.s6, 'musica', (t, s) => { s.head += .12 * S(t * 7.6); s.lean = .08 * S(t * 7.6); s.rest = .2; }],
    [Z.s7, 'ilusion', (t, s) => { s.lookx = 1; s.looky = lerp(.2, -1, ss(k4.pueden, k4.escaleras + .4, t)); s.wideEye = .5; s.paws = [[-8, -20 - 34 * Math.max(0, S(t * 9))], [8, -20 - 34 * Math.max(0, -S(t * 9))]]; }],
    [Z.s8, 'suplica', (t, s) => { s.lookx = .8; s.looky = -1.2; s.wideEye = 1; s.head += .06 * S(t * 3); }],
    [Z.s9, 'senala_abierto', (t, s) => { s.brazo = [.15 + .22 * S(t * 10), .35]; s.lookx = -1.1; s.looky = .2; s.wideEye = .75; }],
    [Z.s10, 'pensando', (t, s) => { s.lookx = -.6 + .7 * S(t * .9); s.looky = -.6; s.head += .05 * S(t * 2); }],
    [k5.por - .08, 'senala_abierto', senala(-.35, .35, 8)],
    [k5.estan - .06, 'ilusion', (t, s) => { s.wideEye = 1.05; s.lookx = -1.1 + .5 * S(t * 3.4); s.looky = -.5; s.paws = [[-20, -46 - 10 * S(t * 11)], [20, -46 - 10 * S(t * 11 + 1)]]; s.earL -= .15; s.earR -= .15; }],
    [k5.ejercito + .5, 'senala_abierto', senala(-.55, .6, 9)],
    [Z.s11, 'serio', (t, s) => { s.lookx = -.8; s.looky = -.2; }],
    [k6.y - .06, 'pensando', (t, s) => { s.lookx = -.3; s.looky = -1; s.head += .07 * S(t * 2.2); }],
    [k6.amanece - .04, 'ilusion', (t, s) => { s.wideEye = .7 + .5 * cerca(t, k6.cabezon + .1, .35); s.lookx = -1; s.looky = -.8; const g = 1 + .8 * sube(t, k6.mas, k6.normal + .3); s.paws = [[-22 * g, -38 * g], [22 * g, -38 * g]]; }],
    [Z.s13, 'ladeado', (t, s) => { s.head += .06 * S(t * 2.6); s.lookx = .9; }],
    [k6.donde - .06, 'suplica', (t, s) => { s.lookx = 1.1; s.looky = -.4; s.wideEye = .8; s.head += .10 * S((t - k6.no) * 9) * sube(t, k6.no, k6.planta + .3); }],
    [Z.s14, 'serio', (t, s) => { s.lookx = .6; s.looky = -.2; }],
    [k7.sabotaje - .06, 'suplica', (t, s) => { s.wideEye = 1.1; s.lookx = .8; s.looky = -.6; s.rest = .35; }],
    [Z.s15, 'sentado', (t, s) => { s.lookx = -.7 * S(t * 1.1); s.head += .06 * S(t * 2.3); }],
    [k8.cuando - .08, 'senala_abierto', senala(-.40, .45, 9)],
    [k8.no - .06, 'pensando', (t, s) => { s.lookx = -1; s.looky = -.5; s.head += .09 * S((t - k8.no) * 9) * sube(t, k8.no, k8.nada + .4); }],
    [k8.aunque - .08, 'senala_abierto', (t, s) => { const b = cerca(t, k8.pega, .3) + cerca(t, k8.nuca + .1, .3); s.brazo = [-.30 - .32 * Math.min(1, b) + .08 * S(t * 12), .4 + .4 * Math.min(1, b)]; s.lookx = -1.1; s.looky = -.8; s.wideEye = .6 + .4 * Math.min(1, b); }],
    [k8.a2 ? k8.a2 - .02 : k8.sus - .1, 'suplica', (t, s) => { s.wideEye = .7; s.lookx = -.6; s.looky = -.3; }],
    [Z.s17, 'ilusion', (t, s) => { s.lookx = -1.0; s.looky = -.3; s.wideEye = .4; s.paws = [[-10, -20 - 10 * S(t * 7)], [10, -20 - 10 * S(t * 7 + 1)]]; }],
    [B[0], 'suplica', (t, s) => { s.wideEye = 1.3; s.lookx = -1; s.looky = -.8; s.rest = .75; s.head += .05 * S(t * 40) * Math.exp(-(t - B[0]) * 4); s.earL -= .3; s.earR -= .3; }],
    [Z.s18, 'ilusion', (t, s) => { const q = Math.max(0, t - B[1]), h = t > B[1] ? Math.exp(-q * 3) : 0; s.lookx = 1; s.looky = -.6; s.wideEye = .5 + .8 * h; s.rest = .3 + .4 * h; s.head += .05 * S(t * 40) * h; s.paws = [[-14, -26 - 30 * h - 8 * S(t * 7)], [14, -26 - 30 * h - 8 * S(t * 7 + 1)]]; s.earL -= .25 * h; s.earR -= .25 * h; }],
    [Z.s19, 'senala_abierto', senala(-.35, .4, 8)],
    [k9.ni - .10, 'senala', (t, s) => { s.brazo = [-.12 + .20 * S(t * 12), .2]; s.tongue = .5; s.rest = .35; s.head += .05 * S(t * 12); }],
    [Z.s20, 'serio', (t, s) => { s.lookx = .9; s.looky = -.3; s.head += .03 * S(t * 2); }],
    [k10.petaseta - .08, 'ilusion', (t, s) => { s.lookx = 1.1; s.looky = -.6; s.wideEye = 1; s.paws = [[-18, -40 - 8 * S(t * 9)], [18, -40 - 8 * S(t * 9 + 1)]]; }],
    [Z.s21, 'gafas', (t, s) => { s.head += .06 * S(t * 4.4); s.rest = .22; s.arm = .05 * S(t * 7) * sube(t, Z.s21, k10.logica); }],
    [k11.porque - .08, 'sentado', (t, s) => { s.lookx = .8 * S(t * 1.2); s.head += .08 * S((t - k11.no) * 8) * sube(t, k11.no, k11.importa + .4); }],
    [k11.aliado - .08, 'ladeado', (t, s) => { const b = ss(k11.enemigo - .1, k11.enemigo + .12, t); s.lookx = lerp(-.8, .9, b); s.head += lerp(-.06, .08, b); }],
    [Z.s22, 'ilusion', (t, s) => { s.lookx = 1.1; s.looky = -.5; s.wideEye = .8; s.paws = [[-12, -30 - 12 * S(t * 9)], [12, -30 - 12 * S(t * 9 + 1)]]; }],
    [k11.simplemente - .08, 'serio', (t, s) => { s.lookx = .3; s.head -= .02; }],
    [B[3] - .01, 'suplica', (t, s) => { const h = Math.exp(-(t - B[3]) * 1.3); s.wideEye = .8 + .6 * h; s.lookx = 1; s.looky = -.9; s.rest = .3 + .5 * h; s.head += .07 * S(t * 42) * h; s.earL -= .32 * h; s.earR -= .32 * h; }],
    [Z.s24, 'saludo', (t, s) => { s.arm = .24 * S((t - k12.chao) * 14); s.rest = .45; s.tongue = .55; }],
    [k12.siganme - .10, 'corazon', (t, s) => { s.heart = .07 * S(t * 11); s.happy = .6; }],
    [k12.que - .06, 'senala_abierto', (t, s) => { s.brazo = [-.35 + .12 * S(t * 9), .4]; s.wideEye = .6; }],
    [F('k12') - .05, 'saludo', (t, s) => { s.arm = .22 * S((t - F('k12')) * 13); s.rest = .5; s.open = Math.max(s.open, .45); s.tongue = .6; }]];
}
let SAL = [];
const brinco = t => SAL.reduce((y, [a, h]) => { const u = (t - a) / .36; return u > 0 && u < 1 ? y - h * 4 * u * (1 - u) : y; }, 0), aplasta = t => SAL.reduce((s, [a, h]) => { const u = t - a, k = h / 70; return s - (u > -.10 && u < 0 ? .09 * k * (1 + u / .10) : 0) + (u >= 0 && u < .36 ? .07 * k * S(u / .36 * PI) : 0) - (u >= .36 ? .15 * k * Math.exp(-8 * (u - .36)) * Math.cos((u - .36) * 20) : 0); }, 1);
window.Pel = {
  async init() {
    await Rig.init('/capas'); TL = await (await fetch('/datos/timeline.json')).json(); E = await (await fetch('/datos/momentos.json')).json(); W = E.w; B = E.bums.map(q => q[0]); Z = Object.fromEntries(E.planos.map(p => [p.id, p.t0]));
    SAL = [[.02, 60], [W.k1.soy, 60], [W.k2.inteligentes, 46], [W.k3.deporte - .1, 54], [W.k3.prohibidos, 44], [W.k3.prohibidos + .42, 40], [W.k4.vuelan, 60], [W.k5.estan, 70], [W.k6.cabezon, 50], [W.k7.sabotaje, 62], [W.k8.pega, 44], [B[0], 90], [B[1], 90], [B[2], 80], [W.k10.petaseta, 50], [B[3] + .03, 120], [W.k12.chao, 60], [E.l.k12[1] - .2, 60]]; Actor.prep(TL); L = plan(); return { end: E.fin };
  },
  cuadro(t) {
    const w = Actor.swap(t, L.map(q => [q[0], q[1]]), 34), i = L.reduce((r, q, j) => t >= q[0] ? j : r, 0), s = Actor.state(t, { seed: 41, y: brinco }); L[i][2](t, s); let sy = w.sy, y = w.y; if (i === 0) { sy = 1; y = 0; }
    sy *= aplasta(t); s.sy = sy; s.sx = 1 / Math.sqrt(sy); const yy = y + brinco(t); X.setTransform(1, 0, 0, 1, 0, 0); X.clearRect(0, 0, 1240, 1400); Rig.draw(X, w.pose, s, BX + (w.pose.startsWith('senala') ? -40 : 0), BY, K, t); return { y: +(-yy).toFixed(2), p: w.pose, open: +s.open.toFixed(3) };
  },
  png(t) { const d = this.cuadro(t); return [d, C.toDataURL('image/png').split(',')[1]]; }
};
