"""Veículos e objetos."""
from core import *
from m_nature_food import P, M, kawaii, face_marks

def wheels(xs, y, r=11, hub='cinza'):
    return [P('roda', U(*[circ(x, y, r) for x in xs]), 'preto'), P('calota', U(*[circ(x, y, r*0.5) for x in xs]), hub)]

def car(title, col, roof_col=None, base='azulc', kind='car'):
    body = soft(U(rect(0, -6, 108, 28, 10), soft(Polygon([(-30, 6), (-20, 34), (22, 34), (36, 6)]), 6)), 2)
    ps = [P('carroceria', body, col), P('janela', U(soft(Polygon([(-24, 8), (-17, 29), (-1, 29), (-1, 8)]), 2), soft(Polygon([(4, 8), (4, 29), (19, 29), (29, 8)]), 2)), 'azulc'),
          P('farol', U(circ(50, -2, 4.5)), 'amarelo'), P('lanterna', circ(-50, -2, 3.5), 'vermelho'), P('maçaneta', rect(-6, -2, 8, 2.6, 1), 'branco')]
    ps += wheels([-30, 32], -22, 12)
    return M(title, 'Veículos', ps, base, 'Imaginação e meios de transporte')

def bus():
    ps = [P('ônibus', soft(rect(0, 0, 118, 56, 9), 2), 'amarelo'), P('janela', U(*[rect(-40+i*22, 12, 17, 18, 3) for i in range(5)]), 'azulc'), P('porta', rect(46, -6, 16, 34, 2), 'azul'),
          P('faixa', rect(0, -12, 118, 5), 'preto'), P('farol', circ(54, -18, 3.5), 'laranja')]
    ps += wheels([-34, 34], -28, 12)
    return M('Ônibus Escolar', 'Veículos', ps, 'azulc', 'Meios de transporte')

def truck(title='Caminhão', col='vermelho', cargo='azul'):
    ps = [P('carga', soft(rect(-22, 4, 76, 52, 3), 2), cargo), P('cabine', soft(U(rect(44, -8, 36, 36, 5), rect(46, 12, 32, 24, 6)), 2), col), P('janela', soft(Polygon([(36, 0), (36, 24), (54, 24), (62, 0)]), 2), 'azulc'),
          P('farol', circ(60, -12, 3.4), 'amarelo')]
    ps += wheels([-36, -6, 50], -26, 11)
    return M(title, 'Veículos', ps, 'amarelo', 'Meios de transporte')

def train():
    ps = [P('fumaça', U(circ(-26, 60, 7), circ(-14, 68, 6), circ(-4, 74, 5)), 'cinza'), P('chaminé', soft(Polygon([(-34, 30), (-18, 30), (-14, 50), (-38, 50)]), 2), 'preto'), P('caldeira', soft(rect(-24, 6, 62, 36, 14), 2), 'azul'),
          P('cabine', soft(rect(30, 12, 38, 52, 4), 2), 'vermelho'), P('teto', rect(30, 40, 46, 6, 2), 'marromesc'), P('janela', rect(30, 20, 18, 20, 3), 'amarelo'), P('farol', circ(-56, 8, 5), 'amarelo'), P('para-choque', tri(-60, -22, 20, 14, 90, 1), 'cinzaesc')]
    ps += [P('roda', U(circ(-34, -20, 12), circ(-6, -20, 12), circ(32, -16, 16)), 'preto'), P('calota', U(circ(-34, -20, 5), circ(-6, -20, 5), circ(32, -16, 7)), 'amarelo')]
    return M('Trem Maria-Fumaça', 'Veículos', ps, 'azulc', 'Meios de transporte')

def plane(title='Avião', col='branco', wing='azul', base='azulc'):
    ps = [P('asa (trás)', rot(rect(-8, 28, 20, 56, 5), -20, (-8, 28)) , wing), P('cauda', soft(Polygon([(-52, 4), (-70, 38), (-54, 38), (-30, 6)]), 2), wing), P('fuselagem', ell(0, 0, 66, 17), col),
          P('asa', rot(rect(-8, -26, 22, 54, 5), 20, (-8, -26)), wing), P('janela', U(*[circ(-34+i*13, 3, 3.4) for i in range(5)]), 'azulc'), P('cabine', ell(46, 5, 12, 6), 'azulc'), P('nariz', circ(62, 0, 5), wing)]
    return M(title, 'Veículos', ps, base, 'Meios de transporte')

def heli():
    ps = [P('hélice', U(rect(0, 44, 120, 4, 2), rect(0, 40, 5, 8, 1)), 'cinzaesc'), P('cauda', rot(rect(-56, 8, 62, 8, 3), 6, (-56, 8)), 'vermelho'), P('hélice traseira', circ(-86 if False else -84, 18, 8), 'cinza'),
          P('corpo', ell(10, 4, 38, 28), 'vermelho'), P('janela', ell(24, 8, 16, 14), 'azulc'), P('esqui', U(rect(10, -34, 70, 4, 2), thick(LineString([(-8, -26), (-8, -32)]), 3), thick(LineString([(30, -26), (30, -32)]), 3)), 'cinzaesc')]
    return M('Helicóptero', 'Veículos', ps, 'azulc', 'Meios de transporte')

def sailboat():
    ps = [P('vela grande', soft(Polygon([(0, -4), (0, 66), (-40, -4)]), 3), 'branco'), P('vela pequena', soft(Polygon([(6, -4), (6, 50), (40, -4)]), 3), 'amarelo'), P('mastro', rect(2, 28, 3.5, 78, 1), 'marrom'),
          P('casco', soft(Polygon([(-50, -8), (50, -8), (36, -30), (-36, -30)]), 3), 'vermelho'), P('bandeira', tri(6, 70, 14, 10, 90, 1), 'vermelho'), P('onda', U(*[circ(-54+i*18, -36, 9) for i in range(7)]), 'azul')]
    return M('Barco a Vela', 'Veículos', ps, 'azulc', 'Meios de transporte')

def ship():
    ps = [P('chaminé', U(rect(-14, 44, 12, 22, 1), rect(10, 44, 12, 22, 1)), 'vermelho'), P('chaminé (faixa)', U(rect(-14, 58, 12, 4, 0), rect(10, 58, 12, 4, 0)), 'preto'), P('cabine', soft(rect(0, 22, 58, 24, 2), 2), 'branco'), P('janela', U(*[circ(-18+i*12, 22, 3.6) for i in range(4)]), 'azulc'),
          P('casco', soft(Polygon([(-62, 8), (62, 8), (46, -24), (-46, -24)]), 3), 'azul'), P('faixa', rect(0, 0, 120, 4), 'vermelho'), P('onda', U(*[circ(-60+i*20, -30, 10) for i in range(7)]), 'azulc')]
    ps[5].geom = ps[5].geom.intersection(soft(Polygon([(-62, 8), (62, 8), (46, -24), (-46, -24)]), 3))
    return M('Navio', 'Veículos', ps, 'amarelo', 'Meios de transporte')

def submarine():
    ps = [P('periscópio', U(rect(10, 40, 5, 26, 1), rect(18, 52, 16, 5, 1)), 'cinzaesc'), P('torre', soft(rect(2, 26, 26, 14, 4), 2), 'amarelo'), P('hélice', U(ell(-62, 8, 4, 12), ell(-62, -8, 4, 12)), 'cinzaesc'),
          P('submarino', ell(0, 0, 56, 26), 'amarelo'), P('janela', U(*[circ(-24+i*22, 2, 7) for i in range(3)]), 'azulc'), P('janela (aro)', U(*[circ(-24+i*22, 2, 9) for i in range(3)]).difference(U(*[circ(-24+i*22, 2, 7) for i in range(3)])), 'laranja'),
          P('bolha', U(circ(66, 20, 4), circ(74, 32, 3), circ(62, 36, 2.5)), 'azulc')]
    return M('Submarino', 'Veículos', ps, 'azul', 'Meios de transporte')

def rocket(title='Foguete', col='branco', base='marinho'):
    ps = [P('chama', U(ell(0, -62, 10, 18), ell(0, -58, 5, 11)), 'laranja'), P('aleta', U(tri(-28, -34, 24, 40, 0, 2).intersection(box(-60, -60, 0, 60)), tri(28, -34, 24, 40, 0, 2).intersection(box(0, -60, 60, 60))), 'vermelho'),
          P('corpo', U(ell(0, 8, 24, 56)), col), P('nariz', soft(U(ell(0, 40, 24, 26).intersection(box(-30, 30, 30, 80))), 2), 'vermelho'), P('janela', circ(0, 14, 11), 'azulc'), P('janela (aro)', circ(0, 14, 13).difference(circ(0, 14, 11)), 'cinzaesc'), P('estrela', U(star(-52, 40, 6, 2.5), star(48, 24, 5, 2), star(50, -30, 7, 3)), 'amarelo')]
    ps[3].geom = ell(0, 8, 24, 56).intersection(box(-30, 30, 30, 80))
    return M(title, 'Veículos', ps, base, 'Espaço e contagem regressiva')

def balloon():
    env = circ(0, 20, 40)
    ps = [P('cesto', soft(rect(0, -46, 26, 18, 3), 2), 'marrom'), P('corda', U(thick(LineString([(-12, -38), (-24, -10)]), 1.6), thick(LineString([(12, -38), (24, -10)]), 1.6)), 'cinzaesc'), P('balão', env, 'vermelho'),
          P('listra', U(env.intersection(rect(0, 20, 16, 100)), env.intersection(rect(-36, 20, 12, 100)), env.intersection(rect(36, 20, 12, 100))), 'amarelo'), P('boca', tri(0, -6, 18, 14, 180, 1), 'vermelho')]
    ps[3].geom = U(env.intersection(rot(rect(0, 20, 18, 100), 0)), )
    ps[3].geom = U(env.intersection(rect(0, 20, 16, 100)).buffer(0), env.intersection(rect(-30, 20, 10, 100)), env.intersection(rect(30, 20, 10, 100)))
    return M('Balão de Ar Quente', 'Veículos', ps, 'azulc', 'Meios de transporte')

def bike():
    def ring(cx, cy, R=26, w=4): return circ(cx, cy, R).difference(circ(cx, cy, R-w))
    ps = [P('roda', U(ring(-34, -14), ring(34, -14)), 'preto'), P('quadro', U(thick(LineString([(-34, -14), (-6, 8), (24, 8), (34, -14)]), 4), thick(LineString([(-6, 8), (10, -14), (-34, -14)]), 4), thick(LineString([(24, 8), (22, 28)]), 4)), 'vermelho'),
          P('guidão', U(thick(LineString([(22, 28), (30, 32)]), 4), thick(LineString([(22, 28), (14, 30)]), 4)), 'cinzaesc'), P('selim', rect(-8, 18, 18, 5, 2), 'marromesc'), P('selim (haste)', thick(LineString([(-6, 8), (-8, 16)]), 3), 'cinzaesc'), P('pedal', circ(10, -14, 7), 'cinza')]
    return M('Bicicleta', 'Veículos', ps, 'verde', 'Meios de transporte')

def tractor():
    ps = [P('chaminé', rect(34, 36, 5, 22, 1), 'cinzaesc'), P('capô', soft(rect(30, 4, 56, 28, 4), 2), 'verde'), P('cabine', soft(Polygon([(-34, -4), (-34, 44), (6, 44), (6, -4)]), 3), 'verde'), P('janela', rect(-14, 26, 28, 24, 3), 'azulc'), P('roda grande', circ(-26, -22, 28), 'preto'), P('calota grande', circ(-26, -22, 14), 'amarelo'),
          P('roda pequena', circ(52, -32, 14), 'preto'), P('calota pequena', circ(52, -32, 7), 'amarelo')]
    return M('Trator', 'Veículos', ps, 'amarelo', 'Fazenda e máquinas')

def ambulance():
    ps = [P('ambulância', soft(U(rect(-16, 0, 80, 54, 4), rect(44, -8, 36, 38, 6)), 2), 'branco'), P('cruz', U(rect(-22, 4, 8, 26, 1), rect(-22, 4, 26, 8, 1)), 'vermelho'), P('janela', soft(Polygon([(40, 2), (40, 24), (60, 24), (68, 2)]), 2), 'azulc'), P('sirene', soft(rect(8, 32, 14, 8, 3), 2), 'vermelho'), P('faixa', rect(-6, -10, 100, 5, 0), 'vermelho')]
    ps[4].geom = ps[4].geom.intersection(ps[0].geom)
    ps += wheels([-30, 46], -28, 11)
    return M('Ambulância', 'Veículos', ps, 'azulc', 'Profissões e veículos')

def firetruck():
    ps = [P('escada', U(rect(-26, 38, 84, 4, 1), rect(-26, 30, 84, 4, 1), *[rect(-60+i*10+30, 34, 3, 14, 0) for i in range(8)]), 'cinza'), P('caminhão', soft(U(rect(-14, 2, 84, 40, 4), rect(50, -8, 34, 36, 6)), 2), 'vermelho'), P('janela', soft(Polygon([(44, 2), (44, 22), (62, 22), (72, 2)]), 2), 'azulc'),
          P('faixa', rect(-14, -2, 84, 5, 0), 'amarelo'), P('sirene', circ(56, 24, 4), 'azul')]
    ps[3].geom = ps[3].geom.intersection(ps[1].geom)
    ps += wheels([-34, 12, 56], -24, 11)
    return M('Caminhão de Bombeiro', 'Veículos', ps, 'amarelo', 'Profissões e veículos')

def police():
    c = car('Carro de Polícia', 'azul', base='lilas')
    c.parts.append(P('sirene', U(rect(-8, 40, 10, 8, 2, 0), rect(4, 40, 10, 8, 2)), 'vermelho'))
    c.parts[-1].geom = U(rect(-6, 40, 10, 8, 2), rect(6, 40, 10, 8, 2))
    c.parts.append(P('faixa', rect(0, -8, 108, 5), 'branco')); c.parts[-1].geom = c.parts[-1].geom.intersection(c.parts[0].geom)
    c.parts[-1], c.parts[-2] = c.parts[-1], c.parts[-2]
    return c

def moto():
    ps = [P('roda', U(circ(-36, -20, 20), circ(36, -20, 20)), 'preto'), P('calota', U(circ(-36, -20, 9), circ(36, -20, 9)), 'cinza'), P('corpo', soft(U(rect(-4, 4, 60, 18, 8), tri(-34, 6, 28, 26, -90, 3)), 2), 'vermelho'), P('tanque', ell(10, 18, 18, 8), 'laranja'),
          P('guidão', U(thick(LineString([(32, -2), (40, 34)]), 5), thick(LineString([(40, 34), (28, 36)]), 4)), 'cinzaesc'), P('selim', rect(-20, 18, 30, 7, 3), 'marromesc'), P('farol', circ(44, 22, 5), 'amarelo')]
    return M('Moto', 'Veículos', ps, 'verde', 'Meios de transporte')

def ufo():
    ps = [P('luz', soft(Polygon([(-18, -6), (18, -6), (40, -62), (-40, -62)]), 2), 'amarelo'), P('cúpula', circ(0, 14, 26).intersection(box(-30, 12, 30, 44)), 'azulc'), P('disco', ell(0, 6, 62, 18), 'cinza'), P('luzes', U(*[circ(-40+i*20, 6, 4) for i in range(5)]), 'amarelo'), P('alien', U(circ(0, 26, 8)), 'lima')]
    ps[4].geom = U(circ(0, 24, 8)); ps[4].marks = []
    return M('Disco Voador', 'Veículos', ps+[P('olho', U(circ(-3, 26, 1.4), circ(3, 26, 1.4)), 'preto'), P('estrela', U(star(-60, 44, 6, 2.5), star(56, 36, 7, 3)), 'amarelo')], 'marinho', 'Espaço')

def skate():
    ps = [P('shape', soft(rect(0, 0, 110, 24, 12), 2), 'rosaesc'), P('rodinha', U(circ(-34, -20, 9), circ(34, -20, 9)), 'amarelo'), P('eixo', U(rect(-34, -10, 14, 5, 1), rect(34, -10, 14, 5, 1)), 'cinzaesc'), P('estrela', star(0, 0, 8, 3.4), 'amarelo')]
    return M('Skate', 'Veículos', ps, 'turquesa', 'Equilíbrio')

def vagao():
    ps = [P('vagão', soft(rect(0, 4, 100, 50, 5), 2), 'amarelo'), P('janela', U(*[rect(-30+i*30, 12, 18, 18, 3) for i in range(3)]), 'azulc'), P('faixa', rect(0, -10, 100, 6), 'vermelho'), P('engate', rect(-56, -6, 10, 5, 1), 'cinzaesc'), P('engate', rect(56, -6, 10, 5, 1), 'cinzaesc')]
    ps += wheels([-30, 30], -26, 11)
    return M('Vagão de Trem', 'Veículos', ps, 'verde', 'Contagem de vagões')

VEH = [lambda: car('Carrinho Vermelho', 'vermelho'), lambda: car('Carrinho Azul', 'azul', base='amarelo'), lambda: car('Carrinho Amarelo', 'amarelo', base='menta'), lambda: car('Carrinho Verde', 'verde', base='rosa'), bus, truck, lambda: truck('Caminhão Basculante', 'amarelo', 'laranja'), train, plane, lambda: plane('Avião Vermelho', 'vermelho', 'branco', 'amarelo'), heli,
       sailboat, ship, submarine, rocket, lambda: rocket('Foguete Azul', 'azulc', 'roxo'), balloon, bike, tractor, ambulance, firetruck, police, moto, ufo, skate, vagao]

# ---------------- OBJETOS ----------------
def casa(title='Casinha', wall='amarelo', roof='vermelho', base='azulc', door='marrom'):
    ps = [P('parede', rect(0, -14, 84, 60, 2), wall), P('telhado', soft(Polygon([(-54, 16), (54, 16), (0, 62)]), 3), roof), P('chaminé', rect(32, 52, 12, 24, 1), 'marrom'), P('porta', soft(rect(0, -30, 22, 32, 2), 1), door, 1), P('maçaneta', circ(6, -30, 2), 'amarelo'),
          P('janela', U(rect(-26, -4, 18, 18, 2), rect(26, -4, 18, 18, 2)), 'azulc', 1, [LineString([(-26, -13), (-26, 5)]), LineString([(-35, -4), (-17, -4)]), LineString([(26, -13), (26, 5)]), LineString([(17, -4), (35, -4)])]), P('janela (circular)', circ(0, 30, 8), 'azulc')]
    ps[2], ps[1] = ps[2], ps[1]
    ps.insert(0, ps.pop(2))
    return M(title, 'Casa e Objetos', ps, base, 'Casa e família')

def celeiro():
    ps = [P('celeiro', soft(Polygon([(-50, -50), (50, -50), (50, 12), (28, 38), (0, 50), (-28, 38), (-50, 12)]), 3), 'vermelho'), P('porta', soft(rect(0, -28, 40, 44, 2), 1), 'branco', 1, [LineString([(-20, -50), (20, -6)]), LineString([(20, -50), (-20, -6)]), LineString([(0, -50), (0, -6)])]),
          P('janela', rect(0, 24, 16, 12, 2), 'branco'), P('feno', U(*[circ(-60+i*8, -54, 4) for i in range(0)]), 'amarelo'), P('grama', U(rect(0, -58, 120, 10, 2)), 'verde')]
    return M('Celeiro', 'Casa e Objetos', ps, 'azulc', 'Fazenda')

def castelo():
    ps = [P('muro', rect(0, -22, 100, 50, 1), 'cinza'), P('torre', U(rect(-44, 8, 20, 90, 1), rect(44, 8, 20, 90, 1)), 'bege'), P('torre central', rect(0, 20, 30, 66, 1), 'bege'),
          P('ameia', U(*[rect(x, 56 if abs(x) > 30 else 56, 6, 8, 0) for x in (-52, -44, -36, 36, 44, 52)], *[rect(x, 56, 6, 8, 0) for x in (-8, 0, 8)]), 'bege'), P('telhado', U(tri(-44, 68, 28, 28, 0, 1), tri(44, 68, 28, 28, 0, 1)), 'vermelho'), P('portão', soft(U(rect(0, -34, 22, 24, 0), circ(0, -22, 11)), 1), 'marromesc'),
          P('janela', U(rect(-44, 24, 6, 14, 3), rect(44, 24, 6, 14, 3), rect(0, 34, 7, 16, 3)), 'azul')]
    ps[3].geom = U(*[rect(x, 59, 6, 9, 0) for x in (-8, 0, 8)])
    ps[4].geom = U(tri(-44, 60, 28, 24, 0, 1), tri(44, 60, 28, 24, 0, 1))
    ps[1].geom = U(rect(-44, 8, 20, 70, 1), rect(44, 8, 20, 70, 1))
    return M('Castelo', 'Casa e Objetos', ps, 'azulc', 'Contos de fadas')

def barraca():
    ps = [P('barraca', soft(Polygon([(-56, -40), (56, -40), (0, 46)]), 2), 'laranja'), P('entrada', soft(Polygon([(-18, -40), (18, -40), (0, 6)]), 1), 'marromesc'), P('bandeirinha', tri(0, 58, 12, 12, 90, .5), 'vermelho'), P('estaca', rect(0, 52, 2.4, 12, 0), 'marrom'), P('fogueira', U(tri(-34, -34, 10, 16, 0, 1)), 'amarelo')]
    ps[4].geom = U(tri(48, -32, 14, 20, 0, 1)); ps[4].marks = []
    ps.append(P('lenha', U(rect(42, -42, 22, 4, 1, 15), rect(42, -42, 22, 4, 1, -15)), 'marrom'))
    return M('Barraca de Camping', 'Casa e Objetos', ps, 'verde', 'Aventura')

def farol():
    ps = [P('luz', soft(Polygon([(10, 38), (70, 56), (70, 22)]), 1), 'amarelo'), P('torre', soft(Polygon([(-18, -50), (18, -50), (10, 34), (-10, 34)]), 2), 'branco'), P('faixa', U(soft(Polygon([(-15, -22), (15, -22), (13, -6), (-13, -6)]), 0), soft(Polygon([(-11, 14), (11, 14), (10, 26), (-10, 26)]), 0)), 'vermelho'),
          P('lanterna', rect(0, 40, 20, 14, 2), 'amarelo'), P('teto', tri(0, 52, 28, 12, 0, 1), 'vermelho'), P('onda', U(*[circ(-60+i*20, -56, 10) for i in range(7)]), 'azul')]
    return M('Farol', 'Casa e Objetos', ps, 'azulc', 'Mar e aventura')

def chave():
    ps = [P('chave', U(circ(-34, 0, 22).difference(circ(-34, 0, 10)), rect(18, 0, 78, 9, 3), rect(46, -10, 8, 16, 1), rect(60, -8, 8, 12, 1)), 'amarelo'), P('brilho', circ(-34, 14, 2.2), 'branco')]
    ps[0].geom = U(circ(-34, 0, 22), rect(18, 0, 78, 9, 3), rect(46, -9, 8, 14, 1), rect(60, -8, 8, 12, 1)).difference(circ(-34, 0, 10))
    return M('Chave Mágica', 'Casa e Objetos', ps[:1], 'lilas', 'Contos de fadas')

def coroa(title='Coroa Real', col='amarelo', gem='vermelho', base='roxo'):
    ps = [P('coroa', soft(Polygon([(-50, -26), (50, -26), (54, 30), (28, 8), (0, 40), (-28, 8), (-54, 30)]), 3), col), P('faixa', rect(0, -22, 100, 10, 2), 'mostarda'), P('pedra', U(circ(0, -22, 5.5), circ(-28, -22, 4.2), circ(28, -22, 4.2)), gem), P('bolinha', U(circ(-54, 34, 5), circ(0, 44, 5), circ(54, 34, 5)), 'branco')]
    return M(title, 'Casa e Objetos', ps, base, 'Faz de conta')

def guardachuva(title='Guarda-chuva', col='vermelho', base='cinza'):
    dome = circ(0, 8, 52).intersection(box(-60, 8, 60, 70))
    ps = [P('cabo', U(thick(LineString([(0, 8), (0, -48)]), 4), thick(arc_line(-10, -48, 10, 180, 360), 4)), 'marromesc'), P('cúpula', dome, col), P('gomo', U(*[circ(-40+i*26.7, 8, 13.5).intersection(box(-60, 0, 60, 8)) for i in range(0)]), 'branco'),
          P('gomo (listra)', U(dome.intersection(rect(-26, 30, 14, 60, 0)), dome.intersection(rect(26, 30, 14, 60, 0))), 'branco'), P('gota', U(*[soft(U(circ(x, y-1.5, 3.6), tri(x, y+2.5, 7, 8, 0, .4)), .4) for x, y in [(-40, -14), (-20, -30), (36, -20), (20, -40)]]), 'azul')]
    ps[2].geom = U(*[circ(-39+i*26, 8, 13) for i in range(4)]).intersection(box(-60, -6, 60, 8)); ps[2].color = col
    ps[3].geom = U(dome.intersection(rect(-26, 30, 12, 60, 0)), dome.intersection(rect(26, 30, 12, 60, 0)))
    ps[3].color = 'branco' if col != 'branco' else 'azulc'
    return M(title, 'Casa e Objetos', ps, base, 'Clima')

def bota():
    ps = [P('bota', soft(U(rect(-10, 20, 36, 74, 3), rect(8, -28, 72, 28, 8)), 4), 'amarelo'), P('sola', rect(8, -44, 76, 7, 3), 'marromesc'), P('detalhe', rect(-10, 52, 36, 8, 0), 'laranja'), P('estrela', star(-10, 22, 7, 3), 'vermelho')]
    ps[0].geom = soft(U(rect(-10, 14, 34, 64, 3), rect(8, -26, 70, 26, 10)), 4)
    ps[2].geom = rect(-10, 40, 34, 8, 0).intersection(ps[0].geom)
    return M('Bota de Chuva', 'Casa e Objetos', ps, 'azulc', 'Vestuário')

def camiseta(title='Camiseta', col='azul', stripe=None, base='amarelo'):
    sh = soft(Polygon([(-24, 52), (-52, 40), (-66, 6), (-46, -2), (-34, 12), (-34, -54), (34, -54), (34, 12), (46, -2), (66, 6), (52, 40), (24, 52), (12, 46), (-12, 46)]), 3)
    ps = [P('camiseta', sh, col), P('gola', circ(0, 52, 16).intersection(box(-20, 30, 20, 60)).difference(circ(0, 52, 11)) if False else ell(0, 46, 14, 6), 'branco')]
    ps[1].geom = soft(U(circ(0, 52, 15)).intersection(box(-20, 36, 20, 62)).difference(circ(0, 54, 9)), .5)
    if stripe: ps.append(P('listra', rect(0, 4, 68, 8), stripe)); ps[-1].geom = ps[-1].geom.intersection(sh)
    ps.append(P('estrela', star(0, -24, 12, 5), 'amarelo' if col != 'amarelo' else 'vermelho'))
    return M(title, 'Casa e Objetos', ps, base, 'Vestuário')

def calca():
    sh = soft(Polygon([(-34, 54), (34, 54), (36, -62), (4, -62), (0, -6), (-4, -62), (-36, -62)]), 3)
    ps = [P('calça', sh, 'azul'), P('cós', rect(0, 50, 68, 8, 1), 'azulc'), P('bolso', U(rect(-18, 30, 16, 14, 2), rect(18, 30, 16, 14, 2)), 'marinho'), P('botão', circ(0, 50, 3), 'amarelo')]
    ps[1].geom = rect(0, 50, 68, 8, 1)
    return M('Calça Jeans', 'Casa e Objetos', ps, 'amarelo', 'Vestuário')

def vestido(title='Vestido', col='rosa', base='lilas'):
    sh = soft(Polygon([(-12, 56), (12, 56), (14, 24), (52, -50), (-52, -50), (-14, 24)]), 3)
    ps = [P('alça', U(thick(LineString([(-9, 56), (-9, 40)]), 4), thick(LineString([(9, 56), (9, 40)]), 4)), col), P('vestido', sh, col), P('cinto', soft(rect(0, 22, 28, 8, 1), 1), 'rosaesc'), P('laço', U(tri(-9, 22, 10, 10, 90, .8), tri(9, 22, 10, 10, -90, .8)), 'rosaesc'),
          P('barra', rect(0, -46, 104, 8, 0), 'branco'), P('bolinha', U(circ(-20, -20, 4), circ(18, -10, 4), circ(-4, -32, 4), circ(30, -34, 4), circ(-6, 0, 4)), 'branco')]
    ps[4].geom = ps[4].geom.intersection(sh); ps[5].geom = ps[5].geom.intersection(sh.buffer(-3))
    ps[3].geom = U(tri(-9, 22, 12, 12, 90, .8), tri(9, 22, 12, 12, -90, .8), circ(0, 22, 2.5))
    ps[2].geom = rect(0, 22, 26, 8, 1)
    return M(title, 'Casa e Objetos', ps, base, 'Vestuário')

def meias():
    def meia(dx, col, stripe):
        s = soft(U(rect(dx, 16, 28, 56, 4), rot(rect(dx+10, -20, 44, 26, 12), 0, (dx+10, -20))), 4)
        return s
    s1 = soft(U(rect(-30, 10, 28, 62, 4), rect(-16, -26, 54, 28, 12)), 4); s2 = soft(U(rect(36, 10, 28, 62, 4), rect(50, -26, 54, 28, 12)), 4)
    ps = [P('meia', s1, 'vermelho'), P('punho', rect(-30, 38, 28, 12, 0), 'branco'), P('calcanhar', U(circ(-38, -26, 9)), 'amarelo'), P('meia (par)', s2, 'azul'), P('punho (par)', rect(36, 38, 28, 12, 0), 'branco'), P('calcanhar (par)', circ(28, -26, 9), 'amarelo')]
    ps[1].geom = rect(-30, 38, 28, 12, 0).intersection(s1); ps[4].geom = rect(36, 38, 28, 12, 0).intersection(s2)
    ps[2].geom = circ(-42, -22, 9).intersection(s1); ps[5].geom = circ(30, -22, 9).intersection(s2)
    return M('Par de Meias', 'Casa e Objetos', ps, 'amarelo', 'Pares e combinações')

def chapeu(title='Chapéu de Palha'):
    ps = [P('aba', ell(0, -10, 62, 16), 'mostarda'), P('copa', soft(U(ell(0, 6, 30, 32).intersection(box(-40, 0, 40, 50)), rect(0, 6, 60, 10, 0)), 2), 'amarelo'), P('fita', rect(0, 4, 60, 9, 0), 'vermelho')]
    ps[1].geom = ell(0, 8, 32, 40).intersection(box(-40, -2, 40, 50)); ps[2].geom = rect(0, 2, 62, 9, 0).intersection(ps[1].geom.buffer(1))
    return M(title, 'Casa e Objetos', ps, 'azulc', 'Vestuário')

def oculos():
    ps = [P('aro', U(circ(-30, 0, 24).difference(circ(-30, 0, 18)), circ(30, 0, 24).difference(circ(30, 0, 18)), rect(0, 8, 14, 6, 2)), 'preto'), P('lente', U(circ(-30, 0, 18), circ(30, 0, 18)), 'azulc'), P('haste', U(thick(LineString([(-54, 8), (-72, 14)]), 4), thick(LineString([(54, 8), (72, 14)]), 4)), 'preto'), P('brilho', U(ell(-36, 8, 3, 7, 30), ell(24, 8, 3, 7, 30)), 'branco')]
    return M('Óculos', 'Casa e Objetos', ps, 'amarelo', 'Vestuário')

def relogio_parede():
    ps = [P('relógio', circ(0, 0, 50), 'marrom'), P('mostrador', circ(0, 0, 42), 'branco'), P('marca', U(*[rot(rect(0, 36, 3, 8, 1), a*30, (0, 0)) for a in range(12)]), 'preto'), P('ponteiro (hora)', thick(LineString([(0, 0), (-12, 14)]), 5), 'vermelho'), P('ponteiro (minuto)', thick(LineString([(0, 0), (0, 30)]), 3.4), 'azul'), P('centro', circ(0, 0, 4), 'preto')]
    return M('Relógio de Parede', 'Casa e Objetos', ps, 'azulc', 'Horas')

def presente(title='Presente', col='vermelho', ribbon='amarelo', base='azulc'):
    ps = [P('caixa', rect(0, -14, 84, 60, 2), col), P('tampa', rect(0, 26, 94, 20, 2), col), P('fita (vertical)', rect(0, 4, 14, 100, 0), ribbon), P('laço', U(rot(ell(-14, 50, 14, 9), 20, (-14, 50)), rot(ell(14, 50, 14, 9), -20, (14, 50)), circ(0, 40, 5)), ribbon)]
    ps[2].geom = U(rect(0, -14, 14, 60, 0), rect(0, 26, 14, 20, 0)); ps[3].geom = U(rot(ell(-14, 44, 14, 9), 20, (-14, 44)), rot(ell(14, 44, 14, 9), -20, (14, 44)), circ(0, 38, 5))
    return M(title, 'Casa e Objetos', ps, base, 'Datas especiais')

def bola(title='Bola', col='vermelho'):
    ps = [P('bola', circ(0, 0, 50), 'branco'), P('gomo', U(*[rot(Polygon([(0, 0), (-14, 36), (14, 36)]), a, (0, 0)).intersection(circ(0, 0, 50)) for a in range(0, 360, 90)]), col), P('faixa', U(circ(0, 0, 50).difference(circ(0, 0, 42))), col)]
    ps[1].geom = ngon(0, 0, 18, 5, 90, 1)
    ps[2].geom = U(*[rot(tri(0, 32, 14, 30, 0, 1.5), a, (0, 0)) for a in range(36, 360, 72)]).intersection(circ(0, 0, 49)) if False else U(*[ngon(35*math.cos(math.radians(a)), 35*math.sin(math.radians(a)), 10, 5, a+180, 1).intersection(circ(0, 0, 50)) for a in range(90, 450, 72)])
    ps[1].color = 'preto'; ps[2].color = 'preto'
    return M('Bola de Futebol', 'Casa e Objetos', ps, 'verde', 'Esportes')

def pipa():
    ps = [P('rabiola', thick(curve([(0, -34), (10, -50), (-8, -62), (6, -74)]), 2), 'cinzaesc'), P('laços', U(*[U(tri(x-4, y, 8, 8, 90, .5), tri(x+4, y, 8, 8, -90, .5)) for x, y in [(6, -50), (-6, -62)]]), 'vermelho'), P('pipa', soft(Polygon([(0, 64), (36, 8), (0, -34), (-36, 8)]), 2), 'amarelo'), P('quadrante', U(Polygon([(0, 64), (36, 8), (0, 8)]), Polygon([(0, -34), (-36, 8), (0, 8)])), 'vermelho')]
    ps[3].geom = U(Polygon([(0, 62), (33, 8), (0, 8)]), Polygon([(0, -32), (-33, 8), (0, 8)]))
    return M('Pipa', 'Casa e Objetos', ps, 'azulc', 'Brincadeiras')

def mamadeira():
    ps = [P('bico', soft(U(ell(0, 62, 8, 12), rect(0, 52, 8, 10, 0)), 1), 'rosa'), P('tampa', rect(0, 40, 38, 12, 3), 'rosaesc'), P('mamadeira', rect(0, -10, 34, 70, 5), 'branco'), P('leite', rect(0, -22, 34, 46, 3), 'azulc'), P('coração', heart(0, -6, 16), 'rosa')]
    ps[3].geom = rect(0, -20, 34, 44, 3).intersection(ps[2].geom); ps[3].color = 'branco'
    ps[2].color = 'azulc'
    ps[3].marks = []
    return M('Mamadeira', 'Casa e Objetos', ps[:3]+[ps[4]], 'rosa', 'Bebê')

def chupeta():
    ps = [P('argola', circ(0, -34, 20).difference(circ(0, -34, 12)), 'azul'), P('escudo', soft(U(ell(0, 0, 36, 16), ), 2), 'azulc'), P('bico', U(rect(0, 18, 12, 14, 0), circ(0, 32, 10)), 'rosa'), P('coração', heart(0, 0, 14), 'branco')]
    return M('Chupeta', 'Casa e Objetos', ps, 'amarelo', 'Bebê')

def sapatinho(title='Sapatinho de Bebê', col='rosa'):
    sh = soft(U(rect(-10, 14, 34, 40, 4), rect(10, -12, 70, 28, 12)), 3)
    ps = [P('sapatinho', sh, col), P('sola', rect(8, -30, 74, 6, 3), 'branco'), P('tira', rect(-10, 4, 36, 8, 0), 'branco'), P('botão', circ(-10, 4, 4), 'amarelo'), P('coração', heart(30, -8, 14), 'branco')]
    ps[1].geom = rect(8, -28, 74, 6, 2).intersection(sh.buffer(2)); ps[2].geom = rect(-10, 4, 36, 8, 0).intersection(sh)
    return M(title, 'Casa e Objetos', ps, 'azulc', 'Bebê')

def luva():
    fingers = U(*[rect(-27+i*18, 30+(8 if i in (1, 2) else 0)-(0 if i != 3 else 6), 14, 42, 7) for i in range(4)])
    ps = [P('luva', soft(U(fingers, rect(0, -14, 70, 62, 10), rot(rect(-44, 4, 14, 36, 7), 40, (-44, 4))), 3), 'vermelho'), P('punho', rect(0, -46, 74, 18, 3), 'branco'), P('floco', star(0, -14, 14, 6, 6, 90, 1), 'branco')]
    ps[0].geom = soft(U(rect(-24, 24, 15, 54, 7), rect(-8, 32, 15, 58, 7), rect(8, 32, 15, 58, 7), rect(24, 24, 15, 50, 7), rect(0, -8, 64, 56, 10), rot(rect(-40, -2, 14, 38, 7), 40, (-40, -2))), 3)
    return M('Luva de Inverno', 'Casa e Objetos', ps, 'azulc', 'Inverno')

def cachecol():
    ps = [P('cachecol', soft(U(rect(0, 10, 96, 22, 8), rect(-26, -20, 22, 56, 4)), 3), 'vermelho'), P('listra', U(rect(-30, 10, 8, 22, 0), rect(14, 10, 8, 22, 0), rect(36, 10, 8, 22, 0)), 'branco'), P('franja', U(*[rect(-33+i*5.5, -52, 2.4, 12, 1) for i in range(5)]), 'vermelho')]
    ps[1].geom = U(rect(-30, 10, 8, 22, 0), rect(14, 10, 8, 22, 0), rect(36, 10, 8, 22, 0)); ps[1].geom = ps[1].geom.intersection(ps[0].geom)
    return M('Cachecol', 'Casa e Objetos', ps, 'azulc', 'Inverno')

def mochila():
    ps = [P('alça', thick(curve([(-30, 30), (-48, 0), (-34, -30)]), 6), 'azul'), P('mochila', soft(rect(0, -2, 64, 84, 14), 2), 'azul'), P('bolso', soft(rect(0, -22, 46, 32, 6), 2), 'azulc'), P('zíper', rect(0, -10, 46, 3, 1), 'amarelo'), P('alça de cima', thick(arc_line(0, 40, 12, 0, 180), 5), 'azul'), P('estrela', star(0, 24, 11, 4.6), 'amarelo')]
    return M('Mochila', 'Casa e Objetos', ps, 'amarelo', 'Escola')

def lapis(title='Lápis', col='amarelo'):
    ps = [P('lápis', soft(rect(0, 8, 24, 100, 1), 1), col), P('ponta', tri(0, -56, 24, 22, 180, 1), 'bege'), P('grafite', tri(0, -62, 8, 10, 180, .5), 'preto'), P('borracha', rect(0, 66, 24, 14, 3), 'rosa'), P('metal', rect(0, 56, 24, 8, 0), 'cinza')]
    ps[0].geom = rect(0, 8, 24, 100, 1)
    return M(title, 'Casa e Objetos', ps, 'azulc', 'Escola')

def livro():
    ps = [P('capa', soft(rect(0, 0, 70, 90, 5), 2), 'vermelho'), P('páginas', rect(4, 0, 60, 82, 3), 'branco'), P('lombada', rect(-32, 0, 8, 90, 0), 'marromesc'), P('marca-página', rect(18, -50, 6, 22, 0), 'amarelo')]
    ps[3].geom = U(rect(20, -46, 7, 30, 0))
    return M('Livro', 'Casa e Objetos', ps+[P('estrela', star(6, 8, 14, 6), 'mostarda')], 'amarelo', 'Leitura')

def lampada():
    ps = [P('lâmpada', soft(U(circ(0, 22, 32), tri(0, -16, 38, 28, 180, 2)), 4), 'amarelo'), P('rosca', U(rect(0, -34, 28, 8, 2), rect(0, -44, 24, 8, 2)), 'cinza'), P('ponta', circ(0, -52, 6), 'cinzaesc'), P('filamento', thick(curve([(-8, -26), (-8, 8), (-4, 14), (0, 8), (4, 14), (8, 8), (8, -26)]), 2.4), 'laranja'), P('raios', U(*[rot(rect(0, 56, 3.4, 12, 1), a, (0, 22)) for a in (-60, -30, 0, 30, 60)]), 'mostarda')]
    return M('Lâmpada', 'Casa e Objetos', ps, 'marinho', 'Ideias')

def violao():
    body = soft(U(circ(0, -30, 30), circ(0, 6, 22)), 8)
    ps = [P('braço', rect(0, 52, 12, 70, 1), 'marromesc'), P('cabeça', rect(0, 92, 18, 22, 3), 'marrom'), P('corpo', body, 'laranja'), P('boca', circ(0, -22, 12), 'preto'), P('cavalete', rect(0, -48, 24, 6, 2), 'marromesc'), P('corda', U(*[thick(LineString([(dx, -48), (dx, 90)]), 1) for dx in (-3, -1, 1, 3) if False]), 'cinza'), P('tarraxa', U(*[circ(sx*13, 88+i*6, 2.6) for sx in (-1, 1) for i in range(3)]), 'cinza')]
    ps[5].geom = U(*[thick(LineString([(dx, -48), (dx, 88)]), 0.8) for dx in (-3, -1, 1, 3)])
    ps[4].geom = rect(0, -46, 24, 6, 2)
    return M('Violão', 'Casa e Objetos', ps, 'amarelo', 'Música')

def tambor():
    ps = [P('tambor', rect(0, -6, 82, 52, 4), 'vermelho'), P('pele', ell(0, 20, 41, 11), 'branco'), P('zigue-zague', thick(LineString([(-40+i*10, -28 if i % 2 == 0 else 8) for i in range(9)]), 3), 'amarelo'), P('baqueta', U(thick(LineString([(-46, 50), (-12, 28)]), 4), thick(LineString([(46, 50), (12, 28)]), 4)), 'marrom'), P('ponta', U(circ(-12, 28, 5), circ(12, 28, 5)), 'laranja')]
    ps[1].geom = ell(0, 20, 41, 12)
    return M('Tambor', 'Casa e Objetos', ps, 'azulc', 'Música')

def trompete():
    ps = [P('tubo', thick(LineString([(-60, 6), (20, 6), (20, -14), (-40, -14)]), 8), 'mostarda'), P('campana', soft(Polygon([(20, 14), (20, -22), (62, -42), (62, 34)]), 2), 'amarelo'), P('boca', rect(-64, 6, 10, 12, 2), 'mostarda'), P('pistão', U(*[rect(-24+i*14, 24, 7, 20, 2) for i in range(3)]), 'cinza'), P('botão', U(*[circ(-24+i*14, 38, 4.4) for i in range(3)]), 'azul')]
    return M('Trompete', 'Casa e Objetos', ps, 'rosa', 'Música')

def cadeira():
    ps = [P('encosto', soft(rect(-18, 24, 12, 66, 3), 2), 'marrom'), P('assento', soft(rect(0, -8, 64, 12, 3), 2), 'marrom'), P('perna', U(rect(-26, -42, 9, 56, 1), rect(26, -42, 9, 56, 1)), 'marromesc'), P('almofada', rect(2, 0, 50, 8, 3), 'vermelho')]
    ps[0].geom = U(rect(-24, 22, 10, 74, 2), rect(-24, 40, 10, 6, 0)); ps[2].geom = U(rect(-24, -34, 9, 54, 1), rect(24, -34, 9, 50, 1))
    return M('Cadeirinha', 'Casa e Objetos', ps, 'amarelo', 'Casa')

def cama():
    ps = [P('cabeceira', soft(rect(-48, 4, 10, 64, 3), 2), 'marrom'), P('colchão', soft(rect(2, -12, 96, 24, 6), 2), 'branco'), P('cobertor', soft(rect(18, -10, 64, 24, 6), 2), 'azul'), P('travesseiro', soft(rect(-30, 6, 28, 12, 6), 2), 'rosa'), P('pé', U(rect(-48, -42, 8, 14, 1), rect(48, -42, 8, 14, 1)), 'marrom'), P('estrela', star(10, -8, 7, 3), 'amarelo')]
    return M('Caminha', 'Casa e Objetos', ps, 'lilas', 'Rotina do sono')

def escova():
    ps = [P('cabo', soft(rect(-14, 0, 78, 14, 6), 2), 'azul'), P('cabeça', soft(rect(40, 0, 32, 20, 6), 2), 'azulc'), P('cerdas', U(*[rect(30+i*6, 20, 3.4, 12, 1) for i in range(5)]), 'branco'), P('creme', soft(U(ell(60, 40, 16, 6), ell(48, 40, 6, 6)), 1), 'verde'), P('bolhas', U(circ(-30, 20, 5), circ(-16, 30, 3.6)), 'azulc')]
    ps[2].geom = U(*[rect(30+i*6, 14, 3.6, 12, 1) for i in range(5)]); ps[3].geom = rot(ell(40, 26, 18, 4), 0, (40, 26)); ps[3].color = 'turquesa'
    return M('Escova de Dentes', 'Casa e Objetos', ps, 'rosa', 'Higiene')

def patinho_banho():
    ps = [P('corpo', U(ell(0, -10, 40, 28), tri(-38, 0, 18, 22, 80, 2)), 'amarelo'), P('cabeça', circ(22, 28, 20), 'amarelo'), P('bico', ell(44, 26, 11, 6), 'laranja'), P('asa', rot(ell(-8, -6, 18, 10), 12, (-8, -6)), 'mostarda'), P('olho', circ(28, 34, 2.4), 'preto'), P('bolhas', U(circ(-30, 40, 7), circ(-44, 52, 5), circ(-20, 56, 4)), 'azulc'), P('água', ell(0, -42, 60, 8), 'azul')]
    return M('Patinho de Banho', 'Casa e Objetos', ps, 'turquesa', 'Hora do banho')

def sabonete_bolhas():
    return None

def telefone():
    ps = [P('telefone', soft(rect(0, 0, 50, 90, 10), 2), 'preto'), P('tela', soft(rect(0, 4, 40, 66, 4), 2), 'azulc'), P('botão', circ(0, -38, 5), 'cinza'), P('ícone', U(*[soft(rect(-12+(i % 3)*12, 30-(i//3)*14, 9, 9, 3), 1) for i in range(6)]), 'branco')]
    ps[3].color = 'amarelo'
    return M('Celular', 'Casa e Objetos', ps, 'rosa', 'Tecnologia')

def camera():
    ps = [P('câmera', soft(rect(0, -4, 90, 56, 8), 2), 'cinzaesc'), P('topo', U(rect(-26, 28, 22, 10, 3), rect(26, 26, 16, 7, 2)), 'cinza'), P('lente (aro)', circ(0, -4, 22), 'cinza'), P('lente', circ(0, -4, 15), 'azul'), P('brilho', circ(-5, 2, 4), 'branco'), P('flash', rect(-32, 14, 14, 8, 2), 'amarelo')]
    return M('Câmera Fotográfica', 'Casa e Objetos', ps, 'amarelo', 'Tecnologia')

def regador():
    ps = [P('bico', thick(LineString([(30, -6), (62, 30)]), 7), 'azul'), P('chuveiro', rot(ell(66, 34, 8, 12), -20, (66, 34)), 'azulc'), P('alça', thick(arc_line(-4, 4, 40, 0, 180), 5), 'azul'), P('regador', soft(Polygon([(-32, 32), (32, 32), (38, -40), (-38, -40)]), 6), 'azul'), P('gotas', U(*[circ(x, y, 2.8) for x, y in [(70, 14), (76, 6), (66, 4), (74, -6)]]), 'azulc'), P('flor', circ(-10, 0, 10), 'amarelo')]
    ps[2].geom = thick(arc_line(0, 28, 34, 20, 160), 5)
    return M('Regador', 'Casa e Objetos', ps, 'verde', 'Jardinagem')

def martelo():
    ps = [P('cabo', rect(0, -14, 12, 90, 3), 'marrom'), P('cabeça', soft(rect(0, 44, 64, 24, 3), 2), 'cinza'), P('garra', soft(Polygon([(32, 36), (56, 50), (32, 52)]), 1), 'cinza')]
    ps[2].geom = soft(Polygon([(-30, 34), (-58, 22), (-58, 28), (-30, 54)]), 1)
    return M('Martelo', 'Casa e Objetos', ps, 'amarelo', 'Profissões')

OBJ = [casa, lambda: casa('Casa Rosa', 'rosa', 'roxo', 'menta', 'azul'), lambda: casa('Casa Azul', 'azulc', 'marinho', 'amarelo', 'vermelho'), celeiro, castelo, barraca, farol, chave, coroa, lambda: coroa('Coroa de Princesa', 'rosa', 'azul', 'lilas'), guardachuva, lambda: guardachuva('Guarda-chuva Azul', 'azul', 'amarelo'),
       bota, camiseta, lambda: camiseta('Camiseta Listrada', 'branco', 'azul', 'rosa'), calca, vestido, lambda: vestido('Vestido Amarelo', 'amarelo', 'azulc'), meias, chapeu, oculos, relogio_parede, presente, lambda: presente('Presente Azul', 'azul', 'rosa', 'amarelo'), bola, pipa,
       mamadeira, chupeta, sapatinho, lambda: sapatinho('Sapatinho Azul', 'azulc'), luva, cachecol, mochila, lapis, lambda: lapis('Lápis Azul', 'azul'), livro, lampada, violao, tambor, trompete, cadeira, cama, escova, patinho_banho, telefone, camera, regador, martelo]
