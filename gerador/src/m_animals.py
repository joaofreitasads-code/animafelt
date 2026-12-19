"""Animais: rostos parametrizados + corpo inteiro."""
from core import *

def smile_marks(rx, ry, y0=None, w=None):
    y0 = -ry*0.34 if y0 is None else y0
    w = rx*0.12 if w is None else w
    return [arc_line(-w, y0, w, 180, 360), arc_line(w, y0, w, 180, 360), LineString([(0, y0+w*0.1), (0, y0+w*0.9)])]

def whisk_marks(rx, ry, y=None):
    y = -ry*0.3 if y is None else y
    L = []
    for sgn in (-1, 1):
        for k, dy in enumerate((-4, 0, 4)):
            L.append(LineString([(sgn*rx*0.25, y+dy*0.3), (sgn*rx*0.78, y+dy*1.2+k*0.0)]))
    return L

EARS = {}
def ears(kind, rx, ry, col, inner):
    P = []
    def two(g, g2=None):
        return U(g, mirror(g)), (U(g2, mirror(g2)) if g2 is not None else None)
    if kind == 'round':
        a, b = two(circ(rx*0.68, ry*0.78, rx*0.27), circ(rx*0.68, ry*0.78, rx*0.15))
    elif kind == 'biground':
        a, b = two(circ(rx*0.72, ry*0.74, rx*0.36), circ(rx*0.72, ry*0.74, rx*0.2))
    elif kind == 'tri':
        a, b = two(tri(rx*0.55, ry*0.86, rx*0.5, ry*0.62, -22, 2.0), tri(rx*0.55, ry*0.84, rx*0.3, ry*0.38, -22, 1.5))
    elif kind == 'tall':
        a, b = two(rot(ell(rx*0.42, ry*1.25, rx*0.15, ry*0.62), -8, (rx*0.42, ry*1.25)), rot(ell(rx*0.42, ry*1.25, rx*0.07, ry*0.46), -8, (rx*0.42, ry*1.25)))
    elif kind == 'floppy':
        a, b = two(rot(ell(rx*0.98, ry*0.1, rx*0.26, ry*0.62), 14, (rx*0.98, ry*0.1)), None)
    elif kind == 'big':
        a, b = two(ell(rx*1.0, ry*0.1, rx*0.5, ry*0.8), ell(rx*1.0, ry*0.1, rx*0.3, ry*0.58))
    elif kind == 'pointy':
        a, b = two(tri(rx*0.6, ry*0.95, rx*0.42, ry*0.9, -12, 1.5), tri(rx*0.6, ry*0.92, rx*0.22, ry*0.5, -12, 1.0))
    elif kind == 'small':
        a, b = two(circ(rx*0.7, ry*0.7, rx*0.2), None)
    elif kind == 'horse':
        a, b = two(tri(rx*0.52, ry*0.98, rx*0.3, ry*0.72, -8, 1.5), tri(rx*0.52, ry*0.96, rx*0.14, ry*0.4, -8, 1))
    else:
        return None, None
    return a, b

def face(title, hc, ear='round', ec=None, ei=None, rx=40, ry=36, muz='bege', nose=('oval', 'preto'),
         cheeks=None, extra_back=None, extra_front=None, eyes_kind='dot', mouth=True, whisk=False, mane=None,
         tongue=False, muz_ry=0.3, muz_rx=0.42, base='menta', skill='Vocabulário e sons', eyecol='preto'):
    ec = ec or hc
    parts = []
    if mane: parts.append(Part('juba', mane[0], mane[1]))
    if extra_back:
        for p in extra_back: parts.append(p)
    a, b = ears(ear, rx, ry, ec, ei)
    if a is not None: parts.append(Part('orelha', a, ec, 1))
    parts.append(Part('cabeça', ell(0, 0, rx, ry), hc))
    if b is not None and ei: parts.append(Part('orelha (interna)', b, ei))
    if muz:
        mk = smile_marks(rx, ry) if mouth else []
        if whisk: mk = mk+whisk_marks(rx, ry)
        parts.append(Part('focinho', ell(0, -ry*0.32, rx*muz_rx, ry*muz_ry), muz, 1, mk))
    elif mouth or whisk:
        mk = (smile_marks(rx, ry) if mouth else [])+(whisk_marks(rx, ry) if whisk else [])
        parts[-1].marks = mk
    if extra_front:
        for p in extra_front: parts.append(p)
    if cheeks:
        parts.append(Part('bochecha', U(circ(rx*0.62, -ry*0.18, rx*0.11), circ(-rx*0.62, -ry*0.18, rx*0.11)), cheeks))
    if eyes_kind == 'dot':
        parts.append(Part('olho', U(circ(rx*0.36, ry*0.2, 2.6), circ(-rx*0.36, ry*0.2, 2.6)), eyecol))
    elif eyes_kind == 'big':
        parts.append(Part('olho (branco)', U(circ(rx*0.38, ry*0.2, rx*0.2), circ(-rx*0.38, ry*0.2, rx*0.2)), 'branco'))
        parts.append(Part('pupila', U(circ(rx*0.38, ry*0.2, rx*0.09), circ(-rx*0.38, ry*0.2, rx*0.09)), 'preto'))
    n, ncol = nose
    ny = -ry*0.17
    if n == 'oval': g = ell(0, ny, rx*0.12, ry*0.08)
    elif n == 'tri': g = tri(0, ny, rx*0.18, ry*0.12, 180, 1)
    elif n == 'round': g = circ(0, ny, rx*0.1)
    elif n == 'big': g = ell(0, ny, rx*0.2, ry*0.13)
    elif n == 'pig': g = ell(0, -ry*0.3, rx*0.3, ry*0.22)
    else: g = None
    if g is not None: parts.append(Part('nariz', g, ncol))
    if n == 'pig':
        parts.append(Part('narina', U(ell(rx*0.1, -ry*0.3, 1.8, 3.2), ell(-rx*0.1, -ry*0.3, 1.8, 3.2)), 'rosaesc'))
    if tongue:
        parts.append(Part('língua', ell(0, -ry*0.53, rx*0.1, ry*0.12), 'goiaba'))
    return Motif(title, 'Animais', parts, base, skill)

FACES = []
def F(*a, **k): FACES.append(lambda a=a, k=k: face(*a, **k))

# ---- gatos, cães, ursos... (cada linha = uma folha diferente)
F('Gatinho Laranja', 'laranja', 'tri', 'laranja', 'rosa', muz='pessego', nose=('tri', 'rosaesc'), whisk=True, cheeks='rosa', base='azulc')
F('Gato Preto', 'cinzaesc', 'tri', 'cinzaesc', 'rosaesc', muz='cinza', nose=('tri', 'rosaesc'), whisk=True, eyecol='amarelo', base='lilas')
F('Gato Siamês', 'bege', 'tri', 'marromesc', 'rosa', muz='branco', nose=('tri', 'marromesc'), whisk=True, extra_front=[Part('máscara', ell(0, -12, 18, 16), 'marrom')], base='rosa')
F('Cachorrinho', 'bege', 'floppy', 'marrom', None, muz='branco', nose=('big', 'preto'), tongue=True, cheeks=None, base='amarelo')
F('Dálmata', 'branco', 'floppy', 'preto', None, muz='branco', nose=('big', 'preto'), tongue=True,
  extra_front=[Part('mancha', U(circ(-20, 22, 5), circ(26, 10, 4), circ(5, 30, 3.5), circ(30, -8, 3)), 'preto')], base='azulc')
F('Cão Caramelo', 'mostarda', 'floppy', 'marrom', None, muz='bege', nose=('big', 'preto'), tongue=True, base='menta')
F('Ursinho Marrom', 'marrom', 'round', 'marrom', 'bege', muz='bege', nose=('oval', 'marromesc'), base='amarelo')
F('Urso Polar', 'branco', 'round', 'branco', 'azulc', muz='cinza', nose=('oval', 'preto'), base='azulc')
F('Panda', 'branco', 'round', 'preto', None, muz='branco', nose=('oval', 'preto'),
  extra_front=[Part('mancha do olho', U(rot(ell(-15, 7, 9, 12), 25, (-15, 7)), rot(ell(15, 7, 9, 12), -25, (15, 7))), 'preto')], eyes_kind=None, base='menta')
F('Coelhinho', 'branco', 'tall', 'branco', 'rosa', rx=33, ry=33, muz='branco', nose=('round', 'rosaesc'), cheeks='rosa', whisk=True, base='lilas')
F('Coelho Cinza', 'cinza', 'tall', 'cinza', 'rosa', rx=33, ry=33, muz='branco', nose=('round', 'rosaesc'), whisk=True, base='pessego')
F('Ratinho', 'cinza', 'biground', 'cinza', 'rosa', rx=34, ry=34, muz='branco', nose=('round', 'rosaesc'), whisk=True, base='amarelo')
F('Porquinho', 'rosa', 'tri', 'rosa', 'rosaesc', rx=40, ry=36, muz=None, nose=('pig', 'rosaesc'), mouth=False, cheeks='rosaesc', base='menta')
F('Leãozinho', 'mostarda', 'round', 'mostarda', 'bege', rx=34, ry=32, muz='bege', nose=('tri', 'marromesc'), whisk=True, base='azulc',
  mane=(U(*[circ(52*math.cos(math.radians(a))*0.88, 48*math.sin(math.radians(a))*0.9, 14) for a in range(0, 360, 30)]), 'marrom'))
F('Tigre', 'laranja', 'round', 'laranja', 'bege', rx=40, ry=35, muz='bege', nose=('tri', 'rosaesc'), whisk=True,
  extra_front=[Part('listra', U(*[rot(rect(sx*(24+j*0), 24-j*6, 12, 3.2, 1.2), sx*(-20+j*8), (sx*24, 24-j*6)) for sx in (-1, 1) for j in range(3)], rect(0, 30, 3.2, 12, 1.2), rect(7, 29, 3, 9, 1.2, -8), rect(-7, 29, 3, 9, 1.2, 8)), 'preto')], base='verde')
F('Raposa', 'laranja', 'pointy', 'laranja', 'marromesc', rx=40, ry=32, muz=None, nose=('round', 'preto'), mouth=True, base='bege',
  extra_front=[Part('bochecha branca', U(tri(-20, -14, 36, 26, 90, 3), tri(20, -14, 36, 26, -90, 3)), 'branco')])
F('Coala', 'cinza', 'biground', 'cinza', 'bege', rx=38, ry=34, muz='cinza', nose=('big', 'preto'), base='menta', muz_ry=0.2, muz_rx=0.2)
F('Macaquinho', 'marrom', 'biground', 'marrom', 'pessego', rx=36, ry=34, muz=None, nose=('round', 'marromesc'), base='lima',
  extra_front=[Part('rosto', U(circ(-14, 2, 15), circ(14, 2, 15), ell(0, -14, 22, 17)), 'pessego', 1, smile_marks(36, 34, -17))])
F('Guaxinim', 'cinza', 'round', 'cinza', 'cinzaesc', rx=40, ry=34, muz='branco', nose=('round', 'preto'), base='lilas',
  extra_front=[Part('máscara', U(ell(-17, 7, 14, 9, 10), ell(17, 7, 14, 9, -10), rect(0, 8, 14, 7)), 'cinzaesc')])
F('Hipopótamo', 'lilas', 'small', 'lilas', None, rx=42, ry=34, muz='rosa', nose=('oval', 'roxo'), muz_rx=0.8, muz_ry=0.45, base='azulc', mouth=False, tongue=False,
  extra_front=[Part('narina', U(circ(-14, -22, 2.8), circ(14, -22, 2.8)), 'roxo')])
F('Vaquinha', 'branco', 'small', 'branco', None, rx=38, ry=33, muz='rosa', nose=('oval', 'rosaesc'), muz_rx=0.6, muz_ry=0.4, mouth=False, base='menta',
  extra_back=[Part('chifre', U(tri(-26, 34, 10, 16, 20, 1), tri(26, 34, 10, 16, -20, 1)), 'bege'), Part('orelha de vaca', U(ell(-44, 16, 14, 7, 10), ell(44, 16, 14, 7, -10)), 'preto')],
  extra_front=[Part('mancha', U(blob(-18, 20, 13, 9, 0.2), blob(24, 24, 8, 6, 0.2)), 'preto'), Part('narina', U(circ(-10, -22, 2.4), circ(10, -22, 2.4)), 'rosaesc')])
F('Ovelhinha', 'cinzaesc', 'small', 'branco', None, rx=26, ry=28, muz=None, nose=('round', 'rosa'), base='azulc', mouth=True, eyecol='branco',
  extra_back=[Part('lã', U(*[circ(46*math.cos(math.radians(a))*0.9, 44*math.sin(math.radians(a))*0.9, 13) for a in range(0, 360, 36)], circ(0, 0, 38)), 'branco'),
              Part('orelha', U(ell(-34, 4, 14, 6, 15), ell(34, 4, 14, 6, -15)), 'cinzaesc')],
  extra_front=[Part('franja', U(*[circ(-18+i*9, 28, 7.5) for i in range(5)]), 'branco')])
F('Sapinho', 'verde', 'none', rx=44, ry=32, muz='lima', nose=('none', 'preto'), eyes_kind=None, mouth=True, base='azulc', cheeks='rosa',
  extra_back=[Part('olho (base)', U(circ(-24, 30, 14), circ(24, 30, 14)), 'verde')],
  extra_front=[Part('olho branco', U(circ(-24, 32, 9), circ(24, 32, 9)), 'branco'), Part('pupila', U(circ(-24, 32, 4.2), circ(24, 32, 4.2)), 'preto')])
F('Elefantinho', 'azulc', 'big', 'azulc', 'rosa', rx=36, ry=36, muz=None, nose=('none', 'x'), base='amarelo', mouth=False,
  extra_front=[Part('tromba', soft(U(rect(0, -18, 24, 40, 12), circ(0, -40, 12)), 3).intersection(box(-30, -70, 30, 40)), 'azulc', 1, [arc_line(0, -30, 18, 200, 340)]), Part('presa', U(tri(-16, -22, 8, 20, 10, 1), tri(16, -22, 8, 20, -10, 1)), 'branco')])
F('Girafinha', 'mostarda', 'small', 'mostarda', None, rx=32, ry=36, muz='bege', nose=('round', 'marromesc'), base='menta', mouth=True, muz_rx=0.6,
  extra_back=[Part('ossicone', U(rect(-12, 42, 4, 14, 1.5), rect(12, 42, 4, 14, 1.5), circ(-12, 50, 4.5), circ(12, 50, 4.5)), 'marrom')],
  extra_front=[Part('mancha', U(blob(-18, 22, 7, 6, .2), blob(20, 26, 6, 5, .2), blob(2, 33, 5, 4, .2), blob(-24, 2, 5, 4, .2)), 'marrom')])
F('Zebrinha', 'branco', 'horse', 'branco', 'rosa', rx=32, ry=40, muz='cinza', nose=('oval', 'preto'), base='lima', mouth=True, muz_rx=0.55, muz_ry=0.28,
  mane=(U(*[rot(rect(0, 44, 7, 20, 2), a, (0, 0)) for a in (-14, 0, 14)]), 'preto'),
  extra_front=[Part('listra', U(*[rect(sx*(10+i*9), 26-i*5, 3.4, 12, 1.2, sx*-18) for sx in (-1, 1) for i in range(3)], rect(0, 30, 4, 14, 1.5)), 'preto')])
F('Cavalinho', 'marrom', 'horse', 'marrom', 'bege', rx=32, ry=40, muz='bege', nose=('oval', 'marromesc'), base='amarelo', mouth=True, muz_rx=0.55, muz_ry=0.28,
  mane=(U(*[rot(rect(0, 44, 7, 22, 2), a, (0, 0)) for a in (-16, 0, 16)]), 'marromesc'),
  extra_front=[Part('estrela', ell(0, 22, 4, 12), 'branco')])
F('Burrinho', 'cinza', 'tall', 'cinza', 'bege', rx=31, ry=38, muz='bege', nose=('oval', 'cinzaesc'), base='bege', mouth=True, muz_rx=0.6, muz_ry=0.3)
F('Cabrita', 'branco', 'floppy', 'cinza', None, rx=30, ry=34, muz='bege', nose=('round', 'rosaesc'), base='menta', mouth=True,
  extra_back=[Part('chifre', U(rot(ell(-18, 44, 5, 14), 22, (-18, 44)), rot(ell(18, 44, 5, 14), -22, (18, 44))), 'bege')],
  extra_front=[Part('barba', tri(0, -48, 12, 18, 180, 1.5), 'branco')])
F('Lobo', 'cinza', 'pointy', 'cinza', 'cinzaesc', rx=38, ry=32, muz='branco', nose=('round', 'preto'), base='azulc', mouth=True, muz_rx=0.5, muz_ry=0.35, eyecol='amarelo')
F('Rena', 'marrom', 'round', 'marrom', 'bege', rx=34, ry=32, muz='bege', nose=('round', 'vermelho'), base='azulc', mouth=True,
  extra_back=[Part('chifre', U(thick(curve([(-18, 28), (-28, 50), (-26, 62)]), 4), thick(curve([(18, 28), (28, 50), (26, 62)]), 4), thick(LineString([(-26, 52), (-38, 56)]), 3.5), thick(LineString([(26, 52), (38, 56)]), 3.5)), 'mostarda')])
F('Ouriço', 'marrom', 'small', 'marrom', None, rx=30, ry=26, muz='bege', nose=('round', 'preto'), base='lima', mouth=True, muz_rx=0.6,
  extra_back=[Part('espinhos', U(*[rot(tri(0, 44, 12, 22, 0, 1), a, (0, 0)) for a in range(-80, 81, 20)]).union(ell(0, 6, 44, 30)), 'marromesc')],
  extra_front=[])
F('Esquilo', 'laranja', 'tri', 'laranja', 'bege', rx=30, ry=30, muz='bege', nose=('round', 'marromesc'), base='menta', mouth=True, whisk=True,
  extra_back=[Part('cauda', rot(ell(52, 12, 14, 34), -20, (52, 12)), 'marrom')],
  extra_front=[Part('dentinhos', rect(0, -30, 8, 5, 1), 'branco')])
F('Preguiça', 'bege', 'none', rx=38, ry=32, muz='pessego', nose=('oval', 'marromesc'), base='menta', mouth=True, muz_ry=0.22, eyes_kind=None,
  extra_front=[Part('mancha dos olhos', U(rot(ell(-15, 8, 10, 6.5), -25, (-15, 8)), rot(ell(15, 8, 10, 6.5), 25, (15, 8))), 'marrom'), Part('olho', U(circ(-14, 8, 2.2), circ(14, 8, 2.2)), 'branco')])
F('Corujinha', 'marrom', 'pointy', 'marrom', None, rx=38, ry=36, muz=None, nose=('none', 'x'), mouth=False, eyes_kind='big', base='lilas',
  extra_front=[Part('disco facial', U(circ(-15, 8, 17), circ(15, 8, 17)), 'bege'), Part('barriga', ell(0, -25, 18, 8), 'bege'), Part('bico', tri(0, -6, 11, 14, 180, 1.5), 'laranja')])
F('Pinguim', 'preto', 'none', rx=36, ry=38, muz=None, nose=('none', 'x'), mouth=False, eyes_kind=None, base='azulc',
  extra_front=[Part('rosto', U(circ(-14, 8, 17), circ(14, 8, 17), ell(0, -14, 25, 20)), 'branco'), Part('olho', U(circ(-15, 10, 2.8), circ(15, 10, 2.8)), 'preto'), Part('bico', tri(0, -4, 14, 12, 180, 1.5), 'laranja')])
F('Rinoceronte', 'cinza', 'small', 'cinza', None, rx=42, ry=32, muz='cinza', nose=('none', 'x'), muz_rx=0.6, muz_ry=0.4, base='bege', mouth=False,
  extra_front=[Part('chifre', tri(0, -4, 16, 26, 0, 2), 'branco'), Part('narina', U(circ(-14, -24, 2.5), circ(14, -24, 2.5)), 'cinzaesc')])
F('Morsa', 'marrom', 'none', rx=42, ry=32, muz='bege', nose=('big', 'marromesc'), muz_rx=0.6, muz_ry=0.38, base='azulc', mouth=False,
  extra_front=[Part('presa', U(rect(-14, -40, 5, 24, 2), rect(14, -40, 5, 24, 2)), 'branco'), Part('bigode', U(*[circ(sx*(6+i*5), -26, 2) for sx in (-1, 1) for i in range(3)]), 'marromesc')])
F('Panda Vermelho', 'laranja', 'biground', 'marromesc', 'bege', rx=38, ry=32, muz='branco', nose=('round', 'preto'), base='menta', mouth=True,
  extra_front=[Part('mancha do olho', U(ell(-24, -4, 7, 10, 20), ell(24, -4, 7, 10, -20)), 'branco')])
F('Cachorro Bulldog', 'bege', 'floppy', 'marromesc', None, rx=40, ry=33, muz='bege', nose=('big', 'preto'), tongue=True, base='lilas', muz_rx=0.5)
F('Gatinha com Laço', 'branco', 'tri', 'branco', 'rosa', rx=38, ry=34, muz='branco', nose=('tri', 'rosaesc'), whisk=True, cheeks='rosa', base='rosa',
  extra_front=[Part('laço', U(tri(14, 38, 16, 14, 90, 2) if False else rot(ell(26, 32, 10, 6), 30, (26, 32)), rot(ell(36, 40, 10, 6), -10, (36, 40)), circ(31, 36, 3.5)), 'rosaesc')])
F('Coruja Branca', 'branco', 'pointy', 'cinza', None, rx=38, ry=36, muz=None, nose=('none', 'x'), mouth=False, eyes_kind='big', base='azul',
  extra_front=[Part('disco', U(circ(-15, 8, 17), circ(15, 8, 17)), 'bege'), Part('bico', tri(0, -6, 11, 14, 180, 1.5), 'laranja')])
F('Hipopótamo Rosa', 'rosa', 'small', 'rosa', None, rx=42, ry=34, muz='rosaesc', nose=('oval', 'roxo'), muz_rx=0.8, muz_ry=0.45, base='lima', mouth=False,
  extra_front=[Part('narina', U(circ(-14, -22, 2.8), circ(14, -22, 2.8)), 'roxo')])
F('Unicórnio', 'branco', 'horse', 'branco', 'rosa', rx=33, ry=38, muz='rosa', nose=('oval', 'rosaesc'), base='lilas', mouth=True, muz_rx=0.55, muz_ry=0.28, cheeks='rosa',
  mane=(U(*[rot(rect(0, 44, 8, 24, 3), a, (0, 0)) for a in (-20, -8, 8, 20)]), 'lilas'),
  extra_front=[Part('chifre', tri(0, 52, 12, 34, 0, 1.5), 'amarelo', 1, [LineString([(-4, 42), (4, 46)]), LineString([(-3, 50), (3, 53)])])])
F('Lhama', 'bege', 'tall', 'bege', 'rosa', rx=28, ry=38, muz='branco', nose=('tri', 'marromesc'), base='amarelo', mouth=True, muz_rx=0.6, muz_ry=0.28,
  extra_front=[Part('franja', U(*[circ(-12+i*8, 34, 7) for i in range(4)]), 'branco')])
F('Raposa Polar', 'branco', 'pointy', 'branco', 'rosa', rx=38, ry=31, muz=None, nose=('round', 'preto'), base='azulc', mouth=True, eyecol='preto')
F('Tigre Branco', 'branco', 'round', 'branco', 'rosa', rx=40, ry=35, muz='bege', nose=('tri', 'rosaesc'), whisk=True, base='turquesa',
  extra_front=[Part('listra', U(*[rot(rect(sx*24, 24-j*6, 12, 3.2, 1.2), sx*(-20+j*8), (sx*24, 24-j*6)) for sx in (-1, 1) for j in range(3)], rect(0, 30, 3.2, 12, 1.2)), 'azul')])
F('Ursinho Bege com Laço', 'bege', 'round', 'bege', 'pessego', muz='branco', nose=('oval', 'marromesc'), base='rosa', cheeks='rosa',
  extra_front=[Part('gravata borboleta', U(tri(-8, -50, 14, 12, 90, 1), tri(8, -50, 14, 12, -90, 1), circ(0, -50, 3.5)), 'vermelho')])

# ------------- corpo inteiro -------------
def body_fish(title, col, fin, base='azulc', stripes=None):
    body = ell(0, 0, 38, 24)
    tail = soft(Polygon([(-30, 0), (-60, 24), (-56, 0), (-60, -24)]), 3)
    parts = [Part('cauda', tail, fin), Part('nadadeira superior', soft(Polygon([(-14, 18), (4, 36), (18, 18)]), 3), fin),
             Part('corpo', body, col, 1, [arc_line(-4, 0, 22, 120, 240), arc_line(8, 0, 12, 140, 220), arc_line(-12, 0, 8, 140, 220)]),
             Part('nadadeira lateral', rot(ell(-6, -6, 10, 6), 25, (-6, -6)), fin)]
    if stripes:
        for i, x in enumerate((-8, 6)):
            parts.append(Part('listra', body.intersection(rect(x, 0, 6, 60)), stripes))
    parts += [Part('olho', circ(24, 6, 3.2), 'preto'), Part('olho (brilho)', circ(25, 7.2, 1.0), 'branco'),
              Part('bolha', U(circ(52, 24, 4), circ(60, 38, 3), circ(48, 40, 2.5)), 'azulc')]
    parts[2].marks.append(arc_line(33, -3, 5, 200, 330))
    return Motif(title, 'Animais', parts, base, 'Cores e vida marinha')

def f_whale():
    body = U(ell(0, 0, 46, 28), ell(-30, 8, 22, 14, 25))
    tail = soft(U(ell(-56, 26, 10, 18, -35), ell(-70, 20, 12, 8, 30)), 2)
    parts = [Part('cauda', U(rot(ell(-52, 22, 8, 18), -30, (-52, 22)), rot(ell(-66, 28, 9, 12), 40, (-66, 28))), 'azul'),
             Part('esguicho', U(circ(24, 42, 4), circ(30, 52, 3), circ(18, 54, 3), rect(24, 34, 3, 8, 1)), 'azulc'),
             Part('corpo', ell(0, 0, 46, 29), 'azul', 1, [arc_line(30, -3, 6, 200, 330)]),
             Part('barriga', ell(6, -13, 36, 11), 'branco'), Part('nadadeira', rot(ell(-4, -14, 11, 5), 20, (-4, -14)), 'marinho'),
             Part('olho', circ(28, 6, 3), 'preto'), Part('bochecha', circ(20, -4, 4.5), 'rosa')]
    return Motif('Baleia Azul', 'Animais', parts, 'azulc', 'Cores e vida marinha')

def f_octopus():
    from real import tapered
    arms_l = [[(-12, 6), (-30, 12), (-46, 8), (-56, 20)], [(-12, -2), (-32, -10), (-50, -18), (-60, -8)],
              [(-8, -8), (-20, -26), (-32, -38), (-44, -42)], [(-4, -10), (-8, -30), (-14, -44), (-24, -54)]]
    arms = []
    tips = []
    for pts in arms_l:
        arms.append(tapered(pts, 16, 10)); arms.append(tapered([(-x, y) for x, y in pts], 16, 10)); tips += [pts[-1], (-pts[-1][0], pts[-1][1])]
    head = ell(0, 26, 31, 32)
    body = soft(U(head, ell(0, 0, 20, 16), *arms), 2.5)
    parts = [Part('bolha', U(circ(-52, 58, 10), circ(-32, 64, 6), circ(36, 62, 8.5), circ(52, 56, 8), circ(-58, 40, 5)), 'azulc'),
             Part('polvo', body, 'lilas', 1, [arc_line(0, 20, 6.5, 200, 340)]),
             Part('bochecha', U(circ(-17, 18, 4.6), circ(17, 18, 4.6)), 'rosa'),
             Part('olho', U(circ(-9, 27, 3.1), circ(9, 27, 3.1)), 'preto'),
             Part('botão', U(*[circ(x, y, 5.6) for x, y in tips]), 'rosa')]
    return Motif('Polvo Lilás', 'Animais', parts, 'menta', 'Cores e vida marinha')

def f_turtle():
    parts = [Part('cabeça', circ(50, 8, 14), 'verde', 1, [arc_line(54, 2, 5, 200, 340)]),
             Part('pata', U(ell(-24, -24, 9, 13, 20), ell(24, -24, 9, 13, -20), ell(-30, 24, 9, 13, -30), ell(28, 26, 9, 13, 30)), 'verde'),
             Part('cauda', tri(-48, 2, 12, 16, 90, 1.5), 'verde'),
             Part('casco', ell(0, 4, 42, 32), 'verdees'),
             Part('casco (hexágono)', U(ngon(0, 4, 13, 6, 0, 1.5), ngon(-24, 4, 8, 6, 0, 1), ngon(24, 4, 8, 6, 0, 1), ngon(0, 25, 8, 6, 0, 1), ngon(0, -17, 8, 6, 0, 1)), 'lima'),
             Part('olho', circ(54, 12, 2.4), 'preto')]
    return Motif('Tartaruga', 'Animais', parts, 'azulc', 'Formas e padrões')

def f_snail():
    spir = U(*[])
    parts = [Part('corpo', U(rect(0, -28, 90, 16, 8), rot(ell(40, -8, 7, 22), 0, (40, -8)), thick(LineString([(44, 6), (50, 24)]), 3), thick(LineString([(38, 6), (34, 24)]), 3), circ(50, 26, 4), circ(34, 26, 4)), 'pessego'),
             Part('casco', circ(-8, 2, 34), 'laranja', 1, [curve([(-8, 2), (-4, 4), (-2, -2), (-10, -8), (-18, 0), (-16, 14), (-4, 20), (10, 12), (14, -4), (4, -18), (-14, -22)], 6)]),
             Part('olho', U(circ(50, 26, 1.6), circ(34, 26, 1.6)), 'preto')]
    return Motif('Caracol', 'Animais', parts, 'verde', 'Observação da natureza')

def f_butterfly(title, wc, wc2, spot, body='marromesc', base='azulc'):
    wl = U(ell(-30, 26, 30, 22, 25), )
    parts = [Part('asa superior', U(ell(-30, 22, 30, 24, 28), ell(30, 22, 30, 24, -28)), wc),
             Part('asa inferior', U(ell(-22, -22, 20, 18, -28), ell(22, -22, 20, 18, 28)), wc2),
             Part('bolinha da asa', U(circ(-34, 26, 8), circ(34, 26, 8)), spot),
             Part('bolinha pequena', U(circ(-24, -22, 5), circ(24, -22, 5)), spot),
             Part('corpo', ell(0, 0, 6, 34), body),
             Part('antena', U(thick(curve([(-2, 32), (-8, 48), (-18, 56)]), 2), thick(curve([(2, 32), (8, 48), (18, 56)]), 2)), body),
             Part('olho', U(circ(-2, 24, 1.3), circ(2, 24, 1.3)), 'branco')]
    return Motif(title, 'Animais', parts, base, 'Simetria')

def f_bee():
    body = ell(0, -4, 36, 26)
    parts = [Part('asa', U(ell(-14, 34, 14, 20, 15), ell(14, 34, 14, 20, -15)), 'azulc'),
             Part('corpo', body, 'amarelo', 1),
             Part('listra', U(body.intersection(rect(-10, -4, 9, 60)), body.intersection(rect(10, -4, 9, 60))), 'preto'),
             Part('ferrão', tri(-40, -4, 10, 12, 90, 1), 'preto'),
             Part('cabeça', circ(34, 0, 16), 'amarelo'),
             Part('olho', circ(38, 4, 2.4), 'preto'),
             Part('bochecha', circ(32, -6, 3.5), 'rosa'),
             Part('antena', U(thick(curve([(30, 14), (30, 28), (38, 34)]), 1.6), thick(curve([(38, 14), (46, 26), (52, 28)]), 1.6)), 'preto'),
             Part('flor', U(*[circ(-40+14*math.cos(math.radians(a)), -48+14*math.sin(math.radians(a)), 7) for a in range(0, 360, 72)]), 'rosa'),
             Part('miolo', circ(-40, -48, 6), 'amarelo')]
    return Motif('Abelhinha', 'Animais', parts, 'menta', 'Contagem e listras')

def f_ladybug():
    parts = [Part('cabeça', ell(0, 40, 17, 11), 'preto'),
             Part('corpo', circ(0, 0, 42), 'vermelho', 1, [LineString([(0, 38), (0, -40)])]),
             Part('pinta', U(circ(-20, 14, 6.5), circ(20, 14, 6.5), circ(-22, -14, 6), circ(22, -14, 6), circ(-8, -28, 4.5), circ(8, -28, 4.5)), 'preto'),
             Part('olho', U(circ(-6, 42, 2.2), circ(6, 42, 2.2)), 'branco'),
             Part('antena', U(thick(curve([(-5, 48), (-12, 58), (-20, 60)]), 1.8), thick(curve([(5, 48), (12, 58), (20, 60)]), 1.8)), 'preto')]
    return Motif('Joaninha', 'Animais', parts, 'lima', 'Contagem de pintas')

def f_caterpillar():
    parts = []
    cols = ['verde', 'lima', 'verde', 'lima', 'verde']
    for i in range(5):
        parts.append(Part('gomo', circ(-52+i*22, -6+(6 if i % 2 else 0), 14), cols[i]))
    parts += [Part('cabeça', circ(56, 0, 17), 'amarelo'), Part('olho', U(circ(60, 6, 2.6), circ(50, 6, 2.6)), 'preto'),
              Part('antena', U(thick(curve([(50, 17), (46, 30), (40, 34)]), 1.8), thick(curve([(60, 17), (64, 30), (70, 32)]), 1.8)), 'verdees'),
              Part('bochecha', U(circ(64, -2, 3.4), circ(48, -2, 3.4)), 'rosa'),
              Part('folha', soft(U(ell(0, -34, 46, 9)), 3), 'verdees', 1, [LineString([(-40, -34), (40, -34)])])]
    parts[-1].geom = rot(parts[-1].geom, -6, (0, -34))
    parts[-2].marks = []
    parts[6].marks = [arc_line(56, -4, 7, 200, 340)]
    return Motif('Lagartinha', 'Animais', parts, 'bege', 'Contagem e padrões')

def f_crab():
    parts = [Part('perna', U(*[thick(curve([(sx*30, -10-i*6), (sx*48, -14-i*10), (sx*56, -30-i*8)]), 4) for sx in (-1, 1) for i in range(3)]), 'vermelho'),
             Part('braço', U(thick(LineString([(-26, 10), (-44, 30)]), 5), thick(LineString([(26, 10), (44, 30)]), 5)), 'vermelho'),
             Part('pinça', U(*[soft(U(circ(sx*50, 40, 14), ), 1) .difference(tri(sx*50, 52, 12, 16, 180 if False else 0, 0.5) ) for sx in (-1, 1)]), 'vermelho'),
             Part('corpo', ell(0, -4, 36, 26), 'vermelho', 1, [arc_line(0, -10, 14, 200, 340)]),
             Part('olho (haste)', U(thick(LineString([(-12, 18), (-14, 30)]), 3), thick(LineString([(12, 18), (14, 30)]), 3)), 'vermelho'),
             Part('olho', U(circ(-14, 32, 5.5), circ(14, 32, 5.5)), 'branco'), Part('pupila', U(circ(-14, 32, 2.4), circ(14, 32, 2.4)), 'preto'),
             Part('bochecha', U(circ(-22, -6, 4), circ(22, -6, 4)), 'rosa')]
    return Motif('Caranguejo', 'Animais', parts, 'bege', 'Simetria')

def f_starfish():
    parts = [Part('estrela-do-mar', star(0, 0, 58, 22, 5, 90, 6), 'laranja'),
             Part('pinta', U(*[circ(math.cos(math.radians(90+72*i))*r, math.sin(math.radians(90+72*i))*r, 2.6) for i in range(5) for r in (18, 32, 44)]), 'amarelo'),
             Part('olho', U(circ(-6, 6, 2.4), circ(6, 6, 2.4)), 'preto'), Part('bochecha', U(circ(-12, -1, 3.4), circ(12, -1, 3.4)), 'rosa')]
    parts[0].marks = []
    return Motif('Estrela-do-mar', 'Animais', parts, 'azulc', 'Contagem de 5')

def f_jelly():
    dome = circ(0, 14, 36).intersection(box(-40, 8, 40, 60))
    dome = U(dome, rect(0, 14, 72, 12, 5))
    parts = [Part('tentáculo', U(*[thick(curve([(x, 10), (x+5, -6), (x-5, -22), (x+4, -42)]), 4.5) for x in (-26, -13, 0, 13, 26)]), 'lilas'),
             Part('cabeça', dome, 'rosa', 1, [arc_line(0, 14, 12, 220, 320)]),
             Part('olho', U(circ(-12, 24, 2.6), circ(12, 24, 2.6)), 'preto'), Part('brilho', ell(-18, 42, 8, 4, 30), 'branco'),
             Part('bochecha', U(circ(-20, 16, 3.5), circ(20, 16, 3.5)), 'rosaesc')]
    return Motif('Água-viva', 'Animais', parts, 'azul', 'Vida marinha')

def f_dolphin():
    body = U(rot(ell(0, 0, 50, 20), 18, (0, 0)), ell(46, 26, 14, 7, 10))
    parts = [Part('cauda', U(rot(ell(-52, -24, 5, 14), 55, (-52, -24)), rot(ell(-66, -12, 14, 5), 20, (-66, -12))), 'azul'),
             Part('barbatana', tri(0, 24, 18, 24, 15, 2), 'azul'),
             Part('corpo', body, 'azul', 1, [arc_line(50, 24, 6, 200, 320)]),
             Part('barriga', rot(ell(2, -8, 40, 8), 18, (2, -8)).intersection(body.buffer(-1)), 'azulc'),
             Part('nadadeira', rot(ell(-4, -12, 12, 5), -30, (-4, -12)), 'azul'),
             Part('olho', circ(36, 22, 2.6), 'preto'), Part('bolha', U(circ(60, 46, 4), circ(52, 56, 3)), 'azulc')]
    return Motif('Golfinho', 'Animais', parts, 'azulc', 'Vida marinha')

def f_shark():
    body = U(ell(0, 0, 54, 22), tri(52, -4, 36, 22, 90, 3).intersection(box(0, -40, 80, 40)))
    body = ell(0, 0, 52, 22)
    parts = [Part('cauda', soft(Polygon([(-44, 0), (-72, 28), (-66, 0), (-72, -26)]), 3), 'cinza'),
             Part('barbatana', soft(Polygon([(-10, 18), (6, 46), (20, 16)]), 3), 'cinza'),
             Part('corpo', body, 'cinza', 1, [arc_line(32, -2, 8, 200, 330), LineString([(14, 10), (16, -2)]), LineString([(20, 10), (22, -2)]), LineString([(26, 10), (28, -2)])]),
             Part('barriga', ell(2, -12, 44, 9).intersection(body.buffer(-0.5)), 'branco'),
             Part('nadadeira', tri(-2, -26, 20, 20, 160, 2), 'cinza'),
             Part('olho', circ(36, 8, 2.6), 'preto'), Part('dente', U(*[tri(30+i*6, -6, 4, 5, 180, 0.3) for i in range(0)]), 'branco')]
    return Motif('Tubarão', 'Animais', parts, 'azulc', 'Vida marinha')

def f_duck():
    parts = [Part('cauda', tri(-40, 6, 16, 22, 80, 2), 'amarelo'),
             Part('corpo', U(ell(-6, -8, 40, 28), ), 'amarelo'),
             Part('cabeça', circ(26, 30, 18), 'amarelo'),
             Part('asa', rot(ell(-12, -6, 20, 12), 10, (-12, -6)), 'mostarda'),
             Part('bico', U(ell(46, 28, 12, 6)), 'laranja'),
             Part('olho', circ(30, 36, 2.6), 'preto'), Part('bochecha', circ(24, 26, 3.5), 'rosa'),
             Part('pé', U(tri(-6, -42, 18, 8, 0, 1), tri(14, -42, 18, 8, 0, 1)), 'laranja')]
    return Motif('Patinho', 'Animais', parts, 'azulc', 'Sons dos animais')

def f_chicken():
    parts = [Part('cauda', U(*[rot(ell(-36, 14+i*0, 6, 20), 40-i*16, (-36, 14)) for i in range(4)]), 'marrom'),
             Part('perna', U(rect(-6, -48, 4, 18, 1), rect(10, -48, 4, 18, 1)), 'laranja'),
             Part('corpo', U(ell(0, -8, 38, 32)), 'branco'),
             Part('asa', rot(ell(-8, -8, 18, 12), 15, (-8, -8)), 'bege', 1, [arc_line(-8, -8, 9, 200, 340)]),
             Part('crista', U(circ(22, 52, 6), circ(30, 54, 6), circ(37, 50, 5)), 'vermelho'),
             Part('cabeça', circ(30, 38, 17), 'branco'),
             Part('bico', tri(50, 36, 12, 12, -90, 1), 'laranja'), Part('barbela', ell(42, 24, 4, 7), 'vermelho'),
             Part('olho', circ(34, 42, 2.6), 'preto')]
    return Motif('Galinha', 'Animais', parts, 'amarelo', 'Sons dos animais')

def f_bird(title, col, wing, belly, base='azulc'):
    parts = [Part('cauda', U(rot(ell(-46, -6, 18, 5), 12, (-46, -6)), rot(ell(-46, -12, 18, 5), -2, (-46, -12))), wing),
             Part('corpo', U(ell(0, 0, 40, 32)), col),
             Part('barriga', ell(6, -10, 28, 18), belly),
             Part('asa', rot(ell(-10, 4, 20, 13), -20, (-10, 4)), wing),
             Part('bico', tri(46, 8, 12, 14, -90, 1), 'laranja'),
             Part('olho', circ(24, 14, 3), 'preto'), Part('pé', U(thick(LineString([(0, -30), (0, -46)]), 2.5), thick(LineString([(12, -28), (12, -46)]), 2.5)), 'laranja'),
             Part('bochecha', circ(28, 4, 4), 'rosa')]
    return Motif(title, 'Animais', parts, base, 'Sons dos animais')

def f_flamingo():
    neck = thick(curve([(10, 0), (22, 26), (4, 44), (-6, 62)]), 7)
    parts = [Part('perna', U(thick(LineString([(0, -28), (-2, -66)]), 2.6), thick(LineString([(14, -26), (22, -62)]), 2.6)), 'rosaesc'),
             Part('corpo', U(ell(-4, -10, 36, 24), tri(-40, -6, 16, 24, 90, 2)), 'rosa'),
             Part('asa', rot(ell(-6, -10, 20, 12), 12, (-6, -10)), 'rosaesc'),
             Part('pescoço', neck, 'rosa'),
             Part('cabeça', circ(-6, 64, 8), 'rosa'),
             Part('bico', U(rot(ell(-18, 62, 9, 3.2), 20, (-18, 62))), 'preto'),
             Part('olho', circ(-4, 66, 1.6), 'preto')]
    return Motif('Flamingo', 'Animais', parts, 'azulc', 'Equilíbrio e cores')

def f_parrot():
    parts = [Part('cauda', U(rot(ell(-4, -52, 7, 26), 6, (-4, -52)), rot(ell(10, -50, 6, 24), -8, (10, -50))), 'azul'),
             Part('corpo', ell(0, -4, 28, 44), 'vermelho'),
             Part('asa', rot(ell(-12, -8, 12, 30), -6, (-12, -8)), 'azul'),
             Part('asa (ponta)', rot(ell(-12, -30, 10, 10), -6, (-12, -30)), 'amarelo'),
             Part('cabeça', circ(8, 42, 18), 'vermelho'),
             Part('rosto', circ(14, 40, 11), 'branco'),
             Part('bico', U(ell(24, 38, 11, 9), tri(32, 32, 10, 12, 180, 1)), 'preto'),
             Part('olho', circ(14, 44, 2.6), 'preto'),
             Part('crista', U(*[rot(ell(0, 60, 3.5, 9), a, (0, 44)) for a in (-30, -10, 10)]), 'amarelo')]
    parts[6].geom = U(ell(24, 36, 10, 8))
    return Motif('Papagaio', 'Animais', parts, 'lima', 'Cores primárias')

def f_swan():
    neck = thick(curve([(14, 0), (30, 20), (22, 42), (8, 52), (8, 62)]), 8)
    parts = [Part('corpo', U(ell(-4, -12, 44, 24), tri(-46, -2, 18, 24, 80, 2)), 'branco'),
             Part('asa', rot(ell(-8, -10, 24, 14), 10, (-8, -10)), 'cinza'),
             Part('pescoço', neck, 'branco'),
             Part('cabeça', circ(10, 66, 8), 'branco'),
             Part('bico', tri(21, 64, 8, 12, -90, 1), 'laranja'), Part('olho', circ(11, 68, 1.7), 'preto'),
             Part('lago', ell(0, -42, 62, 10), 'azulc')]
    return Motif('Cisne', 'Animais', parts, 'azul', 'Sons e cores')

def f_snake():
    body = thick(curve([(-56, -30), (-38, -50), (-14, -32), (6, -6), (26, 20), (48, 30), (60, 8)], 14), 12)
    parts = [Part('corpo', body, 'verde'),
             Part('listra', U(*[circ(-38+i*17, y, 3) for i, y in enumerate((-48, -34, -14, 6, 30, 30, 12))]), 'amarelo'),
             Part('cabeça', ell(62, 10, 15, 12, 20), 'verde'),
             Part('língua', U(thick(LineString([(74, 8), (88, 6)]), 2), thick(LineString([(88, 6), (94, 10)]), 2), thick(LineString([(88, 6), (94, 2)]), 2)), 'vermelho'),
             Part('olho', circ(64, 16, 2.4), 'preto')]
    return Motif('Cobrinha', 'Animais', parts, 'bege', 'Formas curvas')

def f_dino_brachio():
    parts = [Part('cauda', rot(ell(-50, -8, 26, 7), 8, (-50, -8)), 'verde'),
             Part('pescoço', thick(curve([(14, 4), (28, 24), (34, 48), (40, 60)]), 14), 'verde'),
             Part('perna', U(rect(-22, -36, 14, 24, 5), rect(18, -36, 14, 24, 5)), 'verdees'),
             Part('corpo', ell(-4, -4, 42, 24), 'verde'),
             Part('cabeça', ell(46, 64, 12, 8, -10), 'verde'),
             Part('olho', circ(50, 67, 2.2), 'preto'), Part('mancha', U(circ(-22, 0, 5), circ(-6, 10, 5), circ(12, -2, 4.5), circ(-4, -10, 3.5)), 'lima')]
    return Motif('Dinossauro Pescoção', 'Animais', parts, 'amarelo', 'Imaginação')

def f_dino_stego():
    plates = U(*[rot(Polygon([(-7, 0), (0, 15), (7, 0)]), (i-3)*10, (0, 0)).buffer(0) and affinity.translate(rot(soft(Polygon([(-7, 0), (0, 16), (7, 0)]), 1.5), (i-3)*14, (0, 0)), -42+i*16, 14+ (3-abs(i-3))*3) for i in range(7)])
    parts = [Part('placa', plates, 'laranja'),
             Part('cauda', rot(ell(-52, -8, 24, 7), 10, (-52, -8)), 'verde'),
             Part('perna', U(rect(-26, -30, 12, 22, 5), rect(20, -30, 12, 22, 5)), 'verdees'),
             Part('corpo', ell(-4, -2, 48, 22), 'verde'),
             Part('cabeça', ell(50, -6, 14, 9, -15), 'verde'),
             Part('olho', circ(54, -3, 2.2), 'preto'), Part('pinta', U(circ(-24, 0, 5), circ(-4, 6, 4), circ(18, -2, 4.5)), 'lima')]
    return Motif('Estegossauro', 'Animais', parts, 'lima', 'Imaginação')

def f_croc():
    body = U(ell(-10, -6, 54, 16), rot(ell(-58, -10, 20, 5), 10, (-58, -10)))
    parts = [Part('cauda', rot(ell(-64, -8, 24, 6), 5, (-64, -8)), 'verde'),
             Part('perna', U(ell(-26, -26, 9, 12, 15), ell(16, -26, 9, 12, -15)), 'verdees'),
             Part('corpo', ell(-12, -4, 50, 18), 'verde'),
             Part('focinho', ell(52, 2, 28, 11), 'verde', 1, [arc_line(44, -2, 14, 270, 360)]),
             Part('barriga', ell(-12, -14, 44, 6), 'lima'),
             Part('olho', U(circ(36, 14, 6), ), 'verde'), Part('olho (branco)', circ(36, 15, 3.6), 'branco'), Part('pupila', circ(37, 15, 1.8), 'preto'),
             Part('dente', U(*[tri(32+i*9, -7, 5, 7, 180, 0.4) for i in range(5)]), 'branco'),
             Part('espinho', U(*[tri(-40+i*14, 15, 8, 8, 0, 0.8) for i in range(6)]), 'verdees')]
    return Motif('Jacaré', 'Animais', parts, 'azulc', 'Imaginação')

def f_giraffe_full():
    parts = [Part('cauda', thick(curve([(-34, -6), (-44, -18), (-46, -34)]), 3), 'marrom'),
             Part('perna', U(rect(-24, -38, 8, 36, 3), rect(-10, -38, 8, 36, 3), rect(14, -38, 8, 36, 3), rect(28, -38, 8, 36, 3)), 'mostarda'),
             Part('corpo', ell(0, 0, 40, 22), 'mostarda'),
             Part('pescoço', rot(rect(30, 28, 14, 56, 5), -8, (30, 28)), 'mostarda'),
             Part('cabeça', U(rot(ell(40, 62, 16, 9), 10, (40, 62))), 'mostarda'),
             Part('ossicone', U(rect(34, 74, 3, 8, 1), rect(42, 74, 3, 8, 1), circ(35.5, 83, 3), circ(43.5, 83, 3)), 'marrom'),
             Part('mancha', U(blob(-18, 4, 8, 7, .2), blob(8, -4, 7, 6, .2), blob(20, 8, 6, 5, .2), blob(31, 34, 4.5, 4, .2), blob(28, 52, 4, 3.5, .2), blob(-26, -26, 3.5, 5, .2), blob(20, -24, 3.5, 5, .2)), 'marrom'),
             Part('olho', circ(42, 65, 2), 'preto')]
    return Motif('Girafa Alta', 'Animais', parts, 'menta', 'Altura e comparação')

def f_dragon():
    wing = soft(Polygon([(0, 0), (-14, 36), (-30, 26), (-38, 40), (-52, 20), (-30, 0)]), 2)
    parts = [Part('asa', mirror(affinity.translate(wing, 22, 6)) if False else affinity.translate(wing, 6, 8), 'roxo'),
             Part('cauda', thick(curve([(-14, -20), (-40, -36), (-58, -26), (-70, -40)]), 12), 'verde'),
             Part('espinho', U(*[tri(-8+i*12, 36-i*0, 8, 10, 0, 0.8) for i in range(0)]), 'laranja'),
             Part('corpo', ell(0, -6, 30, 36), 'verde'),
             Part('barriga', ell(6, -10, 18, 26), 'lima'),
             Part('cabeça', ell(30, 34, 22, 17, 10), 'verde'),
             Part('focinho', ell(46, 30, 10, 8), 'lima'),
             Part('olho', circ(32, 40, 3), 'preto'),
             Part('chifre', U(tri(20, 54, 8, 14, -10, 1), tri(34, 54, 8, 14, 10, 1)), 'amarelo'),
             Part('chama', U(blob(70, 22, 10, 6, .2), blob(80, 22, 7, 4, .2)), 'laranja'),
             Part('pé', U(ell(-12, -44, 12, 6), ell(14, -44, 12, 6)), 'verdees')]
    return Motif('Dragãozinho', 'Animais', parts, 'lilas', 'Imaginação')

def f_spider():
    legs = []
    for sx in (-1, 1):
        for i, (a, b) in enumerate([(30, 40), (12, 26), (-6, 12), (-24, 0)]):
            legs.append(thick(curve([(sx*12, a*0.3), (sx*40, a+10), (sx*54, b-30)]), 3.5))
    parts = [Part('perna', U(*legs), 'preto'), Part('abdômen', ell(0, -14, 24, 26), 'preto'),
             Part('cabeça', circ(0, 20, 16), 'cinzaesc'), Part('olho', U(circ(-6, 22, 4.4), circ(6, 22, 4.4)), 'branco'),
             Part('pupila', U(circ(-6, 22, 1.8), circ(6, 22, 1.8)), 'preto'), Part('mancha', ell(0, -12, 7, 12), 'vermelho'),
             Part('fio', thick(LineString([(0, 36), (0, 62)]), 1.2), 'cinza')]
    return Motif('Aranha', 'Animais', parts, 'lilas', 'Contagem de 8 pernas')

def f_ant():
    parts = [Part('perna', U(*[thick(curve([(x, 0), (x+dx, -22), (x+dx*1.4, -34)]), 2.8) for x, dx in [(-30, -10), (-4, 0), (24, 12)]]+[thick(curve([(x, 0), (x+dx, 20), (x+dx*1.4, 30)]), 2.8) for x, dx in [(-30, -10), (-4, 0), (24, 12)]]), 'preto'),
             Part('abdômen', ell(-40, 0, 24, 17), 'marromesc'), Part('tórax', ell(-4, 0, 14, 11), 'marromesc'),
             Part('cabeça', circ(34, 2, 18), 'marromesc'), Part('olho', circ(40, 8, 2.8), 'branco'),
             Part('antena', U(thick(curve([(34, 18), (40, 34), (52, 40)]), 2), thick(curve([(26, 18), (24, 34), (14, 44)]), 2)), 'marromesc'),
             Part('folha', rot(ell(0, 40, 26, 10), 15, (0, 40)), 'verde')]
    return Motif('Formiguinha', 'Animais', parts, 'bege', 'Contagem de 6 pernas')

def f_dragonfly():
    parts = [Part('asa', U(ell(-26, 14, 26, 8, 12), ell(26, 14, 26, 8, -12), ell(-24, 0, 24, 7, -6), ell(24, 0, 24, 7, 6)), 'azulc'),
             Part('corpo', U(ell(0, -20, 6, 52), circ(0, 36, 11)), 'turquesa'),
             Part('olho', U(circ(-5, 38, 4), circ(5, 38, 4)), 'preto'),
             Part('listra', U(*[rect(0, -8-i*14, 11, 3, 1) for i in range(3)]), 'azul')]
    return Motif('Libélula', 'Animais', parts, 'lima', 'Simetria')

def f_bat():
    wing = soft(Polygon([(10, 0), (30, 22), (52, 16), (46, 2), (58, -8), (40, -12), (30, -26), (14, -12)]), 2)
    parts = [Part('asa', U(wing, mirror(wing)), 'roxo'), Part('orelha', U(tri(-9, 28, 9, 14, 0, 1), tri(9, 28, 9, 14, 0, 1)), 'cinzaesc'),
             Part('corpo', ell(0, 0, 14, 22), 'cinzaesc'), Part('cabeça', circ(0, 18, 12), 'cinzaesc'),
             Part('olho', U(circ(-4.5, 20, 2.2), circ(4.5, 20, 2.2)), 'branco'), Part('presa', U(tri(-3, 11, 2.6, 4, 180, 0.3), tri(3, 11, 2.6, 4, 180, 0.3)), 'branco')]
    return Motif('Morcego', 'Animais', parts, 'azul', 'Imaginação')

def f_hedgehog_body():
    pass

def f_seahorse():
    body = thick(curve([(6, 52), (-4, 36), (-2, 14), (6, -6), (4, -30), (-14, -40), (-26, -30), (-20, -20)]), 14)
    parts = [Part('corpo', body, 'laranja'), Part('cabeça', U(circ(8, 54, 14), rot(ell(26, 54, 14, 5), -10, (26, 54))), 'laranja'),
             Part('barbatana', rot(ell(-12, 14, 7, 12), 20, (-12, 14)), 'amarelo'), Part('olho', circ(8, 58, 2.4), 'preto'),
             Part('coroa', U(*[tri(-4+i*7, 70, 6, 9, 0, 0.5) for i in range(3)]), 'amarelo'),
             Part('listra', U(*[rot(rect(6, -14+i*14, 14, 2.4, 1), 10, (6, -14+i*14)) for i in range(0, 3)]), 'mostarda')]
    return Motif('Cavalo-marinho', 'Animais', parts, 'azulc', 'Vida marinha')

def f_fox_body():
    pass

def f_camel():
    parts = [Part('perna', U(rect(-26, -40, 8, 34, 3), rect(-12, -40, 8, 34, 3), rect(16, -40, 8, 34, 3), rect(30, -40, 8, 34, 3)), 'bege'),
             Part('corpo', U(ell(0, 0, 42, 20), circ(-14, 20, 14), circ(12, 20, 14)), 'mostarda'),
             Part('pescoço', rot(rect(40, 24, 12, 42, 5), -18, (40, 24)), 'mostarda'),
             Part('cabeça', rot(ell(54, 48, 15, 8), 8, (54, 48)), 'mostarda'), Part('olho', circ(56, 51, 1.8), 'preto'),
             Part('orelha', circ(46, 56, 3), 'marrom'), Part('cauda', thick(LineString([(-42, 4), (-50, -12)]), 3), 'marrom'),
             Part('manta', rect(0, 4, 36, 8, 2), 'vermelho')]
    return Motif('Camelo', 'Animais', parts, 'amarelo', 'Contagem de corcovas')

def f_kangaroo():
    parts = [Part('cauda', rot(ell(-40, -34, 28, 6), 25, (-40, -34)), 'marrom'),
             Part('perna', U(rot(ell(-4, -34, 10, 18), -10, (-4, -34)), ell(14, -52, 18, 6)), 'marrom'),
             Part('corpo', rot(ell(2, 0, 24, 40), -8, (2, 0)), 'marrom'),
             Part('bolsa', ell(4, -6, 14, 10), 'bege'),
             Part('cabeça', ell(18, 46, 13, 15), 'marrom'), Part('focinho', ell(26, 40, 9, 7), 'bege'),
             Part('orelha', U(rot(ell(12, 66, 4, 14), 10, (12, 66)), rot(ell(24, 64, 4, 14), -14, (24, 64))), 'marrom'),
             Part('braço', rot(ell(22, 14, 5, 11), -30, (22, 14)), 'marrom'), Part('olho', circ(22, 50, 1.8), 'preto'), Part('nariz', circ(32, 42, 2), 'preto'),
             Part('filhote', circ(6, 0, 6), 'pessego')]
    return Motif('Canguru', 'Animais', parts, 'laranja', 'Imaginação')

def f_rooster_unused(): pass

def f_cow_full():
    pass

def f_peacock():
    feathers = U(*[rot(ell(0, 40, 9, 24), a, (0, -8)) for a in range(-70, 71, 20)])
    parts = [Part('leque', feathers, 'turquesa'), Part('olho da pena', U(*[rot(circ(0, 52, 5), a, (0, -8)) for a in range(-70, 71, 20)]), 'verdees'),
             Part('centro da pena', U(*[rot(circ(0, 52, 2.2), a, (0, -8)) for a in range(-70, 71, 20)]), 'amarelo'),
             Part('corpo', ell(0, -22, 18, 28), 'azul'), Part('cabeça', circ(0, 8, 9), 'azul'),
             Part('bico', tri(0, 2, 5, 6, 180, 0.5), 'amarelo'), Part('olho', U(circ(-3, 10, 1.4), circ(3, 10, 1.4)), 'preto'),
             Part('coroa', U(*[circ(-4+i*4, 21, 1.8) for i in range(3)]), 'azulc'), Part('perna', U(rect(-5, -52, 2.4, 12, 1), rect(5, -52, 2.4, 12, 1)), 'laranja')]
    return Motif('Pavão', 'Animais', parts, 'rosa', 'Cores e padrões')

BODIES = [lambda: body_fish('Peixinho Laranja', 'laranja', 'amarelo', 'azulc'),
          lambda: body_fish('Peixe Azul Listrado', 'azul', 'azulc', 'menta', 'branco'),
          lambda: body_fish('Peixe Rosa', 'rosa', 'rosaesc', 'lilas'),
          lambda: body_fish('Peixe Amarelo', 'amarelo', 'laranja', 'turquesa', 'mostarda'),
          f_whale, f_octopus, f_turtle, f_snail,
          lambda: f_butterfly('Borboleta Rosa', 'rosa', 'lilas', 'amarelo'),
          lambda: f_butterfly('Borboleta Azul', 'azulc', 'azul', 'branco', base='amarelo'),
          lambda: f_butterfly('Borboleta Laranja', 'laranja', 'amarelo', 'preto', 'marromesc', 'menta'),
          f_bee, f_ladybug, f_caterpillar, f_crab, f_starfish, f_jelly, f_dolphin, f_shark, f_duck, f_chicken,
          lambda: f_bird('Passarinho Azul', 'azul', 'marinho', 'branco', 'amarelo'),
          lambda: f_bird('Passarinho Amarelo', 'amarelo', 'laranja', 'bege', 'azulc'),
          lambda: f_bird('Passarinho Vermelho', 'vermelho', 'marromesc', 'pessego', 'menta'),
          f_flamingo, f_parrot, f_swan, f_snake, f_dino_brachio, f_dino_stego, f_croc, f_giraffe_full, f_dragon,
          f_spider, f_ant, f_dragonfly, f_bat, f_seahorse, f_camel, f_kangaroo, f_peacock]

def all_animals():
    out = [f() for f in FACES]
    out += [f() for f in BODIES]
    return out
