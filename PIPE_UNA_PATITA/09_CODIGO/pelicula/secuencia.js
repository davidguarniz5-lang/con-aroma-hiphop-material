/* VIDEO 5 — secuencia de prueba: el juego real y el patio nocturno de PIPE en un mismo ritmo.
   Cada plano nace de una palabra de la narración: T guarda los tiempos y tanto la imagen como el sonido los leen. */
import { THREE, V3, PipeSprite, Post, rnd, ss, lerp, clamp, io, eo, sm, inv } from './kit3d.js';
import { patio, PIS, Salpica } from './patio.js';
const W = 1080, H = 1920, PI = Math.PI, s = Math.sin, c = Math.cos, cv = document.getElementById('c'), C = cv.getContext('2d', { alpha: false, willReadFrequently: true });
const aux = document.createElement('canvas'); aux.width = W; aux.height = H; const X = aux.getContext('2d', { alpha: false });
let ren, post, cam, P1, R, TL, OPT, S1, S2, WD, T = {}, TOM; const N = (t, k) => Actor.N1(t, k), mz = (a, b, u) => a.map((v, i) => lerp(v, b[i], u)), ei = x => x * x * x, V = v => v.join ? v : [v.x, v.y, v.z];
/* palabras de la narración que mandan en el montaje */
const ANT = .05;
export async function init(o) {
  OPT = o; TL = await (await fetch('/datos/timeline.json')).json(); TOM = await (await fetch('/datos/tomas.json')).json(); await document.fonts.load('80px Lilita', 'Aáñ¿¡'); WD = TL.lines.flatMap(l => l.words.map((w, j) => j ? w : { ...w, br: 1 })); const w = i => WD[i].t - ANT;
  Object.assign(T, { g1: 0, g2: w(2) - .02, g3: w(3) + .02, g4: w(6), b1: w(10) - .10, b2: w(15), b3: w(20) + .02, b4: w(25), b5: w(28), b6: w(33), b7: w(36) - .04, g5: w(37), g6: w(40), g7: w(42), end: TL.dur, diez: w(4), zomb: w(2), conoce: w(9), soy: w(10), pipe: w(11), noche: w(14), piscina: w(24), todos: w(27), ojo: w(29), ultimo: w(32), personal: w(35), listo: w(36), uno: w(39), malos: w(41), eran: w(43), zfin: w(44), fin: WD.at(-1).e });
  T.r1 = T.b4 + (T.b5 - T.b4) * .36; T.r2 = T.b4 + (T.b5 - T.b4) * .68; T.toque = T.b3 + .34; T.salto = T.b7 + .16; T.cae = T.g5 - .10; T.ruido = T.b5 + .02;
  Actor.prep(TL); if (o.solo !== 'juego') { ren = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); ren.setSize(W, H, false); ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFShadowMap; post = new Post(ren, W, H, { nd: 48 }); cam = new THREE.PerspectiveCamera(46, W / H, .05, 160); await Rig.init('/capas'); P1 = new PipeSprite(1400); R = patio({ noche: true }); R.s.add(P1.g); P1.m.rotation.order = 'YXZ'; S1 = new Salpica(130, .42, false); S2 = new Salpica(420, .62); R.s.add(S1.g, S2.g); }
  return T;
}
/* ---------- cámara ---------- */
const ojo = (t, p, l, fov = 46, roll = 0, vib = 1) => { cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(p[0] + .012 * vib * N(t * .9, 21), p[1] + .010 * vib * N(t * .95, 22), p[2] + .006 * vib * N(t * .8, 25)); cam.up.set(s(roll), c(roll), 0); cam.lookAt(l[0] + .012 * vib * N(t * 1.1, 23), l[1] + .012 * vib * N(t * .9, 24), l[2]); cam.updateMatrixWorld(); };
/* saltito de perro regordete: despega, vuela y aplasta al caer. u = saltos transcurridos */
const salto = (u, h) => { const n = Math.floor(u), f = u - n, a = .72; if (f < a) { const v = f / a; return { y: h * 4 * v * (1 - v), p: n + v, q: 1 + .09 * Math.abs(1 - 2 * v) }; } const v = (f - a) / (1 - a); return { y: 0, p: n + 1, q: 1 - .17 * s(PI * v) }; };
const pose = (n, q = 1) => ({ pose: n, since: 1, sy: q, sx: 1 / Math.sqrt(q), y: 0 });
const LUZ = { amb: '#c6bfe6', k: .82, luz: '#5fc8ff', dir: [.8, -.5], borde: '#bcd0ff', bk: 1.15, bdir: [.62, .78], som: .28, vol: .58 };
function pipe(t, { p, po = 'sentado', q = 1, dy = 0, alto = .92, st = {}, luz = {}, faro = [-1.98, .66, -1.35], fk = 1, flip, rot = 0, tumba = 0, sesgo = 0, sombra = .55 }) {
  const a = Actor.state(t, { seed: 41, ...st }); if (st.mas) Object.assign(a, st.mas(a)); P1.dibuja(t, pose(po, q), a, { pos: p, alto, cam, som: .6, dy, flip, sesgo }); P1.m.rotation.x = -tumba; P1.m.rotation.z = -rot; P1.luces({ ...LUZ, lk: .20 * (1 + .25 * s(t * 1.9)), ...luz }); if (fk > 0) P1.farol(faro, cam, { r: .70, k: 1.05 * fk, c: '#ffab5c' }); if (sombra) P1.sombra([-.34, 1.05], sombra * clamp(1 - dy * 1.2, 0, 1), .004); P1.g.visible = true;
}
/* ---------- planos dentro del patio ---------- */
const cieloA = (g = 0) => { const d = V3(0, 0, -1).applyQuaternion(cam.quaternion), a = Math.atan2(-d.x, -d.z) + g; R.cielo.position.set(cam.position.x - 75 * s(a), 30, cam.position.z - 75 * c(a)); R.cielo.rotation.y = a; }, cieloN = () => { R.cielo.position.set(0, 30, -75); R.cielo.rotation.y = 0; };
const BZ = -1.18, POS = [-1.20, .062, -.55];
function patioPlano(t) {
  const o = { t, bloom: .62, vi: .40, con: .34, ex: 1.14, sombras: [.90, .95, 1.16], luces: [1.03, 1.0, .96], R: 24 }, ray = k => o.rayos = { p: R.lum, k, c: [.62, .74, 1.2], lej: 40 }, E = R.cielo.material.uniforms.es;
  R.vida(t); cieloN(); R.hemi.intensity = .95; E.value = .9; S1.g.visible = S2.g.visible = false; for (let i = 0; i < 8; i++) R.onda(i, 0, 0, -99, 0); const u = (a, b) => inv(T[a], T[b], t);
  if (t < T.b2) { // cae desde la vista del tablero y aterriza junto a PIPE, que viene saltando por el borde
    const v = u('b1', 'b2'), e = eo(clamp(v * 1.04, 0, 1)), az = lerp(1.571, .36, sm(clamp(v * 1.15, 0, 1))), el = lerp(1.47, .20, e), r = lerp(4.5, 2.42, e), k = salto((t - T.b1) / .36 + .12, .24), z = lerp(-2.05, -.72, clamp(k.p / 3.4, 0, 1)), tg = [lerp(-.62, -1.12, e), lerp(.05, .56, e), lerp(-1.35, -.95, e)];
    ojo(t, [tg[0] + r * c(el) * s(az), tg[1] + r * s(el), tg[2] + r * c(el) * c(az)], tg, lerp(56, 48, e), .10 * (1 - e)); o.foco = r; o.ap = .30 * ss(.5, 1, v); ray(.14 * e);
    pipe(t, { p: [BZ, .062, z], po: v > .74 ? 'saludo' : 'sentado', q: k.q, dy: k.y, tumba: (el - .10) * .92, rot: .05 * s(t * 9), st: { head: x => .06 * s(x * 9) } });
  } else if (t < T.b3) { // travelling lateral a ras del pasto
    const v = u('b2', 'b3'), k = salto((t - T.b2) / .33 + .2, .26), z = -4.55 + k.p * .78, cz = lerp(-4.30, -1.75, v); ojo(t, [-4.15, .46, cz - .25], [0, .74, cz + .15], 40, .03 * s(v * 4)); cieloA(-.42); o.foco = 2.9; o.ap = .50; E.value = .7;
    pipe(t, { p: [BZ, .062, z], po: 'ladeado', q: k.q, dy: k.y, faro: [-1.98, .66, lerp(-4.6, -1.35, ss(.35, .7, v))], rot: .07 - .14 * clamp((k.y - .1) * 4, 0, 1), st: { head: x => .05 * s(x * 11) }, luz: { bdir: [.2, .9] } });
  } else if (t < T.b4) { // a ras del agua: mete la patita y salen ondas
    const v = u('b3', 'b4'), a = t - T.toque; ojo(t, mz([-.30, -.03, 1.30], [-.52, .02, .98], sm(v)), mz([-1.02, .36, -.55], [-1.00, .33, -.55], v), 46, -.035); o.foco = lerp(1.95, 1.6, v); o.ap = .34; E.value = .7;
    [0, .24, .50].forEach((q, i) => R.onda(i, -.72, -.36, T.toque + q, 1 - .22 * i)); S1.ve(t, T.toque, [-.72, PIS.y, -.36], .40, 1);
    const b = ss(-.22, 0, a) * (1 - ss(0, .24, a)); pipe(t, { p: [-1.03, .058, -.55], po: 'sentado', q: 1 - .06 * b, st: { hy: () => 26 * ss(-.4, -.1, a), head: () => .10 * ss(-.4, -.1, a), mas: q => ({ looky: 1.2, lookx: .5, footL: .05 * s(t * 5), footR: -.42 * b + .10 * s(t * 14) * ss(.2, .3, a), smile: .8, wideEye: .5 * ss(0, .15, a) }) }, sombra: 0 });
  } else if (t < T.b5) { // PIPE a cámara
    const v = u('b4', 'b5'), e = eo(v), k = 1 - .12 * Math.exp(-9 * v) * c(v * 16); ojo(t, mz([.42, 1.02, 1.95], [-.55, .80, 1.42], e), mz([-1.05, .66, -.55], [-1.26, .50, -.55], e), lerp(50, 43, e), .05 * (1 - e)); o.foco = Math.hypot(cam.position.x - POS[0], cam.position.z - POS[2]); o.ap = .55; o.R = 26; ray(.12);
    pipe(t, { p: POS, po: 'saludo', q: k, faro: [-1.98, .66, -.10], st: { head: x => .05 * s(x * 7), mas: () => ({ arm: .30 * s(t * 15), smile: 1 }) } });
  } else if (t < T.b6) { // oye algo: gira, se pone serio y la cámara se le va encima
    const v = u('b5', 'b6'), a = t - T.ruido, g = ss(.10, .22, a), e = sm(v), D = 1 - .42 * ss(0, .35, a); R.lu.forEach(([l]) => l.intensity *= D); R.hemi.intensity = .95 * lerp(1, .80, v); ojo(t, mz([-.62, .78, 1.45], [-1.02, .74, .80], e), mz([-1.22, .53, -.55], [-1.20, .55, -.55], e), lerp(42, 37, e), lerp(-.02, .085, e), 1.6); o.foco = cam.position.z - POS[2]; o.ap = .62; o.R = 28; o.vi = lerp(.42, .72, v); o.ex = 1.06; E.value = .3;
    pipe(t, { p: POS, po: g < .5 ? 'pensando' : 'serio', q: 1 - .10 * s(PI * clamp((a - .08) / .2, 0, 1)), faro: [-1.98, .66, -.10], fk: D, st: { head: () => lerp(-.12, .02, g), mas: () => ({ hx: lerp(-26, 4, g), lookx: g < .5 ? -1.4 : 0, pom: .5 * s(a * 16) * Math.exp(-3 * a) }) }, luz: { k: .82 * lerp(1, .84, v), luz: '#7fb4ff', lk: .34 } });
  } else if (t < T.b7) { // contrapicado: la luna enorme detrás
    const v = u('b6', 'b7'), e = eo(v); ojo(t, mz([-1.50, .13, 3.05], [-1.42, .14, 2.62], e), mz([-1.10, .92, -1.05], [-1.045, .87, -1.30], e), lerp(35, 32, e), lerp(-.05, .015, e)); o.foco = cam.position.z - POS[2]; o.ap = .16; ray(.42); o.vi = .55; o.ex = 1.10; o.bloom = .8; R.lu.forEach(([l]) => l.intensity *= .6);
    pipe(t, { p: POS, po: 'serio', faro: [-1.98, .66, -.10], fk: .8, st: { mas: () => ({ looky: .8 }) }, luz: { k: .66, borde: '#dfe8ff', bk: 2.1, bdir: [.35, .95], vol: .7 }, sombra: .7 });
  } else { // salta a la piscina
    const a = t - T.salto, L = T.cae - T.salto, v = clamp(a / L, 0, 1), pre = ss(-.16, 0, a), q0 = 1 - .22 * pre * (1 - ss(0, .05, a)), h = a > 0 ? .62 * 4 * v * (1 - v) : 0, p = [lerp(-1.12, .06, v), lerp(.062, -.16, v), lerp(-1.0, -.55, v)]; ojo(t, mz([.62, .30, 1.35], [.50, .24, .95], u('b7', 'g5')), [lerp(-.86, .02, sm(v)), lerp(.42, .10, v * v) + .52 * s(PI * v) * .8, -.8], 56, .05, 1.4); o.foco = 1.9; o.ap = .22; if (t < T.cae) ray(.14);
    const hu = t > T.cae ? 1 : 0; pipe(t, { p, po: 'ilusion', q: a > 0 ? 1 + .12 * Math.abs(1 - 2 * v) : q0, dy: h, rot: .30 * s(PI * v) * (a > 0), st: { mas: () => ({ wideEye: .8 }) }, sombra: 0 }); if (hu) P1.g.visible = false; P1.sm.visible = a < 0;
    S2.ve(t, T.cae, [.06, PIS.y, -.55], 1.35, 2); R.onda(3, .06, -.55, T.cae, 2); R.onda(4, .06, -.55, T.cae + .12, 1.6);
  }
  if (t < T.b7) P1.sm.visible = true; return o;
}
/* ---------- juego real a pantalla completa ---------- */
const IM = new Map(), carga = async u => { if (IM.has(u)) return IM.get(u); const i = new Image(); i.src = u; await i.decode(); IM.set(u, i); if (IM.size > 10) IM.delete(IM.keys().next().value); return i; };
/* x,y: centro del encuadre (0..1); z: acercamiento; r: giro */
async function toma(q, t, x, y, z, r = 0, cx = C) { const D = TOM[q], n = clamp(1 + (D.i || 0) + Math.floor(t * 30 * (D.v || 1)), 1, D.n), im = await carga(`/datos/${OPT.src ? 'src' : 'hd'}/${q}/${String(n).padStart(3, '0')}.jpg`), k = H / im.height * z, w = im.width * k, h = im.height * k; cx.save(); cx.imageSmoothingQuality = 'high'; cx.translate(W / 2, H / 2); if (r) cx.rotate(r); cx.translate(-clamp(x * w, W / 2 + 4, w - W / 2 - 4), -clamp(y * h, H / 2, h - H / 2)); cx.drawImage(im, 0, 0, w, h); cx.restore(); }
const entra = (u, k = .16) => k * Math.exp(-11 * u);          // golpe de cámara al entrar cada plano
async function juego(t) {
  const u = (a, b) => clamp((t - T[a]) / (T[b] - T[a]), 0, 1), d = a => t - T[a];
  if (t < T.g2) await toma('planta', d('g1') + .10, lerp(.30, .27, u('g1', 'g2')), .47, 1.36 + entra(d('g1'), .30) + .10 * u('g1', 'g2'), .02 * (1 - u('g1', 'g2')));
  else if (t < T.g3) await toma('lentos', d('g2') + .5, lerp(.38, .47, sm(u('g2', 'g3'))), .42, 1.32 + entra(d('g2')) + .10 * u('g2', 'g3'), -.02);
  else if (t < T.g4) await toma('tumba', d('g3') + .10, .5, .50, 1.06 + entra(d('g3'), .10) + .14 * u('g3', 'g4'));
  else if (t < T.b1 + .14) { const v = u('g4', 'b1'), z = 1.02 + entra(d('g4'), .12) + .16 * v + 1.0 * ei(ss(.62, 1, v)); await toma('alberca', d('g4') + .04, lerp(.46, .40, v), lerp(.40, .47, v), z, .05 * ei(v)); }
  else if (t < T.r1) await toma('flor', d('b4') + .35, .5, .47, 1.12 + entra(d('b4'), .40) + .10 * u('b4', 'r1'), .05 * (1 - u('b4', 'r1')));
  else if (t < T.r2) await toma('horda', d('r1') + .5, lerp(.42, .52, u('r1', 'r2')), .56, 1.22 + entra(d('r1'), .30), -.02);
  else if (t < T.b5) await toma('horda', d('r2') + 1.1, lerp(.50, .54, u('r2', 'b5')), .405, 1.95 + entra(d('r2'), .5) + .12 * u('r2', 'b5'), .03);
  else if (t < T.g6) await toma('tropa', d('g5') + .4, lerp(.60, .74, sm(u('g5', 'g6'))), .66, 1.24 + entra(d('g5'), .34) + .06 * u('g5', 'g6'));
  else if (t < T.g7) await toma('foco', d('g6') + .9, lerp(.55, .60, u('g6', 'g7')), .36, 1.34 + entra(d('g6')) + .10 * u('g6', 'g7'));
  else { const v = clamp(d('g7') / (T.end - T.g7), 0, 1); await toma('cerco', d('g7') + .1, lerp(.70, .82, sm(clamp(v * 1.6, 0, 1))), lerp(.42, .36, v), 1.14 + entra(d('g7')) + .42 * sm(v), .03 * v); }
}
/* ---------- remate óptico: barridos y zooms de transición ---------- */
const copia = () => { X.globalAlpha = 1; X.drawImage(cv, 0, 0); };
function zoomBlur(k, x = W / 2, y = H / 2, n = 9) { if (k < .004) return; copia(); for (let i = 1; i <= n; i++) { const z = 1 + k * i / n; C.globalAlpha = 1 / (i + 1); C.setTransform(z, 0, 0, z, x - x * z, y - y * z); C.drawImage(aux, 0, 0); } C.setTransform(1, 0, 0, 1, 0, 0); C.globalAlpha = 1; }
function barrido(dx, dy, n = 11) { if (Math.hypot(dx, dy) < 3) return; copia(); const m = 1 + Math.max(Math.abs(dx) / W, Math.abs(dy) / H); for (let i = 0; i < n; i++) { const q = i / (n - 1) - .5; C.globalAlpha = 1 / (i + 1); C.drawImage(aux, W / 2 - W * m / 2 + dx * q, H / 2 - H * m / 2 + dy * q, W * m, H * m); } C.globalAlpha = 1; }
/* gotas sobre el lente: nacen en el chapuzón, estallan hacia afuera y resbalan */
function gotas(t) { const a = t - T.cae; if (a < 0 || a > .85) return; const lam = ss(0, .07, a) * (1 - ss(.10, .30, a)); if (lam > 0) { const g = C.createRadialGradient(W / 2, H * .56, 60, W / 2, H * .56, 1250); g.addColorStop(0, `rgba(236,250,255,${.96 * lam})`); g.addColorStop(.45, `rgba(120,200,245,${.88 * lam})`); g.addColorStop(1, `rgba(28,96,190,${.80 * lam})`); C.fillStyle = g; C.fillRect(0, 0, W, H); }
  copia(); for (let i = 0; i < 46; i++) { const f = rnd(i) * 6.283, d = 90 + 1050 * Math.pow(rnd(i + 50), .8) * (1 - Math.exp(-7.5 * a)), r = (12 + 62 * Math.pow(rnd(i + 90), 2.4)) * ss(0, .12, a) * (1 - ss(.42 + .3 * rnd(i + 7), .85, a)), x = W / 2 + d * c(f), y = H * .56 + d * s(f) * 1.35 + 260 * a * a * (1 + rnd(i + 3)); if (r < 3) continue; C.save(); C.beginPath(); C.ellipse(x, y, r, r * (1.08 + .5 * a), 0, 0, 7); C.clip(); C.drawImage(aux, x - (x - r * 3.2) * 1 - r * 3.2 + (r * 3.2 - x) * -.0 - 26, 30, W, H); const g = C.createRadialGradient(x - r * .3, y - r * .4, r * .05, x, y, r * 1.15); g.addColorStop(0, 'rgba(255,255,255,.75)'); g.addColorStop(.22, 'rgba(200,235,255,.16)'); g.addColorStop(.78, 'rgba(120,195,245,.14)'); g.addColorStop(1, 'rgba(20,60,130,.55)'); C.fillStyle = g; C.fillRect(x - r * 1.2, y - r * 1.6, r * 2.4, r * 3.2); C.restore(); } }
/* ---------- letras: rótulo con contorno, entra de golpe con cada palabra ---------- */
const F = n => `${n}px Lilita`, rot = (q, x, y, n, col, { k = 1, r = 0, a = 1, al = 'center', g = .17 } = {}) => { if (k <= .01) return; C.save(); C.globalAlpha = a; C.translate(x, y); C.rotate(r); C.scale(k, k); C.font = F(n); C.textAlign = al; C.textBaseline = 'middle'; C.lineJoin = 'round'; C.shadowColor = 'rgba(3,6,20,.55)'; C.shadowBlur = 22; C.shadowOffsetY = 10; C.strokeStyle = '#0d1226'; C.lineWidth = n * g; C.strokeText(q, 0, 0); C.shadowColor = 'transparent'; C.fillStyle = col; C.fillText(q, 0, 0); C.restore(); };
const bote = u => u <= 0 ? 0 : 1 + .34 * Math.exp(-13 * u) * c(u * 30) - Math.exp(-34 * u);
const CLA = { zombis: '#a6ee5a', zombis_: 1, pipe: '#ffe04a', plantas: '#a6ee5a', nadie: '#ffe04a', noche: '#8fd0ff', piscina: '#6fd6ff', todos: '#ffe04a', ojo: '#ff6a5a', personal: '#ff6a5a', 'último': '#ffe04a', listo: '#ffe04a', malos: '#ff6a5a' };
let GR; function subt(t, y = 1500) {
  if (!GR) { GR = []; let g = null; WD.forEach((w, i) => { if ((i >= 4 && i <= 5) || (i >= 37 && i <= 39)) { g = null; return; } if (!g || w.br) { g = { w: [] }; GR.push(g); } g.w.push({ ...w, q: w.w.replace(/P[íi]pe/g, 'PIPE').replace(/[.,…]+$/, '') }); }); GR.forEach((g, i) => { g.a = g.w[0].t - .05; const n = GR[i + 1]; g.b = Math.min(g.w.at(-1).e + .32, n ? n.w[0].t - .05 : 1e9); C.font = F(108); const sp = 26, an = g.w.map(w => C.measureText(w.q).width), tot = an.reduce((p, q) => p + q + sp, -sp); g.k = Math.min(1, 900 / tot); let x = -tot / 2; g.w.forEach((w, j) => { w.x = x + an[j] / 2; x += an[j] + sp; }); }); }
  const g = GR.find(q => t >= q.a && t < q.b); if (!g) return; const n = 108 * g.k; g.w.forEach((w, j) => { const u = t - w.t + .05; if (u <= 0) return; const l = w.w.toLowerCase().replace(/[^a-záéíóúñ]/g, '').replace('pípe', 'pipe'); rot(w.q, W / 2 + w.x * g.k, y + 6 * s(j * 2.1), n, CLA[l] || '#ffffff', { k: bote(u), r: .10 * Math.exp(-10 * u) * (j % 2 ? 1 : -1) }); });
}
function rotulos(t) {
  if (t > T.diez && t < T.g4) { const u = t - T.diez, sal = 1 - ss(T.g4 - .07, T.g4, t); rot('10', W / 2, 520, 430, '#ffe04a', { k: bote(u) * (1 + .05 * u), r: -.05 + .16 * Math.exp(-9 * u), a: sal, g: .11 }); rot('SECRETOS', W / 2, 800, 196, '#ffffff', { k: bote(u - (WD[5].t - WD[4].t)), r: .02, a: sal, g: .15 }); }
  if (t > T.g5 && t < T.g6) { const u = t - T.g5 - .04, sal = 1 - ss(T.g6 - .06, T.g6, t); rot('SECRETO', W / 2 - 20, 520, 190, '#ffffff', { k: bote(u), r: -.03, a: sal, g: .15 }); rot('1', W / 2, 800, 460, '#ffe04a', { k: bote(t - T.uno + .06), r: .05 - .3 * Math.exp(-9 * Math.max(0, t - T.uno + .06)), a: sal, g: .10 }); }
}
const velo = (k, col = '4,6,16') => { if (k > 0) { C.fillStyle = `rgba(${col},${clamp(k, 0, 1)})`; C.fillRect(0, 0, W, H); } };
export async function cuadro(t) {
  t = clamp(t, 0, T.end - .001); C.setTransform(1, 0, 0, 1, 0, 0); C.globalAlpha = 1; const en3D = t >= T.b1 && t < T.g5 && !(t >= T.b4 && t < T.b5);
  if (en3D) { const o = patioPlano(t); post.render(R.s, cam, o); C.drawImage(ren.domElement, 0, 0); } else await juego(t);
  if (t >= T.b1 && t < T.b1 + .14) { const k = 1 - ss(0, .14, t - T.b1); X.globalAlpha = 1; await toma('alberca', t - T.g4 + .04, .40, .47, 2.18 + 5 * (t - T.b1), .05, X); C.globalAlpha = k; C.drawImage(aux, 0, 0); C.globalAlpha = 1; }
  const im = (a, k, w) => k * Math.exp(-w * Math.max(0, t - a)) * (t >= a);          // empujón óptico tras cada corte
  zoomBlur(.55 * ei(ss(T.b1 - .20, T.b1, t)) * (t < T.b1) + im(T.b1, .50, 8) + im(T.g5 + .02, .20, 12) * (t > T.g5) + im(T.b5 + .10, .10, 14) * (t < T.b6) + (im(T.b4, .22, 14) + im(T.r1, .18, 14) * (t >= T.r1) + im(T.r2, .18, 14)) * (t < T.b5), W / 2, H * .5);
  const cor = (a, d) => t >= a - .10 && t < a ? ei((t - a + .10) / .10) * d : t >= a && t < a + .16 ? Math.exp(-22 * (t - a)) * d : 0; barrido(cor(T.b2, 300) + cor(T.g2, -300) + cor(T.g7, 280), cor(T.b3, 330) + cor(T.g6, -260));
  gotas(t); if (!OPT.limpio) { const g = C.createLinearGradient(0, 1180, 0, 1700); g.addColorStop(0, 'rgba(4,8,22,0)'); g.addColorStop(.5, 'rgba(4,8,22,.26)'); g.addColorStop(1, 'rgba(4,8,22,.10)'); C.fillStyle = g; C.fillRect(0, 1180, W, H - 1180); rotulos(t); subt(t); }
  velo(ss(T.end - .22, T.end - .02, t)); return cv;
}
export const jpg = async (t, q = .92) => (await cuadro(t)).toDataURL('image/jpeg', q).split(',')[1];
