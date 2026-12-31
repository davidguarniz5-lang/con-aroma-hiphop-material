/* VIDEO 5 — pruebas de dirección artística: A) juego a pantalla completa, B) patio de noche con piscina y PIPE, C) jardín de día */
import { THREE, V3, COL, PipeSprite, Post, rnd, ss, lerp, clamp, io, eo, sm, inv } from './kit3d.js';
import { patio, PIS } from './patio.js';
const W = 1080, H = 1920, PI = Math.PI, s = Math.sin, cv = document.getElementById('c'), C = cv.getContext('2d', { alpha: false, willReadFrequently: true });
let ren, post, cam, P1, R, TL, OPT, T = {}, off = 0, CL = {}; const N = (t, k) => Actor.N1(t, k), pw = (l, i) => TL.lines[l].words[i].t - off, fin = l => TL.lines[l].e - off, mz = (a, b, u) => a.map((v, i) => lerp(v, b[i], u));
/* tomas del juego: carpeta, cuadros, y paneo horizontal (0 izquierda, 1 derecha) */
export async function init(o) {
  OPT = o; TL = await (await fetch('/datos/timeline.json')).json(); for (const w of [600, 700, 800]) await document.fonts.load(`${w} 40px Outfit`, 'Aáñ¿');
  if (o.prueba === 'A') { off = 26.18; const D = await (await fetch('/datos/tomas_a.json')).json(); Object.assign(T, { a1: 0, a2: pw(4, 4) - .04, a3: pw(4, 7) - .16, a4: pw(4, 10) - .06, a5: pw(5, 0) - .34, a6: pw(5, 5) - .10, a7: pw(5, 8) - .16, pero: pw(4, 0), zomb: pw(4, 15), adem: pw(5, 0), lento: pw(5, 4), guep: pw(5, 7), nofun: pw(5, 8), end: fin(5) + .70 }); CL = D; return T; }
  ren = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); ren.setSize(W, H, false); ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFShadowMap; post = new Post(ren, W, H, { nd: 60 }); cam = new THREE.PerspectiveCamera(46, W / H, .08, 160);
  if (o.prueba === 'B') { off = 5.55; Actor.prep(TL); await Rig.init('/capas'); P1 = new PipeSprite(1500); R = patio({ noche: true }); R.s.add(P1.g); Object.assign(T, { soy: pw(1, 0), pipe: pw(1, 1), esta: pw(1, 2), y: pw(1, 7), diez: pw(1, 10), ult: pw(1, 12), es: pw(1, 14), fin: fin(1), end: fin(1) + 1.25 }); }
  if (o.prueba === 'C') { off = 38.15; R = patio({ noche: false }); Object.assign(T, { sec: pw(6, 0), dos: pw(6, 1), el: pw(6, 2), giras: pw(6, 3), no: pw(6, 4), exi: pw(6, 5), end: pw(6, 5) + 2.5 }); }
  return T;
}
const ojo = (t, p, l, fov = 46, roll = 0, vib = 1) => { cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(p[0] + .010 * vib * N(t * .4, 21), p[1] + .008 * vib * N(t * .45, 22), p[2]); cam.up.set(s(roll), Math.cos(roll), 0); cam.lookAt(l[0] + .008 * vib * N(t * .5, 23), l[1] + .008 * vib * N(t * .42, 24), l[2]); cam.updateMatrixWorld(); };
/* ---- B: la noche ---- */
function noche(t) {
  const o = { t, bloom: .62, vi: .42, con: .34, ex: 1.12, sombras: [.90, .95, 1.16], luces: [1.03, 1.0, .96], rayos: { p: R.lum, k: .16, c: [.62, .74, 1.2], lej: 40 } }, B = t >= T.y - .12; R.vida(t);
  const pos = [-1.20, .062, -.55], alto = .92;
  if (!B) { const u = t / (T.y - .12), v = sm(u); ojo(t, mz([-1.02, 1.62, 5.5], [-1.24, 1.42, 4.3], v), mz([-1.0, 1.36, -3], [-1.20, 1.16, -3], v), 47); R.cielo.material.uniforms.es.value = 1; o.foco = cam.position.z + 1.6; o.ap = .10; }
  else { const u = inv(T.y - .12, T.end, t), v = sm(u); ojo(t, mz([-.20, .92, 2.42], [-.42, .86, 2.02], v), mz([-1.42, .74, -1.2], [-1.46, .72, -1.2], v), 43); R.cielo.material.uniforms.es.value = .35; o.foco = cam.position.z - pos[2]; o.ap = .62; o.R = 26; }
  const P = Actor.swap(t, [[-1, 'espalda'], [T.soy - .42, 'sentado'], [T.y - .10, 'sentado'], [T.ult - .1, 'ladeado']], 30);
  const st = Actor.state(t + off, { seed: 41, head: x => .05 * s(x * 1.3) }); P1.dibuja(t, P, st, { pos, alto, cam, som: .55 });
  P1.luces({ amb: '#c3bede', k: .80, luz: '#5fc8ff', lk: .16 * (1 + .25 * s(t * 1.9)), dir: [.8, -.5], borde: '#bcd0ff', bk: 1.15, bdir: [.62, .78], som: .28, vol: .55 }).farol([-1.98, .66, -.10], cam, { r: .66, k: 1.05, c: '#ffab5c' }).sombra([-.34, 1.05], .62, .004); return [R.s, o];
}
/* ---- C: el día ---- */
function dia(t) {
  const o = { t, bloom: .30, vi: .22, con: .36, ex: 1.0, sombras: [.94, .98, 1.08], luces: [1.03, 1.0, .95] }; const k = 1 - io(inv(T.no - .02, T.no + 1.05, t)); R.gi.forEach((q, i) => q.k = 1 - io(inv(T.no - .02 + .11 * i, T.no + .85 + .11 * i, t))); R.vida(t);
  const v = sm(t / T.end); ojo(t, mz([2.35, 1.62, -.85], [1.12, 1.30, -1.60], v), mz([-2.95, 1.14, -3.08], [-2.95, 1.20, -3.02], v), 44); { const d = V3(0, 0, -1).applyQuaternion(cam.quaternion), a = Math.atan2(-d.x, -d.z); R.cielo.position.set(cam.position.x - 75 * s(a), 30, cam.position.z - 75 * Math.cos(a)); R.cielo.rotation.y = a; } const df = Math.hypot(cam.position.x + 2.9, cam.position.z + 2.9); o.foco = lerp(2.4, df, io(inv(.15, 1.3, t))); o.ap = .24; o.R = 20; return [R.s, o];
}
/* ---- textos: limpios, con sombra suave, sin adornos ---- */
const F = (n, w = 800) => `${w} ${n}px Outfit`, letra = (q, x, y, f, col = '#fff', { al = 'left', a = 1, sp = 0, som = 1 } = {}) => { C.save(); C.globalAlpha *= a; C.font = f; C.textAlign = al; C.textBaseline = 'alphabetic'; C.letterSpacing = sp + 'px'; C.shadowColor = `rgba(4,8,20,${.62 * som})`; C.shadowBlur = 26; C.shadowOffsetY = 5; C.fillStyle = col; C.fillText(q, x, y); C.shadowColor = `rgba(4,8,20,${.45 * som})`; C.shadowBlur = 6; C.shadowOffsetY = 2; C.fillText(q, x, y); C.restore(); };
/* título: línea fina, rótulo y nombre; entra deslizando con máscara y se va en silencio */
function titulo(t, a, b, sup, tit, y, col = '#ffe14a') { if (t < a || t > b) return; const sal = 1 - ss(b - .30, b, t), e1 = eo(inv(a, a + .45, t)), e2 = eo(inv(a + .12, a + .70, t)), x = 84; C.save(); C.globalAlpha = sal; C.save(); C.globalAlpha = sal * e1; letra(sup, x, y - 96 + 14 * (1 - e1), F(38, 700), col, { sp: 7 }); C.restore(); tit.forEach((q, i) => { const e = eo(inv(a + .12 + .10 * i, a + .70 + .10 * i, t)), yy = y + i * 112; C.save(); C.beginPath(); C.rect(0, yy - 122, W, 160); C.clip(); C.globalAlpha = sal * clamp(e * 1.6, 0, 1); letra(q, x, yy + 90 * (1 - e), F(116), '#ffffff', { sp: -2 }); C.restore(); }); C.restore(); }
const CLA = /^(jard[ií]n(es)?|zombis|lento|guepardos|pipe|secretos|personal|girasol|exist[ií]a)$/i;
let GR; const VER = q => q.replace(/P[íi]pe/g, 'PIPE');
function subt(t, L, y = 1545) { const tg = t + off; if (!GR) { GR = []; L.forEach(l => { let g = null; TL.lines[l].words.forEach(w => { if (l === 6 && w.t > 42.3) return; if (!g || w.br || g.w.length >= 5) { g = { w: [] }; GR.push(g); } g.w.push({ ...w, w: VER(w.w) }); if (/[.?!:…]$/.test(w.w)) g = null; }); }); GR.forEach((g, i) => { g.a = g.w[0].t - .08; const n = GR[i + 1]; g.b = Math.min(g.w.at(-1).e + .40, n ? n.w[0].t - .08 : 1e9); }); }
  const g = GR.find(q => tg >= q.a && tg < q.b); if (!g) return; const a = ss(g.a, g.a + .14, tg) * (1 - ss(g.b - .10, g.b, tg)); C.save(); C.font = F(60, 700); const sp = 16, ws = g.w.map(w => C.measureText(w.w).width); const an = ws.reduce((p, q) => p + q + sp, -sp), lado = OPT.prueba === 'A' && g.a - off >= T.a4 - .05 && g.a - off < T.a5 - .05; let x = lado ? 76 : W / 2 - an / 2; if (lado) y = 1330; g.w.forEach((w, i) => { const on = ss(w.t - .06, w.t + .06, tg); letra(w.w, x, y + 8 * (1 - ss(g.a, g.a + .18, tg)), F(60, 700), CLA.test(w.w.replace(/[^a-záéíóúñ]/gi, '')) ? '#ffe45c' : '#ffffff', { a: a * lerp(.50, 1, on) }); x += ws[i] + sp; }); C.restore(); }
/* ---- A: juego real a pantalla completa ---- */
const IM = new Map(), carga = async u => { if (IM.has(u)) return IM.get(u); const i = new Image(); i.src = u; await i.decode(); IM.set(u, i); if (IM.size > 10) IM.delete(IM.keys().next().value); return i; };
async function juego(t) {
  const M = [['a1', 'a2'], ['a2', 'a3'], ['a3', 'a4'], ['a4', 'a5'], ['a5', 'a6'], ['a6', 'a7'], ['a7', 'end']], i = M.findIndex(([a, b]) => t >= T[a] && t < T[b]), k = i < 0 ? 6 : i, D = CL[k], a = T[M[k][0]], b = T[M[k][1]], q = t - a, u = clamp(q / (b - a), 0, 1), n = clamp(Math.floor(1 + (D.i || 0) + q * 30 * (D.v || 1)), 1, D.n), im = await carga(`/datos/${OPT.src ? 'src' : 'hd'}/${D.c}/${String(n).padStart(3, '0')}.jpg`), wv = W / H * im.height, x = lerp(D.p[0], D.p[1], D.s ? sm(u) : u) * (im.width - wv); C.imageSmoothingQuality = 'high'; C.drawImage(im, x, 0, wv, im.height, 0, 0, W, H);
}
const velo = (k, c = '4,6,16') => { if (k > 0) { C.fillStyle = `rgba(${c},${clamp(k, 0, 1)})`; C.fillRect(0, 0, W, H); } };
const degr = (y0, y1, a0, a1) => { const g = C.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(4,8,22,${a0})`); g.addColorStop(1, `rgba(4,8,22,${a1})`); C.fillStyle = g; C.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); };
export async function cuadro(t) {
  t = clamp(t, 0, T.end - .001); C.globalAlpha = 1; const q = OPT.prueba;
  if (q === 'A') { await juego(t); if (!OPT.limpio) { degr(1280, 1640, 0, .34); degr(1640, 1920, .34, .20); titulo(t, .35, T.a2 - .02, 'SECRETO 1', ['Demasiados', 'jardines'], 362); subt(t, [4, 5], 1592); } }
  else { const [sc, o] = q === 'B' ? noche(t) : dia(t); post.render(sc, cam, o); C.drawImage(ren.domElement, 0, 0); if (!OPT.limpio) { degr(1300, 1640, 0, q === 'B' ? .30 : .26); degr(1640, 1920, q === 'B' ? .30 : .26, .15); if (q === 'C') titulo(t, T.sec - .10, T.end - .15, 'SECRETO 2', ['El girasol'], 372); if (q === 'B') titulo(t, T.diez - .12, T.end - .2, 'PLANTS VS. ZOMBIES', ['10 secretos'], 400); subt(t, q === 'B' ? [1] : [6], q === 'B' && t >= T.y - .12 ? 1622 : 1545); } }
  velo(1 - ss(0, .35, t)); velo(ss(T.end - .32, T.end - .02, t)); return cv;
}
export const jpg = async (t, q = .92) => (await cuadro(t)).toDataURL('image/jpeg', q).split(',')[1];
