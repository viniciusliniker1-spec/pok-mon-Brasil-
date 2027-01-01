// Lê, na hora, os mapas da ROM que o jogador abriu. Nada do jogo vem dentro do aplicativo.
export class Rom {
  constructor(u8) { this.b = u8; this.v = new DataView(u8.buffer, u8.byteOffset, u8.byteLength); this.nome = {}; this.cache = {};
    const v = this.v, fo = v.getUint32(0x40, true); this.fat = v.getUint32(0x48, true);
    const d = (i, p) => { let o = fo + v.getUint32(fo + 8 * (i & 0xfff), true), k = v.getUint16(fo + 8 * (i & 0xfff) + 4, true);
      while (u8[o]) { const t = u8[o], n = t & 127; let s = ''; for (let q = 1; q <= n; q++) s += String.fromCharCode(u8[o + q]); o += 1 + n;
        if (t & 128) { d(v.getUint16(o, true), p + s + '/'); o += 2; } else this.nome[p + s] = k++; } };
    d(0xf000, ''); for (const n of ['fielddata/mapmatrix/map_matrix.narc', 'fielddata/land_data/land_data.narc', 'fielddata/build_model/build_model.narc', 'poketool/pokegra/pl_pokegra.narc', 'fielddata/areadata/area_map_tex/map_tex_set.narc', 'fielddata/areadata/area_build_model/areabm_texset.narc', 'fielddata/areadata/area_data.narc', 'data/mmodel/mmodel.narc', 'poketool/waza/pl_waza_tbl.narc']) { const c = this.arq(n).slice(); this.narc(n, c); } this.b = this.v = null; }
  arq(n) { const k = this.nome[n]; if (k === undefined) throw Error('A ROM não tem ' + n);
    return this.b.subarray(this.v.getUint32(this.fat + 8 * k, true), this.v.getUint32(this.fat + 8 * k + 4, true)); }
  narc(n, dado) { if (this.cache[n]) return this.cache[n]; const b = dado, v = dv(b); let p = v.getUint16(12, true); const N = v.getUint16(p + 8, true), e = [];
    for (let i = 0; i < N; i++) e.push([v.getUint32(p + 12 + 8 * i, true), v.getUint32(p + 16 + 8 * i, true)]);
    p += v.getUint32(p + 4, true); p += v.getUint32(p + 4, true) + 8; return this.cache[n] = e.map(([a, z]) => b.subarray(p + a, p + z)); }
}
export const dv = b => new DataView(b.buffer, b.byteOffset, b.byteLength);
function dic(b, v, o) { const n = b[o + 1], e = o + v.getUint16(o + 6, true), su = v.getUint16(e, true), on = v.getUint16(e + 2, true), r = [];
  for (let i = 0; i < n; i++) { let s = ''; for (let q = 0; q < 16 && b[e + on + 16 * i + q]; q++) s += String.fromCharCode(b[e + on + 16 * i + q]); r.push([s, e + 4 + su * i]); } return r; }
const NP = new Uint8Array(256); for (const [k, n] of [[16,1],[18,1],[19,1],[20,1],[22,16],[23,12],[24,16],[25,12],[26,9],[27,3],[28,3],[32,1],[33,1],[34,1],[35,2],[36,1],[37,1],[38,1],[39,1],[40,1],[41,1],[42,1],[43,1],[48,1],[49,1],[50,1],[51,1],[52,32],[64,1]]) NP[k] = n;
const s10 = v => (v << 22) >> 22, s16 = v => (v << 16) >> 16;
function lista(v, p, fim, esc) { const T = []; let x = 0, y = 0, z = 0, V = [], m = 0; esc /= 65536; // fx12 -> unidades/16 = quadradinhos
  const tri = (a, b, c) => T.push(...V[a], ...V[b], ...V[c]);
  const fecha = () => { const n = V.length; if (m === 0) for (let i = 0; i + 2 < n; i += 3) tri(i, i + 1, i + 2);
    else if (m === 1) for (let i = 0; i + 3 < n; i += 4) { tri(i, i + 1, i + 2); tri(i, i + 2, i + 3); }
    else if (m === 2) for (let i = 0; i + 2 < n; i++) i & 1 ? tri(i + 1, i, i + 2) : tri(i, i + 1, i + 2);
    else for (let i = 0; i + 3 < n; i += 2) { tri(i, i + 1, i + 3); tri(i, i + 3, i + 2); } V = []; };
  while (p + 4 <= fim) { const cs = [0, 1, 2, 3].map(i => v.getUint8(p + i)); p += 4;
    for (const c of cs) { const a = p + 4 <= fim ? v.getUint32(p, true) : 0, a1 = p + 8 <= fim ? v.getUint32(p + 4, true) : 0; p += 4 * NP[c];
      if (c === 64) { m = a & 3; V = []; } else if (c === 65) fecha();
      else if (c >= 35 && c <= 40) { if (c === 35) { x = s16(a); y = a >> 16; z = s16(a1); } else if (c === 36) { x = s10(a) * 64; y = s10(a >> 10) * 64; z = s10(a >> 20) * 64; }
        else if (c === 37) { x = s16(a); y = a >> 16; } else if (c === 38) { x = s16(a); z = a >> 16; } else if (c === 39) { y = s16(a); z = a >> 16; } else { x += s10(a); y += s10(a >> 10); z += s10(a >> 20); }
        V.push([x * esc, y * esc, z * esc]); } } }
  return T; }
// devolve [[textura, Float array de triângulos]] em quadradinhos
export function modelo(b) { const v = dv(b); let o = v.getUint16(12, true); for (let q = 0; ; q++) { o = v.getUint32(16 + 4 * q, true); if (v.getUint32(o, true) === 0x304c444d) break; }
  const M = o + v.getUint32(dic(b, v, o + 8)[0][1], true), esc = v.getInt32(M + 0x1c, true) / 4096, mt = M + v.getUint32(M + 8, true), sh = M + v.getUint32(M + 12, true), tex = {};
  const mats = dic(b, v, mt + 4); for (const [n, d] of dic(b, v, mt + v.getUint16(mt, true))) { const of = v.getUint16(d, true); for (let i = 0; i < b[d + 2]; i++) tex[b[mt + of + i]] = n; }
  const shp = dic(b, v, sh).map(([, d]) => { const q = sh + v.getUint32(d, true), a = q + v.getUint32(q + 8, true); return [a, a + v.getUint32(q + 12, true)]; });
  let p = M + v.getUint32(M + 4, true), mat = 0; const R = [];
  for (let g = 0; g < 4000; g++) { const c = b[p], k = c & 31, f = c >> 5; if (k === 1) break; if (k === 4) mat = b[p + 1]; if (k === 5) R.push([tex[mat] || mats[mat]?.[0] || '', lista(v, shp[b[p + 1]][0], shp[b[p + 1]][1], esc)]);
    const ex = (f === 1 || f === 2 ? 1 : 0) + (f === 3 ? 2 : 0); p += 1 + [0, 0, 2, 1, 1, 1, 3 + ex, 1 + ex, 1 + ex, 2 + 3 * b[p + 2], 8, 0, 2, 2][k]; }
  return R; }
export class Mapas { constructor(rom, id = 0) { this.rom = rom; this.id = id; const m = rom.narc('fielddata/mapmatrix/map_matrix.narc')[id], v = dv(m); this.w = m[0]; this.h = m[1]; let p = 5 + m[4]; const q = this.w * this.h;
    const u = () => { const r = []; for (let i = 0; i < q; i++) r.push(v.getUint16(p + 2 * i, true)); p += 2 * q; return r; };
    this.cab = m[2] ? u() : null; this.alt = m[3] ? m.slice(p, p += q) : new Uint8Array(q); this.terra = u(); this.pb = {}; }
  caixa(id) { if (this.pb[id] !== undefined) return this.pb[id]; let r = null; try { const B = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]; for (const [, T] of modelo(this.rom.narc('fielddata/build_model/build_model.narc')[id])) for (let i = 0; i < T.length; i++) { const k = i % 3; B[k] = Math.min(B[k], T[i]); B[k + 3] = Math.max(B[k + 3], T[i]); } r = B; } catch (e) { } return this.pb[id] = r; }
  bloco(cx, cz) { if (cx < 0 || cz < 0 || cx >= this.w || cz >= this.h) return null; const i = cz * this.w + cx, id = this.terra[i]; if (id === 65535) return null;
    const b = this.rom.narc('fielddata/land_data/land_data.narc')[id], v = dv(b), a = v.getUint32(0, true), pr = v.getUint32(4, true), md = v.getUint32(8, true), props = []; const atr = new Uint16Array(1024); for (let k = 0; k < 1024; k++) atr[k] = v.getUint16(16 + 2 * k, true);
    let o = 16 + a; for (let k = 0; k < pr / 48; k++) { const f = j => v.getInt32(o + 48 * k + 4 * j, true) / 65536, n = v.getUint32(o + 48 * k, true); props.push({ id: n, x: f(1), y: f(2), z: f(3), cx: this.caixa(n) }); }
    o += pr; return { cx, cz, id, alt: this.alt[i] / 2, atr, props, malha: modelo(b.subarray(o, o + md)) }; }
}

// desenho de luta guardado na ROM: {w:160,h:80,px:Uint8 índices, cor:[r,g,b]...} com os dois quadros lado a lado
export function desenho(rom, especie, costas, brilhante) { const A = rom.narc('poketool/pokegra/pl_pokegra.narc'), q = 6 * especie + (costas ? 0 : 2); let g = A[q + 1]; if (!g || g.length < 6400) g = A[q]; if (!g || g.length < 6400) return null; const pal = A[6 * especie + (brilhante ? 5 : 4)], v = dv(g), px = new Uint8Array(12800), o = g.length - 6400; const le = s0 => { let s = s0; for (let i = 0; i < 3200; i++) { let w = v.getUint16(o + 2 * i, true); if (s0) { w ^= s & 0xffff; s = (Math.imul(s, 0x41C64E6D) + 0x6073) >>> 0; } for (let k = 0; k < 4; k++) px[4 * i + k] = w >> 4 * k & 15; } }; le(v.getUint16(o, true));
  const pv = dv(pal), po = pal.length - 32, cor = []; for (let i = 0; i < 16; i++) { const c = pv.getUint16(po + 2 * i, true); cor.push([(c & 31) * 255 / 31, (c >> 5 & 31) * 255 / 31, (c >> 10 & 31) * 255 / 31]); } return { px, cor }; }
