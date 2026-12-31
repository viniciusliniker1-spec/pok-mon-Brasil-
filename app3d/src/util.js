import * as T from 'three';
export { T };
export const sorte = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// Junta geometrias simples numa só, com cor por vértice
export class Massa { constructor() { this.p = []; this.n = []; this.c = []; this.u = []; }
  add(g, cor, m, uv = 0) { g = g.index ? g.toNonIndexed() : g.clone(); if (m) g.applyMatrix4(m); const P = g.attributes.position.array, N = g.attributes.normal.array, U = g.attributes.uv?.array, c = cor.isColor ? cor : new T.Color(cor);
    for (let i = 0; i < P.length; i++) { this.p.push(P[i]); this.n.push(N[i]); } for (let i = 0; i < P.length / 3; i++) { this.c.push(c.r, c.g, c.b); this.u.push(uv ? U[2 * i] : 0, uv ? U[2 * i + 1] : 0); } return this; }
  caixa(x, y, z, w, h, d, cor, ry = 0, rx = 0, rz = 0) { return this.add(new T.BoxGeometry(w, h, d), cor, M(x, y, z, 1, 1, 1, rx, ry, rz)); }
  geo() { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(this.c, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(this.u, 2)); return g; } }
export const M = (x, y, z, sx = 1, sy = sx, sz = sx, rx = 0, ry = 0, rz = 0) => new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(sx, sy, sz));
export const varia = (cor, r, k = .08) => { const c = new T.Color(cor), h = {}; c.getHSL(h); return c.setHSL((h.h + (r() - .5) * k * .35 + 1) % 1, Math.min(1, h.s * (1 + (r() - .5) * k * 2)), Math.min(1, h.l * (1 + (r() - .5) * k * 2.6))); };
export const RUIDO = `
float hh(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*7.13);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.03+7.1)*.3+vn(p*4.1+3.7)*.2;}
float nuvem(vec2 p,float t){return mix(.72,1.,smoothstep(.36,.56,fb(p*.055+vec2(t*.012,t*.007))));}`;
export const tempo = { value: 0 }, heroi = { value: new T.Vector3() }, tela = { value: new T.Vector4(0, 0, 0, 1) };
