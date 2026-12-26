"""Pinta o cenário 3D com cara de Brasil: chão, árvores, calçadas e casario de cada região.
Só troca cores e desenhos das texturas; tamanhos, formatos e modelos ficam iguais.
Parte sempre dos arquivos originais (commit BASE), então pode rodar quantas vezes quiser.
uso: python3 ferramentas/pintura.py"""
import colorsys, glob, json, math, os, random, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from tex0 import Tex0
from pares import pares
BASE = '0b6fe279'
TS = 'res/field/mapmodels/texture_sets/map_texture_set_%s.nsbtx'

class Tex(Tex0):
    def __init__(s, f):
        super().__init__(f); s.pr = dict(pares(bytes(s.b))) if f.endswith('nsbmd') else {}
    def usa(s, k): return s.pr[k] if s.pr.get(k) in s.pal else s.par(k)
    def rgba(s, k, pal=None): return super().rgba(k, pal or s.usa(k))
    def unicas(s):
        d = {}
        for p in s.pal: d.setdefault(s.pal[p][0], []).append(p)
        return d.values()

def restaura(arqs):
    subprocess.run(['git', 'checkout', BASE, '--'] + arqs, check=True)
    subprocess.run(['git', 'reset', '-q', '--'] + arqs, check=True)

lum = lambda a: a[..., :3].astype(float) @ (.299, .587, .114)
def rampa(L, cores):
    """L de 0 a 1 -> cor entre as da lista (escura -> clara)"""
    c = np.array(cores, float); x = np.clip(L, 0, 1) * (len(c) - 1); i = np.minimum(x.astype(int), len(c) - 2)
    f = (x - i)[..., None]
    return c[i] * (1 - f) + c[i + 1] * f

# ---------------------------------------------------------------- texturas -> 16 cores
def junta(px, n):
    u, inv, k = np.unique((px // 8).astype(int), axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel(); u = u * 8. + 4
    if len(u) <= n: return u, inv
    C = [u[np.argmax(k)]]
    while len(C) < n:
        d = np.min([((u - c) ** 2).sum(1) for c in C], 0) * np.sqrt(k); C.append(u[np.argmax(d)])
    C = np.array(C)
    for _ in range(12):
        q = np.argmin(((u[:, None] - C[None]) ** 2).sum(2), 1)
        for i in range(n):
            if (q == i).any(): C[i] = np.average(u[q == i], 0, k[q == i])
    q = np.argmin(((u[:, None] - C[None]) ** 2).sum(2), 1)
    return C, q[inv]

def grava(t, pal, imgs):
    """imgs: {textura: RGBA}; todas usam a mesma paleta"""
    ini = t.pal[pal][0]  # outras texturas que usam as mesmas cores entram junto, para não saírem trocadas
    feitos = {t.tex[k]['ofs'] for k in imgs}
    for k in t.tex:
        q = t.usa(k)
        if k not in imgs and t.tex[k]['ofs'] not in feitos and q and t.pal[q][0] == ini:
            if t.tex[k]['fmt'] not in (2, 3, 4): print('paleta dividida com transparência:', t.caminho, k); return
            imgs[k] = t.rgba(k, q)
    n = min(t.pal[pal][1], min({2: 4, 3: 16, 4: 256}[t.tex[k]['fmt']] for k in imgs))
    tr = any((a[..., 3] == 0).any() for a in imgs.values())
    L = [a[..., :3][a[..., 3] > 0] for a in imgs.values()]
    C, q = junta(np.concatenate(L), n - tr); C = np.clip(C, 0, 255)
    P = np.vstack([np.zeros((1, 3))] * tr + [C]); t.grava_paleta(pal, P); o = 0
    for k, a in imgs.items():
        v = a[..., 3] > 0; m = np.zeros(v.shape, 'u1'); w = int(v.sum()); m[v] = q[o:o + w] + tr; o += w
        t.grava_indices(k, m)

# ---------------------------------------------------------------- árvores
MATA = [(28, 48, 34), (44, 84, 44), (74, 128, 52), (112, 168, 64), (164, 208, 88)]
OLIVA = [(52, 52, 28), (84, 88, 40), (124, 128, 56), (160, 164, 76), (200, 196, 100)]
AMARELO = [(120, 80, 16), (184, 132, 16), (232, 180, 24), (252, 216, 48), (255, 244, 140)]
ROSA = [(96, 40, 84), (148, 60, 124), (200, 92, 164), (232, 136, 196), (252, 196, 228)]
PALMA = [(24, 52, 36), (40, 92, 44), (72, 136, 48), (124, 180, 60), (184, 216, 92)]
ACAI = [(16, 48, 40), (24, 84, 56), (44, 124, 64), (84, 164, 76), (144, 204, 104)]
PINHO = [(20, 44, 36), (36, 76, 52), (60, 112, 64), (100, 152, 80), (156, 192, 108)]
NEVE = [(60, 76, 100), (120, 144, 176), (184, 204, 228), (228, 236, 248), (255, 255, 255)]

def contorno(a, cor):
    v = a[..., 3] > 0; p = np.pad(v, 1); d = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    e = d & ~v; a[e] = (*cor, 255); return a

def palma(w, h, R, claro, n=9, giro=0., coco=False):
    a = np.zeros((h, w, 4), 'u1'); cx, cy = w / 2 - .5, h / 2 - 1.5; rx, ry = w / 2 - 2, h / 2 - 2.5
    for k in sorted(range(n), key=lambda k: math.sin(2 * math.pi * (k / n) + giro)):
        an = 2 * math.pi * k / n + giro; dx, dy = math.cos(an), math.sin(an)
        for s in range(0, 101, 2):
            s /= 100; x = cx + dx * rx * s; y = cy + dy * ry * s * .92 + 2.5 * s * s
            larg = 2.9 * math.sin(math.pi * min(1, .16 + s * .84)) * (w / 32) + .35
            for j in np.arange(-larg, larg + .01, .5):
                X, Y = int(round(x - dy * j + dx * abs(j) * .7)), int(round(y + dx * j + dy * abs(j) * .7))
                if 0 <= X < w and 0 <= Y < h:
                    d = (int(s * 9) + (j > 0)) % 2
                    q = claro + .26 * (j * dx < 0) - .12 * d + .12 * s
                    if abs(j) < .3: q = claro + .5
                    a[Y, X] = (*rampa(np.array(q), R), 255)
    if coco:
        for x, y in ((-2, 0), (1, 1), (0, -2)):
            X, Y = int(cx + x), int(cy + y); a[Y:Y + 2, X:X + 2] = (*((132, 88, 44) if coco == 1 else (72, 32, 84)), 255)
    return contorno(a, R[0])

def tufo(a, x, y, r, R, claro):
    h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; d = np.hypot(xx - x, (yy - y) * 1.15)
    m = d <= r; q = claro + .3 * ((x - xx) * .4 + (y - yy)) / r - .15 * ((xx + yy) % 3 == 0)
    a[m, :3] = rampa(q[m], R); a[m, 3] = 255

def araucaria(w, h, R, claro, n=9, giro=0.):
    a = np.zeros((h, w, 4), 'u1'); cx, cy = w / 2 - .5, h / 2 - .5; r = w * .115
    for k in range(n):
        an = 2 * math.pi * k / n + giro
        for s in np.arange(0, 1, .04):
            X, Y = int(cx + math.cos(an) * s * (w / 2 - r - 1)), int(cy + math.sin(an) * s * (h / 2 - r - 1))
            a[Y:Y + 2, X] = (92, 68, 48, 255)
    for k in range(n):
        an = 2 * math.pi * k / n + giro
        tufo(a, cx + math.cos(an) * (w / 2 - r - 1.5), cy + math.sin(an) * (h / 2 - r - 1), r, R, claro)
    tufo(a, cx, cy, r * 1.25, R, claro + .1); return contorno(a, tuple(np.array(PINHO[0])))

def copa(orig, R, claro, larg=.55, flor=None, dens=.0, sem=1):
    """copa redonda: desenho original com outras cores e, se pedido, flores"""
    a = orig.copy(); v = a[..., 3] > 0; L = lum(a); lo, hi = L[v].min(), L[v].max()
    a[v, :3] = rampa(claro + larg * (L[v] - lo) / max(1, hi - lo), R)
    if flor:
        rnd = random.Random(sem); ys, xs = np.nonzero(v)
        for i in rnd.sample(range(len(ys)), int(len(ys) * dens)):
            q = rnd.choice(flor)
            for X in (xs[i], xs[i] + 1):
                if X < a.shape[1] and v[ys[i], X]: a[ys[i], X, :3] = q
    return a

def especie(nome, camada, orig, giro=0.):
    """camada: 0 escura (baixo), 1 meio, 2 topo"""
    h, w = orig.shape[:2]; c = (.02, .28, .45)[camada]
    if nome == 'mata': return copa(orig, MATA, c)
    if nome == 'florida': return copa(orig, MATA, c, flor=[(236, 84, 60), (252, 168, 72)], dens=.05 * camada, sem=camada)
    if nome == 'ipe': return copa(orig, AMARELO, (.0, .3, .45)[camada], flor=AMARELO[3:] + [MATA[2]] * (camada < 2), dens=.12, sem=camada)
    if nome == 'iperosa': return copa(orig, ROSA, (.0, .3, .45)[camada], flor=ROSA[3:] + [MATA[2]] * (camada < 2), dens=.12, sem=camada)
    if nome == 'cerrado': return copa(orig, OLIVA, c, flor=[OLIVA[4], OLIVA[1]], dens=.06, sem=camada)
    if nome == 'pequi': return copa(orig, OLIVA, c, flor=AMARELO[2:], dens=(.03, .16, .3)[camada], sem=camada)
    if nome in ('coqueiro', 'acai', 'carnauba'):
        R = {'coqueiro': PALMA, 'acai': ACAI, 'carnauba': OLIVA}[nome]
        return palma(w, h, R, (.0, .28, .5)[camada], (11, 9, 7)[camada], giro + camada * .35, (0, 0, 2 if nome == 'acai' else 1)[camada])
    if nome == 'araucaria': return araucaria(w, h, PINHO, (.12, .4, .6)[camada], (10, 7, 5)[camada], giro + camada * .4)
    if nome == 'nevada': return araucaria(w, h, NEVE if camada else PINHO, (.1, .35, .6)[camada], (11, 8, 5)[camada], giro + camada * .4)

# caixas (x0, y0, x1, y1) de cada camada
P1 = {0: (22, 29, 64, 64), 1: (0, 0, 33, 29), 2: (1, 42, 21, 63)}
PB = [(0, 0, 32, 37), (32, 0, 64, 37)]
PT = {1: [(0, 29, 32, 64), (32, 29, 64, 64)], 2: [(5, 4, 26, 25), (38, 4, 59, 25)]}
def troca(a, cx, nome, camada, giro=0.):
    x0, y0, x1, y1 = cx; o = a[y0:y1, x0:x1].copy()
    v = o[..., 3] > 0
    if not v.any(): return
    ys, xs = np.nonzero(v); Y0, Y1, X0, X1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    n = especie(nome, camada, o[Y0:Y1, X0:X1], giro); a[y0:y1, x0:x1] = 0; a[y0 + Y0:y0 + Y1, x0 + X0:x0 + X1] = n

def arvores(t, A, B, F):
    """A: (esquerda, direita) das árvores 1; B: das árvores 2; F: a florida que aparece no meio do mato"""
    im = {}
    for k, sp in (('tree01', A[0]), ('tree04_2', F), ('tree2_01', B[0])):
        if k in t.tex:
            im[k] = t.rgba(k)
            for c, cx in P1.items(): troca(im[k], cx, sp, c)
    for q, par in (('conttree', A), ('conttree2', B)):
        if q + '_b' not in t.tex: continue
        im[q + '_b'], im[q + '_t'] = t.rgba(q + '_b'), t.rgba(q + '_t')
        for i in (0, 1):
            troca(im[q + '_b'], PB[i], par[i], 0, i * .5)
            for c in (1, 2): troca(im[q + '_t'], PT[c][i], par[i], c, i * .5)
    g = {}
    for k, a in im.items(): g.setdefault(t.pal[t.usa(k)][0], (t.usa(k), {}))[1][k] = a
    for p, d in g.values(): grava(t, p, d)

# ---------------------------------------------------------------- chão
def hsv(c): return colorsys.rgb_to_hsv(*(np.asarray(c, float) / 255))
def rgb(h, s, v): return tuple(int(round(min(1, max(0, x)) * 255)) for x in colorsys.hsv_to_rgb(h, s, v))
NAO = ('tree', 'taki', 'sea', 'lake', 'kemuri', 'plant', 'imped', 'nectg', 'shadowchip', 'puddle', 'cycle', 'lamp', 'light', 'numa', 'gate', 'kanban', 'l_grass', 'g1_')
def chao(t, grama=None, terra=None, rocha=None):
    """grama/terra/rocha: (matiz, saturação x, valor x)"""
    for ns in t.unicas():
        if any(n in p for n in NAO for p in ns): continue
        p = ns[0]
        P = t.paleta(p).astype(float); N = P.copy()
        for i, c in enumerate(P):
            h, s, v = hsv(c)
            if grama and .24 < h < .48 and s > .17: N[i] = rgb(grama[0] + (h - .39) * .35, s * grama[1], v * grama[2])
            elif terra and ({'nsand', 'sandset', 'nsandp', 'hage', 'ckado'} & set(ns) or any(q.startswith('c3_road') for q in ns)) and .02 < h < .2 and s > .12: N[i] = rgb(terra[0], min(.8, s * terra[1]), v * terra[2])
            elif rocha and any('criff' in q or 'cliff' in q or q in ('hanger', 'dhole', 'apeak', 'wcriff') for q in ns) and (h < .12 or h > .92) and v > .15: N[i] = rgb(rocha[0], min(.75, s * rocha[1]), v * rocha[2])
        t.grava_paleta(p, N)

def pinta(t, nome, f, mascara=None):
    """f(x, y) -> cor, aplicada onde a máscara do desenho original deixa"""
    if nome not in t.tex: return
    a = t.rgba(nome); h, w = a.shape[:2]; m = a[..., 3] > 0
    if mascara: m &= np.array([[mascara(a[y, x, :3]) for x in range(w)] for y in range(h)])
    for y in range(h):
        for x in range(w):
            if m[y, x]: a[y, x, :3] = f(x, y, a[y, x, :3])
    grava(t, t.usa(nome), {nome: a})

def ondas(x, y, _):
    """calçadão de Copacabana, período 16"""
    s = 3.2 * math.sin(2 * math.pi * x / 16); q = (y + s) % 16
    g = 224 if q < 8 else 60
    return (g - (4 if (x * 5 + y * 3) % 7 == 0 else 0),) * 3
nao_verde = lambda c: not (.24 < hsv(c)[0] < .5 and hsv(c)[1] > .2)

def pedras(R, tam=8, sem=3):
    """calçamento irregular (pé de moleque), período 16"""
    rnd = random.Random(sem); pts = [(x * tam + rnd.random() * tam * .8, y * tam + rnd.random() * tam * .8, rnd.random()) for x in range(16 // tam) for y in range(16 // tam)]
    def f(x, y, _):
        d = sorted((min(abs(x % 16 - a), 16 - abs(x % 16 - a)) ** 2 + min(abs(y % 16 - b), 16 - abs(y % 16 - b)) ** 2, k) for a, b, k in pts)
        borda = math.sqrt(d[1][0]) - math.sqrt(d[0][0])
        return tuple(rampa(np.array(0 if borda < 1.1 else .55 + .35 * d[0][1] + (.1 if borda > 2.5 else 0)), R))
    return f
def recolore(t, prefixo, R, menos=()):
    """troca as cores de todas as paletas que começam com o prefixo, pela claridade"""
    for ns in t.unicas():
        if any(p.startswith(prefixo) and not any(m in p for m in menos) for p in ns):
            P = t.paleta(ns[0]); L = lum(P); us = {}
            for k in t.tex:
                if t.usa(k) in ns and t.indices(k) is not None:
                    for i, q in zip(*np.unique(t.indices(k), return_counts=True)): us[i] = us.get(i, 0) + q
            tot = sum(us.values()) or 1; u = [L[i] for i, q in us.items() if i < len(L) and nao_verde(P[i]) and L[i] > 12 and q > tot * .02]
            if not u: continue
            lo, hi = min(u), max(max(u), min(u) + 60)
            t.grava_paleta(ns[0], np.array([rampa(np.array((l - lo) / (hi - lo)), R) if nao_verde(c) and l > 12 else c for l, c in zip(L, P)]))

PEDRA_MG = [(128, 108, 92), (150, 130, 110), (176, 154, 128), (206, 186, 158)]
VERDE = dict(caipira=(.285, .82, .84), agreste=(.17, .62, .86), mata=(.345, .95, .72), rio=(.31, .85, .82), cerrado=(.205, .66, .86),
             babacu=(.29, .8, .86), pampa=(.235, .72, .9), paulista=(.30, .75, .8), bahia=(.30, .8, .86), praia=(.30, .8, .88))
ROXA, VERMELHA, BARRO = (.035, 1.55, .80), (.055, 1.35, .88), (.075, 1.15, .95)

def regioes():
    R = {}
    def reg(n, arv, grama=None, terra=None, rocha=None, extra=None):
        t = Tex(TS % n); arvores(t, *arv); chao(t, VERDE.get(grama), terra, rocha)
        if extra: extra(t)
        t.salva()
    def ouro(t):
        recolore(t, 'c1_r1', [(88, 74, 64), (150, 130, 112), (226, 208, 182)])
        f = pedras(PEDRA_MG); pinta(t, 'c1_r1', lambda x, y, c: (166, 146, 124)); pinta(t, 'c1_r1_s1', f)
        for p in ('s_snow_pl', 's_snow02_pl', 's_sonwp_pl', 's_snow04_pl'):  # a neve da vila vira areia clara
            if p in t.pal:
                P = t.paleta(p); t.grava_paleta(p, np.array([rampa(np.array((l - 190) / 65), [(206, 160, 112), (236, 200, 150)]) if nao_verde(c) or l > 200 else c for l, c in zip(lum(P), P)]))
        recolore(t, 'c1_g1', [(150, 134, 116), (184, 168, 146), (214, 200, 178)])
    def baia(t):
        for k in 'a b b2 d l r u'.split(): pinta(t, 'c5_base_' + k, ondas, nao_verde)
        recolore(t, 'c1_r1', [(118, 114, 110), (184, 180, 174), (232, 228, 220)])
    def seringal(t): recolore(t, 'c4_road', [(140, 78, 54), (184, 116, 80), (222, 170, 124)])
    def lanca(t):
        recolore(t, 'c07_road', [(104, 96, 92), (150, 138, 130), (214, 202, 188)]); recolore(t, 'c07_base', [(150, 138, 128), (204, 192, 174), (240, 230, 210)])
    def porto(t):
        recolore(t, 'c02_', [(128, 92, 72), (196, 160, 124), (248, 230, 196)])
    def faisca(t): recolore(t, 'c08_road', [(120, 120, 118), (168, 168, 164), (220, 220, 214)])
    def pedra(t): recolore(t, 'c3_grand', [(70, 36, 24), (178, 104, 68), (236, 184, 140)])
    reg('006', (('mata', 'mata'), ('ipe', 'mata'), 'ipe'), 'caipira', ROXA, (.03, 1.5, .95), ouro)
    reg('007', (('cerrado', 'carnauba'), ('carnauba', 'cerrado'), 'ipe'), 'agreste', VERMELHA, (.05, 1.5, 1.), pedra)
    reg('008', (('acai', 'mata'), ('mata', 'acai'), 'florida'), 'mata', VERMELHA, (.04, 1.4, .9), seringal)
    reg('009', (('mata', 'coqueiro'), ('coqueiro', 'mata'), 'ipe'), 'rio', BARRO, None, baia)
    reg('010', (('cerrado', 'pequi'), ('cerrado', 'pequi'), 'ipe'), 'cerrado', ROXA, (.045, 1.5, .98))
    reg('011', (('coqueiro', 'mata'), ('coqueiro', 'mata'), 'florida'), 'babacu', BARRO, None, lanca)
    reg('012', (('araucaria', 'araucaria'), ('araucaria', 'araucaria'), 'ipe'), 'pampa', BARRO, None)
    reg('013', (('mata', 'iperosa'), ('iperosa', 'mata'), 'iperosa'), 'paulista', VERMELHA, None, faisca)
    reg('014', (('araucaria', 'araucaria'), ('nevada', 'nevada'), 'ipe'))
    reg('015', (('coqueiro', 'mata'), ('coqueiro', 'mata'), 'florida'), 'bahia', BARRO, None, porto)
    reg('017', (('cerrado', 'cerrado'), ('carnauba', 'cerrado'), 'ipe'), 'agreste', VERMELHA, None)
    reg('018', (('coqueiro', 'mata'), ('coqueiro', 'mata'), 'ipe'), 'praia', BARRO, None)
    reg('019', (('coqueiro', 'mata'), ('coqueiro', 'mata'), 'ipe'), 'praia', BARRO, None)

# ---------------------------------------------------------------- casario
TELHA = [(108, 36, 20), (172, 72, 36), (214, 108, 60), (240, 150, 96)]
CAL = [(150, 140, 130), (214, 206, 192), (250, 246, 234)]
OCRE = [(150, 92, 32), (222, 164, 64), (252, 216, 128)]
ROSADO = [(150, 72, 76), (224, 132, 128), (252, 196, 184)]
AZUL = [(24, 48, 112), (48, 92, 180), (112, 160, 232)]
ANIL = [(56, 104, 150), (116, 172, 212), (190, 226, 244)]
VERDEJ = [(16, 72, 48), (32, 124, 80), (112, 188, 136)]
TURQ = [(24, 104, 104), (72, 176, 168), (176, 232, 220)]
PALHA = [(104, 76, 36), (168, 132, 64), (212, 180, 100), (240, 216, 144)]
TABUA = [(72, 44, 28), (132, 88, 52), (184, 136, 84)]
TIJOLO = [(120, 48, 28), (196, 96, 56), (232, 152, 104)]
LAJE = [(150, 100, 76), (186, 128, 98)]
CINZA = [(88, 84, 80), (150, 146, 140), (208, 204, 196)]
def telhas(a, cx, R=TELHA):
    """telha colonial: fileiras de capa e canal"""
    x0, y0, x1, y1 = cx
    for y in range(y0, y1):
        for x in range(x0, x1):
            if a[y, x, 3]:
                j, i = (y - y0) % 8, (x - x0) % 4; q = (.95, .8, .55, .3)[i] - (.0, 0, .04, .08, .12, .16, .3, .45)[j]
                a[y, x, :3] = rampa(np.array(max(0, q)), R)
def azulejo(a, cx):
    x0, y0, x1, y1 = cx
    for y in range(y0, y1):
        for x in range(x0, x1):
            i, j = (x - x0) % 8, (y - y0) % 8; u, v = min(i, 7 - i), min(j, 7 - j)
            c = (200, 216, 236) if u == 0 or v == 0 else (44, 84, 176) if u + v == 3 or (u == 3 and v == 3) or u + v == 2 else (240, 244, 250)
            a[y, x, :3] = c
def tinge(a, cx, R):
    x0, y0, x1, y1 = cx; b = a[y0:y1, x0:x1]; v = b[..., 3] > 0
    if not v.any(): return
    L = lum(b); lo, hi = np.percentile(L[v], 2), np.percentile(L[v], 98)
    b[v, :3] = rampa(.12 + .85 * (L[v] - lo) / max(24, hi - lo), R)
T, W, Z = 'telha', 'cor', 'azulejo'
MOLDURA = (24, 32, 48, 56)
CASAS = {
 # interior de São Paulo e Minas: cal, janela azul e telha de barro
 't1_h01': [(T, (0, 0, 24, 32)), (W, (24, 0, 32, 8), TELHA), (W, (32, 0, 64, 32), CAL), (W, (0, 32, 24, 56), CAL), (W, (24, 32, 48, 56), AZUL)],
 't1_s01_1': [(W, (0, 0, 64, 8), TELHA), (W, (0, 8, 64, 64), OCRE), (W, (13, 15, 35, 35), VERDEJ)],
 't1_s01_2': [(W, (0, 0, 32, 24), OCRE), (W, (8, 5, 24, 20), VERDEJ), (W, (0, 24, 32, 32), TELHA), (W, (32, 0, 48, 8), TELHA), (W, (16, 32, 32, 56), OCRE)],
 't2_h01': [(T, (0, 0, 16, 32)), (W, (24, 0, 32, 16), TELHA), (W, (32, 0, 64, 32), ROSADO), (W, (0, 32, 24, 56), ROSADO), (W, (24, 32, 48, 56), CAL)],
 't2_s01_1': [(W, (0, 0, 32, 32), TELHA), (W, (32, 0, 64, 32), CAL), (W, (0, 32, 32, 64), CAL)],
 't2_s01_2': [],
 't2_s02_1': [(T, (0, 0, 24, 40)), (W, (56, 0, 64, 8), TELHA), (W, (24, 0, 56, 8), CAL), (W, (24, 8, 64, 40), CAL), (W, (0, 40, 64, 64), CAL), (W, (26, 14, 46, 34), AZUL)],
 'c1_school_1': [(W, (24, 16, 64, 43), OCRE)],
 'c1_school_2': [],
 'c1_b01_3': [(W, (0, 32, 32, 64), LAJE), (W, (32, 16, 64, 64), CAL)],
 'c1_b02_1': [(W, (0, 32, 32, 64), LAJE), (W, (0, 0, 32, 32), OCRE), (W, (32, 16, 64, 52), CAL)],
 # Pedra Grande: art déco de cor viva
 'c3_h01': [(T, (0, 0, 16, 32)), (W, (32, 0, 64, 32), TURQ), (W, (0, 32, 24, 56), TURQ), (W, (24, 32, 48, 56), CAL)],
 'c3_s01_a': [(W, (0, 0, 64, 32), OCRE)],
 # Brejo Verde: casa cuiabana
 't3_h01': [(W, (32, 0, 64, 32), OCRE), (W, (0, 32, 16, 56), OCRE), (W, (24, 32, 48, 56), VERDEJ)],
 't3_s01_a': [],
 # Seringal: palha e tábua pintada
 'c4_h01': [(W, (0, 0, 24, 32), PALHA), (W, (24, 0, 64, 16), PALHA), (W, (0, 32, 24, 56), VERDEJ), (W, (24, 32, 48, 64), CAL)],
 'c4_s01_a': [],
 # Baía Bela: laje, tijolo à vista e parede colorida
 'c5_h01_a': [(W, (0, 0, 24, 24), TIJOLO), (W, (24, 0, 56, 24), ROSADO), (W, (0, 24, 56, 48), TELHA), (W, (24, 48, 48, 56), TELHA)],
 'c5_b01_a': [(W, (0, 0, 24, 32), TELHA), (W, (24, 0, 64, 32), ANIL)],
 # Cinzal: taipa caiada e telha
 't4_h01_a': [(W, (24, 24, 56, 48), TELHA), (W, (16, 0, 24, 48), CAL), (W, (0, 0, 16, 48), TIJOLO)],
 't4_s01_a': [],
 # Palafita: palha e madeira do rio
 't5_s02': [(W, (0, 0, 24, 32), PALHA), (W, (24, 0, 64, 32), TURQ), (W, (0, 32, 24, 56), TURQ), (W, (24, 32, 56, 48), PALHA)],
 't5_s01': [(W, (0, 0, 24, 32), PALHA)],
 'r210h02_a': [(W, (0, 0, 8, 32), PALHA), (W, (24, 0, 32, 16), PALHA)],
 # Lança Céu: azulejo português
 'c7_h01_a': [(Z, (0, 0, 24, 24)), (W, (24, 0, 48, 24), CAL), (W, (0, 24, 56, 48), TELHA), (W, (32, 48, 40, 64), TELHA)],
 # Lagoa Funda: tijolo gaúcho e telha escura
 'c6_h01_a': [(W, (0, 24, 40, 60), TELHA)],
 # Nova Faísca: concreto paulistano
 'c8_h01_a': [(W, (0, 0, 32, 32), CINZA), (W, (32, 0, 48, 32), OCRE), (W, (0, 32, 32, 64), ROSADO)],
 # Serra Geada: madeira de pinho
 'c9_h01': [(W, (0, 0, 32, 32), TELHA), (W, (32, 0, 64, 32), TABUA), (W, (0, 32, 24, 56), TABUA), (W, (24, 32, 48, 56), CAL)],
 # Porto Maré: sobrados do Pelourinho
 'c2_h01': [(W, (0, 0, 16, 32), TELHA), (W, (24, 8, 32, 16), TELHA), (W, (32, 0, 64, 44), ROSADO)],
 'c2_s02_a': [(W, (0, 0, 24, 32), TELHA), (W, (24, 0, 64, 32), OCRE)],
 't6_h01_a': [(W, (0, 24, 56, 48), TELHA)],
}
for a, b in (('t1_s02_1', 't1_s01_1'), ('t1_s02_2', 't1_s01_2')): CASAS[a] = CASAS[b]
def loja(a):
    """placa da loja: SHOP -> LOJA"""
    x0, y0, x1, y1 = 21, 2, 62, 16; fundo = a[3, 21, :3].copy()
    letra = np.array([c for c in a[y0:y1, x0:x1, :3].reshape(-1, 3)]); claro = letra[np.argmax(lum(letra))]; esc = np.array((40, 72, 160))
    a[y0:y1, x0:x1, :3] = fundo
    G = {'L': '100 100 100 100 111', 'O': '111 101 101 101 111', 'J': '001 001 001 101 111', 'A': '111 101 111 101 101'}
    m = np.zeros((y1 - y0, x1 - x0), bool)
    for i, c in enumerate('LOJA'):
        for j, l in enumerate(G[c].split()):
            for k, b in enumerate(l):
                if b == '1': X, Y = 2 + i * 10 + k * 3 - (k > 0) * 0, 2 + j * 2; m[Y:Y + 2, X:X + 3 - (k == 2)] = 1
    p = np.pad(m, 1); d = p[2:, 1:-1] | p[:-2, 1:-1] | p[1:-1, 2:] | p[1:-1, :-2]
    s = a[y0:y1, x0:x1]; s[d, :3] = esc; s[m, :3] = claro

def casario():
    M = sorted(glob.glob('res/field/props/models/*.nsbmd')); PR = {}
    for f in M: PR.update(Tex(f).pr)
    for f in M + sorted(glob.glob('res/field/props/texture_sets/*.nsbtx')):
        t = Tex(f); t.pr = PR; alvo = [n for n in t.tex if CASAS.get(n) or n == 'fsloof']
        if not alvo: continue
        vistos = set()
        for n in alvo:
            if t.tex[n]['ofs'] in vistos: continue
            vistos.add(t.tex[n]['ofs'])
            p = t.usa(n); a = t.rgba(n)
            if n == 'fsloof':
                if a.shape[1] < 64: continue
                loja(a)
            for op in CASAS.get(n, []):
                if op[0] == T: telhas(a, *op[1:])
                elif op[0] == Z: azulejo(a, op[1])
                else: tinge(a, op[1], op[2])
            grava(t, p, {n: a})
        t.salva()

if __name__ == '__main__':
    restaura(['res/field/mapmodels/texture_sets', 'res/field/props/models', 'res/field/props/texture_sets'])
    regioes(); casario()
