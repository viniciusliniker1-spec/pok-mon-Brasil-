"""Lê e regrava texturas de NSBTX/NSBMD (bloco TEX0), sem mudar tamanho nem formato."""
import json, os, struct
import numpy as np
PARES = json.load(open(os.path.join(os.path.dirname(__file__), 'pares_mapa.json')))
BPP = {1: 8, 2: 2, 3: 4, 4: 8, 6: 8, 7: 16}

class Tex0:
    def __init__(s, caminho):
        s.caminho = caminho
        s.b = b = bytearray(open(caminho, 'rb').read())
        n = struct.unpack_from('<H', b, 14)[0]
        s.o = next((o for o in struct.unpack_from('<%dI' % n, b, 16) if b[o:o + 4] == b'TEX0'), None)
        s.tex, s.pal = {}, {}
        if s.o is None:
            return
        o = s.o
        u16 = lambda p: struct.unpack_from('<H', b, o + p)[0]
        u32 = lambda p: struct.unpack_from('<I', b, o + p)[0]
        for nome, (ofs, par) in s._dic(o + u16(0x0E), '<HH'):
            f = par >> 10 & 7
            s.tex[nome] = dict(fmt=f, w=8 << (par >> 4 & 7), h=8 << (par >> 7 & 7), c0=par >> 13 & 1,
                               ofs=o + (u32(0x24) if f == 5 else u32(0x14)) + ofs * 8)
        base = o + u32(0x38)
        fim = base + u16(0x30) * 8
        L = [(nome, base + ofs * 8) for nome, (ofs, _) in s._dic(o + u32(0x34), '<HH')]
        for nome, p in L:
            prox = min([q for _, q in L if q > p] + [fim])
            s.pal[nome] = (p, (prox - p) // 2)

    def _dic(s, p, fmt):
        b = s.b
        n = b[p + 1]
        q = p + 12 + 4 * n
        tam = struct.unpack_from('<H', b, q)[0]
        q += 4
        for i in range(n):
            nome = bytes(b[q + tam * n + 16 * i:][:16]).split(b'\0')[0].decode('latin1')
            yield nome, struct.unpack_from(fmt, b, q + tam * i)

    def paleta(s, nome):
        p, n = s.pal[nome]
        v = np.frombuffer(s.b, '<u2', n, p).astype(int)
        return np.stack([(v >> k & 31) * 255 // 31 for k in (0, 5, 10)], 1)

    def grava_paleta(s, nome, rgb):
        p, n = s.pal[nome]
        c = np.clip(np.round(np.asarray(rgb)[:n] * 31 / 255), 0, 31).astype('<u2')
        v = (c[:, 0] | c[:, 1] << 5 | c[:, 2] << 10).astype('<u2')
        s.b[p:p + 2 * len(v)] = v.tobytes()

    def indices(s, nome):
        t = s.tex[nome]
        n = t['w'] * t['h']
        if t['fmt'] in (0, 5, 7):
            return None
        bpp = BPP[t['fmt']]
        r = np.frombuffer(s.b, 'u1', n * bpp // 8, t['ofs'])
        if bpp < 8:
            r = np.stack([r >> k & ((1 << bpp) - 1) for k in range(0, 8, bpp)], 1).ravel()
        return r.reshape(t['h'], t['w']).copy()

    def grava_indices(s, nome, m):
        t = s.tex[nome]
        bpp = BPP[t['fmt']]
        r = np.asarray(m, 'u1').ravel()
        if bpp < 8:
            k = 8 // bpp
            r = sum(r[i::k].astype(int) << (bpp * i) for i in range(k)).astype('u1')
        s.b[t['ofs']:t['ofs'] + len(r)] = r.tobytes()

    def par(s, nome):
        """paleta mais provável para a textura"""
        for c in PARES.get(nome, []):
            if c in s.pal:
                return c
        for c in (nome + '_pl', nome, nome[:13] + '_pl', nome[:12] + '_pl'):
            if c in s.pal:
                return c
        c = [p for p in s.pal if p.startswith(nome[:10])]
        return c[0] if c else (list(s.pal)[0] if len(s.pal) == 1 else None)

    def rgba(s, nome, pal=None):
        t, m, pal = s.tex[nome], s.indices(nome), pal or s.par(nome)
        if m is None or pal is None:
            return None
        P = s.paleta(pal)
        if t['fmt'] == 1:
            a, i = (m >> 5) * 255 // 7, m & 31
        elif t['fmt'] == 6:
            a, i = (m >> 3) * 255 // 31, m & 7
        else:
            i = m
            a = np.where((m == 0) & bool(t['c0']), 0, 255)
        return np.dstack([P[np.minimum(i, len(P) - 1)], a]).astype('u1')

    def salva(s):
        open(s.caminho, 'wb').write(s.b)
