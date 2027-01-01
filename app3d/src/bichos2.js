import { A } from './bichos_a.js';
import { D } from './bichos_d.js';
import { C } from './bichos_c.js';
import { B } from './bichos_b.js';
const NOMES = {}; export const NOVOS = {}; for (const P of [A, B, C, D]) for (const k in P) NOVOS[k] = { esc: 1, faz: P[k] };
