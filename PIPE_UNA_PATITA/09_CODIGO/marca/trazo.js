// Dibujo a mano: trazos con tinta irregular, garabatos y capas de PIPE (determinista)
const R0 = s => { let a = s >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const carga = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; });
const lienzo = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
// tiñe la silueta de una imagen (para sombras y contornos)
const tinte = (im, col) => { const c = lienzo(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, c.width, c.height); return c; };
// contorno grueso alrededor de una imagen
const borde = (C, im, x, y, w, h, r, col, n = 48) => { const t = tinte(im, col); for (let i = 0; i < n; i++) C.drawImage(t, x + Math.cos(i / n * 6.2832) * r, y + Math.sin(i / n * 6.2832) * r, w, h); };
// línea a mano: pts [[x,y]…], g = grosor
function tinta(C, pts, g, col, o = {}) { const rnd = R0(o.s || 7), P = [], N = pts.length, cer = o.cerrado, q = i => cer ? pts[(i + N) % N] : pts[Math.max(0, Math.min(N - 1, i))];
  if (o.recto) { for (let i = 0; i < (cer ? N : N - 1); i++) { const a = q(i), b = q(i + 1); for (let k = 0; k < 14; k++) P.push([a[0] + (b[0] - a[0]) * k / 14, a[1] + (b[1] - a[1]) * k / 14]); } if (!cer) P.push(pts[N - 1]); }
  else for (let i = 0; i < (cer ? N : N - 1); i++) { const a = q(i - 1), b = q(i), c = q(i + 1), d = q(i + 2); for (let k = 0; k < 18; k++) { const t = k / 18, t2 = t * t, t3 = t2 * t; P.push([0, 1].map(j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t3))); } }
  if (!cer && !o.recto) P.push(pts[N - 1]);
  const f1 = rnd() * 9, f2 = rnd() * 9; C.lineCap = C.lineJoin = 'round'; C.strokeStyle = C.fillStyle = col;
  if (o.relleno) { C.beginPath(); P.forEach((p, i) => i ? C.lineTo(...p) : C.moveTo(...p)); C.closePath(); C.fillStyle = o.relleno; C.fill(); }
  const M = P.length; for (let i = 0; i < M - (cer ? 0 : 1); i++) { const a = P[i], b = P[(i + 1) % M], u = i / M, p = o.punta ? Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, u * .96 + .02))), o.punta) : 1; C.lineWidth = Math.max(.6, g * p * (1 + .10 * Math.sin(i * .21 + f1) + .07 * Math.sin(i * .53 + f2))); C.beginPath(); C.moveTo(...a); C.lineTo(...b); C.stroke(); } }
const giro = (C, x, y, r, e, f) => { C.save(); C.translate(x, y); C.rotate(r); C.scale(e, e); f(); C.restore(); };
const estrella = (C, x, y, e, r, col, rel, s = 3) => giro(C, x, y, r, e, () => { const p = []; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, k = i % 2 ? 21 : 48; p.push([Math.cos(a) * k, Math.sin(a) * k]); } tinta(C, p, 10, col, { cerrado: 1, recto: 1, relleno: rel, s }); });
const corazon = (C, x, y, e, r, col, rel, s = 5) => giro(C, x, y, r, e, () => tinta(C, [[0, -22], [-20, -50], [-54, -46], [-62, -12], [-36, 24], [0, 60], [36, 24], [62, -12], [54, -46], [20, -50]], 13, col, { cerrado: 1, relleno: rel, s }));
const corona = (C, x, y, e, r, col, rel, s = 9) => giro(C, x, y, r, e, () => { tinta(C, [[-74, 46], [-92, -34], [-40, 2], [0, -62], [40, 2], [92, -34], [74, 46]], 12, col, { cerrado: 1, recto: 1, relleno: rel, s }); for (const [a, b] of [[-92, -38], [0, -66], [92, -38]]) { C.fillStyle = col; C.beginPath(); C.arc(a, b, 13, 0, 7); C.fill(); } });
const huella = (C, x, y, e, r, col) => giro(C, x, y, r, e, () => { C.fillStyle = col; for (const [a, b, w, h, g] of [[-43, -14, 12, 17, -.5], [-17, -42, 13, 19, -.14], [17, -42, 13, 19, .14], [43, -14, 12, 17, .5]]) { C.beginPath(); C.ellipse(a, b, w, h, g, 0, 7); C.fill(); } C.beginPath(); C.moveTo(0, -12); C.bezierCurveTo(22, -12, 24, 8, 36, 20); C.bezierCurveTo(48, 36, 32, 52, 14, 46); C.bezierCurveTo(5, 43, -5, 43, -14, 46); C.bezierCurveTo(-32, 52, -48, 36, -36, 20); C.bezierCurveTo(-24, 8, -22, -12, 0, -12); C.fill(); });
