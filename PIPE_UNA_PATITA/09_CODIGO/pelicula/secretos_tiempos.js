/* VIDEO 5 — momentos clave del guion: cada nombre es el instante en que se dice esa palabra o empieza esa parte.
   Los usan la imagen y la partitura, para que todo caiga sobre la voz. */
export function tiempos(TL) {
  const T = {}, pw = (l, i, d = 0) => TL.lines[l].words[i].t + d, fin = l => TL.lines[l].e;
  const ini = (l, d = -.30) => Math.max(0, pw(l, 0) + d);
  Object.assign(T, { voz: pw(0, 0), nunca: pw(0, 5), yen: pw(0, 8) - .10, nohab: pw(0, 11), s0: ini(1), pipe: pw(1, 1), cuido: pw(1, 4), diez: pw(1, 10), ulti: pw(1, 12) - .1, pers: pw(1, 15),
    s1: ini(2), extra: pw(2, 5), veni: pw(2, 6) - .1, peces: pw(2, 12), fan: pw(2, 16), canso: pw(3, 0) - .15, pesc: pw(3, 4), ensa: pw(3, 8), pero: pw(4, 0) - .2, jard: pw(4, 6), penso: pw(4, 9), zomb: pw(4, 16), adem: pw(5, 0) - .2, lento: pw(5, 4), vs: pw(5, 5) - .08, guep: pw(5, 7), nofun: pw(5, 8),
    s2: ini(6), giras: pw(6, 3), noex: pw(6, 4), tub: pw(6, 6) - .1, regar: pw(6, 10) - .05, arran: pw(6, 12) - .05, vend: pw(6, 15) - .05, s3: ini(7), lanza: pw(7, 3), tomate: pw(7, 7), escupe: pw(7, 9), s4: ini(8), planta: pw(8, 4), para: fin(8) + .06, borr: pw(9, 1),
    s5: ini(10), lawn: pw(10, 8), cesp: pw(10, 13) - .1, chiste: pw(10, 18), peli: pw(10, 21), perm: pw(11, 0) - .15, grabo: pw(11, 6), progr: pw(11, 9), grun: pw(11, 11), resp: pw(12, 0) - .15, no: pw(12, 2), asi: pw(13, 0) - .2, si: pw(13, 7), pvz: pw(13, 8), prov: pw(13, 14),
    s6: ini(14), peri: pw(14, 5), bano: pw(14, 11), herm: pw(14, 12) - .1, papa: pw(14, 18), s7: ini(15), bail: pw(15, 3), s8: ini(16), s9: ini(17), s10: ini(19), fin10: fin(19), pas: pw(20, 0) - .15, un: pw(21, 0) - .15, hoy: pw(22, 0) - .15, soy: pw(23, 0) - .25, rec: 0, logo: fin(23) + .15, end: TL.dur });
  const b = (l, q) => { const L = l => l.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, ''), w = TL.lines[l].words.find(w => L(w.w).startsWith(q)); if (!w) throw 'sin palabra ' + q; return w.t; };
  Object.assign(T, { mj: b(15, 'maicol'), hered: b(15, 'sus') - .1, recl: b(15, 'reclam'), cambio: b(15, 'camb') - .1, disco: b(15, 'disco'), bili: b(16, 'bili'), peda: b(16, 'pedazo'), badg: b(16, 'bad'), lite: b(16, 'liter'), pcz: b(16, 'plantas'), term: b(17, 'termina') - .1, vuelve: b(17, 'vuelve') - .1, nivel: b(17, 'nivel'), cuatro: b(17, 'cuatro'), apar: b(17, 'apar') - .1, yeti: b(17, 'yeti'), venc: b(18, 'vence') - .15, huya: b(18, 'huya'), diam: b(18, 'diam'), arch: b(19, 'archivos'), escon: b(19, 'escond'), gigan: b(19, 'girasol') - .08, ardi: b(19, 'ardilla') - .1, zsin: b(19, 'zombis') - .1, paseo: b(20, 'paseaba'), perro: b(20, 'perro'), unp: TL.lines[21].words[3].t, borro: b(21, 'borraron') - .1, alp: TL.lines[21].words.at(-1).t, entra: b(22, 'entra'), yo: b(22, 'yo'), plan: b(23, 'planta'), cuenta: b(23, 'cuent') - .1, rec: b(23, 'recuerda') - .15 });
  return T;
}
/* la voz usa ortografia fonetica; en pantalla se escribe el nombre real */
export const VER = { yorch: 'George', lon: 'Lawn', de: 0, ded: 'Dead', maicol: 'Michael', yakson: 'Jackson', bili: 'Billie', ailish: 'Eilish', bad: 'Bad', gai: 'Guy', pipe: 'PIPE' };
