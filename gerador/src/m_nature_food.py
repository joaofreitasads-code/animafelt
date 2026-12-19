"""Natureza e alimentos."""
from core import *
P = Part

def face_marks(x, y, w=5):
    return [arc_line(x-w*0.5, y, w*0.5, 180, 360), arc_line(x+w*0.5, y, w*0.5, 180, 360)]

def kawaii(x, y, s=1.0, cheeks=True):
    ps = [P('olho', U(circ(x-8*s, y, 2.2*s), circ(x+8*s, y, 2.2*s)), 'preto')]
    if cheeks: ps.append(P('bochecha', U(circ(x-15*s, y-5*s, 3.6*s), circ(x+15*s, y-5*s, 3.6*s)), 'rosa'))
    return ps

def M(title, cat, parts, base='azulc', skill='', extras=None, kind='geral'):
    return Motif(title, cat, parts, base, skill, extras, kind)

# ---------------- NATUREZA ----------------
def sol():
    rays = U(*[rot(tri(0, 52, 14, 20, 0, 1.5), a, (0, 0)) for a in range(0, 360, 30)])
    return M('Sol Sorridente', 'Natureza', [P('raios', rays, 'laranja'), P('sol', circ(0, 0, 40), 'amarelo', 1, face_marks(0, -12, 12))]+kawaii(0, 6, 1.4), 'azulc', 'Observação do clima')

def lua():
    return M('Lua e Estrelas', 'Natureza', [P('lua', crescent(-6, 0, 50, 0.6, 20), 'amarelo', 1, [arc_line(-32, 0, 5, 200, 340)]), P('estrela', U(star(40, 36, 13, 5.5), star(46, -26, 9, 3.8)), 'mostarda'),
                                           P('olho', circ(-26, 6, 2), 'preto'), P('bochecha', circ(-30, -8, 4), 'rosa')], 'marinho', 'Noite e dia')

def nuvem(title='Nuvem Fofa', col='branco', base='azulc', rain=False):
    cl = U(blob(0, 0, 50, 22, 0), circ(-20, 14, 22), circ(10, 20, 27), circ(34, 8, 18), rect(0, -8, 94, 18, 9))
    ps = []
    if rain:
        ps.append(P('gota', U(*[soft(U(circ(x, y-1.5, 4.2), tri(x, y+3, 8, 9, 0, .5)), .5) for x, y in [(-32, -34), (-14, -44), (6, -34), (24, -46), (40, -34)]]), 'azul'))
    ps += [P('nuvem', cl, col, 1, face_marks(0, -3, 12))] + kawaii(0, 10, 1.3)
    return M(title, 'Natureza', ps, base if not rain else 'cinza', 'Clima e tempo')

def arcoiris():
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azul', 'roxo']
    ps = []
    for i, c in enumerate(cols):
        R = 62-i*7.5
        ps.append(P(f'faixa {PALETTE[c][1]}', circ(0, -20, R).intersection(box(-70, -20, 70, 70)).difference(circ(0, -20, R-7.5)), c))
    ps.append(P('nuvem', U(U(circ(-62, -22, 11), circ(-48, -20, 9), circ(-72, -20, 8), rect(-60, -26, 36, 10, 5)), U(circ(62, -22, 11), circ(48, -20, 9), circ(72, -20, 8), rect(60, -26, 36, 10, 5))), 'branco'))
    return M('Arco-íris', 'Natureza', ps, 'azulc', 'Cores e ordem')

def arvore(title, crown_col, trunk='marrom', fruit=None, base='azulc', n=3):
    crown = U(circ(0, 24, 30), circ(-26, 6, 22), circ(26, 6, 22), circ(0, 40, 22))
    ps = [P('tronco', soft(Polygon([(-8, -58), (8, -58), (6, 0), (14, 14), (4, 14), (0, 8), (-4, 14), (-14, 14), (-6, 0)]), 1.5), trunk), P('copa', crown, crown_col)]
    if fruit:
        pts = [(-20, 16), (14, 26), (-4, 44), (28, 6), (-30, 4)][:n+2]
        ps.append(P('fruto', U(*[circ(x, y, 6) for x, y in pts]), fruit))
    return M(title, 'Natureza', ps, base, 'Observação da natureza')

def pinheiro():
    ps = [P('tronco', rect(0, -52, 14, 18, 1), 'marrom'), P('copa (baixo)', tri(0, -22, 80, 46, 0, 2), 'verdees'), P('copa (meio)', tri(0, 10, 64, 40, 0, 2), 'verde'), P('copa (cima)', tri(0, 38, 46, 36, 0, 2), 'lima'),
          P('estrela', star(0, 62, 8, 3.4), 'amarelo')]
    return M('Pinheiro', 'Natureza', ps, 'azulc', 'Formas: triângulos')

def palmeira():
    leaves = U(*[rot(ell(0, 22, 9, 34), a, (0, 0)) for a in (-80, -45, -10, 25, 60, 95)])
    ps = [P('tronco', thick(curve([(-4, -64), (8, -30), (-2, 0), (4, 28)]), 14), 'marrom'), P('folha', affinity.translate(leaves, 4, 26), 'verde'), P('coco', U(circ(0, 24, 7), circ(12, 22, 6.5)), 'marromesc'),
          P('ilha', ell(0, -66, 54, 10), 'bege')]
    return M('Palmeira', 'Natureza', ps, 'azulc', 'Observação da natureza')

def flor(title, pet_col, mid_col, n=8, pet='round', base='menta', stem=True, leaf=True, rr=26):
    ps = []
    if stem:
        ps.append(P('caule', thick(curve([(0, -10), (4, -34), (0, -64)]), 6), 'verdees'))
        if leaf: ps.append(P('folha', U(rot(ell(20, -40, 14, 6), 30, (20, -40)), rot(ell(-18, -50, 14, 6), -30, (-18, -50))), 'verde'))
    cy = 18 if stem else 0
    shape = {'round': lambda a: ell(rr*math.cos(math.radians(a)), rr*math.sin(math.radians(a)), 16, 9.5, a), 'pointy': lambda a: ell(rr*math.cos(math.radians(a)), rr*math.sin(math.radians(a)), 20, 6, a),
             'circle': lambda a: circ(rr*0.95*math.cos(math.radians(a)), rr*0.95*math.sin(math.radians(a)), 13)}[pet]
    ps.append(P('pétala', affinity.translate(U(*[shape(a+90) for a in range(0, 360, 360//n)]), 0, cy), pet_col))
    ps.append(P('miolo', circ(0, cy, 14 if pet != 'pointy' else 13), mid_col))
    return M(title, 'Natureza', ps, base, 'Observação da natureza')

def girassol():
    petals = U(*[rot(ell(0, 40, 8, 17), a, (0, 0)) for a in range(0, 360, 20)])
    ps = [P('pétala', petals, 'amarelo'), P('miolo', circ(0, 0, 28), 'marromesc'), P('semente', U(*[circ(10*math.cos(a)*r/10, 10*math.sin(a)*r/10, 1.8) for r in (6, 14, 20) for a in [i*2*math.pi/(r//2) for i in range(r//2)]]), 'marrom')]
    return M('Girassol', 'Natureza', ps, 'azulc', 'Padrões da natureza')

def tulipa(title='Tulipa', col='vermelho'):
    ps = [P('caule', thick(curve([(0, -4), (0, -34), (0, -66)]), 6), 'verdees'), P('folha', U(rot(ell(18, -42, 20, 6), 40, (18, -42)), rot(ell(-18, -42, 20, 6), -40, (-18, -42))), 'verde'),
          P('pétala (fundo)', ell(0, 22, 26, 32), col), P('pétala (lado)', U(rot(ell(-18, 26, 11, 28), 14, (-18, 26)), rot(ell(18, 26, 11, 28), -14, (18, 26))), col)]
    ps[2].geom = ell(0, 20, 22, 28); ps[3].color = 'rosaesc' if col == 'rosa' else 'goiaba'
    return M(title, 'Natureza', ps, 'bege', 'Cores e flores')

def rosa():
    ps = [P('caule', thick(curve([(0, -4), (0, -34), (0, -66)]), 6), 'verdees'), P('folha', U(rot(ell(18, -42, 18, 6), 40, (18, -42)), rot(ell(-18, -42, 18, 6), -40, (-18, -42))), 'verde'),
          P('rosa (base)', circ(0, 24, 30), 'vermelho'), P('rosa (meio)', circ(0, 24, 21), 'goiaba'), P('rosa (centro)', circ(0, 24, 11), 'vermelho'), P('sépala', tri(0, -2, 26, 12, 180, 1.5), 'verdees')]
    ps[2].marks = [arc_line(0, 24, 25, 40, 300)]; ps[3].marks = [arc_line(0, 24, 16, 100, 360)]
    return M('Rosa Vermelha', 'Natureza', ps, 'rosa', 'Flores e jardim')

def cogumelo():
    ps = [P('pé', soft(Polygon([(-12, -48), (12, -48), (9, -6), (-9, -6)]), 4), 'bege'), P('chapéu', circ(0, 8, 46).intersection(box(-50, -2, 50, 60)), 'vermelho'),
          P('bolinha', U(circ(-24, 20, 8), circ(8, 32, 7), circ(26, 16, 7), circ(-2, 12, 4.5)), 'branco'), P('olho', U(circ(-5, -22, 2), circ(5, -22, 2)), 'preto'), P('grama', ell(0, -50, 50, 6), 'verde')]
    ps[0].marks = [arc_line(0, -30, 4, 190, 350)]
    return M('Cogumelo', 'Natureza', ps, 'menta', 'Natureza')

def folha(title='Folha', col='verde'):
    leaf = soft(U(ell(0, 0, 30, 54)), 3)
    ps = [P('folha', leaf, col, 1, [LineString([(0, -54), (0, 48)])]+[LineString([(0, y), (sx*18, y+14)]) for y in (-30, -10, 10, 30) for sx in (-1, 1)]), P('cabo', thick(LineString([(0, -54), (0, -70)]), 4), 'verdees')]
    return M(title, 'Natureza', ps, 'amarelo', 'Observação da natureza')

def trevo():
    ps = [P('caule', thick(curve([(0, 0), (6, -26), (2, -54)]), 5), 'verdees'), P('folha', U(*[rot(heart(0, 20, 36), a, (0, 0)) for a in (0, 90, 180, 270)]), 'verde')]
    ps[1].marks = [LineString([(0, 6), (0, 36)]), LineString([(6, 0), (36, 0)]), LineString([(-6, 0), (-36, 0)]), LineString([(0, -6), (0, -36)])] if False else []
    return M('Trevo da Sorte', 'Natureza', ps, 'menta', 'Simetria')

def cacto():
    ps = [P('vaso', soft(Polygon([(-24, -58), (24, -58), (28, -30), (-28, -30)]), 3), 'laranja'), P('braço', U(rect(-28, 4, 10, 26, 5), rect(-22, -6, 18, 10, 4), rect(28, 14, 10, 26, 5), rect(22, 6, 18, 10, 4)), 'verde'),
          P('cacto', rect(0, 6, 28, 76, 14), 'verde', 1, [LineString([(-7, 38), (-7, -26)]), LineString([(7, 38), (7, -26)])]), P('flor', circ(0, 48, 7), 'rosa'), P('olho', U(circ(-5, 12, 2), circ(5, 12, 2)), 'preto'), P('bochecha', U(circ(-10, 6, 3), circ(10, 6, 3)), 'rosa')]
    return M('Cacto no Vaso', 'Natureza', ps, 'amarelo', 'Natureza')

def gota():
    ps = [P('gota', soft(U(circ(0, -10, 34), tri(0, 28, 56, 70, 0, 1)), 2), 'azul'), P('brilho', ell(-12, -10, 5, 12, -15), 'azulc')]+kawaii(0, -12, 1.2)
    return M('Gota Feliz', 'Natureza', ps, 'azulc', 'Ciclo da água')

def floco():
    arm = U(rect(0, 30, 6, 60, 2), tri(0, 38, 20, 14, 180, 1) if False else rot(rect(0, 40, 22, 5, 2), 35, (0, 40)), rot(rect(0, 40, 22, 5, 2), -35, (0, 40)), rot(rect(0, 18, 14, 4, 2), 35, (0, 18)), rot(rect(0, 18, 14, 4, 2), -35, (0, 18)))
    return M('Floco de Neve', 'Natureza', [P('floco', U(*[rot(arm, a, (0, 0)) for a in range(0, 360, 60)]), 'azulc'), P('centro', ngon(0, 0, 10, 6, 0, 1), 'branco')], 'marinho', 'Simetria')

def montanha():
    ps = [P('montanha', U(tri(-26, -20, 90, 80, 0, 3), tri(30, -26, 70, 62, 0, 3)), 'cinzaesc'), P('montanha (frente)', tri(30, -26, 70, 62, 0, 3), 'cinza'),
          P('neve', U(tri(-26, 14, 30, 24, 0, 1.2), tri(30, 0, 22, 18, 0, 1.2)), 'branco'), P('sol', circ(52, 44, 11), 'amarelo'), P('grama', ell(0, -56, 74, 12), 'verde')]
    return M('Montanhas', 'Natureza', ps, 'azulc', 'Paisagens')

def vulcao():
    ps = [P('lava', U(blob(0, 54, 14, 12, .2), rect(0, 40, 22, 20, 4)), 'laranja'), P('vulcão', soft(Polygon([(-60, -50), (60, -50), (16, 34), (-16, 34)]), 3), 'marrom'), P('lava (escorre)', U(thick(curve([(-6, 34), (-10, 14), (-6, -4)]), 6), thick(curve([(8, 34), (14, 10), (12, -16)]), 5)), 'laranja'),
          P('fumaça', U(circ(-4, 74, 6), circ(10, 66, 5)), 'cinza')]
    return M('Vulcão', 'Natureza', ps, 'azulc', 'Ciências')

def concha():
    sh = circ(0, -20, 52).intersection(box(-60, -20, 60, 50))
    sh = U(sh, rect(0, -20, 40, 10, 3)) if False else sh
    ps = [P('concha', soft(Polygon([(-1, -52)]+[(52*math.cos(math.radians(a)), -48+88*math.sin(math.radians(a))) for a in range(20, 161, 5)]+[(1, -52)]) if False else U(sh), 3), 'rosa', 1, [LineString([(0, -20), (52*math.cos(math.radians(a)), -20+52*math.sin(math.radians(a)))]) for a in range(20, 161, 28)]), P('base', rect(0, -24, 24, 10, 4), 'rosaesc')]
    return M('Concha do Mar', 'Natureza', ps, 'azulc', 'Vida marinha')

def terra():
    ps = [P('planeta', circ(0, 0, 54), 'azul'), P('continente', U(blob(-14, 20, 20, 14, .3, 5), blob(18, -14, 16, 22, .3, 4), blob(30, 30, 8, 6, .2)), 'verde')]+kawaii(0, 0, 1.2, False)
    return M('Planeta Terra', 'Natureza', ps, 'marinho', 'Ciências')

def saturno():
    ps = [P('anel (trás)', ell(0, 0, 66, 15, 20), 'amarelo'), P('planeta', circ(0, 0, 34), 'laranja'), P('anel', rot(ell(0, 0, 66, 15), 20, (0, 0)).intersection(rot(box(-80, -80, 80, -2), 20, (0, 0))), 'amarelo'), P('listra', U(rect(0, 12, 66, 5, 2).intersection(circ(0, 0, 33)), rect(0, -8, 66, 4, 2).intersection(circ(0, 0, 33))), 'mostarda')]
    ps[0].geom = rot(ell(0, 0, 66, 15), 20, (0, 0)); ps[2].geom = rot(ell(0, 0, 66, 15), 20, (0, 0)).difference(circ(0, 0, 34)).intersection(box(-80, -40, 80, 0)) if False else rot(ell(0, 0, 66, 15), 20, (0, 0)).difference(rot(ell(0, 0, 50, 7), 20, (0, 0))).intersection(Polygon([(-80, -80), (80, -80), (80, -1), (-80, 22)]))
    ps[0].geom = ps[0].geom.difference(circ(0, 0, 34))
    return M('Saturno', 'Natureza', ps, 'marinho', 'Ciências')

def raio():
    return M('Raio', 'Natureza', [P('raio', soft(Polygon([(8, 62), (-30, -6), (-6, -6), (-16, -62), (30, 8), (6, 8)]), 2), 'amarelo'), P('nuvem', U(circ(-6, 66, 16), circ(16, 70, 14), circ(-26, 62, 12), rect(-4, 60, 60, 12, 6)), 'cinzaesc')], 'cinza', 'Clima')

def espiga():
    grains = U(*[ell(sx*8, y, 5, 10, sx*-28) for y in range(-10, 54, 12) for sx in (-1, 1)], ell(0, 62, 5, 11))
    return M('Espiga de Trigo', 'Natureza', [P('caule', thick(LineString([(0, -66), (0, 8)]), 4), 'verdees'), P('grão', grains, 'mostarda')], 'bege', 'Natureza')

def abobora(title='Abóbora', face=False, base='bege'):
    body = U(ell(-20, 0, 24, 36), ell(20, 0, 24, 36), ell(0, 0, 26, 38))
    ps = [P('abóbora', body, 'laranja', 1, [arc_line(-10, 0, 40, 150, 210) if False else LineString([(-9, 32), (-12, 0), (-9, -32)]), LineString([(9, 32), (12, 0), (9, -32)])]), P('cabo', soft(U(rect(0, 42, 10, 16, 3)), 2), 'verdees'), P('folha', rot(ell(18, 46, 14, 6), 30, (18, 46)), 'verde')]
    if face:
        ps += [P('olho', U(tri(-16, 8, 12, 12, 0, 1), tri(16, 8, 12, 12, 0, 1)), 'preto'), P('boca', soft(Polygon([(-22, -10), (22, -10), (14, -22), (6, -16), (0, -22), (-6, -16), (-14, -22)]), 1), 'preto')]
    return M(title, 'Natureza', ps, base, 'Estações do ano')

def ilha():
    ps = [P('onda', U(*[circ(-60+i*20, -50, 10) for i in range(7)]), 'azul'), P('ilha', ell(0, -30, 50, 14), 'bege'), P('tronco', thick(curve([(-10, -30), (0, -6), (-6, 14)]), 7), 'marrom'),
          P('folha', U(*[rot(ell(0, 14, 7, 24), a, (0, 0)) for a in (-80, -40, 0, 40, 80)]) if False else affinity.translate(U(*[rot(ell(0, 18, 7, 24), a, (0, 0)) for a in (-80, -40, 0, 40, 80)]), -6, 16), 'verde'), P('sol', circ(46, 40, 11), 'amarelo')]
    return M('Ilha Deserta', 'Natureza', ps, 'azulc', 'Paisagens')

def onda():
    w = U(*[circ(-54+i*27, 0, 15) for i in range(5)])
    ps = [P('onda (fundo)', U(rect(0, -30, 130, 40, 6), *[circ(-54+i*27, -8, 15) for i in range(5)]), 'azul'), P('onda (frente)', U(rect(0, -48, 130, 24, 6), *[circ(-40+i*27, -30, 15) for i in range(5)]), 'azulc'),
          P('espuma', U(*[circ(-54+i*27, 6, 4) for i in range(5)]), 'branco'), P('barquinho', U(rect(0, 34, 30, 8, 3), tri(0, 52, 22, 24, 0, 1)), 'vermelho')]
    return M('Ondas do Mar', 'Natureza', ps, 'amarelo', 'Paisagens')

def jardim():
    ps = [P('grama', U(*[tri(-60+i*10, -50, 9, 16, 0, .5) for i in range(13)], rect(0, -58, 130, 12, 2)), 'verde')]
    for i, (x, h, c) in enumerate([(-42, 30, 'rosa'), (0, 50, 'amarelo'), (42, 36, 'lilas')]):
        ps.append(P('caule', thick(LineString([(x, -50), (x, -50+h)]), 4), 'verdees'))
        ps.append(P(f'flor {PALETTE[c][1]}', U(*[circ(x+11*math.cos(math.radians(a+90)), -50+h+11*math.sin(math.radians(a+90)), 8.5) for a in range(0, 360, 72)]), c))
        ps.append(P('miolo', circ(x, -50+h, 7), 'amarelo' if c != 'amarelo' else 'laranja'))
    return M('Jardim de Flores', 'Natureza', ps, 'azulc', 'Jardim')

def borboleta_flor():
    return None

NATURE = [sol, lua, nuvem, lambda: nuvem('Nuvem de Chuva', 'cinza', rain=True), arcoiris,
          lambda: arvore('Árvore Frondosa', 'verde'), lambda: arvore('Macieira', 'verde', 'marrom', 'vermelho', 'azulc', 3), lambda: arvore('Árvore de Outono', 'laranja', 'marromesc', 'amarelo', 'bege', 3),
          lambda: arvore('Árvore Cerejeira', 'rosa', 'marromesc', 'rosaesc', 'azulc', 3), lambda: arvore('Laranjeira', 'verdees', 'marrom', 'laranja', 'amarelo', 4), pinheiro, palmeira,
          lambda: flor('Margarida', 'branco', 'amarelo', 10, 'pointy', 'menta'), lambda: flor('Flor Rosa', 'rosa', 'amarelo', 6, 'round', 'lilas'), lambda: flor('Flor Lilás', 'lilas', 'amarelo', 5, 'circle', 'amarelo'),
          lambda: flor('Flor Azul', 'azulc', 'branco', 8, 'round', 'rosa'), lambda: flor('Flor Vermelha', 'vermelho', 'amarelo', 5, 'circle', 'menta'), girassol, tulipa, lambda: tulipa('Tulipa Rosa', 'rosa'), rosa, cogumelo, folha,
          lambda: folha('Folha de Outono', 'laranja'), trevo, cacto, gota, floco, montanha, vulcao, concha, terra, saturno, raio, espiga, abobora, ilha, onda, jardim]

# ---------------- ALIMENTOS ----------------
def fruta_face(fn):
    return fn

def maca(title='Maçã', col='vermelho'):
    body = U(circ(-14, 0, 30), circ(14, 0, 30), ell(0, -10, 36, 28))
    ps = [P('maçã', body, col, 1, [LineString([(0, 28), (0, 20)])]), P('cabo', thick(curve([(0, 28), (2, 38), (6, 46)]), 4), 'marromesc'), P('folha', rot(ell(18, 42, 16, 7), 25, (18, 42)), 'verde'), P('brilho', rot(ell(-24, 10, 4, 10), 20, (-24, 10)), 'rosa')]
    return M(title, 'Alimentos', ps, 'menta', 'Frutas')

def banana():
    b = thick(curve([(-54, 30), (-30, -20), (10, -34), (50, -6), (60, 30)], 14), 24)
    ps = [P('banana', b, 'amarelo', 1, [curve([(-46, 26), (-24, -12), (10, -26), (44, -4)], 14)]), P('ponta', U(circ(-54, 30, 6), circ(60, 30, 6)), 'marromesc'), P('cabinho', rect(-56, 40, 9, 8, 2), 'marrom')]
    ps[1].geom = U(circ(-54, 32, 6), circ(60, 32, 6))
    return M('Banana', 'Alimentos', ps, 'azulc', 'Frutas')

def laranja_fatia(title='Fatia de Laranja', col='laranja', mid='amarelo'):
    ps = [P('casca', circ(0, 0, 52), col), P('polpa', circ(0, 0, 45), mid)]
    ps.append(P('gomo', U(*[rot(soft(Polygon([(0, 3), (-9, 40), (9, 40)]), 2.5), a, (0, 0)) for a in range(0, 360, 45)]), col if False else 'pessego'))
    return M(title, 'Alimentos', ps, 'verde', 'Frutas e frações')

def morango():
    body = soft(Polygon([(-34, 24), (34, 24), (30, -2), (0, -56), (-30, -2)]), 14)
    body = U(ell(0, 6, 34, 36), tri(0, -22, 60, 56, 180, 8)).buffer(0)
    body = soft(U(circ(-14, 12, 26), circ(14, 12, 26), tri(0, -18, 60, 64, 180, 10)), 3)
    ps = [P('morango', body, 'vermelho'), P('semente', U(*[ell(x, y, 1.8, 2.8) for x, y in [(-14, 14), (0, 18), (14, 14), (-22, 0), (-8, 2), (8, 2), (22, 0), (-14, -14), (0, -12), (14, -14), (0, -30)]]), 'amarelo'),
          P('folhas', U(*[rot(tri(0, 36, 14, 22, 0, 1.2), a, (0, 28)) for a in range(-80, 81, 40)]), 'verde')]
    return M('Morango', 'Alimentos', ps, 'rosa', 'Frutas')

def uva():
    bunch = [(-24, 20), (0, 20), (24, 20), (-12, 0), (12, 0), (0, -20), (-36, 40), (36, 40)][:6]
    ps = [P('cabo', thick(curve([(0, 48), (4, 60), (16, 66)]), 5), 'marromesc'), P('folha', rot(ell(-18, 56, 22, 10), 20, (-18, 56)), 'verde'),
          P('uva', U(*[circ(x, y+8, 13) for x, y in bunch]+[circ(0, -40, 13)]), 'roxo'), P('brilho', U(*[circ(x-4, y+12, 2.6) for x, y in bunch]), 'lilas')]
    return M('Cacho de Uvas', 'Alimentos', ps, 'verde', 'Contagem')

def melancia():
    ps = [P('casca', circ(0, 20, 56).intersection(box(-60, -60, 60, 20)), 'verdees'), P('polpa', circ(0, 20, 49).intersection(box(-60, -60, 60, 20)), 'vermelho'), P('parte branca', circ(0, 20, 51).intersection(box(-60, -60, 60, 20)).difference(circ(0, 20, 48)), 'branco'),
          P('semente', U(*[ell(x, y, 2.4, 4, 15*(1 if x > 0 else -1)) for x, y in [(-30, -10), (-10, -22), (12, -14), (30, -8), (0, -34), (-18, -38)]]), 'preto')]
    ps[0].geom = circ(0, 20, 56).intersection(box(-60, -60, 60, 20)); ps[1].geom = circ(0, 20, 48).intersection(box(-60, -60, 60, 20))
    return M('Fatia de Melancia', 'Alimentos', ps, 'menta', 'Frutas')

def abacaxi():
    ps = [P('folha', U(*[rot(ell(0, 62, 6, 20), a, (0, 28)) for a in (-40, -20, 0, 20, 40)]), 'verde'), P('abacaxi', ell(0, -6, 32, 46), 'amarelo', 1, [LineString([(-26, 20), (20, -30)]), LineString([(-30, 2), (6, -38)]), LineString([(26, 20), (-20, -30)]), LineString([(30, 2), (-6, -38)])]),
          P('olho', U(circ(-9, -2, 2.2), circ(9, -2, 2.2)), 'preto'), P('bochecha', U(circ(-17, -9, 3.5), circ(17, -9, 3.5)), 'rosa')]
    return M('Abacaxi', 'Alimentos', ps, 'azulc', 'Frutas')

def cereja():
    ps = [P('cabo', U(thick(curve([(-22, -20), (-14, 14), (6, 50)]), 3), thick(curve([(22, -26), (18, 10), (6, 50)]), 3)), 'verdees'), P('folha', rot(ell(20, 50, 20, 8), 15, (20, 50)), 'verde'), P('cereja', U(circ(-24, -28, 24), circ(24, -34, 24)), 'vermelho'),
          P('brilho', U(circ(-32, -22, 4), circ(16, -28, 4)), 'rosa')]
    return M('Cerejas', 'Alimentos', ps, 'rosa', 'Contagem de 2')

def pera():
    ps = [P('pera', soft(U(circ(0, -20, 36), circ(0, 20, 22)), 6), 'lima'), P('cabo', thick(curve([(0, 38), (2, 48), (8, 54)]), 4), 'marromesc'), P('folha', rot(ell(18, 50, 14, 6), 25, (18, 50)), 'verde'), P('brilho', rot(ell(-18, -12, 4, 12), 15, (-18, -12)), 'amarelo')]
    return M('Pera', 'Alimentos', ps, 'bege', 'Frutas')

def limao():
    ps = [P('limão', U(ell(0, 0, 50, 34), circ(-52, 0, 4), circ(52, 0, 4)), 'amarelo'), P('folha', rot(ell(0, 40, 22, 8), 20, (0, 40)), 'verde')] + kawaii(0, 0, 1.2)
    return M('Limão', 'Alimentos', ps, 'menta', 'Frutas')

def abacate():
    ps = [P('casca', soft(U(circ(0, -14, 40), tri(0, 28, 44, 70, 0, 4)), 6), 'verdees'), P('polpa', soft(U(circ(0, -14, 34), tri(0, 28, 36, 60, 0, 4)), 6), 'lima'), P('caroço', circ(0, -16, 17), 'marrom')]
    return M('Abacate', 'Alimentos', ps, 'bege', 'Frutas')

def cenoura():
    ps = [P('folha', U(*[rot(ell(0, 56, 6, 20), a, (0, 40)) for a in (-30, 0, 30)]), 'verde'), P('cenoura', soft(Polygon([(-20, 42), (20, 42), (4, -68), (-4, -68)]), 10), 'laranja', 1, [LineString([(-14, 24), (-4, 24)]), LineString([(8, 10), (16, 10)]), LineString([(-10, -8), (-2, -8)]), LineString([(2, -28), (8, -28)])]),
          P('cenoura (topo)', ell(0, 42, 21, 9), 'mostarda')]
    return M('Cenoura', 'Alimentos', ps, 'amarelo', 'Legumes')

def tomate():
    ps = [P('tomate', ell(0, 0, 46, 40), 'vermelho'), P('folhas', U(*[rot(tri(0, 42, 14, 24, 0, 1.2), a, (0, 38)) for a in range(-72, 73, 36)]), 'verde'), P('brilho', ell(-24, 18, 5, 9, 40), 'rosa')]
    return M('Tomate', 'Alimentos', ps, 'bege', 'Legumes')

def milho():
    ps = [P('folha', U(rot(ell(-24, -10, 12, 56), 12, (-24, -10)), rot(ell(24, -10, 12, 56), -12, (24, -10))), 'verde'), P('espiga', ell(0, 8, 22, 60), 'amarelo'), P('grãos', U(*[ell(x, y, 5.5, 5.5) for y in range(-36, 52, 11) for x in (-10, 0, 10) if abs(x) < 22-abs(y-8)*0.12]), 'mostarda')]
    return M('Milho', 'Alimentos', ps, 'menta', 'Legumes')

def brocolis():
    ps = [P('caule', soft(Polygon([(-10, -56), (10, -56), (8, -6), (-8, -6)]), 3), 'lima'), P('brócolis', U(circ(-24, 12, 20), circ(0, 28, 24), circ(24, 12, 20), circ(0, 8, 24), circ(-12, 22, 20), circ(12, 22, 20)), 'verde')]
    return M('Brócolis', 'Alimentos', ps, 'bege', 'Legumes')

def berinjela():
    ps = [P('berinjela', soft(U(circ(8, -20, 28), ell(-6, 12, 20, 34, 30)), 6), 'roxo'), P('coroa', U(*[rot(tri(0, 34, 12, 14, 0, 1), a, (0, 20)) for a in (-50, -25, 0, 25, 50)]), 'verde'), P('brilho', rot(ell(-12, 0, 3.5, 14), 25, (-12, 0)), 'lilas')]
    ps[0].geom = soft(U(circ(-4, -22, 26), rot(ell(10, 14, 16, 40), -30, (10, 14))), 6) if False else ps[0].geom
    ps[1].geom = affinity.translate(ps[1].geom, 14, 28)
    return M('Berinjela', 'Alimentos', ps, 'bege', 'Legumes')

def pimentao(title='Pimentão', col='vermelho'):
    ps = [P('pimentão', U(circ(-16, 0, 24), circ(16, 0, 24), circ(0, -20, 28), rect(0, 8, 56, 30, 12)), col, 1, [LineString([(0, 30), (-5, -30)])]), P('cabo', thick(curve([(0, 30), (3, 40), (10, 44)]), 5), 'verdees')]
    return M(title, 'Alimentos', ps, 'bege', 'Legumes')

def pizza():
    ps = [P('fatia (massa)', soft(Polygon([(-34, 52), (34, 52), (0, -58)]), 6), 'mostarda'), P('queijo', soft(Polygon([(-29, 44), (29, 44), (0, -44)]), 6), 'amarelo'), P('borda', soft(rect(0, 50, 72, 14, 7), 6), 'mostarda'),
          P('pepperoni', U(circ(-8, 22, 7), circ(10, 8, 7), circ(-4, -10, 6), circ(2, 34, 6)), 'vermelho'), P('azeitona', U(circ(10, 28, 3.4), circ(-14, 6, 3.4), circ(6, -22, 3.4)), 'preto')]
    return M('Fatia de Pizza', 'Alimentos', ps, 'vermelho', 'Alimentos e frações')

def hamburguer():
    ps = [P('pão (cima)', circ(0, 20, 50).intersection(box(-60, 18, 60, 80)), 'laranja'), P('alface', U(*[circ(-44+i*18, 14, 9) for i in range(6)], rect(0, 10, 100, 6, 2)), 'verde'), P('queijo', soft(Polygon([(-50, 6), (50, 6), (30, -4), (14, 6), (0, -8), (-14, 6), (-30, -4)]), 1), 'amarelo'),
          P('carne', rect(0, -6, 100, 14, 7), 'marromesc'), P('pão (baixo)', rect(0, -24, 100, 14, 7), 'laranja'), P('gergelim', U(*[ell(x, y, 3, 1.8, 20) for x, y in [(-24, 40), (-8, 46), (10, 44), (26, 38), (0, 34), (-30, 30), (30, 26)]]), 'bege')]
    ps[0].geom = soft(circ(0, 16, 50).intersection(box(-60, 16, 60, 80)), 3)
    return M('Hambúrguer', 'Alimentos', ps, 'amarelo', 'Alimentos')

def sorvete(title='Sorvete', col='rosa', col2='marrom'):
    ps = [P('casquinha', soft(Polygon([(-24, 6), (24, 6), (0, -66)]), 3), 'mostarda', 1, [LineString([(-18, 0), (10, -48)]), LineString([(18, 0), (-10, -48)]), LineString([(-8, 4), (14, -34)]), LineString([(8, 4), (-14, -34)])]),
          P('bola (embaixo)', U(circ(0, 16, 28), rect(0, 8, 56, 10, 5)), col), P('bola (cima)', circ(0, 38, 22), col2), P('cereja', circ(0, 62, 7), 'vermelho'), P('calda', U(*[circ(-22+i*11, 8, 6) for i in range(5)]), 'branco')]
    return M(title, 'Alimentos', ps, 'azulc', 'Alimentos')

def cupcake(title='Cupcake', col='rosa'):
    ps = [P('forminha', soft(Polygon([(-30, -52), (30, -52), (38, -6), (-38, -6)]), 3), 'azulc', 1, [LineString([(-14, -50), (-18, -8)]), LineString([(0, -50), (0, -8)]), LineString([(14, -50), (18, -8)])]),
          P('cobertura', U(circ(-18, 4, 20), circ(18, 4, 20), circ(0, 24, 22), circ(0, 40, 14)), col), P('cereja', circ(0, 58, 7), 'vermelho'), P('confete', U(circ(-16, 10, 2.4), circ(10, 20, 2.4), circ(18, 4, 2.4), circ(-4, 28, 2.4)), 'amarelo')]
    return M(title, 'Alimentos', ps, 'amarelo', 'Alimentos')

def bolo_fatia():
    ps = [P('prato', ell(0, -42, 60, 8), 'branco'), P('bolo', soft(Polygon([(-50, -36), (50, -36), (50, 6), (-50, 6)]), 3), 'pessego'), P('recheio', rect(0, -14, 100, 6, 2), 'marrom'), P('cobertura', U(rect(0, 12, 100, 14, 6), *[circ(-40+i*20, 4, 7) for i in range(5)]), 'rosa'), P('cereja', circ(-10, 28, 8), 'vermelho')]
    return M('Fatia de Bolo', 'Alimentos', ps, 'lilas', 'Alimentos')

def cookie():
    ps = [P('biscoito', blob(0, 0, 46, 46, .04, 9), 'mostarda'), P('gota de chocolate', U(*[blob(x, y, 7, 6, .2) for x, y in [(-16, 18), (14, 22), (-24, -6), (6, 0), (24, -10), (-6, -24), (14, -32)]]), 'marromesc')]+kawaii(0, -2, 1.1, False)
    ps[-1].geom = U(circ(-8, -2, 2.4), circ(8, -2, 2.4))
    return M('Biscoito com Gotas', 'Alimentos', ps, 'azulc', 'Alimentos')

def donut(title='Donut', col='rosa'):
    ps = [P('massa', U(circ(0, 0, 50)).difference(circ(0, 0, 14)), 'mostarda'), P('cobertura', blob(0, 0, 42, 42, .06, 7).difference(circ(0, 0, 15)), col), P('granulado', U(*[rot(rect(0, r, 8, 2.6, 1), a*37, (0, 0)) for a in range(9) for r in [30+(a%3)*5]]), 'branco')]
    ps[2].geom = U(*[rot(rect(0, 21+(a % 3)*7, 7, 2.6, 1), a*40+(a % 3)*13, (0, 0)) for a in range(9)])
    ps[2].color = 'amarelo'
    return M(title, 'Alimentos', ps, 'azulc', 'Alimentos')

def ovo():
    ps = [P('clara', blob(0, 0, 52, 44, .13, 5, 1), 'branco'), P('gema', circ(6, 4, 20), 'amarelo'), P('brilho', ell(-2, 12, 5, 3, 30), 'branco')]
    return M('Ovo Frito', 'Alimentos', ps, 'rosa', 'Alimentos')

def queijo():
    ps = [P('queijo', soft(Polygon([(-56, -26), (56, -26), (56, 0), (-56, 0), (-56, -26)]).union(Polygon([(-56, 0), (56, 0), (56, 6), (-56, 6)])), 1), 'amarelo')]
    wedge = soft(Polygon([(-58, -30), (58, -30), (58, 4), (6, 44), (-58, 4)]), 4)
    holes = [circ(-30, -10, 9), circ(-6, 10, 7), circ(28, -4, 10), circ(40, -24, 4.5), circ(-44, -22, 5), circ(8, -20, 5)]
    ps = [P('queijo', wedge.difference(U(*holes)), 'amarelo'), P('rato', U(circ(48, 44, 7)), 'cinza')]
    ps[1].geom = U(ell(48, 40, 11, 8), circ(40, 48, 4.5), circ(52, 48, 4.5))
    ps[1].marks = []
    return M('Queijo e Ratinho', 'Alimentos', ps, 'bege', 'Alimentos')

def pao_fatia():
    ps = [P('pão', soft(U(rect(0, -14, 80, 66, 8), circ(-22, 30, 24), circ(22, 30, 24), rect(0, 24, 66, 20, 6)), 4), 'mostarda'), P('miolo', soft(U(rect(0, -14, 64, 52, 6), circ(-18, 28, 17), circ(18, 28, 17), rect(0, 20, 50, 20, 4)), 4), 'bege')]
    return M('Fatia de Pão', 'Alimentos', ps+kawaii(0, -4, 1.3), 'azulc', 'Alimentos')

def leite():
    ps = [P('caixa', rect(0, -10, 56, 76, 3), 'branco'), P('topo', soft(Polygon([(-28, 28), (28, 28), (28, 40), (14, 54), (-14, 54), (-28, 40)]), 2), 'azulc'), P('rótulo', rect(0, -6, 40, 30, 6), 'azul'), P('gota', soft(U(circ(0, -4, 8), tri(0, 8, 14, 18, 0, .5)), 1), 'branco')]
    return M('Caixinha de Leite', 'Alimentos', ps, 'bege', 'Alimentos')

def xicara():
    ps = [P('pires', ell(0, -42, 56, 9), 'rosa'), P('alça', thick(curve([(32, 14), (50, 12), (50, -16), (30, -20)]), 7), 'rosa'), P('xícara', soft(Polygon([(-34, 28), (34, 28), (28, -36), (-28, -36)]), 10), 'branco', 1, [arc_line(0, 16, 20, 200, 340)]),
          P('listra', rect(0, 4, 66, 8, 0).intersection(soft(Polygon([(-34, 28), (34, 28), (28, -36), (-28, -36)]), 10)), 'rosa'), P('vapor', U(thick(curve([(-10, 38), (-4, 48), (-12, 58)]), 3), thick(curve([(8, 38), (14, 48), (6, 58)]), 3)), 'cinza')]
    return M('Xícara de Chá', 'Alimentos', ps, 'lilas', 'Alimentos')

def pirulito(title='Pirulito', col='rosa'):
    ps = [P('palito', thick(LineString([(0, -62), (0, -10)]), 5), 'bege'), P('pirulito', circ(0, 22, 40), col), P('espiral', U(*[circ(0, 22, r).difference(circ(0, 22, r-5)) for r in (36, 22, 8)]), 'branco')]
    ps[2].geom = U(circ(0, 22, 33).difference(circ(0, 22, 28)), circ(0, 22, 21).difference(circ(0, 22, 16)), circ(0, 22, 9).difference(circ(0, 22, 4)))
    return M(title, 'Alimentos', ps, 'azulc', 'Alimentos')

def picole():
    ps = [P('palito', rect(0, -52, 10, 26, 3), 'bege'), P('picolé', soft(U(rect(0, 0, 44, 84, 14)), 3), 'rosa'), P('cobertura', U(rect(0, 20, 44, 40, 14).intersection(rect(0, 28, 44, 44)), *[circ(-14+i*14, 6, 7) for i in range(3)]), 'marrom'), P('granulado', U(*[rect(x, y, 6, 2.2, 1, a) for x, y, a in [(-8, 30, 20), (8, 36, -30), (-2, 22, 60), (10, 18, 10)]]), 'amarelo')]
    ps[2].geom = U(rect(0, 28, 44, 28, 10).intersection(rect(0, 28, 44, 40)), *[circ(-14+i*14, 14, 7) for i in range(3)]).intersection(soft(rect(0, 0, 44, 84, 14), 3))
    return M('Picolé', 'Alimentos', ps, 'amarelo', 'Alimentos')

def suco():
    ps = [P('copo', soft(Polygon([(-30, 44), (30, 44), (24, -46), (-24, -46)]), 5), 'branco'), P('suco', soft(Polygon([(-28, 20), (28, 20), (24, -44), (-24, -44)]), 5), 'laranja'), P('canudo', thick(LineString([(8, 28), (22, 58)]), 5), 'vermelho'), P('fatia', circ(-30, 38, 14).intersection(box(-60, 20, 0, 60)), 'amarelo')]
    return M('Copo de Suco', 'Alimentos', ps+kawaii(0, -12, 1.1), 'verde', 'Alimentos')

def batata_frita():
    ps = [P('batata', U(*[rot(rect(-30+i*12, 18+(i % 2)*6, 8, 54, 2), (i-2.5)*5, (-30+i*12, 18)) for i in range(6)]), 'amarelo'), P('embalagem', soft(Polygon([(-40, 0), (40, 0), (32, -54), (-32, -54)]), 4), 'vermelho'), P('logo', circ(0, -26, 11), 'amarelo')]
    return M('Batata Frita', 'Alimentos', ps, 'bege', 'Alimentos')

def cachorro_quente():
    ps = [P('pão', soft(rect(0, 0, 112, 36, 18), 3), 'mostarda'), P('salsicha', rect(0, 6, 124, 14, 7), 'vermelho'), P('mostarda', thick(curve([(-50, 8), (-34, 16), (-18, 4), (-2, 16), (14, 4), (30, 16), (46, 6)], 8), 4), 'amarelo')]
    return M('Cachorro-quente', 'Alimentos', ps, 'azulc', 'Alimentos')

def pipoca():
    ps = [P('pipoca', U(*[circ(x, y, 10) for x, y in [(-22, 30), (0, 38), (22, 30), (-34, 18), (34, 18), (-10, 24), (12, 22)]]), 'bege'), P('balde', soft(Polygon([(-40, 16), (40, 16), (32, -56), (-32, -56)]), 4), 'branco'),
          P('listra', U(*[soft(Polygon([(-36+i*24, 12), (-24+i*24, 12), (-19+i*18, -54), (-27+i*18, -54)]), 1) for i in range(0, 3)]), 'vermelho')]
    ps[2].geom = U(*[soft(Polygon([(-40+i*27, 14), (-27+i*27, 14), (-22+i*18, -54), (-31+i*18, -54)]), 0.5) for i in range(0, 3)]).intersection(soft(Polygon([(-40, 16), (40, 16), (32, -56), (-32, -56)]), 4))
    return M('Pipoca', 'Alimentos', ps, 'azulc', 'Alimentos')

def bule():
    ps = [P('alça', thick(curve([(-36, 8), (-58, 8), (-58, -22), (-34, -22)]), 6), 'lilas'), P('bico', rot(soft(Polygon([(30, -10), (62, 30), (56, 34), (28, 6)]), 2), 0, (0, 0)), 'lilas'), P('bule', ell(0, -6, 42, 34), 'lilas'),
          P('tampa', ell(0, 28, 18, 7), 'roxo'), P('botão', circ(0, 38, 5), 'roxo'), P('coração', heart(0, -6, 22), 'rosa')]
    return M('Bule de Chá', 'Alimentos', ps, 'rosa', 'Alimentos')

def prato_talher():
    ps = [P('prato', circ(0, 0, 46), 'branco'), P('prato (centro)', circ(0, 0, 32), 'azulc'), P('garfo', U(rect(-62, -20, 5, 44, 2), *[rect(-62+dx, 14, 2.6, 22, 1) for dx in (-6, -2, 2, 6) if False], rect(-62, -2, 12, 4, 1)), 'cinza'), P('faca', soft(Polygon([(56, -40), (64, -40), (64, 40), (56, 30)]), 1), 'cinza')]
    ps[2].geom = U(rect(-60, -20, 5, 46, 2), rect(-60, 12, 14, 4, 1), *[rect(-60+dx, 24, 2.6, 18, 1) for dx in (-6, 0, 6)])
    return M('Prato e Talheres', 'Alimentos', ps, 'amarelo', 'Hora da refeição')

FOOD = [maca, lambda: maca('Maçã Verde', 'verde'), banana, laranja_fatia, lambda: laranja_fatia('Fatia de Limão', 'verde', 'lima'), lambda: laranja_fatia('Fatia de Toranja', 'goiaba', 'rosa'), morango, uva, melancia, abacaxi, cereja, pera, limao, abacate,
        cenoura, tomate, milho, brocolis, berinjela, pimentao if False else (lambda: pimentao()), lambda: pimentao('Pimentão Amarelo', 'amarelo'), pizza, hamburguer, sorvete, lambda: sorvete('Sorvete de Morango', 'rosa', 'bege'),
        cupcake, lambda: cupcake('Cupcake Azul', 'azulc'), bolo_fatia, cookie, donut, lambda: donut('Donut Chocolate', 'marrom'), ovo, queijo, pao_fatia, leite, xicara, pirulito, lambda: pirulito('Pirulito Azul', 'azul'),
        picole, suco, batata_frita, cachorro_quente, pipoca, bule, prato_talher]
