"""Descobre com qual paleta cada textura é usada, lendo os materiais dos modelos (MDL0)."""
import glob, struct, json, collections
def dic(b, p):
    n = b[p + 1]; q = p + 12 + 4 * n; tam = struct.unpack_from('<H', b, q)[0]; q += 4
    return [(bytes(b[q + tam * n + 16 * i:][:16]).split(b'\0')[0].decode('latin1'), q + tam * i) for i in range(n)]
def pares(b):
    """[(textura, paleta)] de todos os modelos do bloco BMD0"""
    r = []
    n = struct.unpack_from('<H', b, 14)[0]
    for o in struct.unpack_from('<%dI' % n, b, 16):
        if b[o:o + 4] != b'MDL0': continue
        for _, p in dic(b, o + 8):
            m = o + struct.unpack_from('<I', b, p)[0]
            mat = m + struct.unpack_from('<I', b, m + 8)[0]
            ot, op = struct.unpack_from('<HH', b, mat)
            d = []
            for off in (ot, op):
                x = {}
                for nome, q in dic(b, mat + off):
                    ofs, k = struct.unpack_from('<HB', b, q)
                    for i in range(k): x.setdefault(b[mat + ofs + i], nome)
                d.append(x)
            r += [(d[0][i], d[1].get(i)) for i in d[0]]
    return r
