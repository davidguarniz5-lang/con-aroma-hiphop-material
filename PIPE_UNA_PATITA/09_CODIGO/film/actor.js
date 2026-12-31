/* ACTOR — convierte la voz grabada en actuacion: labios por letra, gestos con la energia, parpadeos, rebotes */
(function (g) {
  const { ss, lerp, clamp, noise } = Rig, { osc, rnd } = U; let TL, M, EN, DUR; const HZ = 120;
  const V = { a: [.88, .1, 0], e: [.52, .55, 0], i: [.30, .85, 0], y: [.30, .8, 0], o: [.62, 0, .75], u: [.36, 0, 1], m: [0, 0, 0], b: [.02, 0, .1], p: [0, 0, .1], v: [.08, .2, 0], f: [.08, .2, 0], s: [.17, .4, 0], z: [.17, .4, 0], c: [.20, .2, 0], q: [.20, 0, .4], h: [.2, .1, 0], j: [.26, .1, 0], g: [.24, .1, 0], l: [.28, .2, 0], n: [.20, .2, 0], d: [.22, .15, 0], t: [.18, .2, 0], r: [.26, .15, .1] };
  function prep(tl) {
    TL = tl; DUR = tl.dur; const N = Math.ceil(DUR * HZ), T = [0, 1, 2].map(() => new Float32Array(N)); const ch = tl.lines.flatMap(l => l.chars);
    ch.forEach((c, i) => { const v = V[c.c] || [.2, .1, 0], nx = ch[i + 1], isV = 'aeiou'.includes(c.c), e = Math.min(nx ? nx.t : c.t + .2, c.t + (isV ? .34 : .14)); for (let k = Math.round((c.t - .035) * HZ); k < Math.round((e - .035) * HZ); k++) if (k >= 0 && k < N) for (let q = 0; q < 3; q++) T[q][k] = v[q]; });
    M = T.map(a => { const G = [-6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6].map(x => Math.exp(-x * x / 2 / 3.1 ** 2)), s = G.reduce((x, y) => x + y); return a.map((_, i) => G.reduce((r, w, j) => r + w * (a[clamp(i + j - 6, 0, N - 1)] || 0), 0) / s); });
    const E = tl.env, mx = Math.max(...E); EN = E.map((_, i) => { let r = 0, w = 0; for (let j = -7; j <= 7; j++) { const q = Math.exp(-j * j / 24); r += q * (E[clamp(i + j, 0, E.length - 1)] || 0); w += q; } return Math.min(1, r / w / mx * 2.1); });
  }
  const samp = (a, t, hz) => { const x = clamp(t * hz, 0, a.length - 1.001), i = Math.floor(x); return lerp(a[i], a[i + 1], x - i); };
  const mouth = (t, k = .86) => ({ open: samp(M[0], t, HZ) * k, wide: samp(M[1], t, HZ), round: samp(M[2], t, HZ) }), energy = t => samp(EN, t, 60);
  // parpadeos: cada 2,3-4,4 s, a veces doble
  const BL = (() => { const r = []; let t = 1.9; for (let i = 0; t < 420; i++) { r.push(t); if (rnd(i + 7) > .78) r.push(t + .30); t += 2.3 + 2.1 * rnd(i); } return r; })();
  const blink = t => { let b = 0; for (const q of BL) if (t > q && t < q + .24) { const x = (t - q) / .24; b = Math.max(b, x < .35 ? ss(0, .35, x) : 1 - ss(.45, 1, x)); } return b; };
  const N1 = (x, k) => noise(x + 50, k * 3.7 + 9.1, k);
  function state(t, o = {}) {
    const sd = o.seed || 1, talk = o.talk ?? 1, H = x => { const e = energy(x) * talk; return (o.head ? o.head(x) : 0) + .024 * N1(x * .42, sd) + .012 * N1(x * 1.15, sd + 3) + .040 * e * N1(x * 1.05, sd + 6); }, h = H(t), v1 = H(t - .07) - h, v2 = H(t - .16) - H(t - .08), Y = o.y || (() => 0), vy = Y(t - .10) - Y(t);
    const e = energy(t) * talk, m = mouth(t), s = { head: h, hx: 7 * N1(t * .37, sd + 8), hy: (o.hy ? o.hy(t) : 0) - 9 * e + 3 * Math.sin(t * 1.9), breath: Math.sin(t * 2.15), pom: 1.5 * v1 + 1.0 * v2 + .03 * Math.sin(t * 1.6) + vy * .006, earL: .035 * N1(t * .7, sd + 11) + v1 * .9 + vy * .0035 + ear(t, sd), earR: .035 * N1(t * .7, sd + 12) - v1 * .9 + vy * .0035 + ear(t, sd + 4), blink: Math.max(blink(t + sd * .61), o.lids ? o.lids(t) : 0), lookx: .35 * N1(t * .5, sd + 14), looky: .2 * N1(t * .5, sd + 15), tail: .10 * Math.sin(t * 6), footL: .02 * Math.sin(t * 1.9), footR: .02 * Math.sin(t * 1.9 + 1) };
    s.open = Math.max(m.open * talk, o.rest || 0); s.wide = m.wide * talk; s.round = m.round * talk; s.tongue = .15; return Object.assign(s, o.set ? o.set(t, s) : null);
  }
  const ear = (t, k) => { const p = 3.7 + k % 3, x = (t + k * 1.3) % p; return osc(x, .4, .16, 4.2, 9); };
  // cambio de pose con anticipacion, salto y asentamiento (nunca un corte seco)
  function swap(t, L, hop = 30) { let i = 0; while (i + 1 < L.length && t >= L[i + 1][0]) i++; const s = t - L[i][0], u = i + 1 < L.length ? L[i + 1][0] - t : 9; let sy = 1, y = 0; if (u < .14) sy -= .15 * (1 - ss(0, .14, u)); if (i > 0 && s < 1.4) { sy -= .15 * Math.exp(-6.5 * s) * Math.cos(s * 17); if (s < .28) y = -hop * Math.sin(Math.PI * s / .28); } return { pose: L[i][1], since: s, sy, sx: 1 / Math.sqrt(sy), y }; }
  g.Actor = { prep, state, swap, energy, mouth, blink, N1, get TL() { return TL; } };
})(window);
