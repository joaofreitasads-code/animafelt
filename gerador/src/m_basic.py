"""Letras, números e formas."""
from core import *
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
import font_fredoka_one
from shapely.geometry import Polygon

FP = FontProperties(fname=font_fredoka_one.FredokaOne)

def glyph(ch, height):
    tp = TextPath((0, 0), ch, size=100, prop=FP)
    g = None
    for ring in tp.to_polygons():
        if len(ring) < 3: continue
        pg = Polygon(ring).buffer(0)
        g = pg if g is None else g.symmetric_difference(pg)
    g = g.buffer(0.8).buffer(-0.8)
    x0, y0, x1, y1 = g.bounds
    # escala pela altura de uma maiúscula "H" para manter proporção entre letras
    return g, (x1-x0, y1-y0)

CAP = glyph('H', 100)[1][1]

def letter_geom(ch, cap_height):
    g, _ = glyph(ch, 100)
    s = cap_height/CAP
    g = scl(g, s)
    g = soft(g, 0.8)
    return g

WORDS = {'A': 'abelha', 'B': 'baleia', 'C': 'cachorro', 'D': 'dinossauro', 'E': 'elefante', 'F': 'flor', 'G': 'gato',
         'H': 'hipopótamo', 'I': 'iglu', 'J': 'joaninha', 'K': 'koala', 'L': 'leão', 'M': 'macaco', 'N': 'nuvem',
         'O': 'ovelha', 'P': 'pinguim', 'Q': 'queijo', 'R': 'raposa', 'S': 'sapo', 'T': 'tartaruga', 'U': 'urso',
         'V': 'vaca', 'W': 'waffle', 'X': 'xícara', 'Y': 'iogurte', 'Z': 'zebra'}

def letter_sheet(ch, icon_fn):
    up = letter_geom(ch, 92)
    low = letter_geom(ch.lower(), 92)
    parts = []
    ux0, uy0, ux1, uy1 = up.bounds
    parts.append(Part(f'letra {ch} maiúscula', move(up, -78-ux0, -uy0-46), 'rosa'))
    lx0, ly0, lx1, ly1 = low.bounds
    # minúscula com baseline alinhada a "a"
    parts.append(Part(f'letra {ch.lower()} minúscula', move(low, 8-lx0, -46-ly0 + (0 if ch.lower() not in 'gjpqy' else 0)), 'lilas'))
    return parts, icon_fn

def numeral(n):
    g = letter_geom(str(n), 92)
    return g

def number_sheet(n):
    parts = []
    g = numeral(n)
    x0, y0, x1, y1 = g.bounds
    parts.append(Part(f'número {n}', move(g, -x0-65, -y0-30), 'azulc'))
    # n bolinhas (contagem)
    cols = ['vermelho', 'amarelo', 'verde', 'laranja', 'lilas']
    if n == 0:
        return parts, []
    items = []
    r = 6.5
    per_row = 4
    for i in range(n):
        rr, cc = divmod(i, per_row)
        cx = 10 + cc*(2*r+2.5); cy = 30-rr*(2*r+2.5)
        items.append(circ(cx, cy, r))
    parts.append(Part('bolinha de contar', U(*items), 'amarelo'))
    return parts, ['botões ou pompons (opcional) para contar']

def shape_sets():
    """Formas: (título, função geom(size), cor)"""
    S = []
    def add(name, fn, col, extra=None): S.append((name, fn, col))
    add('Círculo', lambda s: circ(0, 0, s/2), 'vermelho')
    add('Quadrado', lambda s: rect(0, 0, s, s, 2), 'azul')
    add('Triângulo', lambda s: tri(0, 0, s*1.1, s*0.95, 0, 2), 'amarelo')
    add('Retângulo', lambda s: rect(0, 0, s*1.5, s*0.8, 2), 'verde')
    add('Oval', lambda s: ell(0, 0, s*0.7, s*0.45), 'laranja')
    add('Estrela', lambda s: star(0, 0, s*0.58, s*0.26), 'mostarda')
    add('Coração', lambda s: heart(0, 0, s*1.1), 'rosaesc')
    add('Losango', lambda s: soft(Polygon([(0, -s*0.65), (s*0.45, 0), (0, s*0.65), (-s*0.45, 0)]), 2), 'turquesa')
    add('Hexágono', lambda s: ngon(0, 0, s*0.55, 6, 0, 2), 'lilas')
    add('Pentágono', lambda s: ngon(0, 0, s*0.55, 5, 90, 2), 'menta')
    add('Octógono', lambda s: ngon(0, 0, s*0.55, 8, 22.5, 2), 'vermelho')
    add('Meia-lua', lambda s: crescent(0, 0, s*0.62, 0.5, 20), 'amarelo')
    add('Cruz', lambda s: soft(U(rect(0, 0, s*0.34, s, 0), rect(0, 0, s, s*0.34, 0)), 2), 'rosa')
    add('Seta', lambda s: soft(Polygon([(-s*0.6, s*0.17), (s*0.1, s*0.17), (s*0.1, s*0.42), (s*0.62, 0), (s*0.1, -s*0.42), (s*0.1, -s*0.17), (-s*0.6, -s*0.17)]), 1.5), 'azul')
    add('Trapézio', lambda s: soft(Polygon([(-s*0.6, -s*0.35), (s*0.6, -s*0.35), (s*0.35, s*0.35), (-s*0.35, s*0.35)]), 2), 'laranja')
    add('Semicírculo', lambda s: soft(circ(0, 0, s*0.6).intersection(box(-s, -s*0.0, s, s)), 1.5), 'verde')
    add('Gota', lambda s: soft(U(circ(0, -s*0.12, s*0.38), Polygon([(-s*0.34, 0), (0, s*0.62), (s*0.34, 0)])), 1.5), 'azulc')
    add('Flor de 6 pétalas', lambda s: U(*[ell(s*0.3*math.cos(math.radians(60*i)), s*0.3*math.sin(math.radians(60*i)), s*0.2, s*0.13, 60*i) for i in range(6)], circ(0, 0, s*0.2)), 'rosa')
    add('Paralelogramo', lambda s: soft(Polygon([(-s*0.55, -s*0.3), (s*0.35, -s*0.3), (s*0.55, s*0.3), (-s*0.35, s*0.3)]), 2), 'turquesa')
    add('Nuvem', lambda s: U(blob(0, 0, s*0.6, s*0.28, 0.0), circ(-s*0.18, s*0.12, s*0.26), circ(s*0.13, s*0.2, s*0.3), circ(s*0.36, s*0.0, s*0.2)), 'azulc')
    add('Cubo (face)', lambda s: rect(0, 0, s*0.9, s*0.9, 6), 'mostarda')
    return S
