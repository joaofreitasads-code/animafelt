"""Atividades de quiet book, emoções, fantasia e datas festivas."""
from core import *
from m_nature_food import P, kawaii, face_marks
from m_basic import letter_geom

def A(title, parts, base, skill, kind, extras=None, cat='Atividades'):
    return Motif(title, cat, parts, base, skill, extras, kind)

def letter_at(ch, x, y, h=14):
    g = letter_geom(ch, h)
    x0, y0, x1, y1 = g.bounds
    return move(g, x-(x0+x1)/2, y-(y0+y1)/2)

def apple(x, y, r=14): return U(circ(x-r*0.35, y, r*0.7), circ(x+r*0.35, y, r*0.7), ell(x, y-r*0.15, r, r*0.8))

# ---------------- ATIVIDADES ----------------
def abc_tree():
    pts = [(-30, 26), (4, 40), (-12, 4), (30, 10)]
    ps = [P('tronco', soft(Polygon([(-9, -64), (9, -64), (6, -4), (14, 12), (4, 12), (0, 2), (-4, 12), (-14, 12), (-6, -4)]), 1.5), 'marrom'), P('copa', U(circ(0, 30, 44), circ(-34, 14, 28), circ(34, 14, 28), circ(0, 44, 28)), 'verde'),
          P('maçã', U(*[apple(x, y, 15) for x, y in pts]), 'vermelho'), P('letra A', letter_at('A', *pts[0]), 'branco'), P('letra B', letter_at('B', *pts[1]), 'branco'), P('letra C', letter_at('C', *pts[2]), 'branco'), P('letra D', letter_at('D', *pts[3]), 'branco'),
          P('cabinho', U(*[thick(LineString([(x, y+11), (x+1, y+17)]), 2) for x, y in pts]), 'marromesc')]
    return A('Árvore do ABC', ps, 'azulc', 'Letras e velcro', 'velcro', ['velcro (4 pares) para fixar as maçãs'])

def lagarta_cores():
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azul', 'roxo']
    ps = [P('gomo '+PALETTE[c][1], circ(-60+i*20, -4+(7 if i % 2 else 0), 12), c) for i, c in enumerate(cols)]
    ps += [P('cabeça', circ(64, 2, 16), 'lima'), P('olho', U(circ(68, 8, 2.6), circ(58, 8, 2.6)), 'preto'), P('antena', U(thick(curve([(58, 18), (54, 32), (46, 36)]), 1.8), thick(curve([(68, 18), (72, 32), (80, 34)]), 1.8)), 'verdees'),
           P('sorriso', circ(63, -2, 5), 'rosa'), P('folha', rot(ell(0, -34, 60, 9), -4, (0, -34)), 'verdees')]
    ps[-2].geom = circ(63, -3, 3.5)
    return A('Lagarta das Cores', ps, 'bege', 'Cores e padrões', 'velcro', ['velcro (6 pares)'])

def casaco_botoes():
    ps = [P('casaco', soft(U(rect(0, 0, 76, 100, 4), rect(-48, 30, 18, 52, 8), rect(48, 30, 18, 52, 8)), 3), 'lilas'), P('gola', U(tri(-12, 46, 22, 22, -30, 2), tri(12, 46, 22, 22, 30, 2)), 'amarelo'), P('barra', rect(0, -44, 76, 12, 0), 'roxo'),
          P('botão', U(*[circ(0, 30-i*22, 6) for i in range(4)]), 'amarelo'), P('bolso', U(rect(-24, -18, 20, 16, 2), rect(24, -18, 20, 16, 2)), 'roxo'), P('casa de botão', U(*[rect(-9, 30-i*22, 12, 2.6, 1) for i in range(4)]), 'preto')]
    ps[0].geom = soft(U(rect(0, 0, 76, 100, 4), rect(-48, 20, 18, 60, 8), rect(48, 20, 18, 60, 8)), 3)
    ps[2].geom = rect(0, -46, 76, 8, 0)
    ps[5].geom = U(*[rect(-9, 30-i*22, 11, 2.4, 1) for i in range(4)])
    return A('Abotoar o Casaco', ps, 'azulc', 'Abotoar (coordenação fina)', 'botoes', ['4 botões médios (2 cm)'])

def carteira():
    ps = [P('carteira', soft(rect(0, -8, 100, 80, 6), 2), 'lilas'), P('aba', soft(rect(0, 40, 100, 30, 6), 2), 'roxo'), P('cartão', U(soft(rect(-20, 4, 38, 24, 3), 1), soft(rect(14, 12, 38, 24, 3), 1)), 'branco'), P('cédula', soft(rect(0, -8, 52, 26, 2), 1), 'verde'),
          P('moeda', U(circ(-30, -34, 9), circ(-8, -34, 9), circ(14, -34, 9)), 'mostarda'), P('fecho', rect(0, 24, 18, 6, 2), 'amarelo')]
    return A('Carteira com Velcro', ps, 'rosa', 'Velcro e dinheiro', 'velcro', ['velcro (1 par)', 'botão para as moedas (opcional)'])

def celeiro_bichos():
    ps = [P('celeiro', soft(Polygon([(-52, -50), (52, -50), (52, 14), (30, 40), (0, 52), (-30, 40), (-52, 14)]), 3), 'vermelho'), P('porta (esquerda)', rect(-12, -26, 22, 46, 1), 'branco'), P('porta (direita)', rect(12, -26, 22, 46, 1), 'branco'),
          P('janela', rect(0, 26, 18, 14, 2), 'branco'), P('porta (cruz)', U(*[thick(LineString([(-22, -48), (-2, -4)]), 2.4), thick(LineString([(-2, -48), (-22, -4)]), 2.4), thick(LineString([(2, -48), (22, -4)]), 2.4), thick(LineString([(22, -48), (2, -4)]), 2.4)]), 'vermelho'),
          P('vaquinha', U(ell(0, -28, 12, 10), circ(-12, -22, 7)), 'preto'), P('feno', rect(0, -54, 120, 8, 3), 'amarelo'), P('grama', rect(0, -60, 130, 8, 2), 'verde')]
    ps[5].geom = U(ell(0, -30, 12, 8), circ(-12, -22, 6)); ps[5].color = 'branco'; ps[5].name = 'bichinho (dentro)'
    ps[6].geom = rect(0, -58, 126, 8, 2); ps[7].geom = rect(0, -64, 130, 6, 2)
    return A('Celeiro dos Bichos', ps, 'azulc', 'Abrir e fechar portas', 'mover', ['velcro para as portas'])

def bolso_ziper():
    ps = [P('casinha', soft(rect(0, -14, 90, 70, 3), 2), 'amarelo'), P('telhado', soft(Polygon([(-56, 24), (56, 24), (0, 70)]), 3), 'vermelho'), P('abertura (zíper)', rect(0, -14, 54, 6, 3), 'preto'), P('puxador', U(circ(22, -14, 4)), 'cinza'),
          P('janela', U(rect(-32, 6, 16, 16, 2), rect(32, 6, 16, 16, 2)), 'azulc'), P('tesouro', circ(0, -34, 8), 'mostarda')]
    ps[2].geom = rect(0, -14, 56, 5, 2)
    ps[5].geom = star(0, -34, 8, 3.4)
    return A('Casinha com Zíper', ps, 'menta', 'Abrir e fechar zíper', 'ziper', ['1 zíper de 15 cm', 'forro de feltro (bolso)'])

def cinto_fivela():
    ps = [P('cinto', soft(rect(10, 0, 116, 15, 3), 1), 'marrom'), P('fivela', soft(rect(-60, 0, 30, 32, 4), 2).difference(rect(-60, 0, 18, 20, 2)), 'cinza'), P('barra da fivela', rect(-60, 0, 4, 20, 1), 'cinza'),
          P('furo', U(*[circ(0+i*16, 0, 2.4) for i in range(5)]), 'marromesc'), P('passador', soft(rect(-28, 0, 9, 22, 2), 1), 'marromesc'), P('estrela', U(star(30, 24, 7, 3), star(50, 24, 7, 3)), 'amarelo')]
    ps[5].geom = U(star(26, 28, 7, 3), star(46, 28, 7, 3)); ps[5].name = 'estrela (decoração)'
    return A('Cinto com Fivela', ps, 'amarelo', 'Fivelas e ajustes', 'fivela', ['fivela de 3 cm'])

def sapato_cadarco():
    sh = soft(U(rect(-22, 14, 46, 64, 6), rect(8, -28, 80, 30, 14)), 4)
    ps = [P('sapato', sh, 'vermelho'), P('sola', rect(8, -46, 82, 7, 3), 'branco'), P('biqueira', circ(40, -26, 16).intersection(sh), 'branco'), P('casa do cadarço', U(*[circ(sx*8-8, 40-i*13, 2.6) for sx in (-1, 1) for i in range(4)]), 'preto'),
          P('cadarço', U(thick(curve([(-8, 20), (4, 28), (-20, 34), (-8, 46)]), 2.6), thick(LineString([(-18, 46), (-8, 34)]), 2.6)), 'amarelo')]
    ps[1].geom = rect(8, -44, 82, 6, 2).intersection(sh.buffer(2)); ps[3].geom = U(*[circ(sx*8-8, 40-i*13, 2.2) for sx in (-1, 1) for i in range(4)])
    ps[4].geom = U(thick(LineString([(-16, 40), (-0, 27)]), 2.6), thick(LineString([(0, 40), (-16, 27)]), 2.6)); ps[4].marks = []
    return A('Sapato de Cadarço', ps, 'azulc', 'Amarrar o cadarço', 'cadarco', ['1 cadarço de 60 cm'])

def laco_presente():
    ps = [P('caixa', rect(0, -10, 84, 64, 2), 'azul'), P('fita (vertical)', rect(0, -10, 14, 64, 0), 'amarelo'), P('laço (esq.)', rot(ell(-18, 36, 18, 11), 22, (-18, 36)), 'amarelo'), P('laço (dir.)', rot(ell(18, 36, 18, 11), -22, (18, 36)), 'amarelo'), P('nó', circ(0, 30, 6), 'mostarda'),
          P('ponta (esq.)', rot(rect(-8, 14, 9, 28, 1), 14, (-8, 14)), 'amarelo'), P('ponta (dir.)', rot(rect(8, 14, 9, 28, 1), -14, (8, 14)), 'amarelo')]
    return A('Laço do Presente', ps, 'rosa', 'Aprender a dar laço', 'laco', ['fita de cetim 50 cm'])

def tranca():
    ps = [P('cabeça', circ(0, 38, 28), 'pessego'), P('cabelo', U(circ(0, 42, 30).intersection(box(-34, 36, 34, 74)), rect(-26, 26, 10, 28, 4), rect(26, 26, 10, 28, 4)), 'marromesc'), P('fio 1', rect(-14, -30, 12, 80, 5), 'marrom'), P('fio 2', rect(0, -30, 12, 80, 5), 'mostarda'), P('fio 3', rect(14, -30, 12, 80, 5), 'laranja'),
          P('olho', U(circ(-9, 38, 2.4), circ(9, 38, 2.4)), 'preto'), P('elástico', rect(0, -34, 44, 7, 3), 'rosa')]
    ps[1].geom = U(circ(0, 44, 30).intersection(box(-34, 40, 34, 76)), rect(-27, 30, 9, 26, 4), rect(27, 30, 9, 26, 4))
    ps[2].geom = rect(-14, -22, 12, 64, 5); ps[3].geom = rect(0, -22, 12, 64, 5); ps[4].geom = rect(14, -22, 12, 64, 5)
    return A('Trança da Menina', ps, 'lilas', 'Trançar', 'laco', ['3 tiras de lã ou fita para trançar'])

def flores_pressao():
    cols = ['rosa', 'amarelo', 'azulc', 'lilas']
    ps = [P('flor '+PALETTE[c][1], U(*[circ(-45+i*30+11*math.cos(math.radians(a+90)), 6+11*math.sin(math.radians(a+90)), 8.5) for a in range(0, 360, 72)]), c) for i, c in enumerate(cols)]
    ps += [P('miolo', U(*[circ(-45+i*30, 6, 6.5) for i in range(4)]), 'laranja'), P('caule', U(*[thick(LineString([(-45+i*30, -6), (-45+i*30, -40)]), 4) for i in range(4)]), 'verdees'), P('vaso', soft(Polygon([(-60, -38), (60, -38), (52, -64), (-52, -64)]), 3), 'marrom')]
    return A('Flores de Pressão', ps, 'azulc', 'Botão de pressão', 'pressao', ['4 botões de pressão (macho/fêmea)'])

def relogio_ponteiros():
    ps = [P('relógio', circ(0, 0, 56), 'azul'), P('mostrador', circ(0, 0, 47), 'branco'), P('marca', U(*[rot(rect(0, 41, 3, 8, 1), a*30, (0, 0)) for a in range(12)]), 'preto')]
    nums = [(math.cos(math.radians(90-a*30))*33, math.sin(math.radians(90-a*30))*33, str((a-1) % 12+1)) for a in range(1, 13)]
    ps.append(P('número', U(*[letter_at(t, x, y, 9) for x, y, t in nums]), 'marinho'))
    ps += [P('ponteiro (hora)', U(thick(LineString([(0, 0), (0, 20)]), 5), tri(0, 24, 10, 10, 0, .5)), 'vermelho'), P('ponteiro (minuto)', U(thick(LineString([(0, 0), (0, 32)]), 3.4), tri(0, 36, 8, 10, 0, .5)), 'verdees'), P('centro', circ(0, 0, 4), 'preto')]
    return A('Relógio de Ponteiros', ps, 'amarelo', 'Aprender as horas', 'mover', ['botão de pressão ou ilhós para os ponteiros'])

def calendario():
    dias = ['D', 'S', 'T', 'Q', 'Q', 'S', 'S']
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azulc', 'azul', 'roxo']
    ps = [P('quadro', soft(rect(0, 0, 124, 96, 4), 2), 'branco'), P('topo', rect(0, 40, 124, 18, 0), 'vermelho')]
    ps[1].geom = rect(0, 44, 124, 18, 0).intersection(ps[0].geom)
    for i, (d, c) in enumerate(zip(dias, cols)):
        ps.append(P(f'bolso dia {i+1}', rect(-54+i*18, 8, 15, 56, 3), c))
    ps.append(P('letra do dia', U(*[letter_at(d, -54+i*18, 36, 8) for i, d in enumerate(dias)]), 'preto'))
    ps.append(P('cartão do dia', U(*[circ(-54+i*18, 14, 5.5) for i in range(7)]), 'amarelo'))
    return A('Dias da Semana', ps, 'rosa', 'Dias da semana', 'velcro', ['velcro e botões para marcar o dia'])

def previsao():
    ps = [P('quadro', soft(rect(0, 0, 120, 100, 6), 2), 'azulc'), P('sol', U(circ(-34, 18, 18), *[rot(tri(-34, 44, 7, 11, 0, 1), a, (-34, 18)) for a in range(0, 360, 45)]), 'amarelo'), P('nuvem', U(circ(26, 28, 14), circ(40, 24, 11), circ(14, 22, 10), rect(28, 20, 40, 10, 5)), 'branco'),
          P('chuva', U(*[soft(U(circ(x, y-1.5, 3.4), tri(x, y+2.5, 7, 8, 0, .4)), .4) for x, y in [(16, -2), (28, -10), (40, -2), (22, -22), (34, -28)]]), 'azul'), P('flocos', U(*[star(-40+i*20, -34, 7, 3, 6, 90, .5) for i in range(4)]), 'branco'), P('vento', U(thick(curve([(-50, -8), (-36, -4), (-24, -12), (-14, -6)]), 3)), 'cinza')]
    return A('Previsão do Tempo', ps, 'marinho', 'Clima', 'velcro', ['velcro (4 pares)'])

def abaco():
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azul']
    ps = [P('moldura', soft(rect(0, 0, 124, 100, 6), 2), 'marrom')]
    for r, c in enumerate(cols):
        ps.append(P('haste', rect(0, 36-r*18, 112, 3, 1), 'marromesc')) if False else None
    ps.append(P('haste', U(*[rect(0, 36-r*18, 112, 3, 1) for r in range(5)]), 'marromesc'))
    for r, c in enumerate(cols):
        ps.append(P(f'conta {PALETTE[c][1]}', U(*[circ(-46+i*11.5, 36-r*18, 5.4) for i in range(5)]), c))
    ps[0].geom = soft(rect(0, 0, 124, 100, 6), 2).difference(rect(0, 0, 112, 88, 3))
    return A('Ábaco de Contas', ps, 'bege', 'Contagem até 5', 'contagem', ['contas de feltro ou botões'])

def jogo_velha():
    g = U(rect(-14, 0, 5, 96, 2), rect(14, 0, 5, 96, 2), rect(0, -14, 96, 5, 2), rect(0, 14, 96, 5, 2))
    xs = U(*[U(rot(rect(0, 0, 4.5, 22, 2), 45, (0, 0)), rot(rect(0, 0, 4.5, 22, 2), -45, (0, 0))) for _ in range(1)])
    ps = [P('tabuleiro', g, 'marrom'), P('peça X', U(*[move(xs, x, y) for x, y in [(-28, 28), (0, 0), (28, -28), (28, 28), (0, -28)][:5]]), 'vermelho'), P('peça O', U(*[circ(x, y, 10).difference(circ(x, y, 6)) for x, y in [(-28, 0), (-28, -28), (0, 28), (28, 0)]]), 'azul')]
    ps[1].qty = 1; ps[2].qty = 1
    return A('Jogo da Velha', ps, 'amarelo', 'Estratégia', 'velcro', ['velcro (para as peças)'])

def labirinto():
    path = thick(LineString([(-48, -44), (-48, 36), (-16, 36), (-16, -20), (16, -20), (16, 36), (48, 36), (48, -44)]), 12)
    ps = [P('caminho', path, 'amarelo'), P('moldura', rect(0, 0, 124, 104, 6).difference(rect(0, 0, 112, 92, 4)), 'azul'), P('início', circ(-48, -44, 9), 'verde'), P('fim', star(48, -44, 10, 4.2), 'vermelho'), P('bolinha', circ(-48, -26, 5), 'laranja')]
    return A('Labirinto', ps, 'lilas', 'Atenção e foco', 'contagem', ['botão grande (a bolinha) e fio de lã'])

def memoria():
    pairs = [('maçã', 'vermelho'), ('sol', 'amarelo'), ('folha', 'verde'), ('gota', 'azul'), ('estrela', 'laranja'), ('coração', 'rosaesc')]
    ps = []
    for i, (n, c) in enumerate(pairs):
        r, k = divmod(i, 3)
        x, y = -40+k*40, 24-r*50
        ps.append(P(f'cartão ({n})', soft(rect(x, y, 34, 42, 4), 2), 'branco'))
    sym = U(circ(-40, 24, 10), circ(0, 24, 8), ell(40, 24, 6, 12, 30), soft(U(circ(-40, -26, 7), tri(-40, -18, 14, 18, 0, .5)), .5), star(0, -26, 11, 4.6), heart(40, -26, 20))
    ps.append(P('figura', sym, 'vermelho'))
    ps[-1].geom = sym
    ps[-1].name = 'figuras (6 tipos)'
    return A('Jogo da Memória', ps, 'azulc', 'Memória visual', 'velcro', ['velcro (6 pares) • pode costurar 12 cartões (2 de cada)'])

def formas_puzzle():
    shapes = [(circ, 'círculo', 'vermelho'), ]
    ps = [P('base', rect(0, 0, 124, 90, 5), 'bege'), P('círculo', circ(-40, 20, 18), 'vermelho'), P('quadrado', rect(0, 20, 34, 34, 3), 'azul'), P('triângulo', tri(40, 20, 38, 34, 0, 2), 'amarelo'),
          P('estrela', star(-40, -26, 20, 8), 'laranja'), P('coração', heart(0, -26, 36), 'rosaesc'), P('losango', soft(Polygon([(40, -48), (58, -26), (40, -4), (22, -26)]), 2), 'verde')]
    ps[0].geom = rect(0, 0, 124, 90, 5).difference(U(circ(-40, 20, 20), rect(0, 20, 36, 36, 3), tri(40, 20, 41, 37, 0, 2), star(-40, -26, 22, 9), heart(0, -26, 39), soft(Polygon([(40, -51), (61, -26), (40, -1), (19, -26)]), 2)))
    return A('Quebra-cabeça de Formas', ps, 'menta', 'Formas e encaixe', 'geral', ['(o recorte da base = molde da peça + 2 mm)'])

def casa_janelas():
    ps = [P('casa', rect(0, -10, 96, 80, 2), 'rosa'), P('telhado', soft(Polygon([(-60, 30), (60, 30), (0, 74)]), 3), 'roxo'), P('porta (aberta)', rect(0, -30, 24, 38, 1), 'marrom'), P('janela', U(rect(-30, 6, 22, 22, 1), rect(30, 6, 22, 22, 1)), 'azulc'), P('morador', U(circ(-30, 8, 7), circ(30, 8, 7)), 'pessego'),
          P('maçaneta', circ(6, -30, 2), 'amarelo'), P('venezianas', U(rect(-47, 6, 8, 22, 1), rect(-13, 6, 8, 22, 1), rect(13, 6, 8, 22, 1), rect(47, 6, 8, 22, 1)), 'verde')]
    ps[3].geom = U(rect(-30, 6, 22, 22, 1), rect(30, 6, 22, 22, 1))
    return A('Casa de Abrir', ps, 'amarelo', 'Abrir portas e janelas', 'mover', ['velcro/botões de pressão nas aberturas'])

def aquario():
    ps = [P('aquário', soft(rect(0, 0, 112, 90, 8), 2), 'azulc'), P('areia', rect(0, -40, 112, 10, 0), 'bege'), P('alga', U(*[thick(curve([(x, -40), (x+6, -22), (x-4, -6), (x+4, 8)]), 5) for x in (-44, 44)]), 'verde'),
          P('peixe', U(ell(-12, 14, 16, 10), tri(-34, 14, 18, 20, 90, 1.5)), 'laranja'), P('peixe (2)', U(ell(24, -6, 14, 9), tri(44, -6, 16, 18, -90, 1.5)), 'amarelo'), P('bolhas', U(circ(0, 36, 4), circ(8, 26, 3), circ(-8, 28, 3)), 'branco'), P('olho', U(circ(-5, 16, 1.8), circ(18, -4, 1.6)), 'preto')]
    ps[0].geom = soft(rect(0, 0, 112, 90, 8), 2); ps[1].geom = rect(0, -38, 112, 14, 0).intersection(ps[0].geom)
    return A('Aquário', ps, 'azul', 'Vida marinha e velcro', 'velcro', ['velcro (peixes soltos)'])

def vestir_boneco():
    ps = [P('cabeça', circ(0, 52, 18), 'pessego'), P('cabelo', circ(0, 56, 19).intersection(box(-24, 52, 24, 80)), 'marromesc'), P('corpo', soft(rect(0, 10, 34, 56, 6), 2), 'pessego'), P('perna', U(rect(-9, -42, 12, 40, 5), rect(9, -42, 12, 40, 5)), 'pessego'),
          P('olho', U(circ(-6, 52, 2), circ(6, 52, 2)), 'preto'), P('camiseta', soft(rect(0, 12, 38, 40, 4), 2), 'vermelho'), P('shorts', soft(rect(0, -20, 38, 24, 3), 2), 'azul'), P('sapato', U(rect(-9, -64, 14, 8, 3), rect(9, -64, 14, 8, 3)), 'marrom')]
    ps[1].geom = circ(0, 56, 19).intersection(box(-24, 54, 24, 80))
    ps[3].geom = U(rect(-9, -38, 11, 44, 5), rect(9, -38, 11, 44, 5))
    ps[7].geom = U(rect(-9, -62, 14, 7, 3), rect(9, -62, 14, 7, 3))
    ps.append(P('braço', U(rect(-26, 12, 9, 40, 4), rect(26, 12, 9, 40, 4)), 'pessego'))
    ps.append(P('vestido', soft(Polygon([(-14, 28), (14, 28), (30, -30), (-30, -30)]), 3), 'rosa'))
    return A('Vestir o Boneco', ps, 'amarelo', 'Vestir e autonomia', 'velcro', ['velcro (1 par por roupa)'])

def pizza_montar():
    ps = [P('massa', circ(0, 0, 54), 'mostarda'), P('molho', circ(0, 0, 46), 'vermelho'), P('queijo', blob(0, 0, 42, 42, .06, 7), 'amarelo'), P('pepperoni', U(*[circ(x, y, 7) for x, y in [(-18, 16), (14, 20), (-6, -6), (22, -14), (-26, -20)]]), 'goiaba'),
          P('cogumelo', U(*[U(circ(x, y, 5), rect(x, y-5, 3.4, 6, 0)) for x, y in [(-6, 30), (26, 4), (-24, -2)]]), 'bege'), P('azeitona', U(*[circ(x, y, 3.6).difference(circ(x, y, 1.4)) for x, y in [(8, -26), (-12, -34), (30, -22), (-32, 12)]]), 'preto'), P('folhinha', U(*[ell(x, y, 5, 2.4, a) for x, y, a in [(2, 8, 20), (-14, -16, 70), (18, -4, 120)]]), 'verde')]
    return A('Pizza para Montar', ps, 'vermelho', 'Montar e nomear', 'velcro', ['velcro (para cada ingrediente)'])

def pescaria():
    ps = [P('lago', ell(0, -10, 62, 42), 'azul'), P('peixe 1', U(ell(-26, 4, 13, 8), tri(-44, 4, 14, 16, 90, 1.2)), 'laranja'), P('peixe 2', U(ell(18, -12, 13, 8), tri(0, -12, 14, 16, -90, 1.2)), 'rosa'), P('peixe 3', U(ell(-4, -28, 13, 8), tri(-22, -28, 14, 16, 90, 1.2)), 'amarelo'),
          P('vara', thick(curve([(30, 70), (44, 50), (50, 30)]), 3), 'marrom'), P('linha', thick(LineString([(50, 30), (50, 4)]), 1), 'cinza'), P('anzol (ímã)', circ(50, 0, 5), 'vermelho'), P('olho', U(circ(-22, 6, 1.6), circ(22, -10, 1.6), circ(0, -26, 1.6)), 'preto'), P('boia', circ(-50, 18, 6), 'vermelho')]
    ps[7].geom = U(circ(-22, 6, 1.6), circ(22, -10, 1.6), circ(0, -26, 1.6))
    return A('Pescaria Magnética', ps, 'azulc', 'Coordenação e foco', 'velcro', ['ímãs pequenos (3) ou botões de pressão'])

def tamanhos():
    ps = [P('ursinho pequeno', U(circ(-48, -20, 14), circ(-58, -8, 5), circ(-38, -8, 5)), 'marrom'), P('ursinho médio', U(circ(-8, -10, 22), circ(-22, 8, 8), circ(6, 8, 8)), 'marrom'), P('ursinho grande', U(circ(46, 4, 30), circ(28, 30, 11), circ(64, 30, 11)), 'marrom'),
          P('barriga', U(circ(-48, -22, 8), circ(-8, -14, 12), circ(46, -2, 17)), 'bege'), P('olho', U(*[circ(x, y, r) for x, y, r in [(-52, -16, 1.8), (-44, -16, 1.8), (-14, -4, 2.4), (-2, -4, 2.4), (36, 12, 3), (56, 12, 3)]]), 'preto'), P('degrau', U(rect(-48, -42, 30, 6, 1), rect(-8, -42, 40, 6, 1), rect(46, -42, 52, 6, 1)), 'cinzaesc')]
    ps[5].geom = U(rect(-48, -40, 36, 5, 1), rect(-8, -40, 46, 5, 1), rect(46, -40, 56, 5, 1))
    return A('Pequeno, Médio e Grande', ps, 'amarelo', 'Comparar tamanhos', 'velcro', ['velcro (3 pares)'])

def semaforo():
    ps = [P('semáforo', soft(rect(0, 8, 46, 100, 8), 2), 'cinzaesc'), P('poste', rect(0, -60, 10, 24, 1), 'cinza'), P('luz vermelha', circ(0, 36, 14), 'vermelho'), P('luz amarela', circ(0, 8, 14), 'amarelo'), P('luz verde', circ(0, -20, 14), 'verde'), P('aro', U(circ(0, 36, 16.5), circ(0, 8, 16.5), circ(0, -20, 16.5)), 'preto')]
    ps[5].geom = U(*[circ(0, y, 17).difference(circ(0, y, 14)) for y in (36, 8, -20)]); ps[5].name = 'aro (3x)'
    return A('Semáforo', ps, 'azulc', 'Trânsito e cores', 'velcro', ['velcro (3 pares)'])

def mao_dedos():
    ps = [P('palma', soft(rect(0, -14, 62, 58, 14), 3), 'pessego')]
    fs = [(-34, 18, 42, -22), (-18, 38, 52, -8), (0, 44, 58, 0), (18, 38, 52, 8), (34, 16, 40, 22)]
    for i, (x, y0, h, a) in enumerate(fs):
        ps.append(P(f'dedo {i+1}', rot(rect(x, y0+h/2-4, 14, h, 7), -a*0.5, (x, y0)), 'pessego'))
    ps.append(P('unhas', U(*[circ(0, 0, 0.01) for _ in range(0)]) if False else U(*[rot(ell(x, y0+h-4, 5, 5), -a*0.5, (x, y0)) for x, y0, h, a in fs]), 'rosa'))
    ps.append(P('número', U(*[letter_at(str(i+1), -34+i*17, -14, 12) for i in range(5)]), 'marinho'))
    return A('Mão de Contar', ps, 'rosa', 'Contar até 5', 'contagem', ['botões ou velcro nas pontas dos dedos'])

def emocao(title, mouth, brows=0, tear=False, extra=None, col='amarelo', base='azulc'):
    ps = [P('rosto', circ(0, 0, 50), col), P('olho', U(circ(-17, 10, 4.5), circ(17, 10, 4.5)), 'preto'), P('bochecha', U(circ(-32, -8, 6), circ(32, -8, 6)), 'rosa')]
    ps[0].marks = mouth
    if brows:
        ps.append(P('sobrancelha', U(thick(LineString([(-26, 24+brows*4), (-10, 24-brows*4)]), 3.4), thick(LineString([(26, 24+brows*4), (10, 24-brows*4)]), 3.4)), 'marromesc'))
    if tear: ps.append(P('lágrima', U(*[soft(U(circ(x, y-1.5, 3.6), tri(x, y+3, 7.5, 9, 0, .4)), .4) for x, y in [(-22, -4), (22, -4)]]), 'azul'))
    if extra: ps += extra
    return A(title, ps, base, 'Emoções', 'velcro', ['velcro opcional (para trocar as expressões)'])

def emocoes():
    return [emocao('Emoção: Feliz', [arc_line(0, -4, 22, 200, 340)]),
            emocao('Emoção: Triste', [arc_line(0, -34, 16, 20, 160)], 1, True, base='azul'),
            emocao('Emoção: Bravo', [LineString([(-14, -24), (14, -24)])], -1, False, col='vermelho', base='amarelo'),
            emocao('Emoção: Surpreso', [], 0, False, [P('boca', ell(0, -22, 8, 12), 'marromesc')], base='lilas'),
            emocao('Emoção: Com Sono', [arc_line(0, -30, 10, 20, 160)], 0, False, [P('Zzz', U(letter_at('Z', 36, 46, 12), letter_at('Z', 50, 58, 9)), 'azul')], base='marinho'),
            emocao('Emoção: Apaixonado', [arc_line(0, -4, 20, 200, 340)], 0, False, [P('coração', U(heart(-34, 48, 14), heart(36, 44, 18)), 'vermelho'), P('olho de coração', U(heart(-17, 10, 12), heart(17, 10, 12)), 'vermelho')], base='rosa'),
            emocao('Emoção: Com Medo', [LineString([(-14, -28), (-7, -22), (0, -28), (7, -22), (14, -28)])], 1, False, col='lima', base='lilas')]

def contar_estrelas():
    ps = [P('faixa', soft(rect(0, 0, 128, 50, 6), 2), 'marinho')]
    for i in range(10):
        r, k = divmod(i, 5)
        ps.append(P('estrela', star(-48+k*24, 10-r*24, 10, 4.2), 'amarelo')) if False else None
    ps.append(P('estrela', U(*[star(-48+(i % 5)*24, 12-(i//5)*24, 10, 4.2, 5, 90, 1) for i in range(10)]), 'amarelo'))
    ps.append(P('número', U(*[letter_at(str(i+1) if i < 9 else '0', -48+(i % 5)*24, 12-(i//5)*24, 7) for i in range(10)]), 'marinho'))
    ps[0].geom = soft(rect(0, 0, 128, 60, 6), 2)
    return A('Contar até 10', ps, 'azulc', 'Contagem 1–10', 'contagem', ['velcro ou botões'])

def roda_cores():
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azul', 'roxo']
    ps = [P(f'fatia {PALETTE[c][1]}', Polygon([(0, 0)]+[(52*math.cos(math.radians(90-60*i-a*10)), 52*math.sin(math.radians(90-60*i-a*10))) for a in range(0, 7)]).buffer(0), c) for i, c in enumerate(cols)]
    ps.append(P('centro', circ(0, 0, 10), 'branco'))
    return A('Roda das Cores', ps, 'bege', 'Cores e frações', 'velcro', ['velcro (6 pares)'])

def coracao_quebra():
    h = heart(0, 0, 100)
    ps = [P('metade esquerda', h.intersection(Polygon([(-80, -80), (-2, -80), (6, -20), (-6, 10), (4, 40), (-4, 80), (-80, 80)])), 'vermelho'), P('metade direita', h.intersection(Polygon([(80, -80), (2, -80), (10, -20), (-2, 10), (8, 40), (0, 80), (80, 80)])), 'rosaesc')]
    return A('Coração Quebra-cabeça', ps, 'rosa', 'Encaixe e simetria', 'velcro', ['velcro ou botão de pressão'])

def dente():
    ps = [P('dente', soft(U(circ(-16, 22, 24), circ(16, 22, 24), rect(0, 10, 56, 24, 8), rect(-16, -28, 18, 44, 8), rect(16, -28, 18, 44, 8)), 3), 'branco'), P('cárie', circ(-12, 26, 7), 'marromesc'), P('brilho', ell(16, 32, 3, 8, 20), 'azulc'), P('bolhas', U(circ(38, 42, 5), circ(46, 54, 3.4)), 'azulc')]
    ps[0].marks = [arc_line(0, 4, 12, 200, 340)]
    return A('Dente Limpinho', ps+kawaii(0, 18, 1.0), 'rosa', 'Higiene bucal', 'velcro', ['velcro (a "cárie" sai com a escova)'])

def solar():
    pl = [('Sol', 24, 'amarelo', -56), ('Terra', 8, 'azul', -22), ('Marte', 6, 'vermelho', -4), ('Júpiter', 15, 'laranja', 20), ('Saturno', 12, 'mostarda', 48)]
    ps = [P(n, circ(x, 0, r), c) for n, r, c, x in pl]
    ps.append(P('anel', ell(48, 0, 22, 4.5, 15).difference(circ(48, 0, 12)), 'bege'))
    ps.append(P('estrela', U(star(-30, 38, 5, 2), star(10, -36, 6, 2.4), star(60, 36, 5, 2)), 'branco'))
    return A('Sistema Solar', ps, 'marinho', 'Ciências', 'velcro', ['velcro (5 pares)'])

def estacoes():
    ps = [P('tronco', rect(0, -22, 14, 56, 1), 'marrom'), P('copa verão', circ(-30, 36, 22), 'verde'), P('copa primavera', circ(30, 36, 22), 'rosa'), P('copa outono', circ(-30, -2, 22), 'laranja'), P('copa inverno', circ(30, -2, 22), 'branco')]
    ps[1].geom = ps[1].geom
    ps[0].geom = rect(0, -30, 14, 70, 1)
    return A('Árvore das Estações', ps, 'azulc', 'Estações do ano', 'velcro', ['velcro (4 copas intercambiáveis)'])

def cesta_frutas():
    ps = [P('alça', thick(arc_line(0, 10, 44, 20, 160), 5), 'marrom'), P('cesta', soft(Polygon([(-52, 10), (52, 10), (42, -50), (-42, -50)]), 6), 'bege', 1, [LineString([(-48, -10), (48, -10)]), LineString([(-45, -30), (45, -30)])]+[LineString([(-30+i*15, 10), (-26+i*13, -50)]) for i in range(5)]),
          P('maçã', circ(-26, 18, 14), 'vermelho'), P('laranja', circ(0, 22, 14), 'laranja'), P('banana', rot(ell(26, 22, 22, 7), 30, (26, 22)), 'amarelo'), P('folha', U(rot(ell(-26, 34, 8, 3), 30, (-26, 34))), 'verde')]
    return A('Cesta de Frutas', ps, 'menta', 'Classificar frutas', 'velcro', ['velcro (frutas soltas)'])

def botoes_coloridos():
    cols = ['vermelho', 'laranja', 'amarelo', 'verde', 'azul', 'roxo']
    ps = [P('base de botão '+PALETTE[c][1], circ(-48+i*19, 0, 9), c) for i, c in enumerate(cols)]
    ps.append(P('furo', U(*[circ(-48+i*19+dx, dy, 1.4) for i in range(6) for dx, dy in [(-2.6, -2.6), (2.6, -2.6), (-2.6, 2.6), (2.6, 2.6)]]), 'branco'))
    ps.append(P('casa de botão', U(*[rect(-48+i*19, -34, 11, 2.6, 1) for i in range(6)]), 'preto'))
    ps.append(P('faixa', rect(0, -34, 120, 22, 4), 'bege'))
    return A('Botões Coloridos', ps[:7]+[ps[8]], 'azulc', 'Abotoar', 'botoes', ['6 botões coloridos'])

def tapete():
    return None

ACT = [abc_tree, lagarta_cores, casaco_botoes, carteira, celeiro_bichos, bolso_ziper, cinto_fivela, sapato_cadarco, laco_presente, tranca, flores_pressao, relogio_ponteiros, calendario, previsao, abaco, jogo_velha,
       labirinto, memoria, formas_puzzle, casa_janelas, aquario, vestir_boneco, pizza_montar, pescaria, tamanhos, semaforo, mao_dedos, contar_estrelas, roda_cores, coracao_quebra, dente, solar, estacoes, cesta_frutas, botoes_coloridos]

# ---------------- FANTASIA E DATAS ----------------
def Fa(title, parts, base, skill='Faz de conta', kind='geral', extras=None): return Motif(title, 'Fantasia e Datas', parts, base, skill, extras, kind)

def fada():
    ps = [P('asa', U(ell(-26, 22, 22, 34, 30), ell(26, 22, 22, 34, -30), ell(-20, -8, 14, 20, -30), ell(20, -8, 14, 20, 30)), 'azulc'), P('cabelo', circ(0, 46, 20), 'amarelo'), P('vestido', soft(Polygon([(-8, 24), (8, 24), (30, -40), (-30, -40)]), 3), 'rosa'), P('cabeça', circ(0, 44, 15), 'pessego'),
          P('franja', circ(0, 50, 15.5).intersection(box(-20, 48, 20, 70)), 'amarelo'), P('olho', U(circ(-5, 44, 1.8), circ(5, 44, 1.8)), 'preto'), P('braço', U(thick(LineString([(-8, 20), (-24, 6)]), 5), thick(LineString([(8, 20), (26, 12)]), 5)), 'pessego'),
          P('varinha', thick(LineString([(26, 12), (40, 30)]), 2.4), 'marrom'), P('estrela', star(42, 36, 10, 4.2), 'amarelo'), P('perna', U(rect(-6, -50, 5, 14, 1), rect(6, -50, 5, 14, 1)), 'pessego')]
    ps[4].geom = circ(0, 50, 15.5).intersection(box(-20, 48, 20, 70))
    return Fa('Fada Madrinha', ps, 'lilas')

def sereia():
    ps = [P('cabelo', U(circ(0, 48, 18), rect(-18, 30, 8, 36, 4), rect(18, 30, 8, 36, 4)), 'vermelho'), P('cauda', soft(U(rect(0, -8, 26, 56, 8), ell(0, -34, 18, 24)), 4), 'turquesa'), P('barbatana', soft(U(ell(-20, -60, 20, 8, 25), ell(20, -60, 20, 8, -25), circ(0, -52, 6)), 2), 'lilas'),
          P('corpo', soft(rect(0, 22, 24, 34, 6), 2), 'pessego'), P('cabeça', circ(0, 46, 14), 'pessego'), P('top', U(circ(-6, 28, 7), circ(6, 28, 7)), 'rosa'), P('olho', U(circ(-5, 46, 1.8), circ(5, 46, 1.8)), 'preto'),
          P('escama', U(*[arc_line(0, 0, 0, 0, 1) for _ in range(0)]) if False else U(*[circ(x, y, 5).difference(circ(x, y-1.6, 5)) for x, y in [(-6, 4), (6, 4), (0, -4), (-6, -12), (6, -12), (0, -20)]]), 'verde'), P('concha', circ(0, 56, 0.1), 'branco')]
    ps[4].geom = circ(0, 46, 14); ps[7].geom = U(*[circ(x, y, 4.6).difference(circ(x, y+2, 4.6)) for x, y in [(-6, 6), (6, 6), (0, -2), (-6, -10), (6, -10), (0, -18)]])
    ps.pop(); ps[1].geom = soft(U(rect(0, 0, 26, 50, 8), ell(0, -28, 18, 22)), 4)
    ps[3].geom = soft(rect(0, 22, 24, 30, 6), 2)
    return Fa('Sereia', ps, 'azulc')

def princesa():
    ps = [P('vestido', soft(Polygon([(-12, 14), (12, 14), (52, -56), (-52, -56)]), 4), 'rosa'), P('corpete', soft(rect(0, 18, 24, 22, 4), 2), 'rosaesc'), P('cabeça', circ(0, 48, 15), 'pessego'), P('cabelo', U(circ(0, 50, 16.5).intersection(box(-20, 48, 20, 70)), rect(-18, 38, 7, 30, 3), rect(18, 38, 7, 30, 3)), 'amarelo'),
          P('coroa', U(tri(-9, 66, 7, 9, 0, .5), tri(0, 68, 7, 12, 0, .5), tri(9, 66, 7, 9, 0, .5), rect(0, 61, 24, 5, 0)), 'mostarda'), P('olho', U(circ(-5, 47, 1.8), circ(5, 47, 1.8)), 'preto'), P('bochecha', U(circ(-9, 42, 3), circ(9, 42, 3)), 'rosa'),
          P('cinto', rect(0, 6, 22, 4, 0), 'amarelo'), P('barra', rect(0, -52, 104, 8, 0), 'branco'), P('braço', U(rect(-16, 20, 6, 20, 3), rect(16, 20, 6, 20, 3)), 'pessego')]
    ps[8].geom = rect(0, -52, 104, 8, 0).intersection(ps[0].geom)
    return Fa('Princesa', ps, 'lilas')

def cavaleiro():
    ps = [P('escudo', soft(Polygon([(-34, 40), (34, 40), (34, -8), (0, -48), (-34, -8)]), 6), 'azul'), P('cruz', U(rect(0, 8, 10, 70, 0), rect(0, 18, 50, 10, 0)), 'branco'), P('estrela', star(0, 34, 7, 3), 'amarelo'), P('espada', U(rect(52, 14, 8, 80, 2), rect(52, -22, 30, 7, 2), rect(52, -34, 8, 14, 2)), 'cinza'), P('punho', rect(52, -22, 30, 7, 2), 'mostarda')]
    ps[1].geom = U(rect(0, 4, 10, 80, 0), rect(0, 14, 50, 10, 0)).intersection(ps[0].geom); ps[2].geom = star(-20, 28, 6, 2.6)
    ps[3].geom = U(soft(Polygon([(48, 60), (52, 72), (56, 60), (56, -20), (48, -20)]), 1)); ps[4].geom = U(rect(52, -22, 30, 7, 2), rect(52, -32, 9, 14, 2))
    return Fa('Escudo e Espada', ps, 'amarelo')

def robo():
    ps = [P('antena', U(rect(0, 70, 3, 14, 0), circ(0, 80, 5)), 'vermelho'), P('cabeça', soft(rect(0, 46, 54, 40, 8), 2), 'cinza'), P('corpo', soft(rect(0, -4, 64, 60, 6), 2), 'azulc'), P('braço', U(rect(-44, -4, 10, 44, 4), rect(44, -4, 10, 44, 4)), 'cinzaesc'), P('mão', U(circ(-44, -28, 8), circ(44, -28, 8)), 'amarelo'),
          P('olho', U(circ(-12, 48, 8), circ(12, 48, 8)), 'branco'), P('pupila', U(circ(-12, 48, 3.4), circ(12, 48, 3.4)), 'preto'), P('boca', rect(0, 34, 26, 5, 1), 'preto'), P('botão', U(circ(-14, 6, 5), circ(0, 6, 5), circ(14, 6, 5)), 'vermelho'), P('visor', rect(0, -16, 40, 14, 3), 'verde'), P('perna', U(rect(-14, -50, 14, 20, 2), rect(14, -50, 14, 20, 2)), 'cinzaesc')]
    ps[5].geom = U(circ(-12, 48, 8), circ(12, 48, 8)); ps[6].geom = U(circ(-12, 48, 3.4), circ(12, 48, 3.4)); ps[3].geom = U(rect(-42, 0, 10, 44, 4), rect(42, 0, 10, 44, 4))
    ps[4].geom = U(circ(-42, -26, 8), circ(42, -26, 8)); ps[10].geom = U(rect(-14, -44, 14, 20, 2), rect(14, -44, 14, 20, 2))
    ps[2].geom = soft(rect(0, -2, 64, 56, 6), 2)
    return Fa('Robozinho', ps, 'amarelo', 'Tecnologia e imaginação')

def astronauta():
    ps = [P('mochila', soft(rect(0, 0, 70, 70, 6), 2), 'cinza'), P('corpo', soft(rect(0, -10, 50, 60, 10), 2), 'branco'), P('capacete', circ(0, 38, 30), 'branco'), P('viseira', soft(ell(0, 38, 21, 18), 4), 'azul'), P('brilho', ell(-8, 44, 5, 3, 25), 'azulc'),
          P('braço', U(rect(-34, -6, 12, 40, 5), rect(34, -6, 12, 40, 5)), 'branco'), P('bota', U(rect(-12, -48, 16, 14, 5), rect(12, -48, 16, 14, 5)), 'cinza'), P('painel', rect(0, -6, 28, 18, 3), 'cinzaesc'), P('botão', U(circ(-8, -6, 3), circ(0, -6, 3), circ(8, -6, 3)), 'vermelho'),
          P('bandeira', rect(40, 46, 22, 14, 0), 'vermelho'), P('estrela', star(-52, 54, 7, 3), 'amarelo')]
    ps[0].geom = soft(rect(0, 4, 66, 56, 6), 2); ps[1].geom = soft(rect(0, -10, 48, 56, 10), 2); ps[9].geom = U(circ(-48, -34, 0.1)) if False else star(46, 52, 8, 3.4)
    ps[9].name = 'estrela (2)'; ps[9].color = 'amarelo'; ps[10].geom = U(star(-54, 56, 7, 3), star(56, 6, 6, 2.6))
    return Fa('Astronauta', ps, 'marinho', 'Espaço e imaginação')

def alien():
    ps = [P('antena', U(thick(LineString([(-12, 50), (-20, 70)]), 2.4), thick(LineString([(12, 50), (20, 70)]), 2.4), circ(-20, 72, 5), circ(20, 72, 5)), 'lima'), P('cabeça', ell(0, 12, 38, 42), 'lima'), P('olho', U(ell(-16, 18, 10, 14, 15), ell(16, 18, 10, 14, -15)), 'preto'), P('brilho', U(circ(-14, 24, 2.6), circ(18, 24, 2.6)), 'branco'),
          P('boca', arc_line(0, -4, 12, 200, 340).buffer(1.3), 'roxo'), P('bochecha', U(circ(-30, -2, 4.4), circ(30, -2, 4.4)), 'rosa')]
    return Fa('Alienígena', ps, 'marinho', 'Espaço e imaginação')

def fantasma():
    body = U(circ(0, 18, 38), rect(0, -22, 76, 40, 0))
    body = U(circ(0, 18, 38), rect(0, -14, 76, 56, 0)).difference(U(*[circ(-26+i*26, -50, 13) for i in range(3)]))
    body = soft(U(circ(0, 18, 38), rect(0, -18, 76, 48, 0)), 2)
    wave = U(*[circ(-25+i*25, -44, 12.5) for i in range(4)][:3])
    ps = [P('fantasma', U(body.difference(rect(0, -50, 90, 20, 0)), U(*[circ(-25.3+i*25.3, -42, 12.7) for i in range(3)])), 'branco'), P('olho', U(ell(-14, 20, 5, 8), ell(14, 20, 5, 8)), 'preto'), P('boca', ell(0, 2, 6, 9), 'preto'), P('bochecha', U(circ(-26, 6, 5), circ(26, 6, 5)), 'rosa')]
    return Fa('Fantasminha', ps, 'roxo', 'Halloween')

def bruxa():
    ps = [P('chapéu (aba)', ell(0, 22, 46, 9), 'roxo'), P('chapéu', soft(Polygon([(-24, 24), (24, 24), (6, 78), (-4, 80)]), 2), 'roxo'), P('faixa', rect(0, 30, 44, 7, 0), 'laranja'), P('fivela', rect(0, 30, 10, 10, 1), 'amarelo'), P('rosto', ell(0, 0, 28, 26), 'verde'), P('olho', U(circ(-10, 4, 3), circ(10, 4, 3)), 'preto'),
          P('nariz', circ(0, -4, 4), 'verdees'), P('cabelo', U(rect(-30, -14, 9, 40, 4), rect(30, -14, 9, 40, 4)), 'preto'), P('sorriso', arc_line(0, -8, 12, 200, 340).buffer(1), 'vermelho')]
    ps[2].geom = rect(0, 31, 38, 7, 0).intersection(ps[1].geom.buffer(1)); ps[3].geom = rect(0, 31, 9, 9, 1)
    ps[7].geom = U(rect(-30, -12, 9, 38, 4), rect(30, -12, 9, 38, 4))
    ps[8].geom = arc_line(0, -6, 12, 200, 340).buffer(1)
    return Fa('Bruxinha', ps, 'laranja', 'Halloween')

def esqueleto():
    return None

def arvore_natal():
    ps = [P('tronco', rect(0, -60, 14, 14, 1), 'marrom'), P('copa (baixo)', tri(0, -28, 90, 50, 0, 2), 'verdees'), P('copa (meio)', tri(0, 8, 72, 44, 0, 2), 'verde'), P('copa (cima)', tri(0, 40, 52, 38, 0, 2), 'lima'), P('estrela', star(0, 68, 11, 4.6), 'amarelo'),
          P('bola', U(circ(-20, -30, 6), circ(24, -22, 6), circ(0, 4, 6), circ(-18, 16, 5.4), circ(16, 36, 5), circ(-6, 38, 5)), 'vermelho'), P('luzinha', U(circ(22, 6, 3.2), circ(-26, -14, 3.2), circ(8, 22, 3.2), circ(-2, -22, 3.2)), 'amarelo'), P('presente', U(rect(-40, -66, 18, 14, 1), rect(34, -68, 22, 12, 1)), 'azul')]
    ps[7].geom = U(rect(-36, -64, 16, 12, 1), rect(34, -66, 20, 10, 1)); ps[7].color = 'rosa'
    return Fa('Árvore de Natal', ps, 'azulc', 'Natal')

def boneco_neve():
    ps = [P('corpo (baixo)', circ(0, -26, 36), 'branco'), P('corpo (meio)', circ(0, 22, 26), 'branco'), P('cabeça', circ(0, 56, 18), 'branco'), P('chapéu', U(rect(0, 72, 30, 3, 0), rect(0, 80, 22, 16, 1)), 'preto'), P('cachecol', soft(U(rect(0, 40, 36, 8, 3), rect(18, 28, 8, 22, 2)), 1), 'vermelho'),
          P('nariz', tri(8, 56, 7, 20, -90, .5), 'laranja'), P('olho', U(circ(-7, 60, 2), circ(7, 60, 2)), 'preto'), P('botão', U(circ(0, 24, 3), circ(0, 14, 3), circ(0, 4, 3)), 'preto'), P('braço', U(thick(LineString([(-24, 24), (-54, 40)]), 3), thick(LineString([(24, 24), (54, 40)]), 3)), 'marrom'), P('neve', U(star(-56, 70, 6, 2.4, 6), star(54, 8, 7, 3, 6), star(-52, -10, 5, 2, 6)), 'azulc')]
    return Fa('Boneco de Neve', ps, 'azul', 'Natal e inverno')

def papai_noel():
    ps = [P('gorro', soft(U(Polygon([(-26, 40), (26, 40), (10, 78), (-4, 80)])), 2), 'vermelho'), P('pompom', circ(8, 80, 7), 'branco'), P('barba', U(circ(0, 4, 34).intersection(box(-40, -50, 40, 8)), circ(-22, 8, 14), circ(22, 8, 14)), 'branco'), P('rosto', ell(0, 22, 26, 24), 'pessego'),
          P('pelo do gorro', rect(0, 40, 56, 11, 5), 'branco'), P('olho', U(circ(-9, 26, 2.4), circ(9, 26, 2.4)), 'preto'), P('nariz', circ(0, 18, 5), 'rosa'), P('bigode', U(ell(-9, 10, 11, 6, 15), ell(9, 10, 11, 6, -15)), 'branco'), P('sobrancelha', U(rect(-9, 32, 10, 3.5, 1), rect(9, 32, 10, 3.5, 1)), 'branco')]
    ps[2].geom = U(circ(0, 0, 34).intersection(box(-40, -50, 40, 10)), circ(-26, 10, 12), circ(26, 10, 12))
    return Fa('Papai Noel', ps, 'azulc', 'Natal')

def meia_natal():
    sh = soft(U(rect(-4, 26, 40, 76, 4), rect(12, -22, 66, 32, 14)), 4)
    ps = [P('meia de Natal', sh, 'vermelho'), P('punho', rect(-4, 56, 40, 18, 3), 'branco'), P('calcanhar e ponta', U(circ(-14, -22, 0.1)), 'verde'), P('listra', U(rect(-4, 30, 40, 7, 0), rect(-4, 16, 40, 7, 0)), 'verde'), P('estrela', star(30, -22, 9, 4), 'amarelo'), P('presente', rect(-4, 80, 14, 12, 1), 'azul')]
    ps[1].geom = rect(-4, 56, 40, 18, 3).intersection(sh); ps[2].geom = U(circ(-14, -22, 8).intersection(sh), ell(56, -18, 10, 10).intersection(sh)); ps[2].color = 'verde'
    ps[3].geom = U(rect(-4, 34, 40, 6, 0), rect(-4, 22, 40, 6, 0)).intersection(sh); ps.pop(); ps[2].geom = circ(-14, -22, 8).intersection(sh)
    ps[2].name = 'calcanhar'
    return Fa('Meia de Natal', ps, 'verdees', 'Natal')

def guirlanda():
    ps = [P('guirlanda', circ(0, 0, 54).difference(circ(0, 0, 30)), 'verde'), P('folha', U(*[rot(ell(0, 44, 5, 11), a*22.5, (0, 0)) for a in range(16)]), 'verdees'), P('laço', U(tri(-12, -50, 18, 16, 90, 1.5), tri(12, -50, 18, 16, -90, 1.5), circ(0, -50, 5)), 'vermelho'), P('bolinha', U(*[circ(42*math.cos(math.radians(a)), 42*math.sin(math.radians(a)), 4) for a in (30, 90, 150, 210, 330)]), 'vermelho')]
    ps[1].geom = U(*[rot(ell(0, 42, 4, 10), a*30+8, (0, 0)) for a in range(12)])
    return Fa('Guirlanda de Natal', ps, 'bege', 'Natal')

def estrela_natal():
    return Fa('Estrela de Natal', [P('estrela', star(0, 0, 58, 25, 5, 90, 3), 'amarelo'), P('brilho', star(0, 0, 32, 14, 5, 90, 2), 'mostarda')]+kawaii(0, 0, 1.2), 'marinho', 'Natal')

def coelho_pascoa():
    ps = [P('orelha', U(rot(ell(-16, 54, 9, 28), 8, (-16, 54)), rot(ell(16, 54, 9, 28), -8, (16, 54))), 'branco'), P('orelha (interna)', U(rot(ell(-16, 54, 4.6, 22), 8, (-16, 54)), rot(ell(16, 54, 4.6, 22), -8, (16, 54))), 'rosa'), P('corpo', ell(0, -34, 28, 30), 'branco'), P('cabeça', ell(0, 6, 28, 24), 'branco'),
          P('olho', U(circ(-10, 12, 2.6), circ(10, 12, 2.6)), 'preto'), P('nariz', circ(0, 2, 3.4), 'rosaesc'), P('bochecha', U(circ(-18, 2, 4.4), circ(18, 2, 4.4)), 'rosa'), P('laço', U(tri(-9, -12, 12, 12, 90, .8), tri(9, -12, 12, 12, -90, .8), circ(0, -12, 3)), 'azul'), P('cesta', soft(Polygon([(-30, -44), (30, -44), (24, -70), (-24, -70)]), 3), 'marrom'), P('ovo', U(ell(-12, -46, 6, 8), ell(2, -48, 6, 8), ell(14, -46, 6, 8)), 'amarelo')]
    ps[8].geom = U(thick(arc_line(0, -44, 28, 20, 160), 3)); ps[8].color = 'marrom'
    ps[9].geom = ell(0, -52, 0.1, 0.1)
    ps.pop(); ps.pop()
    ps.append(P('pata', U(ell(-12, -62, 10, 6), ell(12, -62, 10, 6)), 'branco')); ps.append(P('barriga', ell(0, -34, 16, 20), 'rosa'))
    ps[3].marks = [arc_line(-3, -2, 3, 180, 360), arc_line(3, -2, 3, 180, 360)]
    return Fa('Coelhinho da Páscoa', ps, 'menta', 'Páscoa')

def ovo_pascoa(title='Ovo de Páscoa', c1='rosa', c2='amarelo', base='azulc'):
    egg = soft(U(ell(0, 12, 34, 44), circ(0, -10, 34)), 2)
    egg = U(ell(0, 10, 32, 46).intersection(box(-40, 8, 40, 70)), ell(0, 8, 36, 44).intersection(box(-40, -60, 40, 8)))
    ps = [P('ovo', egg, c1), P('faixa', U(rect(0, 18, 80, 8, 0), rect(0, -8, 80, 8, 0)).intersection(egg), c2), P('ziguezague', thick(LineString([(-34+i*9, 40 if i % 2 == 0 else 32) for i in range(8)]), 2.6).intersection(egg), 'branco'), P('bolinha', U(*[circ(-18+i*18, -30, 4) for i in range(3)]), 'branco'), P('estrela', star(0, 4, 6, 2.5), 'branco')]
    return Fa(title, ps, base, 'Páscoa')

def cesta_pascoa():
    ps = [P('alça', thick(arc_line(0, 6, 46, 10, 170), 5), 'marrom'), P('cesta', soft(Polygon([(-54, 6), (54, 6), (44, -46), (-44, -46)]), 6), 'bege', 1, [LineString([(-50, -12), (50, -12)]), LineString([(-47, -30), (47, -30)])]), P('ovo', U(ell(-24, 18, 11, 14), ell(0, 22, 11, 14), ell(24, 18, 11, 14)), 'rosa'), P('listra', U(rect(-24, 18, 22, 5, 0), rect(0, 22, 22, 5, 0), rect(24, 18, 22, 5, 0)), 'azul'), P('grama', U(*[tri(-34+i*10, 8, 8, 16, 0, .4) for i in range(8)]), 'verde')]
    ps[3].geom = U(rect(-24, 18, 20, 5, 0).intersection(ell(-24, 18, 11, 14)), rect(0, 22, 20, 5, 0).intersection(ell(0, 22, 11, 14)), rect(24, 18, 20, 5, 0).intersection(ell(24, 18, 11, 14)))
    return Fa('Cesta de Páscoa', ps, 'menta', 'Páscoa')

def coracao_amor(title='Coração Apaixonado'):
    return Fa(title, [P('coração', heart(0, 0, 112), 'vermelho'), P('brilho', ell(-24, 22, 8, 14, 35), 'rosa')]+kawaii(0, -2, 1.3), 'rosa', 'Dia dos Namorados / Mães')

def coracao_asas():
    return Fa('Coração com Asas', [P('asa', U(rot(ell(-52, 14, 28, 12), 25, (-52, 14)), rot(ell(-46, 0, 22, 9), 15, (-46, 0)), rot(ell(52, 14, 28, 12), -25, (52, 14)), rot(ell(46, 0, 22, 9), -15, (46, 0))), 'branco'), P('coração', heart(0, 0, 70), 'rosaesc')], 'azulc', 'Dia dos Namorados / Mães')

def bandeirinhas():
    cols = ['vermelho', 'amarelo', 'azul', 'verde', 'laranja', 'rosa']
    ps = [P('barbante', thick(curve([(-64, 32), (-30, 18), (0, 14), (30, 18), (64, 32)]), 1.6), 'marrom')]
    for i, c in enumerate(cols):
        t = (i+0.5)/6*128-64
        y = 14+ (abs(t)/64)**2*18
        ps.append(P('bandeirinha', tri(t, y-12, 22, 24, 180, 1.2), c))
    ps[1:] = [P('bandeirinha '+PALETTE[c][1], tri(t, 14+(abs(t)/64)**2*18-12, 22, 24, 180, 1.2), c) for t, c in [((i+0.5)/6*128-64, cols[i]) for i in range(6)]]
    ps[0].geom = U(thick(curve([(-64, 34), (-30, 20), (0, 16), (30, 20), (64, 34)]), 1.6))
    return Fa('Bandeirinhas Juninas', ps, 'bege', 'Festa Junina')

def balao_junino():
    env = U(circ(0, 26, 38), tri(0, -10, 42, 34, 180, 2).intersection(box(-30, -40, 30, 0)))
    ps = [P('balão', env, 'vermelho'), P('gomo', U(env.intersection(rect(0, 26, 14, 100, 0)), env.intersection(rect(-30, 26, 12, 100, 0)), env.intersection(rect(30, 26, 12, 100, 0))), 'amarelo'), P('boca', rect(0, -28, 14, 6, 1), 'marromesc'), P('chama', ell(0, -42, 5, 9), 'laranja')]
    return Fa('Balão Junino', ps, 'marinho', 'Festa Junina')

def fogueira():
    ps = [P('lenha', U(rect(0, -44, 70, 10, 4, 18), rect(0, -44, 70, 10, 4, -18)), 'marrom'), P('chama', soft(U(ell(0, 0, 24, 40), ell(-22, -12, 12, 26, 18), ell(22, -12, 12, 26, -18)), 4), 'vermelho'), P('chama (meio)', U(ell(0, -6, 15, 30), ell(-16, -18, 7, 17, 18), ell(16, -18, 7, 17, -18)), 'laranja'), P('chama (centro)', ell(0, -14, 8, 18), 'amarelo'), P('faísca', U(circ(-30, 36, 2.4), circ(34, 28, 2.4), circ(-12, 52, 2), circ(18, 54, 2)), 'amarelo')]
    return Fa('Fogueira', ps, 'marinho', 'Festa Junina e acampamento')

def pirata():
    ps = [P('chapéu', soft(U(Polygon([(-44, 40), (44, 40), (30, 60), (0, 72), (-30, 60)])), 3), 'preto'), P('caveira', U(circ(0, 54, 6), rect(0, 47, 6, 6, 0)), 'branco'), P('rosto', circ(0, 14, 34), 'pessego'), P('tapa-olho', U(circ(-12, 16, 9), thick(LineString([(-34, 30), (10, 8)]), 2.6)), 'preto'), P('olho', circ(12, 16, 3.4), 'preto'),
          P('bigode', U(ell(-10, -6, 10, 4, 10), ell(10, -6, 10, 4, -10)), 'marromesc'), P('bochecha', U(circ(-26, -4, 4.6), circ(26, -4, 4.6)), 'rosa'), P('sorriso', arc_line(0, -6, 12, 200, 340).buffer(1.2), 'vermelho'), P('brinco', circ(-34, 0, 4.6).difference(circ(-34, 0, 2.6)), 'amarelo')]
    ps[0].geom = soft(Polygon([(-46, 42), (46, 42), (32, 62), (0, 72), (-32, 62)]), 3); ps[1].geom = U(circ(0, 54, 6.5), rect(0, 47, 6, 5, 0))
    return Fa('Pirata', ps, 'azulc', 'Aventura')

def bau():
    ps = [P('tampa', soft(U(rect(0, 12, 84, 22, 0), circ(0, 12, 42).intersection(box(-45, 12, 45, 60))), 3), 'marrom'), P('baú', soft(rect(0, -20, 84, 44, 3), 2), 'marromesc'), P('faixa', U(rect(-26, -20, 10, 44, 0), rect(26, -20, 10, 44, 0)), 'cinzaesc'), P('fechadura', soft(rect(0, 2, 14, 18, 2), 1), 'amarelo'), P('moeda', U(circ(-14, 40, 9), circ(8, 46, 9)), 'amarelo'), P('gema', tri(30, 40, 14, 14, 0, 1), 'turquesa')]
    ps[0].geom = soft(U(circ(0, 6, 42).intersection(box(-45, 6, 45, 60))), 3)
    ps[4].geom = U(circ(-14, 34, 0.1)); ps[4].geom = U(circ(-6, 38, 8), circ(14, 36, 8)); ps[5].geom = tri(-24, 30, 12, 12, 0, 1)
    return Fa('Baú do Tesouro', ps, 'amarelo', 'Aventura')

def dino_ovo():
    return None

def mapa_x():
    ps = [P('mapa', soft(rect(0, 0, 100, 76, 4), 2), 'bege'), P('trilha', U(*[circ(-40+i*14, [20, 4, 14, -6, -2, -18][i % 6], 2.2) for i in range(6)]), 'vermelho'), P('X', U(rot(rect(32, -20, 5, 26, 1), 45, (32, -20)), rot(rect(32, -20, 5, 26, 1), -45, (32, -20))), 'vermelho'), P('ilha', blob(-24, -10, 18, 12, .2, 5), 'verde'), P('onda', U(*[circ(10+i*9, 24, 4) for i in range(4)]), 'azul')]
    return Fa('Mapa do Tesouro', ps, 'marrom', 'Aventura')

def unicornio_arco():
    return None

def flor_dia_maes():
    ps = [P('caule', thick(curve([(0, -8), (4, -34), (0, -66)]), 6), 'verdees'), P('folha', U(rot(ell(18, -40, 16, 6), 30, (18, -40)), rot(ell(-18, -50, 16, 6), -30, (-18, -50))), 'verde'), P('pétala', affinity.translate(U(*[circ(24*math.cos(math.radians(a+90)), 24*math.sin(math.radians(a+90)), 15) for a in range(0, 360, 60)]), 0, 22), 'rosa'), P('miolo', circ(0, 22, 14), 'amarelo'), P('coração', heart(0, 22, 14), 'vermelho'), P('laço', U(tri(-12, -34, 16, 14, 90, 1), tri(12, -34, 16, 14, -90, 1), circ(0, -34, 4)), 'vermelho')]
    return Fa('Flor para a Mamãe', ps, 'lilas', 'Dia das Mães')

def gravata():
    ps = [P('nó', soft(Polygon([(-10, 40), (10, 40), (6, 26), (-6, 26)]), 2), 'azul'), P('gravata', soft(Polygon([(-8, 26), (8, 26), (22, -36), (0, -52), (-22, -36)]), 3), 'azul'), P('listra', U(*[rot(rect(0, 4-i*14, 60, 4, 0), -20, (0, 4-i*14)) for i in range(3)]), 'amarelo'), P('camisa', soft(Polygon([(-44, 60), (44, 60), (44, 40), (14, 30), (0, 40), (-14, 30), (-44, 40)]), 2), 'branco')]
    ps[2].geom = U(*[rot(rect(0, 8-i*14, 60, 4, 0), -20, (0, 8-i*14)) for i in range(3)]).intersection(ps[1].geom)
    return Fa('Gravata do Papai', ps, 'azulc', 'Dia dos Pais')

def cartola_mago():
    ps = [P('chapéu (aba)', ell(0, -14, 48, 12), 'roxo'), P('chapéu', soft(Polygon([(-26, -14), (26, -14), (10, 64), (-14, 68)]), 3), 'roxo'), P('faixa', rect(0, -2, 52, 8, 0), 'amarelo'), P('estrela', U(star(-4, 28, 8, 3.4), star(8, 10, 5, 2.2), star(-8, 46, 4, 1.8)), 'amarelo'), P('varinha', U(thick(LineString([(36, -40), (62, -10)]), 3.4)), 'preto'), P('ponta da varinha', circ(62, -10, 4.6), 'branco')]
    ps[2].geom = rect(0, -2, 50, 8, 0).intersection(ps[1].geom.buffer(1))
    return Fa('Chapéu de Mago', ps, 'azulc', 'Magia')

def poçao():
    ps = [P('rolha', rect(0, 52, 14, 12, 2), 'marrom'), P('frasco', soft(U(circ(0, -14, 36), rect(0, 22, 16, 50, 2)), 3), 'azulc'), P('poção', soft(circ(0, -14, 31).intersection(box(-40, -50, 40, -2)).union(circ(0, -14, 31).intersection(box(-40, -14, 40, 6))), 2), 'roxo'), P('bolhas', U(circ(-8, 2, 4), circ(10, 12, 3), circ(2, 28, 2.6)), 'lilas'), P('rótulo', soft(rect(0, -20, 26, 18, 3), 1), 'branco'), P('caveira', circ(0, -20, 5), 'preto')]
    ps[2].geom = circ(0, -14, 31).intersection(box(-40, -50, 40, -6))
    ps[5].geom = U(circ(0, -21, 4), rect(0, -25, 3, 3, 0))
    return Fa('Poção Mágica', ps, 'rosa', 'Magia')

FANT = [fada, sereia, princesa, cavaleiro, robo, astronauta, alien, fantasma, bruxa, arvore_natal, boneco_neve, papai_noel, meia_natal, guirlanda, estrela_natal, coelho_pascoa, ovo_pascoa,
        lambda: ovo_pascoa('Ovo de Páscoa Azul', 'azulc', 'laranja', 'rosa'), cesta_pascoa, coracao_amor, coracao_asas, bandeirinhas, balao_junino, fogueira, pirata, bau, mapa_x, flor_dia_maes, gravata, cartola_mago, poçao,
        lambda: abobora_h()]
from m_nature_food import abobora
def abobora_h(): 
    m = abobora('Abóbora de Halloween', True, 'roxo'); m.cat = 'Fantasia e Datas'; return m
def abobora_h2():
    m = abobora('Abóbora Sorridente', True, 'laranja'); m.cat = 'Fantasia e Datas'; return m

def emotion_list(): return emocoes()
